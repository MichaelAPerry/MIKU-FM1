# Miku-FM handoff

## 2026-12-19

0.9 remains published. The 1.0 candidate is local and unqualified on hardware.
Start with the [review](docs/RELEASE_1_REVIEW.md) and [draft notes](docs/RELEASE_1_NOTES.md).
[Validation](docs/VALIDATION.md) and [archived handoffs](docs/archive/) record earlier builds.

- Preserve the 0.9 formats, slot order and flash addresses. Compact English on a save copy.
  Hold SAVE exits without writing. LIBRARY and REC save to a chosen slot.
- Both reviews merged in `3240b4f`. Screen fixes and site checks followed in `6c8991e` and `d8f1ffa`.
  Release and sanitizer suites passed 72/72 each. All native profiles passed their resource checks.
  The standard package without USB video is `build/native/miku-fm-1.0.fwsc` (68,968 flash bytes free).
  The original `build/dinghy/build/dinghy-1.0.fwsc` predates the screen fixes.
  Local contact sheets are `build/review/device-pages.png` and `build/review/outfits.png`.
- No art has been replaced. Wait for a decision on rights, references and spending before phase 2.
  Preserve SUMMER BEAT at index 8, replace it with a fully covered outfit and exclude the old sheet from references.
- Check install, rescue, audio, MIDI and persistence on a physical device with backups.
  Publication and hardware installation require separate authorization.
