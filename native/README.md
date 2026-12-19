# Native FM-1 firmware

`dinghy.c` builds the actual MIKU-FM1 device application on pinned Dinghy. It uses
the formant singer, classic band and MSFA-derived six-operator DX7 backend; the
native song library, lyrics/GEN, wardrobe/stage controls and DX7 BANK editor are
integrated alongside English lyrics and the PHRASE bank. The same device engine is used by host rendering tools. This is no
longer the initial five-vowel/eight-step native prototype.

Start review at [the handoff](../HANDOFF.md). Current DX7
controls, source provenance, save format and native evidence are documented in
[DX7_BANK_HANDOFF.md](../docs/DX7_BANK_HANDOFF.md). Setup and verification are in
[VALIDATION.md](../docs/VALIDATION.md).

Set JIELI_TOOLCHAIN and AC79_SDK to the documented local dependencies, then run
`bash native/build.sh`. `--video` builds the experimental MIDI+UVC profile;
`--video-bench` builds its offline encoder benchmark. Run builds sequentially;
they reuse/reset the ignored build/dinghy checkout. Preserve actual resource and
HAL checks. Device DSP remains freestanding and integer-only.

The experimental video profile is 160x120 MJPEG at nominal 15 fps plus USB MIDI.
USB audio/CDC are disabled: UVC and USB audio share EP4 and cannot be enabled
simultaneously in this implementation. Rendering remains on the main loop;
audio and USB interrupt handlers never encode JPEG. Suspend/resume, endpoint
recovery, stale-session rejection and transmitted-frame statistics are included.
See `docs/evidence/smooth-and-seen/README.md` for counters and CI artifacts.

No physical hardware qualification or sustained USB-video result is claimed.
Do not flash hardware, merge main, release or deploy without owner authorization.
See LICENSING.md for GPL application, Apache MSFA and separate character-art terms.
