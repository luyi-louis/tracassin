#!/usr/bin/env python3
"""
================================================================================
  The version shown by the page — tools/integrer_version.py
================================================================================

METADATA
--------------------------------------------------------------------------------
Author  : ℓouis
Version : v1.0
Date    : 2026-12-23
License : CC BY-SA 4.0

SUMMARY
--------------------------------------------------------------------------------
  The version has one source: PRODUCT_VERSION in
  empaquetage/build-observatoire-appimage.sh. This tool copies it into the line
  « const APP_VERSION » of src/Observatoire.html.

USAGE
--------------------------------------------------------------------------------
  python3 -B tools/integrer_version.py           write the version in the page
  python3 -B tools/integrer_version.py --check   read only; exit 0 when equal

CHANGELOG
--------------------------------------------------------------------------------
  v1.0  2026-12-23  First version.
================================================================================
"""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = re.compile(r'^PRODUCT_VERSION="\$\{PRODUCT_VERSION:-(\d+\.\d+\.\d+)\}"$', re.M)
COPY = re.compile(r"^const APP_VERSION='([^']*)';$", re.M)


def build(html_path=ROOT / 'src' / 'Observatoire.html',
          recipe=ROOT / 'empaquetage' / 'build-observatoire-appimage.sh', check=False):
    versions = SOURCE.findall(Path(recipe).read_text(encoding='utf-8'))
    html = Path(html_path).read_text(encoding='utf-8')
    shown = COPY.findall(html)
    if len(versions) != 1 or len(shown) != 1:
        raise ValueError('Version absente ou écrite deux fois, dans la recette ou dans la page.')
    if check and shown != versions:
        raise ValueError(f'La page affiche {shown[0]}, la recette dit {versions[0]}. '
                         'Lancer tools/integrer_version.py.')
    if not check:
        Path(html_path).write_text(COPY.sub(f"const APP_VERSION='{versions[0]}';", html), encoding='utf-8')
    return versions[0]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Copy the version of the recipe into the page.')
    parser.add_argument('--check', action='store_true', help='read only')
    args = parser.parse_args()
    try:
        print(f'OK : version {build(check=args.check)} ' + ('affichée par la page.' if args.check else 'écrite dans la page.'))
    except (ValueError, OSError) as exc:
        parser.exit(1, str(exc) + '\n')
