# Miku-FM handoff

## 2026-12-19

[1.0](https://github.com/MichaelAPerry/MIKU-FM1/releases/tag/v1.0) · [Notes](docs/RELEASE_1_NOTES.md) · [Review](docs/RELEASE_1_REVIEW.md) · [Recovery](docs/INSTALL.md)

Miku-FM 1.0 was tested on a physical FM-1 and in the emulator.
Michael flashed 1.0 and reported that everything worked. Individual checklist results were not recorded.
The v1.0 release notes now reflect the hardware test. SHA256SUMS uses filenames only. All nine fresh downloads verified against the original hashes. The release workflow stages files at the root so the shared builder keeps those names.
Back up your data before installing. For USB rescue, hold **OCT−** while switching on. The [physical checks](docs/RELEASE_1_REVIEW.md#7-physical-fm-1-checklist) remain open for individual verification.

- Keep the 0.9 formats, slot order and flash addresses. All twelve new looks keep their IDs.
  SUMMER BEAT is index 8. Preserve its covered outfit and the PCL credit.
- Compact English on a save copy. Hold SAVE exits without writing. LIBRARY and REC save to a chosen slot.
- Release and sanitizer tests passed 72/72 each. All four native profiles passed. The standard release
  omits USB video. The image has 49,408 bytes free. The emulator loaded 0.9 songs, looks and a phrase.
- See [LCD pages](docs/evidence/device-pages-1.0.png), [outfits](docs/evidence/device-scenes/twelve-style-scenes.png)
  and [art conversion](docs/ART_PROMPTS.md). Older measurements refer to their named builds.

Post-release checks passed 72/72 each for host and rebuilt r1-sanitized. The older san cache used the wrong linker flags for live_select. Use the cc-san wrapper.

Michael reported the 1.0 page still booted 0.9. Reproduced in Chromium with
0.9 saved under fm1.miku. The emulator pins package bytes by catalog ID.
Both links and the default catalog entry now use the package SHA-256.
The upgrade test booted the released 1.0 and kept the 0.9 save accessible
through Browse saved firmwares. Saves remain separate by firmware hash.
Host tests passed 72/72. Pages checks the generated links and catalog on every build.
