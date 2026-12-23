#!/usr/bin/env python3
"""
================================================================================
  The single test entry of Observatoire — tests/run.py
================================================================================

METADATA
--------------------------------------------------------------------------------
Author  : ℓouis
Version : v1.0
Date    : 2026-12-23
License : CC BY-SA 4.0

SUMMARY
--------------------------------------------------------------------------------
  Runs every live test of this folder, one process per file:
    test_*.py        Python standard library;
    *.test.cjs       Node.js, no dependency;
    *.dom.cjs        Node.js and jsdom: JSDOM_PATH=<.../node_modules/jsdom>;
    *.browser.cjs    Node.js, Playwright and a Chromium browser:
                     PLAYWRIGHT_PATH=<.../node_modules/playwright>, BROWSER_PATH=<browser>.
  A file whose tool is missing is said « skipped », never « ok ».

USAGE
--------------------------------------------------------------------------------
  python3 -B tests/run.py [--list] [--only <file>]
  Exit: 0 nothing failed; 1 a file failed; 2 unknown file.

CHANGELOG
--------------------------------------------------------------------------------
  v1.0  2026-12-23  First version.
================================================================================
"""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
KINDS = ('test_*.py', '*.test.cjs', '*.dom.cjs', '*.browser.cjs')


def files():
    return [path for kind in KINDS for path in sorted(HERE.glob(kind))]


def missing(path):
    """What this station lacks to run the file, or None."""
    if path.suffix == '.py':
        return None
    needs = ['JSDOM_PATH'] if path.name.endswith('.dom.cjs') else \
            ['PLAYWRIGHT_PATH', 'BROWSER_PATH'] if path.name.endswith('.browser.cjs') else []
    lacking = [name for name in needs if not os.environ.get(name)]
    if not shutil.which('node'):
        lacking.insert(0, 'node')
    return ', '.join(lacking) or None


def main():
    parser = argparse.ArgumentParser(description='Run the tests of Observatoire.')
    parser.add_argument('--list', action='store_true', help='print the files, run nothing')
    parser.add_argument('--only', metavar='FILE', help='run one file')
    args = parser.parse_args()
    chosen = files()
    if args.only:
        chosen = [p for p in chosen if p.name == Path(args.only).name]
        if not chosen:
            print(f'unknown test file: {args.only}', file=sys.stderr)
            return 2
    if args.list:
        print('\n'.join(f'tests/{p.name}' for p in chosen))
        return 0
    failed = 0
    for path in chosen:
        lacking = missing(path)
        if lacking:
            print(f'skipped  {path.name} (missing: {lacking})')
            continue
        command = [sys.executable, '-B', '-m', 'unittest', path.name] if path.suffix == '.py' else ['node', path.name]
        done = subprocess.run(command, cwd=HERE, capture_output=True, text=True, encoding='utf-8')
        print(f'{"ok" if done.returncode == 0 else "FAILED":8} {path.name}')
        if done.returncode:
            failed += 1
            print(done.stdout + done.stderr)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
