# Art and song pack: notice

Everything in `assets/` is **separate from the code** and is not covered by the code's GPL-3.0 / MIT licences.
Replace it with your own art to make a different singer: `tools/sprite_pack.py` rebuilds the firmware's sprites.

## The singer (`assets/singer/`)

- Made with Google Nano Banana 3 for 1.0 from the prompts in `docs/ART_PROMPTS.md`:
  `reference.webp` (character sheet), `faces.webp` (face sprite sheet), `stage.webp` (full-body sheet),
  `banner.webp` (site banner), `icon.webp` (icon).
- The singer is **fan art of Hatsune Miku**, Crypton Future Media, INC.'s character, under the Piapro Character License
  (PCL). Credit: この作品はピアプロ・キャラクター・ライセンスに基づいてクリプトン・フューチャー・メディア株式会社の
  キャラクター「初音ミク」を描いたものです。 / This work depicts Crypton Future Media, INC.'s character "Hatsune Miku" under
  the Piapro Character License (PCL), https://piapro.jp/license/pcl/summary. © Crypton Future Media, INC. www.piapro.net
- Free and non-commercial only (no sales, no payment or donations for it, no ads), not official, not to be sublicensed:
  the art is **not** under the code's GPL / MIT licences. The full terms and the list of files that hold the art (also
  `firmware/ui/singer_sprites.h` and `site/media/`) are in [LICENSING.md](../LICENSING.md).

The shared mouth overlays in `assets/singer/mouths.png` and `firmware/ui/mouth_sprites.h`,
and the review sheet in `docs/evidence/mouths/approval_sheet.png`, derive from the same
singer art and retain the PCL credit and terms above.

## The demo song (`assets/songs/`)

- 「おとのはこ」(The Little Sound Box): original lyrics written for Miku-FM with ChatGPT, provided by Michael Perry;
  melody original to Miku-FM. Free to use with the firmware.

## Wardrobe boards

The three boards in `assets/singer/wardrobe/` show poses exported from the 1.0 firmware.
They share the PCL credit above. Use the production sheets for packing.

The lossless compact representation `firmware/ui/singer_compact.h` contains the same character pixels as `singer_sprites.h` and retains their PCL terms; compression does not relicense the artwork.

## Paired wardrobe and stage sheets

`assets/singer/outfits/*/sheet.png` were made with Google Nano Banana 3 from the
new reference, with 12 portraits and eight dance poses per outfit. All retain
the PCL notice above. `firmware/ui/wardrobe_sprites.h` contains
the corresponding character pixels under the same terms.

`assets/stage/effects.png` contains separately generated generic fireworks,
sparkles, confetti and smoke; see `assets/stage/README.md`. It remains part of the
separate art pack, not the code's GPL/MIT grant.

The four selected public-domain factory tunes and transcription references are
listed in `assets/songs/factory/README.md`.
