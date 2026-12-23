#!/usr/bin/env python3
"""
================================================================================
  Index of the files needed to build and run Observatoire — tools/build-index.py
================================================================================

METADATA
--------------------------------------------------------------------------------
Author  : ℓouis
Version : v1.0
Date    : 2026-12-23
License : CC BY-SA 4.0

SUMMARY
--------------------------------------------------------------------------------
  Writes docs/build-index/index.tsv: one line per file strictly needed to run the
  application or to build its AppImage, with its role. The needs are the table
  NEEDS below; a pattern that matches nothing is an error, never a silence.
  tools/usb.py copies the files this index names.

USAGE
--------------------------------------------------------------------------------
  python3 -B tools/build-index.py [refaire] [--auto]   write the index when it changed
  python3 -B tools/build-index.py quels                print the files, write nothing
  python3 -B tools/build-index.py --check              read only; exit 0 when current

CHANGELOG
--------------------------------------------------------------------------------
  v1.0  2026-12-23  First version.
================================================================================
"""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / 'docs' / 'build-index' / 'index.tsv'
NEEDS = [
    ('src/Observatoire.html', 'run', 'the application, standalone'),
    ('src/actualiser_cours.py', 'run', 'local collector, serves the page'),
    ('src/data/mises_a_jour/historique_complet.json', 'run', 'history the collector starts from'),
    ('src/locales/*.json', 'build', 'texts embedded in the page'),
    ('tools/integrer_*.py', 'build', 'embed the prices and the texts, and check them'),
    ('empaquetage/build-observatoire-appimage.sh', 'build', 'AppImage recipe; holds the version'),
    ('empaquetage/app-manifest.json', 'build', 'window of the AppImage'),
    ('empaquetage/lanceur.html', 'build', 'first page of the window'),
    ('empaquetage/gen-icone.py', 'build', 'icon'),
]


def content():
    lines = ['path\tneeded_to\trole']
    for pattern, need, role in NEEDS:
        found = sorted(ROOT.glob(pattern))
        if not found:
            raise SystemExit(f'build-index: nothing matches {pattern}')
        lines += [f'{p.relative_to(ROOT).as_posix()}\t{need}\t{role}' for p in found]
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description='Index of the files needed to build and run Observatoire.')
    parser.add_argument('command', nargs='?', choices=['refaire', 'quels'], default='refaire')
    parser.add_argument('--auto', action='store_true', help='called by a session hook: same as refaire')
    parser.add_argument('--check', action='store_true', help='read only; exit 0 when the index is current')
    args = parser.parse_args()
    new = content()
    if args.command == 'quels':
        print(new, end='')
        return 0
    current = INDEX.is_file() and INDEX.read_text(encoding='utf-8') == new
    if args.check:
        print('analyse : index ' + ('à jour' if current else 'périmé'))
        return 0 if current else 1
    if not current:
        INDEX.parent.mkdir(parents=True, exist_ok=True)
        INDEX.write_text(new, encoding='utf-8')
    print(f'écrivain : {INDEX.relative_to(ROOT).as_posix()} ' + ('inchangé' if current else 'refait'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
