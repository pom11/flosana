#!/usr/bin/env python3
"""Check that money shown to a client recomputes from its own rows.

Rules:
- Every screen's totals equal the sum of the lines printed on that screen.
- cart.html, checkout.html and order-confirmation.html are the same order in a
  demo walk, so they must show the same basket: the cart's subtotal and total
  equal checkout's, and the receipt equals the checkout total.
- Money on client order screens is printed in euro, like 12 other screens;
  no '$' amount on order-tracking.html or order-history.html.

Run from the repo root: python3 scripts/check_mockup_money.py
Exit 0 and print a summary when everything recomputes; exit 1 listing each
mismatch otherwise.
"""
import pathlib
import re
import sys

MOCKUPS = pathlib.Path(__file__).resolve().parent.parent / "mockups"


def cents(text):
    return round(float(text.replace(",", "").strip()) * 100)


def money(c):
    return f"€{c / 100:.2f}"


def read(name):
    return (MOCKUPS / name).read_text(encoding="utf-8")


def require(pattern, src, what, fname):
    m = re.search(pattern, src, re.S)
    if not m:
        sys.exit(f"{fname}: could not find {what} (pattern moved? test is stale)")
    return m


failures = []

# --- checkout.html: item lines, subtotal + fees, button ---------------------
src = read("checkout.html")
lines = [cents(p) for _, p in re.findall(
    r'<span class="item-name">[^<]*<span class="qty">×(\d+)</span></span>\s*'
    r'<span class="price">€([\d.]+)</span>', src)]
if len(lines) < 2:
    sys.exit("checkout.html: expected >=2 item lines (pattern moved? test is stale)")
sub = cents(require(r'class="order-line subtotal">.*?<span>€([\d.]+)</span>',
                    src, "subtotal line", "checkout.html").group(1))
fees = [cents(v) for _, v in re.findall(
    r'<span>(Delivery fee|Service fee)</span>\s*<span>€([\d.]+)</span>', src)]
total = cents(require(r'class="order-line total">.*?class="price">€([\d.]+)</span>',
                      src, "total line", "checkout.html").group(1))
button = cents(require(r'Place order <span class="price">· €([\d.]+)</span>',
                       src, "place-order button", "checkout.html").group(1))
if sum(lines) != sub:
    failures.append(f"checkout.html: lines {money(sum(lines))} != subtotal {money(sub)}")
if sub + sum(fees) != total:
    failures.append(f"checkout.html: subtotal {money(sub)} + fees {money(sum(fees))}"
                    f" != total {money(total)}")
if button != total:
    failures.append(f"checkout.html: button {money(button)} != total {money(total)}")
checkout_total = total

# --- order-confirmation.html: the receipt equals the checkout total ---------
src = read("order-confirmation.html")
receipt = cents(require(r'class="total-amount">€([\d.]+)</span>',
                        src, "receipt total", "order-confirmation.html").group(1))
if receipt != checkout_total:
    failures.append(f"order-confirmation.html: receipt {money(receipt)}"
                    f" != checkout total {money(checkout_total)}")

# --- cart.html: each row = unit x qty, rows sum to subtotal, fees to total --
src = read("cart.html")
rows = re.findall(
    r'class="line-unit">€([\d.]+) each</div>.*?class="qty-value">(\d+)</div>'
    r'.*?class="line-price">€([\d.]+)</div>', src, re.S)
if len(rows) < 2:
    sys.exit("cart.html: expected >=2 line items (pattern moved? test is stale)")
row_sum = 0
for unit, qty, price in rows:
    if cents(unit) * int(qty) != cents(price):
        failures.append(f"cart.html: €{unit} x{qty} != line price €{price}")
    row_sum += cents(price)
cart_sub = cents(require(r'>Subtotal</span>\s*<span class="summary-value">€([\d.]+)</span>',
                         src, "cart subtotal", "cart.html").group(1))
deliv = cents(require(r'>Delivery</span>\s*<span class="summary-value">€([\d.]+)</span>',
                      src, "cart delivery", "cart.html").group(1))
m = re.search(r'>Service fee</span>\s*<span class="summary-value">€([\d.]+)</span>', src)
service = cents(m.group(1)) if m else 0
cart_total = cents(require(r'class="summary-label">Total</span>\s*'
                           r'<span class="summary-value">€([\d.]+)</span>',
                           src, "cart total", "cart.html").group(1))
cart_btn = cents(require(r'class="checkout-total">€([\d.]+)</span>',
                         src, "cart checkout button", "cart.html").group(1))
if row_sum != cart_sub:
    failures.append(f"cart.html: lines {money(row_sum)} != subtotal {money(cart_sub)}")
if cart_sub + deliv + service != cart_total:
    failures.append(f"cart.html: subtotal {money(cart_sub)} + fees {money(deliv + service)}"
                    f" != total {money(cart_total)}")
if cart_btn != cart_total:
    failures.append(f"cart.html: checkout button {money(cart_btn)} != total {money(cart_total)}")
if cart_sub != sub:
    failures.append(f"cart.html: subtotal {money(cart_sub)} != checkout subtotal {money(sub)}"
                    " (a demo walk where cart != checkout)")
if cart_total != checkout_total:
    failures.append(f"cart.html: total {money(cart_total)} != checkout total {money(checkout_total)}")

# --- order screens are euro, like the rest of the set -----------------------
for fname in ("order-tracking.html", "order-history.html"):
    src = read(fname)
    hits = re.findall(r'\$\s*[\d.,]+', src)
    if hits:
        failures.append(f"{fname}: money shown as {hits} — use € like the other 12 screens")

# order-tracking's own rows still add up, in whatever symbol is left
src = read("order-tracking.html")
tlines = [cents(p) for p in re.findall(r'class="order-line-price">[\$€]([\d.]+)</span>', src)]
ttot = cents(require(r'class="order-summary-total">\s*<span>Total</span>\s*'
                     r'<span>[\$€]([\d.]+)</span>',
                     src, "tracking total", "order-tracking.html").group(1))
if sum(tlines) != ttot:
    failures.append(f"order-tracking.html: lines {money(sum(tlines))} != total {money(ttot)}")

if failures:
    print("money mismatches:")
    for f in failures:
        print(f"  FAIL {f}")
    sys.exit(1)
print(f"money ok: checkout basket {money(sub)} + fees = {money(checkout_total)}; "
      f"cart shows the same basket; order screens are euro.")
