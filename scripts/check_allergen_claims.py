#!/usr/bin/env python3
"""No screen may present an allergen claim it cannot back up.

A mockup knows nothing about what is in the food, so no screen may carry an
"Allergens" section that asserts an absence ("Gluten-free", "Dairy-free", ...).
A user's own "allergens to exclude" checklist (dietary-preferences.html,
class allergen-item) is a preference, not a claim, and is allowed.

Run from the repo root: python3 scripts/check_allergen_claims.py
Exit 0 when no screen declares an allergen absence; exit 1 otherwise.
"""
import pathlib
import re
import sys

MOCKUPS = pathlib.Path(__file__).resolve().parent.parent / "mockups"

CLAIM = re.compile(r'(Gluten-free|Dairy-free|Nut-free|Soy-free|Egg-free|Shellfish-free|No allergens)', re.I)

hits = []
for f in sorted(MOCKUPS.glob("*.html")):
    src = f.read_text(encoding="utf-8")
    for m in CLAIM.finditer(src):
        line = src.count("\n", 0, m.start()) + 1
        hits.append(f"{f.name}:{line}: {m.group(0)}")
    # any element tagged as an allergen declaration on a dish screen
    for m in re.finditer(r'class="allergen-tag"', src):
        line = src.count("\n", 0, m.start()) + 1
        hits.append(f"{f.name}:{line}: allergen-tag element (declaration with no source)")

if hits:
    print("allergen claims without a declaration:")
    for h in hits:
        print(f"  FAIL {h}")
    sys.exit(1)
print("no screen declares an allergen absence; nothing to misread.")
