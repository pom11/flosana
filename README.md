# Flosana — app mockups

Static design mockups of a phone app for a meal-delivery service.
They are pictures of screens, not an app: no backend, no data, nothing to build.

## How to look at it

Open `mockups/index.html` in a browser — by double-clicking it, or from any file dialog.
It needs no server and no network. Nothing is fetched from anywhere:

    grep -rho "https\?://[^\"' )]*" --include="*.html" --include="*.css" .

returns no matches (exit status 1) in a clean checkout. Re-run it to check.

To serve it instead, from the repo root:

    python3 -m http.server 8000

then open http://localhost:8000/ — the page there redirects to the gallery.
There is a published copy of `main` too; its address is on the Pages section of this
repository's settings, visible to people with access to this repository.

## What runs and what is a mockup

Read this before clicking anything, so nothing surprises you.

- Every screen is a picture. 24 of the 34 files in `mockups/` contain no `<script>` at all.
- The 10 that do contain one only change that page's own look; four of them finish by
  raising a browser alert box. None of them reads or saves anything — check with
  `grep -rl 'localStorage\|fetch(\|document.cookie' mockups/`, which lists nothing.
- 78 links go nowhere (`href="#"`). Exactly one link moves between two screens:
  `mockups/forgot-password.html:309` → `mockups/login.html`. The 32 thumbnails on the
  gallery page are iframes built by script, not links.
- Switches are drawn, not implemented. Empty `<div class="toggle">` at
  `mockups/settings.html:314`, `:322`, `:371`, and seven more in
  `mockups/subscription-management.html`; empty `<button class="toggle">` ×5 in
  `mockups/dietary-preferences.html`. Two inputs in the whole set are real: the
  checkboxes at `mockups/login.html:327` and `mockups/signup.html:428`.
- **No `<input>` in this repository has a `name` attribute** — 0 of 29:
  `grep -rhoE '<input[^>]*>' --include="*.html" . | grep -c 'name='` prints 0. Nothing
  any person types or ticks can be read, saved or sent by anything.
- Known behaviour, worth knowing before a demo: the `<form>` at
  `mockups/signup.html:342` has no `action`, no `method` and no handler, and its button
  is `type="submit"` (`:435`). Pressing it, or Enter in a field, submits for real and
  the page reloads — everything typed is lost. The login form is held shut
  (`mockups/login.html:289` `onsubmit="return false;"`); this one is not.
- There is no error styling anywhere and no error text: no `required`, no
  `aria-invalid`, nothing that shows a mistake. The only native constraints in the set
  are `maxlength="1"` and `pattern="[0-9]"` on the six code boxes at
  `mockups/otp.html:241-246`, and nothing reads those boxes either.

## What is here

    mockups/                        33 screens + index.html (the gallery) + tokens.css
    docs/discovery-questionnaire.md 190 questions in 24 sections — the brief for the app
    index.html                      a redirect to the gallery, for the published site

- `mockups/tokens.css` — the one shared style file: 68 tokens, linked by all 34 files,
  and the only file whose edit reaches every screen. That includes the phone width:
  `--viewport-width: 390px` (`mockups/tokens.css:102`) sizes 29 of the 34 screens, so
  changing that one line resizes them.
- `docs/discovery-questionnaire.md` asks about areas that have no screen yet: kitchen
  and operations (Q), admin and reporting (R), localization and legal (S), platform and
  branding (T).
- The gallery lists 32 screens in four groups: Auth & Onboarding (6), Discovery (4),
  Plans & Order (13), Account (9).

## How to change something

Edit a token in `mockups/tokens.css` and every screen that uses it follows. Understand
how far that reaches before promising it, because a lot of screens write their values
down again as fixed numbers instead of using the token. Two counts, both grepped from a
clean checkout — run them and you get the same:

    grep -rhoE "#[0-9A-Fa-f]{6}" --include="*.html" . | wc -l
    282
    grep -rhoE "(^|[;{[:space:]])(max-width|min-width|width)[[:space:]]*:[[:space:]]*[0-9][0-9.]*px" --include="*.html" . | wc -l
    177

(Counting hyphenated properties such as `stroke-width` as well lifts the second number
to 196. Either way, changing a token is not changing everything.)

To add a screen: create `mockups/<name>.html`, copy the `<head>` of an existing screen
(the `tokens.css` link first, then the `<style>` block), then add the screen's name to
the `SECTIONS` list in `mockups/index.html` (lines 87-108). Nothing checks that the
folder and the list agree, and they already do not: `mockups/design-system.html` exists
but has no entry, so it is invisible unless you type its address.

## Known problems

**Rendering**

- Three screens use 20 style names that `tokens.css` never defines, so the browser
  discards every rule that uses them: `mockups/help-support.html` (14 of the 20, over
  50 rules) renders as an unstyled wide page rather than a phone screen;
  `mockups/settings.html` (5) loses its card radii and top padding;
  `mockups/meal-detail.html` (1) puts its floating buttons in the corner.
- Nothing adapts to a small screen. There are exactly two `@media` rules in the set
  (`mockups/design-system.html:565`, `mockups/help-support.html:359`) and neither is on
  a screen. 13 of the 34 files contain no `max-width` at all, so a 390px frame on a
  320px phone has no way to give way. 32 of the 34 ask for that 390px at all — 29 of
  them through the `--viewport-width` token, 3 of them written out (`index.html`,
  `design-system.html`, `promo-referral.html`). The two that never set a width are
  `help-support.html`, whose own width rule uses one of the undefined names above and is
  therefore discarded, and `ratings-reviews.html`.
- `mockups/promo-referral.html:10` redefines one shared size for itself alone
  (64px where the shared file says 56px).
- The gallery page is built by script. With JavaScript switched off it is a blank page,
  and there is no `<noscript>` message to say why.

**Content**

- `mockups/settings.html:410` shows a version number in the footer, while the
  repository has no tag, no release and no changelog. There is nothing that version
  refers to.
- Sample text is inconsistent, and a client will notice. The account behind the screens
  is shown under two different sample names, and the plan a person is on is labelled
  five different ways across four screens. All the names, addresses and numbers in
  these files are sample text.
- Prices and totals disagree between screens meant to be the same order: a cart total
  of €55.10 (`mockups/cart.html:472`) and a checkout total of €33.20
  (`mockups/checkout.html:481`) with no item in common, one dish at three different
  prices on three screens, one screen total 3.00 more than the sum of its own lines
  (`mockups/checkout.html:468`, `:472`, `:476`, `:481`), and money written with `$` on
  three screens (`order-history.html`, `order-tracking.html`, `design-system.html`)
  where 12 other screens use `€`.
- Nutrition figures do not add up either: the weekly macro grams at
  `mockups/meal-planner.html:773` imply roughly twice the weekly calorie target printed
  nine lines above it (`:764`), and `mockups/search.html` labels all five of its
  calorie badges `cal` (`:527 :546 :565 :584 :603`) where 6 other screens write `kcal`.
- `mockups/meal-detail.html:383` has a section headed "Allergens" whose only two
  entries are "Gluten-free" and "Dairy-free" (`:385`, `:386`). Nothing declares what is
  in the food.
- Weekdays that do not match their dates: `mockups/home.html:536` promises
  "Next delivery: Fri, Jun 15" — the year this set uses elsewhere is 2026, and 15 June
  2026 is a Monday. And `mockups/meal-planner.html:516` labels 28 July "Mon", in a week
  whose heading (`:505`) reads "Jul 28 — Aug 3, 2026": 2026-07-28 is a Tuesday.
- Three screens show a map. It is drawn with CSS boxes, not a map: no map provider is
  used, and none has been chosen.
- Only one screen has an empty state a person can actually see
  (`mockups/order-history.html:399`). The empty-cart and empty-inbox styles exist but
  are switched off (`display: none`) and nothing uses them; empty favourites and a
  zero-result search have nothing at all.
- Two plan features are shown as if they exist with no screen behind them: "Share with
  up to 4 accounts" (`mockups/plans.html:490`) and the "Terms & Conditions" link
  (`mockups/signup.html:430`).

**Around the edges**

- No 404 page exists, so a mistyped link leaves a visitor on the hosting provider's
  error page with no way back to the gallery.
- On the gallery, 32 screens load as 32 small live pages. On a phone that is a very
  long scroll and a slow first paint; `loading="lazy"` is the only relief, and there is
  no placeholder while they load.

## Not here, on purpose

No user data of any kind. No payment integration. No real authentication. No location
services. No admin or back-office screens. No language switch — all 35 HTML files
declare `lang="en"`. No tests. No CI. No license file yet.

## Status

The mockups were written on 2026-07-27 and 2026-07-28. The last change before this
README was 2026-08-11. There is no tag and no release, and the published copy of `main`
regenerates on each push.
