// SPDX-License-Identifier: GPL-3.0-only
// No MIDI hardware. Exercise the actual controllers with fake ports and delayed file reads.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import vm from "node:vm";
const source = name => readFileSync(new URL("../site/" + name, import.meta.url), "utf8");
const {Updater} = await import("data:text/javascript;base64," + Buffer.from(source("js/fm1ota.js")).toString("base64"));
const port = id => ({name:"FM-1", id, state:"connected"});
const up = new Updater({inputs:[port("a")], outputs:[port("1"),port("2")]});
await assert.rejects(up.find(), {code:"multiple"});
let closed = 0;
const link = {close(){closed++;}, send(){return false;}};
await assert.rejects(up.write({link}, [], () => {}), {code:"lost"});
assert.equal(closed, 1);
up.find = async () => ({link,id:{model:"other"}});
await assert.rejects(up.install([], "FM-1_39010000"), {code:"model"});
assert.equal(closed, 2);

const ui = {};
const $ = id => ui[id] ??= {addEventListener(k, f){this[k] = f;}, disabled:true};
let finishFetch, resolved;
const nav = {requestMIDIAccess: async () => ({})};
let restored;
const context = {
  document:{getElementById:$, documentElement:{}, querySelectorAll:()=>[]}, window:{addEventListener(){}},
  navigator:nav, confirm:()=>true, STOCK_V15_SIZE:1,
  validateStockPackage:async bytes => ({image:bytes, product:"FM-1_15"}),
  productOf:()=>"FM-1_39010000", logicalImage:x=>x,
  fetch:()=>new Promise(r=>finishFetch=()=>r({ok:true,arrayBuffer:async()=>[1]})),
  Updater:class {
    async find(){return null;}
    async install(img, product, step){
      restored = img[0];
      await new Promise(r=>resolved=r);
      step("done");
    }
  }
};
const script = source("install.html").split('<script type="module">')[1].split("</script>")[0];
vm.runInNewContext(script.replace(/^import .*$/gm,"").replace("/*META*/",'{"product":"FM-1_39010000"}'),context);
function choose(arrayBuffer) {
  $("stock-file").files = [{size:1,arrayBuffer}];
  return $("stock-file").change();
}
let first;
const late = choose(()=>new Promise(r=>first=r));
await choose(async()=>[2]);
first([1]);
await late;
const run = $("stock-go").click();
finishFetch();
await new Promise(setImmediate);
assert.equal(restored,2);
assert($("go").disabled && $("stock-go").disabled && $("stock-file").disabled);
resolved();
await run;
assert.match($("status").textContent,/V15 restored/);
assert.equal($("bar").value,100);
nav.requestMIDIAccess = async()=>{throw Error("denied");};
await $("go").click();
assert.equal($("bar").value,0);
assert.match($("status").textContent,/not allowed/);

const unrelated = new Map([["synth", {state:"connected",id:"synth",name:"Other keyboard"}]]);
const midi = {inputs:unrelated,outputs:unrelated};
class Option { constructor(text,value){this.text=text;this.value=value;} }
for(const id of ["out","inp","midiIn","midiOut"]) Object.assign($(id),{
  value:"",replaceChildren(first){this.value=first.value;},add(){}
});
nav.requestMIDIAccess = async()=>midi;
vm.runInNewContext(source("bank.html").split("<script>")[1].split("</script>")[0],{...context,Option});
$("connect").onclick();
await new Promise(setImmediate);
assert.equal($("out").value,"");
assert($("sendone").disabled);
assert.match($("cmsg").textContent,/MIDI ports available/);
assert.equal($("connect").textContent,"Refresh MIDI ports");
midi.outputs = new Map();
midi.onstatechange();
assert.match($("cmsg").textContent,/No MIDI output/);
midi.inputs = new Map();
midi.onstatechange();
assert.match($("cmsg").textContent,/No MIDI ports found/);
midi.inputs = midi.outputs = unrelated;
const editor = source("editor/ui.js");
vm.runInNewContext(editor.slice(editor.indexOf("  function pickPorts"),editor.indexOf("  function choosePorts"))+"pickPorts();",
  {midi, $, Option, tr:s=>s, choosePorts(){}});
assert.equal($("midiOut").value,"");
assert.equal($("midiIn").value,"");
