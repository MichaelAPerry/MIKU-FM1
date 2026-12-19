# Miku-FM 1.0 review

19 December 2026 · [Release notes](RELEASE_1_NOTES.md) · [Guide](MANUAL.md)

## 1. Verdict

**[1.0 released](https://github.com/MichaelAPerry/MIKU-FM1/releases/tag/v1.0).** Miku-FM 1.0 was tested on a physical FM-1 and in the emulator.
Back up your data before installing. For USB rescue, hold **OCT−** while switching on. See [installation and recovery](INSTALL.md) and the hardware checklist below.

The standard image has 49,408 bytes of flash free. The release and sanitizer suites passed 72/72 each.
[Device pages](evidence/device-pages-1.0.png) · [All twelve looks](evidence/device-scenes/twelve-style-scenes.png)

## 2. What changed

Line numbers refer to the cited revisions. High means potential memory damage, wrong data, wrong device or stuck sound.
Medium means a control, transfer or build can give a wrong result. Low means a presentation or maintenance issue.

| Severity | Finding and fix | Location | Commit | Evidence |
|---|---|---|---|---|
| High | Six accented drums wrote 37 characters plus the terminator into 30 bytes on the stack. Short names use 28 plus the terminator and fit the screen. | `native/dinghy.c:319,998,1013` | `3a558d4` | `page_text` builds the all-accent string |
| High | With ON BEAT at 100, stopping “it” after 256 frames could play its ending before the delayed vowel and leave both voices gated. Keep the events in order even across clock wrap. Refresh the editor's embedded engine too. | `firmware/app/engine.c:167` | `ac3c61d` | `english_engine` failed before and passed after, including harmony and wrap. `editor_html` checks the rebuild |
| High | SAVE compacted the live English table. Undo could sing “two” in place of “one” and copied steps could point at the wrong word. Compact a static copy and keep the live indices. | `native/dinghy.c:494` | `e34bd03` | `native_library` reproduces the old failure, checks the live song byte for byte, undoes, then reloads a one-entry v6 save |
| High | An idle activity flag could predate a queued note. The old save path ignored a failed HUSH enqueue. Song, bank and phrase writes now require the command queue to drain and audio to go idle. Abort on a full queue or after 800 ms. | `native/dinghy.c:487,565,627`, `native/phrase_ui.inc:19` | `e34bd03` | `native_library` exercises pending commands and an active tail. Physical erase timing remains open |
| High | Holding SAVE swallowed key releases. A full command ring could also lose note-offs. Service releases through the menu, retry them and respect the MIDI owner of a mono voice. | `native/dinghy.c:1380,1439,1677` | `6910145` | `native_key_ownership`, `native_midi_in` and paired emulator recording below |
| High | Installer discovery could choose the first matching pair or resume on another model's loader. Reject ambiguous pairs, require the matching loader, report loss and close transfer handlers on exit. | `site/js/fm1ota.js:118,189,203,218`, `site/install.html:176` | `6de35ee` | `web_devices` mocks ambiguity, model mismatch, loss and cleanup. Real re-enumeration still needs testing |
| High | The first MIDI port could be an unrelated instrument. A bank read could silently replace local phrases. Require port selection, invalidate identification on changes and confirm before replacing differing local entries. | `site/bank.html:174`, `site/editor/ui.js:365,432,474` | `6de35ee` | `web_devices` checks unsolicited selection. Reviewed the read and cancel branches directly |
| Medium | A V15 restore announced Miku-FM success. Late file checks could select an older file or re-enable controls mid-write. Track the latest choice, lock controls, reset progress and name the actual target in both languages. | `site/install.html:145,160,192` | `6de35ee` | `web_devices` finishes two selections out of order, completes a mocked restore and retries with permission denied |
| Medium | Switching songs could leave previous English clipboard indices and LYRICS or BANK state active. Clear song-specific copies, keep Japanese copies, refresh the open editor. Track buttons can no longer divert PHRASE notes away from VOCAL. | `native/dinghy.c:459,1318,1475` | `3a558d4`, `6910145` | Traced load and HOME handlers. `native_library` and `native_key_ownership` cover related paths, not every page transition |
| Medium | DANCE labels shared eight pixels. Give them separate positions. Fit long GEN, STAGE, LYRICS and toast text, preserve capitals, clear stale phrase lines and tell the truth about releasing SAVE. | `native/dinghy.c:910,1187,1259,1294,1375`, `native/lyrics_ui.inc:90`, `native/phrase_ui.inc:105` | `3a558d4`, `6910145` | Current LCD captures, font widths, `page_text` with 741 states across DANCE, BANK and LIBRARY plus line and drum checks |
| Medium | A release lookup failure could publish a development image on a main update. Stop on failure. Include MIT and dictionary notices in the release materials. | `.github/workflows/pages.yml:46`, `.github/workflows/release.yml:72` | `009b4ec` | Reviewed shell branches and package list, parsed workflows, staged site locally. CI was not run |
| Medium | Capture scripts landed one page early after PHRASE and the trailer said 0.7 regardless of package. Count the extra HOME, preserve older routes and derive captions from the package. | `tools/capture_bank_library_emu.py:20`, `tools/playback_emu_profile.py:39`, `tools/video/walkthrough.py:60`, `.github/workflows/media.yml:39` | `009b4ec`, `f5d2028` | Counted navigation against the native enum. `walkthrough` checks 0.7, 0.8, 0.9 and 1.0 timelines without making media |
| Low | Conflicting versions, page counts, save instructions and review entry points. Use the manual heading for the guide, keep compatibility minimums explicit and separate publication from the candidate. | `CMakeLists.txt:2`, `docs/MANUAL.md:1`, `tools/guide_html.py:127`, `site/bank.html:18`, `HANDOFF.md:1` | `50adb1f`, `7ca2712`, `ceecd9c` | `guide_html`, local links, browser checks |
| Low | There was no single check for a candidate sheet together with the shared lip overlay. Run both real packers in memory. | `tools/check_sheet.py:14`, `tools/mouth_pack.py:263` | `59f0bea` | `sheet_conversion` compares all three committed headers |

### Screen fixes after the merge

1. **Medium · Slot confirmations.** Moving from slot 2 to empty slot 6 left OVERWRITE? REC AGAIN on the screen.
   Returning to 2 could still confirm the first request. Cancel the slot confirmation when the target changes
   or the user leaves. Expire messages while SAVE is held. During playback, REC says STOP FIRST before asking
   about replacement. LIBRARY distinguishes an empty slot from a saved song and labels the factory restore action.
   `3ae2b1e`, `native/dinghy.c:662,1440,1512,1644`, `native/library_ui.inc:3–21`. Checked in `native_library`,
   `page_text` and the emulator.
2. **Medium · Stale pixels.** BANK messages cleared only 24 rows, leaving parts of the large title underneath.
   Clear through row 28, inset the bottom help and give the tallest operator bars room below the caption.
   PATTERN refreshed the roll only on the current row. Clear the last playhead when playback moves off it.
   `3ae2b1e`, `native/dinghy.c:1358,1712`, `native/bank_ui.inc:35,61`. Checked both transitions and maximum bars.
3. **Medium · Syllables and hints.** STAGE and DANCE cut seven-letter spellings after five. The dial also had
   too little room for its neighbours. Show all seven letters and mark the default vowel (A). PHRASE shows
   the destination row. TYPE shows the language being edited even when the slot is empty or holds the other language.
   LOOK and TYPE distinguish playback from stopped editing. BANK says to load a DX7 voice before editing it.
   `3ae2b1e`, `native/dinghy.c:1080,1303`, `native/phrase_ui.inc:122,135`, `native/visuals_ui.inc:34`, `native/bank_ui.inc:46`.
   Checked THROUGH on both screens and ran `page_text` with 2,798 cases including all typing cursor positions.
4. **Medium · Site.** The navigation overran a 320 px window, the installer squeezed its sprite and the home
   dancer covered a tablet button. Wrap links and the installer heading, reserve space for the sprite and keep
   the text readable against the banner. Name SAKURA SAKURA on first boot, label older screenshots, remove
   the misleading release link label and timing guarantee. The bank tool reported a connection without any ports.
   Show available ports and distinguish an input-only setup. `eca84da`, `site/index.html:23,56,99`, `site/site.css:21,48,73`,
   `site/install.html:19,67,99`, `site/editor.html`, `site/bank.html:180`. Checked with `web_devices` and Chromium.

### Earlier cleanup

Removed duplicate flash waits, redundant SAVE state, unused DANCE calculations and browser variables.
Kept the MIT host prototype and its tests. Its MIK1 files are a separate format from the device's MKS2.
Moved the two PR21 review files, the old handoff index and project state to [the archive](archive/).
Keep DX7_BANK_HANDOFF and DEVICE_LOOK_HANDOFF for their measurements. Archive those and the NEXTGEN milestone
notes together once the current hardware evidence replaces them.

## 3. Remaining findings

### Confirmed limitations

- **An interrupted save can lose data.** Dinghy's `firmware/src/platform.c:219` computes a CRC32, erases in place,
  writes the payload and commits the header last. The CRC detects a failed write but cannot restore the previous copy.
  Song and settings commit separately (`native/dinghy.c:501`). The look can fail after the song succeeds.
  One phrase edit rewrites the sector containing four records (`native/phrase_ui.inc:19`).
  A DX7 import writes two independent blobs (`native/dinghy.c:627`). A power cut between them can leave two
  individually valid halves from different banks. Software rollback needs power. Changing this safely needs a storage design and upgrade tests.
- **Compatibility costs RAM.** The save copy costs 6,672 static bytes. Unused entries still count against the live
  120-syllable limit until save and reload. Reclaiming them earlier would require updating all outstanding references,
  including Undo. The saved file contains only the entries in use.
- **Choosing the physical unit still matters.** MIDI port names and product identity cannot distinguish two units
  of the same model across unplug and reconnect. Keep one connected. The generic DX7 tool can send to a deliberately
  selected synthesizer. A browser send does not prove that the FM-1 accepted or stored a bank.

### Suspected, with checks to settle them

- `native/dinghy.c:371` stops waiting for the engine lock after 40 ms and ignores the result.
  `firmware/app/engine.c:287` acknowledges the lock but still reads mixer and voice bytes every block.
  A long edit might expose a partial change or click. Log lock timeouts and record the output during load, GEN and Undo.
- The command ring has 32 entries but live English rotates through eight syllable slots
  (`firmware/app/engine.h`, `native/phrase_ui.inc:30`). A burst might reuse a syllable before the interrupt consumes it.
  Trace slot numbers under simultaneous MIDI and key input. The delayed vocal queue also has a 16-event immediate fallback.
  No stuck note was reproduced on these paths after the fixes.
- Listen for clicks on note stealing, pedal release and patch replacement with DX7 chords, bass, harmony and effects together.
  The device DSP is integer, so floating-point denormals are not an interrupt issue. Host timing cannot establish device deadlines.
- Older scene captures show partial bodies. The current render below does not reproduce that cut. Check transitions on an LCD
  before attributing it to an entrance frame, a partial redraw or an old build.

### Input review (added after the review above, now merged)

| Severity | Finding and fix | Location | Evidence |
|---|---|---|---|
| High | A phrase sent over USB while a note still rang was handled again from inside its own store, because storing polls USB before the message is released. One transfer could erase the sector several times and grow the stack. A message arriving during a panel store could also replace the phrase being stored. Handle one at a time and wait for silence before reading the sector. | `native/phrase_ui.inc` | `native_phrase_store` runs the device code and fails on 0.9 |
| Low | A v6 song too short to hold its syllable count was read past its end before being rejected. | `firmware/song/song_io.c` | `damaged_input` fails on 0.9 under AddressSanitizer |

`damaged_input` feeds cut, altered and random songs, phrases, DX7 dumps and USB messages to every decoder under the
address and undefined-behaviour sanitizers, then saves, reloads and plays what they accept. No other fault was found.
At merge, 72 of 72 host tests passed. The image was 512,008 bytes (69,556 free), static RAM 66,416, pool 284,652.

## 4. Suggested improvements

| Rank | Change | Benefit | Effort | Risk |
|---|---|---|---|---|
| 1 | Keep backed-up 0.6–0.9 fixtures and run an upgrade and reboot matrix on every candidate | Detect changes in sound, slot mapping and retained data | Medium | Low with copies |
| 2 | Trace audio lock timeouts, queue depth and worst interrupt time in a diagnostic build | Settle the timing and burst questions before changing the engine | Small | Low, check instrumentation overhead |
| 3 | Design a spare-sector journal with generation numbers and recovery tests for connected records | Preserve the last complete save through loss of power | Large | High, affects storage layout and wear |
| 4 | Carry live syllable data with queued attacks if reuse is observed | Keep rapid PHRASE playing faithful | Medium | Medium, interrupt and RAM cost |
| 5 | Split the slow full-sheet identity check from quick local iteration while retaining it in the complete suite | Faster edit feedback | Small | Low if CI still requires the full suite |

## 5. Released art

The original plan for a partial refresh was superseded. Google Nano Banana 3 supplied the new
reference, ORIGINAL, eleven paired sheets, banner and icon. [Art notes](ART_PROMPTS.md) describe
the prompts and conversion. The [PCL credit and restrictions](../LICENSING.md) apply to every export.

- The face uses a 90 × 90 cell. Register each expression before fitting the portrait set. Filter against alpha
  to keep the magenta key out of edges. Check the new shared mouth shapes against each neutral face,
  including the lower edge of SNOW GLOW above the scarf. [All twelve mouth shapes](evidence/mouths/approval_sheet.png).
- The 61 × 71 dance frames retain the foot baseline and the shorter bow. RETRO WAVE's loose hair
  stays within its tile at device size. The pink tips vary in warmth across the reduced palettes.
  FESTIVAL's red hand detail still blends with the hair tips during the singing poses.
- SUMMER BEAT stays at index 8 with a sun hat, T-shirt, long shorts and trainers. All 12 saved IDs
  still select their original slots. The companion uses the packed firmware pixels.
- Comparing a host-only reference with all vowel images against the shipped atlases saved 65,389 bytes
  of face arrays. The test checks palettes, retained expressions, dirty rectangles and every dance row.
  The additional outfits use 297,774 of 340,000 bytes. The shared mouth atlas and tables use 672 bytes.

## 6. Before and after

Baseline `f320f42` against 1.0. I checked the earlier logs against the native binaries and symbol
maps, rebuilt the 0.9 release and used the pinned Dinghy checkout for 1.0. Native builds used the
JieLi tools, AC79 SDK `d179b4484759423312073f5fbb232501aa491047` and Dinghy
`f77bf03283bbb2c05294b01cdad68a30b410f93d`. Local archives of the pin replaced checkout and cleanup in the
build setup. The compiler, HAL and resource checks ran as usual.

| Profile, bytes | Image before → after | Flash free before → after | Static RAM before → after | Pool before → after |
|---|---:|---:|---:|---:|
| Default | 512,340 → 532,156 | 69,224 → 49,408 | 59,760 → 66,416 | 284,652 → 284,652 |
| Release 0.9 → 1.0 | 512,340 → 532,156 | 69,224 → 49,408 | 59,760 → 66,416 | 284,652 → 284,652 |
| Experimental video | 519,344 → 539,648 | 62,220 → 41,916 | 58,112 → 64,784 | 304,152 → 304,152 |
| Video benchmark | 518,924 → 539,308 | 62,640 → 42,256 | 58,096 → 64,768 | 295,960 → 295,960 |

All pass. Image limit 581,564 bytes, static limit 98,304, pool limit 344,064. Minimum free respectively
0, 16,384 and 32,768. The closest pool result is video with 39,912 free, 7,144 above reserve.
Standard static RAM has 31,888 free. The padded 612,223-byte package is not the flash measurement.
Release identity is `FM-1_39010000`. The art pass added 19,560 bytes to the image with no change in static RAM or pool use.
The local 1.0 package used for emulator captures had SHA-256
`0c926d72262424c9a51ee3de7172882c28ede8af82ff14630a5dec94ef6d2c18`.
Use the published SHA256SUMS for downloads.

| Check | Result |
|---|---|
| Release host build and full CTest | 67/67 before, 72/72 after. Added `web_devices`, `walkthrough`, `sheet_conversion`, `damaged_input` and `native_phrase_store`. No skips |
| AddressSanitizer and UndefinedBehaviorSanitizer | Earlier run 66/67 with a PIE link failure in `live_select`. Applied the same sanitizer and non-PIE compiler flags to nested builds. Final run 72/72 |
| Native default and video emulator smoke | Each rendered 124,928 audio frames, RMS 2,738 and 38 LCD colours in the sampled frame |
| Held-key regression | Same 2.4-second runs, key 7 held from 450 to 1,150 ms and SAVE from 750 to 1,400 ms. Final 12,000 interleaved samples measured RMS 2,092 on 0.9 and 0 on 1.0 |
| Video driver simulation | 150 frames. Pause case one fresh and 149 repeated. First attempt lacked Git metadata in the exported SDK tree. Rerun on the pinned checkout passed |
| Browser | Local Chromium at 320, 390, 768 and 1,280 px, home, install, guide, bank, editor and companion. No page errors or horizontal overflow. Factory file opened with 32 voices. English compiled to eight syllables and Japanese to six. Preview peak 0.672. MIDI simulated |
| Conversion | Three headers identical, 297,774 wardrobe bytes, 672 mouth bytes |

The source review followed native controls through the engine, song, audio, display, USB and storage paths, the
separate shared host code, companion, browser tools, asset generators and workflows. I checked generated data through
the packers and tests. The save map remains ten 16 KiB slots from 0x97000, 64 one-KiB phrases from 0xBF000,
DX7 halves at 0xF4000 and 0xF5000, settings at 0xFC000. MIKU store magic remains 0x554B494D.
Older MKS2 v1–v3 loads, classic v4, DX7 v5, English v6 and 12-byte preference migration keep their existing paths.
The library and scene tests include slot round trips and legacy migration. This is not a physical 0.6–0.9 upgrade matrix.

### LCD and browser checks

The earlier single capture timed out. Short parallel runs of fm1-emu `9de1ef0` booted the merged .fwsc and
the rebuilt packages. A local emulator harness preloaded a valid slot and settings at the normal save addresses.
It used the project encoder, SAKURA at 240 BPM and one LOOK preset per boot. The packages were unchanged.
The separate default and video smoke runs used the unmodified emulator and factory settings.

- Inspected all eleven 240 × 240 screens in HOME order, stopped and playing, including the two typing languages,
  current and alternate SAVE slots, LIBRARY confirmations, BANK browse and ten edit pages. Checked the
  eight STAGE control banks, their 32 knob graphs, language, character and tempo. A separate English fixture
  selected THROUGH on LYRICS and showed the complete spelling on STAGE and DANCE.
- Under a BANK message, rows 24–28 inside the border went from eleven colours to a solid background.
  PATTERN showed 42 yellow playhead pixels on row 1 at 1,120 ms. After playback left that row,
  none remained at 1,390 or 1,540 ms.
- In each outfit run, HOME at 190 ms and PLAY at 720 ms. Sampled at 320, 480, 680, 920, 1,120 and 1,320 ms.
  Compared all opaque pixels at 3× scale against the packed poses. All 72 release frames matched.
  No missing feet or blank lower band.
- Compiled the song, look and phrase encoders from tag `v0.9`. Their Japanese and English song
  bytes and all twelve settings records matched the emulator fixtures. Booted 1.0 with the English
  song, SUMMER BEAT and a 0.9 MPH1 record at 0xBF000. LYRICS showed THROUGH and two key presses
  moved the phrase cursor from SING to A to SONG.
- Recorded the site trailer from the 1.0 package with the emulator's live backend at 100 ms intervals,
  including explicit panel releases. Checked the screens against the captions and the eleven-page route.
- Applied all seven section 4 checks. The dial, beat, cursor, slot marks, gauges and stage motion communicate
  choices or playback. Kept page icons, selection panels and the product preview. Removed the scrolling slogan,
  decorative numbering, repeated labels and feature card borders. Reviewed copy, version and connection status
  against actual actions. Checked the English and Japanese installer and editor. Wide tables and the piano roll
  scroll inside their own regions. The locally served browser emulator booted after a request-interception
  test failed to load its audio worklet. In three simulated seconds it produced 132,352 audio frames and lit
  all 57,600 pixels. A MIDI note raised the measured level from zero to 0.0641.
  Browser speed under parallel CPU load is not a device timing measurement.

**Pre-release test limits.** No physical FM-1, real USB loader, TRS, Dexed, sustained UVC,
power interruption or hardware deadline test. The experimental benchmark image was built,
without a new sustained frame-rate claim.

## 7. Physical FM-1 checklist

Michael flashed 1.0 and reported that it worked. The individual checks below were not recorded separately.

- [ ] Back up first. On a test unit verify the intended USB identity, install, reboot, OCT− rescue and return to a known package.
- [ ] Try copies of 0.6–0.9 saves. Check the last saved slot, all ten looks, pan, Japanese and English playback, embedded DX7 sounds, phrase neighbours and both halves of the user bank after power cycling.
- [ ] Stop a short English note with ON BEAT high and harmony on. Release keys during SAVE. Try MIDI and panel keys together, sustain, rapid repeats, patch changes and a busy GEN song. Listen for hanging notes, clicks and dropouts.
- [ ] Save an English edit, undo, paste, load another song and check LYRICS and BANK. Test LIBRARY overwrite and a phrase store while stopped. Keep power steady.
- [ ] Check the footer at 240 BPM, six accents, all twelve entrances, feet, eyes, lip closure, effects and bow on the actual LCD.
- [ ] Use USB and TRS notes, pedal and bend. Identify the editor ports, read and write a spare phrase, accept a song with REC, then round-trip a backed-up DX7 bank through the tool and Dexed.
