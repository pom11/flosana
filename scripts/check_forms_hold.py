#!/usr/bin/env python3
"""Every <form> in the mockups must refuse its own submit.

These pages have no backend; a real submit reloads the page and destroys
everything typed. Each <form> tag therefore carries onsubmit="return false;"
(the login form's pattern). Exit 1 for any <form> without it.

Run from the repo root: python3 scripts/check_forms_hold.py
"""
import pathlib
import re
import sys

MOCKUPS = pathlib.Path(__file__).resolve().parent.parent / "mockups"

bad = []
total = 0
for f in sorted(MOCKUPS.glob("*.html")):
    src = f.read_text(encoding="utf-8")
    for m in re.finditer(r'<form\b[^>]*>', src):
        total += 1
        tag = m.group(0)
        if 'onsubmit="return false;"' not in tag:
            line = src.count("\n", 0, m.start()) + 1
            bad.append(f"{f.name}:{line}: {tag.strip()}")

if bad:
    print("forms that submit for real (Enter wipes what was typed):")
    for b in bad:
        print(f"  FAIL {b}")
    sys.exit(1)
print(f"all {total} <form> tags hold shut (onsubmit=\"return false;\").")
