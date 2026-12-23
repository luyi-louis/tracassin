#!/usr/bin/env python3
"""
================================================================================
  USB folder of Observatoire — tools/usb.py
================================================================================

METADATA
--------------------------------------------------------------------------------
Author  : ℓouis
Version : v1.0
Date    : 2026-12-23
License : CC BY-SA 4.0

SUMMARY
--------------------------------------------------------------------------------
  Copies the files named by docs/build-index/index.tsv into usb-<folder>/ (folder:
  the card project.json), at the same paths: enough to run the application and to
  build its AppImage on another station. The folder is ignored by git.

USAGE
--------------------------------------------------------------------------------
  python3 -B tools/usb.py [refaire] [--auto]   copy what changed
  python3 -B tools/usb.py quels                print the files, write nothing
  python3 -B tools/usb.py --check              read only; exit 0 when current

SAFETY
--------------------------------------------------------------------------------
  Writes only inside usb-<folder>/. A file there that the index no longer names is
  reported and makes --check fail; it is never deleted.

CHANGELOG
--------------------------------------------------------------------------------
  v1.0  2026-12-23  First version.
================================================================================
"""
import argparse
import json
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description='USB folder of Observatoire.')
    parser.add_argument('command', nargs='?', choices=['refaire', 'quels'], default='refaire')
    parser.add_argument('--auto', action='store_true', help='called by a session hook: same as refaire')
    parser.add_argument('--check', action='store_true', help='read only; exit 0 when the folder is current')
    args = parser.parse_args()
    target = ROOT / ('usb-' + json.loads((ROOT / 'project.json').read_text(encoding='utf-8'))['folder'])
    index = (ROOT / 'docs' / 'build-index' / 'index.tsv').read_text(encoding='utf-8').splitlines()[1:]
    names = [line.split('\t')[0] for line in index]
    if args.command == 'quels':
        print('\n'.join(names))
        return 0
    stale = [n for n in names if not (target / n).is_file() or (target / n).read_bytes() != (ROOT / n).read_bytes()]
    extra = sorted(p.relative_to(target).as_posix() for p in target.rglob('*')
                   if p.is_file() and p.relative_to(target).as_posix() not in names) if target.is_dir() else []
    if not args.check:
        for name in stale:
            (target / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / name, target / name)
    state = f'{len(stale)} fichier(s) ' + ('à copier' if args.check else 'copié(s)') if stale else 'à jour'
    print(f'dossier USB : {target.name}/, {len(names)} fichiers, {state}')
    for name in extra:
        print(f'  hors index : {name}')
    return 1 if args.check and (stale or extra) else 0


if __name__ == '__main__':
    sys.exit(main())
