#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Pack a replacement 4 by 5 sheet in memory, including shared lip alignment.

With no arguments, prove the conversion against every committed outfit.
The printed grid can be copied into the matching manifest entry on acceptance.
"""
import argparse
import json
from pathlib import Path
from PIL import Image
import mouth_pack as mouth
import wardrobe_pack as wardrobe


def candidate(entry, path, grid):
    with Image.open(path) as sheet:
        if grid is None:
            x, y = wardrobe.grid_boundaries(sheet, 4, 5)
            grid = dict(x=x, y=y)
        wardrobe.cells(sheet, 4, 5, entry['margin'], grid)
    entry.update(sheet=str(path.resolve()), grid=grid)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('slot', nargs='?', help='manifest id, for example snow-glow')
    parser.add_argument('sheet', nargs='?', type=Path)
    parser.add_argument('--grid', type=Path, help='optional JSON object with x and y seam arrays')
    args = parser.parse_args()
    base = mouth.OUTFITS
    manifest = json.loads((base / 'manifest.json').read_text())
    entries = {e['id']: e for e in manifest['outfits']}
    if args.slot:
        if args.slot not in entries or not args.sheet:
            parser.error('supply an existing outfit id and its candidate sheet')
        entry = entries[args.slot]
        candidate(entry, args.sheet, json.loads(args.grid.read_text()) if args.grid else None)
        print('Candidate grid', json.dumps(entry['grid']))
    else:
        if args.grid:
            parser.error('--grid requires a candidate sheet')
        for entry in entries.values():
            candidate(entry, base / entry['sheet'], entry.get('grid'))

    header, report = wardrobe.generate(manifest, base)
    lips, size, *_ = mouth.build(manifest)
    for row in report['outfits']:
        if not args.slot or args.slot == row['id']:
            print(row['id'], row['accounted_bytes'], 'bytes, distinct faces / poses',
                  row['faces']['distinct_frames'], row['stage']['distinct_frames'])
    print('Wardrobe', report['additional_bytes'], '/', report['budget_bytes'],
          'bytes. Shared mouths', size, '/', mouth.SIZE_LIMIT)
    if not args.slot:
        for name, value in [('wardrobe_sprites.h', header), ('wardrobe_meta.h', wardrobe.metadata(report)),
                            ('mouth_sprites.h', lips)]:
            if (mouth.HEADER.parent / name).read_text() != value:
                raise SystemExit(f'Conversion differs from {name}')
        print('All three headers match.')


if __name__ == '__main__':
    main()
