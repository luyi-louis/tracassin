#!/usr/bin/env python3
"""
================================================================================
  Pictures of the README of Observatoire — tools/take-screenshots.py
================================================================================

METADATA
--------------------------------------------------------------------------------
Author  : ℓouis
Version : v1.0
Date    : 2026-12-28
License : CC BY-SA 4.0

SUMMARY
--------------------------------------------------------------------------------
  Writes docs/studies/screenshots/*.png, taken from src/Observatoire.html in a
  browser: French interface, public data of the page only.

USAGE
--------------------------------------------------------------------------------
  BROWSER_PATH=<chromium> <python with Playwright> -B tools/take-screenshots.py [FOLDER]

CHANGELOG
--------------------------------------------------------------------------------
  v1.0  2026-12-28  First version.
================================================================================
"""
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SHOTS = {  # name: (theme, height, gestures)
    'analyse-or': ('light', 1230, ["openSeries('insee_or')"]),
    'vue-ensemble': ('light', 640, ["showPage('overview')"]),
    'ratio-or-argent': ('light', 1270, ["openAsset('ratio')"]),
    'theme-sombre': ('dark', 1230, ["openAsset('bitcoin')"]),
}


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'docs' / 'studies' / 'screenshots'
    folder.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=os.environ['BROWSER_PATH'])
        for name, (theme, height, gestures) in SHOTS.items():
            context = browser.new_context(viewport={'width': 1440, 'height': height}, device_scale_factor=1.5, color_scheme=theme, locale='fr-FR')
            context.add_init_script("localStorage.setItem('observatoire.tour', 'done')")
            page = context.new_page()
            page.on('pageerror', lambda error, name=name: print(name, 'error:', error))
            page.goto((ROOT / 'src' / 'Observatoire.html').as_uri())
            page.wait_for_selector('#price .plot-frame')
            for gesture in gestures:
                page.evaluate(gesture)
            page.wait_for_timeout(600)
            page.screenshot(path=folder / f'{name}.png')
            context.close()
        browser.close()


if __name__ == '__main__':
    main()
