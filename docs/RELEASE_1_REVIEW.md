# Miku-FM 1.0 review

19 December 2026 · [Draft notes](RELEASE_1_NOTES.md) · [Guide](MANUAL.md)

## 1. Verdict

**Hold 1.0.** The candidate plays in the emulator and the standard image has 68,968 bytes free.
Two release checks remain.

1. **Complete.** Both reviews merged in `3240b4f`. Retested the combined candidate and measured the screen fixes in section 6.
2. Decide whether the proposed art process is acceptable. Replace SUMMER BEAT in place with a fully covered outfit,
   review all uses of the old pixels and check the new sheets on the small screen.
3. Verify the upgrade from existing saves, the USB installer and rescue, MIDI, and live audio on a physical FM-1.

0.9 is still the published release. This review covers the local candidate only. No new art, device writes or publication.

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
   `6c8991e`, `native/dinghy.c:662,1440,1512,1644`, `native/library_ui.inc:3–21`. Checked in `native_library`,
   `page_text` and the emulator.
2. **Medium · Stale pixels.** BANK messages cleared only 24 rows, leaving parts of the large title underneath.
   Clear through row 28, inset the bottom help and give the tallest operator bars room below the caption.
   PATTERN refreshed the roll only on the current row. Clear the last playhead when playback moves off it.
   `6c8991e`, `native/dinghy.c:1358,1712`, `native/bank_ui.inc:35,61`. Checked both transitions and maximum bars.
3. **Medium · Syllables and hints.** STAGE and DANCE cut seven-letter spellings after five. The dial also had
   too little room for its neighbours. Show all seven letters and mark the default vowel (A). PHRASE shows
   the destination row. TYPE shows the language being edited even when the slot is empty or holds the other language.
   LOOK and TYPE distinguish playback from stopped editing. BANK says to load a DX7 voice before editing it.
   `6c8991e`, `native/dinghy.c:1080,1303`, `native/phrase_ui.inc:122,135`, `native/visuals_ui.inc:34`, `native/bank_ui.inc:46`.
   Checked THROUGH on both screens and ran `page_text` with 2,798 cases including all typing cursor positions.
4. **Medium · Site.** The navigation overran a 320 px window, the installer squeezed its sprite and the home
   dancer covered a tablet button. Wrap links and the installer heading, reserve space for the sprite and keep
   the text readable against the banner. Name SAKURA SAKURA on first boot, label older screenshots, remove
   the misleading release link label and timing guarantee. The bank tool reported a connection without any ports.
   Show available ports and distinguish an input-only setup. `d8f1ffa`, `site/index.html:23,56,99`, `site/site.css:21,48,73`,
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
- **Media predates the candidate.** The new recorder fixes future captures. Existing stills, cards and video have
  not been replaced. The art pass and a stable build should precede recapture.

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
| 5 | Check the full LCD at several times after each outfit switch and recapture the site from the selected build | Catch partial redraws and stale product pictures | Medium | Low |
| 6 | Split the slow full-sheet identity check from quick local iteration while retaining it in the complete suite | Faster edit feedback | Small | Low if CI still requires the full suite |

## 5. Art plan

**Unclear. Wait for a decision before sending any references.** I found no explicit permission or prohibition for
AI-generated character pictures on either of the two current Crypton pages. The language about making one's own
work leaves a question about using a third-party service. Guidance on synthesized vocals does not answer it.

- [PCL, article 3](https://piapro.jp/license/pcl) uses “利用者自身による” (by the user personally) and
  “あらゆる名目の対価を徴収しまたは報酬を受けて利用してはならない” (no charging or receiving compensation under any name).
- [Crypton character guidelines](https://piapro.jp/license/character_guideline) say
  “PCLでは、非営利かつ無償の場合に限って当社キャラクターの二次創作物の利用を許諾しています。”
  This limits use of derivative character works under the PCL to free, non-commercial uses.

Keep the project unofficial, free and non-commercial. Carry the full bilingual [PCL notice](../LICENSING.md)
with the sources, exports, companion, site and trailer, including © Crypton Future Media, INC. www.piapro.net.
Confirm how the provider handles uploaded references, reuse and training. Seek clarification from Crypton if needed.
The prompts below are a proposal only. No generation or reference uploads took place.

### What the pixels show

I checked the portrait and dance strips in registry order, the shared mouth plate and composites, the stage and effects,
the source concepts, cards, icons, banner, site stills and trailer poster. Heights below count occupied rows in the
61 × 71 exported idle cells, before the 3× display scale. Isolated pixels count too.

| LOOK | Upright px | Keep and change |
|---|---:|---|
| 1 ORIGINAL | 71 | Keep the face proportions, dark eye outlines, turquoise hair, pink tips and clear bow. The identity reference for all outfits. |
| 2 ENCORE | 67 | White boots read at a distance. Dark torso works against the lighter stage. Keep. |
| 3 OFF DUTY | 67 | Hood and broad sleeves make the relaxed pose legible. Keep the clear face opening. |
| 4 RETRO WAVE | 67 | Keep the colour blocks. Two idle poses look much alike at 1×. Improve timing first if the sway feels weak. |
| 5 PRISM | 62 | White panels and the arch read well. Bow reaches 67 px, taller than standing. Check source bounds before buying another sheet. |
| 6 NEON PUNK | 67 | Feet are present. Keep the strong profile. Separate black sleeves, shoes and skirt area from the LED wall with pale edging. |
| 7 CITY BEAT | 60 | Keep the streetwear. Wide hair reduces height and the preview loses shoe detail. Narrow the pose and simplify shoe highlights. |
| 8 SIGNAL SUIT | 67 | High collar and restrained gestures distinguish it. Keep the chin clear of the collar in every mouth state. |
| 9 SUMMER BEAT | 53 | Replace the entire costume, portrait and poses. Keep the name, ID and zero-based index 8 so saved looks select it. Use a tee, long shorts, hat and trainers. |
| 10 SNOW GLOW | 63 | Scarf and pale boots work. The small eyes, wink and low contrast around the cheeks weaken the dancing face. Darken the eye line and frame it with the hood. |
| 11 FESTIVAL | 50 | Smallest figure. A detached strip below the shoes adds height without adding body. Keep the sash, simplify the sleeves and bring the tails inward. |
| 12 MOON CIRCUIT | 66 | Hat, rim and compact stance are distinctive. Keep the clear space around the face. |

**LCD check.** In a new 0.9 capture at 950 ms the stopped footer drew EDIT: LOOKS from x=4 to 92
(exclusive) and ARP SONGS from x=84. The candidate draws EDIT LOOK from x=4 to 76, ARP SONGS from
x=88 to 160 and the tempo against x=236. The labels are separate at 950 ms and in later outfit switches.
LOOK and DANCE both show feet on NEON PUNK (1,750 and 2,500 ms) and FESTIVAL (3,350 and 4,050 ms).
SNOW GLOW's preview and wink (4,950 and 5,600 ms) are harder to read than the full portrait (7,300 ms).
Review the wink at actual size. Replacing the STAGE face alone would miss the problem.

- **Faces and mouths.** Keep the stable neutral outline, blink, smile, surprise and two tilts. REST and MBP have
  different line lengths. FV shows teeth, TH a tongue, EE a narrow bright opening, EH a wider one and AH the deepest.
  OH, OO and UH reduce to very few pixels. L and R need their contrasting vertical and horizontal shapes.
  Keep the shared overlay and plain MBP closure for Japanese. Reject a second lip line, floating teeth or a moving chin.
- **Stage and effects.** ORIGINAL gives the eyes the most separation. GRID and HORIZON show through gaps between
  the feet. CONCERT rails and LED WALL tiles compete with dark outlines. Check both colour modes with frames off,
  corners and rails. Keep the four 32 × 32 frames each for fireworks, sparkles, confetti and smoke, with eight indices
  including transparency. Tiny confetti can resemble stray costume pixels. Inspect with effects off first, then
  test each at full strength, including procedural beams. Avoid extra particles around the eyes.
- **Card and web.** Keep the banner's clear left side, keyboard motif, face icon and high-contrast silhouette.
  The tiny favicon loses the keys first. The older `docs/card.png` has the long language label and
  `docs/card_singer.png` has a useful isolated face. Refresh the former from the candidate if reused.
  Keep the readable English and typing examples. Recapture old BANK, LOOK and DANCE labels, including the
  clipped bank hint, then the trailer and poster. Use real emulator pixels. Check the small dancer, all exported
  faces and poses, historical concept boards, contact sheets and screenshots for the old summer costume before distribution.
  Keep historical material out of new promotional assets and reference uploads.

### Cost and priority

Use a small fixed budget. Each call returns one paired sheet, one image at 1K, portrait 4:5.
Five first attempts, six attempts held for failed or unusable results, eleven maximum including failures.
Check the actual price before each request and stop if it would exceed the cap. No upscaling calls, batches or
unplanned singles. Use retries in priority order, first for coverage, identity, framing or mouth registration.
If the mandatory replacement cannot pass, stop for review. For an optional miss keep the existing sheet.

| Priority and target under `assets/singer/outfits/` | First calls | Current bytes | Maximum replacement bytes | Added flash allowed |
|---|---:|---:|---:|---:|
| 1 `summer-beat/sheet.png` · covered costume | 1 | 22,021 | 26,117 | 4,096 |
| 2 `festival/sheet.png` · recover height | 1 | 22,300 | 26,396 | 4,096 |
| 3 `snow-glow/sheet.png` · readable eyes | 1 | 24,451 | 28,547 | 4,096 |
| 4 `city-beat/sheet.png` · foot and pose legibility | 1 | 23,757 | 27,853 | 4,096 |
| 5 `neon-punk/sheet.png` · contrast on LED tiles | 1 | 27,794 | 31,890 | 4,096 |
| Held for retries of these same files | 6 | — | One accepted version per file | 0 additional |

These are planning caps, not predictions of compression. Measure every result. Current wardrobe accounting is
278,388 of 340,000 bytes. Five full allowances bring it to 298,868. Even reserving all remaining mouth headroom
(6,000 minus 861), growth is at most 25,619 bytes under this plan. Estimated remaining flash is 43,349 standard
and 35,857 in the largest video build before any other changes. The linked image and symbol checks decide.
Skip all other costumes, new mouths, single poses, card, effects, banner, icons and promotional art calls.

### Prompt sheets

For **each** call attach exactly `assets/singer/faces.webp` for expressions and `assets/singer/icon.webp` for
colour, headset and identity. Both are portrait references. Use the same two originals for every retry.
Never attach the existing SUMMER BEAT sheet, a derivative of it, a mixed contact sheet or a concept board.
Use only the face and colour cues. Keep all clothing fully covered for a 16-year-old character.
Each complete prompt is the common text immediately followed by the numbered paragraph for that target.
Use the same size, references, layout and conversion for each of the five.

> Draw one 1K, 4:5 portrait sprite sheet for an unofficial, free, non-commercial Hatsune Miku fan project.
> Match the same kind, youthful face, turquoise eyes, dark navy pixel outline, swept fringe, high turquoise twin tails
> with pink tips and small headset in the two portraits. She is sixteen. Wholesome, fully clothed, opaque layers,
> high neckline, torso covered to the waist and beyond, comfortable stage clothes and closed shoes in every pose.
> No swimwear, revealing cuts, suggestive gestures or camera angles. Straight-on eye-level view. Use clean square
> pixel clusters, flat colours, two tones per material, at most fifteen visible colours in each of the portrait
> and body sets. No gradients, antialiasing, cast shadows, glow, scenery, lettering, logos, numbers or grid lines.
> Use a solid pure #FF00FF background and empty gutters all around every figure. No magenta in the figure.
> Arrange exactly four equal columns and five equal rows, twenty cells. Leave at least eight source pixels clear on
> each side at 1K. Use one costume and face throughout. The top three rows are centred head and shoulder portraits.
> Keep eyes, jaw, lip centre, hair and shoulders registered. Leave flat skin around the mouth. Row one from left to
> right is neutral closed lips, blink, open A, wide I. Row two is small rounded U, smiling open E, round O, closed N.
> Row three is happy, surprised, head tilted left, head tilted right. Rows four and five show the same compact chibi
> dancer from crown to soles, feet on one common line, no stray pixels below. Leave both shoes visible. Keep even
> the widest silhouette narrower than its height and fit every fingertip and hair tip inside its own cell.
> Row four is four distinct beats of a gentle sway, centre, left, centre with bent knees, right.
> Row five is sing with left hand out, sing with right hand out, arms raised in celebration, then a polite lower bow.

1. **SUMMER BEAT** · `summer-beat/sheet.png` · 1K 4:5 · faces.webp and icon.webp

   > Give her a sunny yellow bucket sun hat with two hair openings, a loose high-neck white T-shirt with teal sleeves
   > reaching her elbows, a small sunflower patch, opaque navy knee-length walking shorts, white socks and yellow
   > trainers. Keep the shirt over the waistband even with raised arms. Keep the brim above her eyes and show the
   > yellow hat and teal sleeve edges in every portrait. A cheerful outdoor music rehearsal.

2. **FESTIVAL** · `festival/sheet.png` · 1K 4:5 · faces.webp and icon.webp

   > Give her a deep indigo festival coat with coral trim, fitted cuffs, a high cream underlayer, a wide tied sash,
   > full-length indigo trousers and white festival sneakers. A small red flower clips into the headset.
   > Fold sleeves inward and bring twin tails down beside her legs so the figure fills the cell vertically.
   > Keep hands apart from the sash and the two shoe soles crisp. Nothing hanging or floating below them.

3. **SNOW GLOW** · `snow-glow/sheet.png` · 1K 4:5 · faces.webp and icon.webp

   > Give her an ice-blue hooded winter coat, navy trousers, mittens, white boots with navy soles and a teal scarf
   > below the chin. Frame warm peach cheeks with a deep navy inner hood. Use bold dark upper eyelids, two distinct
   > turquoise irises and one clean white catchlight per open eye, even in the little dancing poses.
   > Keep both eyes open on the standing beats. Show the blink only in its own portrait. No snow particles.

4. **CITY BEAT** · `city-beat/sheet.png` · 1K 4:5 · faces.webp and icon.webp

   > Give her a closed cobalt and cream varsity jacket, straight dark joggers and coral high-top trainers with a
   > white sole stripe. Use one broad diagonal stripe per sleeve. Curve both tails downward inside the elbow span.
   > Use a compact stepping dance with alternating planted feet and a clear gap between the shoes.
   > Keep the head size constant through the sway. Use a separate dark outline for each foot.

5. **NEON PUNK** · `neon-punk/sheet.png` · 1K 4:5 · faces.webp and icon.webp

   > Give her a zipped graphite track jacket over a high collar, violet cargo trousers and black platform sneakers.
   > Add bright mint piping to the cuffs and outer seams, cream soles and one coral headset clip. Use a thin pale
   > edge inside the dark silhouette to separate the arms and shoes from a dark stage. Keep the confident wide stance,
   > face unobstructed, both knees readable, and the raised hands just inside the tips of her hair.

### From a sheet to the device

1. Keep a candidate outside the tracked art directories. Check all twenty cells in the stated order for coverage,
   identity and complete silhouettes, including the bow. At 896 × 1,120 the nominal cell pitch would be 224 × 224.
   Use the returned dimensions. The packer searches for actual gutters within 15% of a column or 28% of a row
   of the expected division. It falls back to equal divisions. Inspect every seam and the four-pixel inset.
2. Run `python3 tools/check_sheet.py snow-glow build/snow-glow.png` with the relevant ID and candidate path.
   This ignores stale seam coordinates for that ID and prints the measured grid. If it crosses a sprite,
   supply `--grid build/grid.json` with five x and six y edges, including zero and the far edge.
   Keep the candidate's own grid. A misplaced seam can alter both the silhouette scale and mouth position.
3. Leave ORIGINAL on `tools/sprite_pack.py`. It estimates source pitch and phase, resamples the native portrait
   and aligns stage feet. Paired sheets use `tools/wardrobe_pack.py`, reusing the key, palette and alignment
   routines. Remove true alpha below 128 or key magenta and clean fringe. Use a common crop and nearest-neighbour
   scaling within each set. Assign transparent index 0 and up to 15 opaque RGB565 colours separately for portraits
   and poses. Inspect colour loss at 1×. Keep the row compression and dirty rectangles.
4. Portraits are 90 × 90. Register frames 1–9 against neutral within three pixels outside the expression box
   (default x=25, y=28, width=42, height=39). Paste only the expression there. Keep both full tilts.
   Preserve A I U E O N in the **source** for mouth location. The compacted frames 2–7 alias neutral.
   Bodies are 61 × 71. Normalize the seven upright heights to the median of the four idles before common fitting.
   Leave the bow lower, centre each body and align the soles. Aim for 64–67 occupied upright rows,
   with no detached pixels. Inspect all eight poses, especially foot contact, not just their bounding boxes.
5. `tools/mouth_pack.py` derives the shared 17 × 10 overlay from ORIGINAL. For each costume locate U and the
   neutral ink in its own search window, clear only that mark and register the twelve visemes. Current exclusive
   windows (left, top, right, bottom) in priority order are (40,52,51,60), (39,53,52,61), (39,51,51,59),
   (40,53,52,61) and (39,53,53,63). Re-measure on the normalized face if the art moves.
   Reject non-skin contact or changes to eyes, collar or jaw. Inspect the full approval sheet.
6. After approval, replace only the chosen sheet and its grid in `assets/singer/outfits/manifest.json`.
   Keep the same path, registry position, name and ID. Run `python3 tools/wardrobe_pack.py --report build/wardrobe.json --preview-dir build/poses`,
   `python3 tools/mouth_pack.py` and `python3 tools/export_companion_art.py`. Review the provenance and PCL notices.
   Repeat `python3 tools/check_sheet.py`, all tests including sprite identity, all native budgets and the
   LOOK → DANCE → STAGE check on every changed outfit. Never relax a pixel, budget or alignment check to pass a take.

**Conversion evidence.** The no-argument test rebuilt the eleven paired sheets plus the original mouth reference.
Wardrobe, metadata and mouth headers matched byte for byte. The candidate command recovered SNOW GLOW at
24,451 bytes. Deliberately ignoring the known CITY BEAT grid put the overlay on non-skin pixels.
The explicit grid below passed the same command at 23,757 bytes with six distinct compact faces and eight poses.
This is a worked example for the existing 1,448 × 1,086 source only.

```json
{"x":[0,362,724,1086,1448],"y":[0,213,425,637,848,1086]}
```

## 6. Before and after

Baseline `f320f42` against this candidate. I checked the earlier logs against the native binaries and symbol
maps, rebuilt the 0.9 release and used the pinned Dinghy checkout for the candidate. Native builds used the
JieLi tools, AC79 SDK `d179b4484759423312073f5fbb232501aa491047` and Dinghy
`f77bf03283bbb2c05294b01cdad68a30b410f93d`. Local archives of the pin replaced checkout and cleanup in the
build setup. The compiler, HAL and resource checks ran as usual.

| Profile, bytes | Image before → after | Flash free before → after | Static RAM before → after | Pool before → after |
|---|---:|---:|---:|---:|
| Default | 512,340 → 512,596 | 69,224 → 68,968 | 59,760 → 66,416 | 284,652 → 284,652 |
| Release 0.9 → candidate 1.0 | 512,340 → 512,596 | 69,224 → 68,968 | 59,760 → 66,416 | 284,652 → 284,652 |
| Experimental video | 519,344 → 520,088 | 62,220 → 61,476 | 58,112 → 64,784 | 304,152 → 304,152 |
| Video benchmark | 518,924 → 519,748 | 62,640 → 61,816 | 58,096 → 64,768 | 295,960 → 295,960 |

All pass. Image limit 581,564 bytes, static limit 98,304, pool limit 344,064. Minimum free respectively
0, 16,384 and 32,768. The closest pool result is video with 39,912 free, 7,144 above reserve.
Standard static RAM has 31,888 free. The padded 612,223-byte package is not the flash measurement.
Release identity for the candidate is `FM-1_39010000`. The screen fixes added 588 image bytes to the
merged build with no change in standard static RAM or pool use. The tested release package has SHA-256
`fb7dabfd9879ff00b24ee6b004e9458fc775878e95f10176932062e40ec93b53`.

| Check | Result |
|---|---|
| Release host build and full CTest | 67/67 before, 72/72 after. Added `web_devices`, `walkthrough`, `sheet_conversion`, `damaged_input` and `native_phrase_store`. No skips |
| AddressSanitizer and UndefinedBehaviorSanitizer | Earlier run 66/67 with a PIE link failure in `live_select`. Applied the same sanitizer and non-PIE compiler flags to nested builds. Final run 72/72 |
| Native default and video emulator smoke | Each rendered 124,928 audio frames, RMS 2,738 and 36 LCD colours in the sampled frame |
| Held-key regression | Same 2.4-second runs, key 7 held from 450 to 1,150 ms and SAVE from 750 to 1,400 ms. Final 12,000 interleaved samples measured RMS 2,092 on 0.9 and 0 on 1.0 |
| Video driver simulation | 150 frames. Pause case one fresh and 149 repeated. First attempt lacked Git metadata in the exported SDK tree. Rerun on the pinned checkout passed |
| Browser | Local Chromium at 320, 390, 768 and 1,280 px, home, install, guide, bank, editor and companion. No page errors or horizontal overflow. Factory file opened with 32 voices. English compiled to eight syllables and Japanese to six. Preview peak 0.672. MIDI simulated |
| Conversion | Three headers identical, 278,388 wardrobe bytes, 861 mouth bytes. Manual seam example above reproduced |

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
  Compared every opaque sprite pixel at 3× scale against all eight packed poses. All 72 frames matched on
  each of the merged and final builds. The two builds also matched pixel for pixel across the entire LCD
  in all 72 samples. No missing feet or blank lower band. The strip under FESTIVAL's shoes
  is in the source pose. SNOW GLOW still has low facial contrast. These remain art decisions.
- The two local contact sheets are `build/review/device-pages.png` and `build/review/outfits.png`.
- Applied all seven section 4 checks. The dial, beat, cursor, slot marks, gauges and stage motion communicate
  choices or playback. Kept page icons, selection panels and the product preview. Removed the scrolling slogan,
  decorative numbering, repeated labels and feature card borders. Reviewed copy, version and connection status
  against actual actions. Checked the English and Japanese installer and editor. Wide tables and the piano roll
  scroll inside their own regions. The locally served browser emulator booted after a request-interception
  test failed to load its audio worklet. In three simulated seconds it produced 132,352 audio frames and lit
  all 57,600 pixels. A MIDI note raised the measured level from zero to 0.0641.
  Browser speed under parallel CPU load is not a device timing measurement.

Two wrapper processes reported termination. All 22 final capture logs had LCD summaries and all 146 requested
frames were present. The repeat Release log ended with 72 passes, matching the earlier complete run.
An interrupted audio check passed on rerun for both default and video builds.

**Limits.** No physical FM-1, real USB loader, TRS, Dexed, sustained UVC,
power interruption or hardware deadline test. No hosted CI, attestation, full trailer encoding or deployment.
The experimental benchmark image was built, without a new sustained frame-rate claim.

## 7. Physical FM-1 checklist

- [ ] Back up first. On a test unit verify the intended USB identity, install, reboot, OCT− rescue and return to a known package.
- [ ] Try copies of 0.6–0.9 saves. Check the last saved slot, all ten looks, pan, Japanese and English playback, embedded DX7 sounds, phrase neighbours and both halves of the user bank after power cycling.
- [ ] Stop a short English note with ON BEAT high and harmony on. Release keys during SAVE. Try MIDI and panel keys together, sustain, rapid repeats, patch changes and a busy GEN song. Listen for hanging notes, clicks and dropouts.
- [ ] Save an English edit, undo, paste, load another song and check LYRICS and BANK. Test LIBRARY overwrite and a phrase store while stopped. Keep power steady.
- [ ] Check the footer at 240 BPM, six accents, all twelve entrances, feet, eyes, lip closure, effects and bow on the actual LCD.
- [ ] Use USB and TRS notes, pedal and bend. Identify the editor ports, read and write a spare phrase, accept a song with REC, then round-trip a backed-up DX7 bank through the tool and Dexed.
