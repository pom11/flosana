#!/usr/bin/env python3
"""Recompute the planner and rating numbers from their own rows.

meal-planner.html:
- each day's printed kcal equals the sum of the cal-badge values in that row;
- the weekly "Total kcal" equals the sum of the seven day totals;
- "Avg / day" equals weekly total / 7, rounded;
- the "Calories target" row's printed numerator equals the weekly total, and
  its bar width equals numerator/target within one whole percent;
- if any macro grams (P/C/F) are printed in the weekly summary, their kcal
  (P*4 + C*4 + F*9, Atwater) must agree with the printed weekly total +-5%.
  Printing no macro figures is allowed; a mockup has no per-meal macro rows.

ratings-reviews.html:
- the printed overall rating equals the star distribution weighted mean,
  to one decimal.

Run from the repo root: python3 scripts/check_nutrition_math.py
Exit 0 when everything recomputes; exit 1 listing each mismatch.
"""
import pathlib
import re
import sys

MOCKUPS = pathlib.Path(__file__).resolve().parent.parent / "mockups"


def num(text):
    return float(text.replace(",", "").strip())


def stale(msg):
    sys.exit(f"pattern moved, checker is stale: {msg}")


failures = []

# --- meal-planner.html -------------------------------------------------------
src = (MOCKUPS / "meal-planner.html").read_text(encoding="utf-8")
rows = re.findall(
    r'<span class="day-calories"><span>([\d,]+)</span> kcal</span>.*?'
    r'<div class="meal-chips">(.*?)</div>\s*</div>', src, re.S)
if len(rows) != 7:
    stale(f"meal-planner: expected 7 day rows, found {len(rows)}")
week = 0
for printed, chips in rows:
    meals = [int(m) for m in re.findall(r'class="cal-badge">(\d+)</span>', chips)]
    shown = int(num(printed))
    if sum(meals) != shown:
        failures.append(f"meal-planner: day shows {shown} kcal, meals sum to {sum(meals)}")
    week += sum(meals)

m = re.search(r'summary-stat-value">([\d,]+)</div>\s*'
              r'<div class="summary-stat-label">Total kcal', src)
if not m:
    stale("meal-planner: weekly Total kcal")
if int(num(m.group(1))) != week:
    failures.append(f"meal-planner: weekly total shows {m.group(1)}, day rows sum to {week:,}")

m = re.search(r'summary-stat-value accent">([\d,]+)</div>\s*'
              r'<div class="summary-stat-label">Avg / day', src)
if not m:
    stale("meal-planner: Avg / day")
want_avg = round(week / 7)
if int(num(m.group(1))) != want_avg:
    failures.append(f"meal-planner: avg shows {m.group(1)}, {week} / 7 rounds to {want_avg}")

m = re.search(r'>Calories target</span>\s*<span><strong>([\d,]+)</strong> / ([\d,]+)</span>.*?'
              r'style="width: (\d+)%;"></div>\s*</div>\s*</div>', src, re.S)
if not m:
    stale("meal-planner: Calories target bar")
shown_num, target, width = int(num(m.group(1))), int(num(m.group(2))), int(m.group(3))
if shown_num != week:
    failures.append(f"meal-planner: Calories target numerator {m.group(1)} != weekly total {week:,}")
pct = round(shown_num / target * 100)
if abs(pct - width) > 1:
    failures.append(f"meal-planner: bar width {width}% != {shown_num}/{target} = {pct}%")

# macro grams, if printed at all, must agree with the kcal
macros = re.findall(r'<span>(Protein|Carbs|Fat)</span>\s*<span><strong>([\d,]+)g</strong>', src)
if macros:
    grams = dict((k, num(v)) for k, v in macros)
    kcal = grams.get("Protein", 0) * 4 + grams.get("Carbs", 0) * 4 + grams.get("Fat", 0) * 9
    if week == 0 or abs(kcal - week) / week > 0.05:
        failures.append(f"meal-planner: printed macro grams imply {kcal:,.0f} kcal, "
                        f"weekly total says {week:,} — nothing on screen has macro rows "
                        "to back these grams")

# --- ratings-reviews.html ----------------------------------------------------
src = (MOCKUPS / "ratings-reviews.html").read_text(encoding="utf-8")
m = re.search(r'class="overall-rating-value">([\d.]+)</span>', src)
if not m:
    stale("ratings-reviews: overall rating value")
shown = float(m.group(1))
dist = re.findall(r'class="distribution-label">(\d) .*?style="width: (\d+)%;"></div>.*?'
                  r'class="distribution-percent">(\d+)%', src, re.S)
if len(dist) != 5:
    stale(f"ratings-reviews: expected 5 distribution rows, found {len(dist)}")
pcts = {int(star): int(pct) for star, w, pct in dist}
if sum(pcts.values()) != 100:
    failures.append(f"ratings-reviews: distribution percentages sum to "
                    f"{sum(pcts.values())}, not 100")
mean = sum(star * p for star, p in pcts.items()) / 100
if round(mean, 1) != shown:
    failures.append(f"ratings-reviews: rating shows {shown}, its own distribution "
                    f"weights to {mean:.2f} (displays {round(mean, 1)})")

if failures:
    print("numbers that do not recompute:")
    for f in failures:
        print(f"  FAIL {f}")
    sys.exit(1)
print(f"nutrition math ok: 7 days sum to {week:,} kcal; rating {shown} matches "
      "its distribution; no macro grams printed beyond what rows support.")
