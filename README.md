# Flosana — app mockups

Static design mockups of a phone app for a meal-delivery service.
They are pictures of screens, not an app: no code to run, no data, no backend.

## How to look at it

Open `mockups/index.html` in a browser — by double-clicking it, or from any file dialog.
It needs no server and no network. Nothing is fetched from anywhere:

    grep -rho "https\?://[^\"' )]*" --include="*.html" --include="*.css" .

returns no matches (exit status 1) in a clean checkout. Re-run it to check.

To serve it instead, from the repo root:

    python3 -m http.server 8000

then open http://localhost:8000/ — the page there redirects to the gallery.
There is also a Pages site published from `main` (see Settings → Pages in this repository).

No build step, no dependencies, no package manager, nothing to install.

## What runs and what is a mockup

Read this before clicking anything, so nothing surprises you.

- Every screen is a picture. 24 of the 34 HTML files contain no `<script>` at all.
- The 10 that do contain one only change that page's own look. Four of them finish
  by raising a browser alert box. None of them reads or stores anything.
- 78 links go nowhere (`href="#"`). Exactly one link moves between two screens:
  `mockups/forgot-password.html:309` → `mockups/login.html`.
- 43 rows look like settings. Two are a real input: the checkboxes at
  `mockups/login.html:327` and `mockups/signup.html:428`. The rest are empty
  `<div>`s and empty `<button>`s drawn to look like switches.
- **No `<input>` in this repository has a `name` attribute** — none, of 29. Nothing
  any person types or ticks can be read, saved or sent by anything.
- Known behaviour, worth knowing before a demo: the `<form>` at
  `mockups/signup.html:342` has no `action`, no `method` and no handler, and its
  button is `type="submit"` (`:435`). Pressing it, or pressing Enter in a field,
  submits for real and the page reloads — everything typed is lost. The login form
  is held shut (`mockups/login.html:289` `onsubmit="return false;"`); this one is not.
- There is no validation and no error styling anywhere: no `required`, no
  `aria-invalid`, no error text. A screen cannot show that something went wrong.

## What is here

    mockups/                        33 screens + index.html (the gallery) + tokens.css
    docs/discovery-questionnaire.md 190 questions in 24 sections — the brief for the app
    docs/ROADMAP.draft.md           a draft plan; its unchecked items name what has no design yet
    index.html                      a redirect to the gallery, for Pages

- `mockups/tokens.css` — the one shared style file: 68 tokens, imported by all 34
  files. The only file whose edit reaches every screen.
- `docs/discovery-questionnaire.md` asks about areas that have no screen yet:
  kitchen and operations (Q), admin and reporting (R), localization and legal (S),
  platform and branding (T).
- The gallery lists 32 screens in four groups: Auth & Onboarding (6), Discovery (4),
  Plans & Order (13), Account (9).

## How to change something

Edit the tokens in `mockups/tokens.css` to restyle every screen at once. Understand
how far that reaches before promising it: inside the screens themselves there are
282 six-digit hex colours and 177 pixel `width`/`max-width`/`min-width` values
written as fixed numbers, and those win over the token. Both counts are grepped, not
estimated — the patterns are in this repository's audit notes.

To add a screen: create `mockups/<name>.html`, copy the `<head>` of an existing
screen (the `tokens.css` link first, then the `<style>` block), then add the screen's
name to the `SECTIONS` list in `mockups/index.html` (lines 87-108). Nothing checks
that the folder and the list agree, and they already do not: `mockups/design-system.html`
exists but has no entry, so it is invisible unless you type its address.

## Known problems

**Rendering**

- Three screens use 20 style names that `tokens.css` never defines, so the browser
  discards every rule that uses them: `mockups/help-support.html` (14 names, 51 rules)
  renders as an unstyled wide page rather than a phone screen;
  `mockups/settings.html` (5 names) loses its card radii and top padding;
  `mockups/meal-detail.html` (1 name) puts its floating buttons in the corner.
- 32 of 34 files pin the phone frame to 390px wide, and 12 of those have no
  `max-width`, so on a narrow phone the right edge can fall off the screen.
- `mockups/promo-referral.html:10` redefines one shared size for itself alone
  (64px where the shared file says 56px).
- The gallery page is built by script. With JavaScript switched off it is a blank
  page, and there is no `<noscript>` message to say why.

**Content**

- `mockups/settings.html:410` shows a version number in the footer, while the
  repository has no tag, no release and no changelog. There is nothing that version
  refers to.
- Sample text is inconsistent, and a client will notice: the same account appears
  under two different sample names on two screens, and the plan a person is on is
  labelled five different ways across four screens. All sample names, addresses and
  numbers in these files are obviously fake; none is a real person's data.
- Prices and totals disagree between screens that are meant to be the same order:
  a cart total of €55.10 and a checkout total of €33.20 with no shared items, one
  dish at three different prices on three screens, one screen total that is 3.00
  more than the sum of its own lines, and some order totals shown in `$` where
  every other screen uses `€`.
- Nutrition figures do not add up either: weekly macro grams that imply about twice
  the weekly calorie target printed next to them, and `mockups/search.html:527`
  labels calories `cal` where every other screen writes `kcal`.
- `mockups/meal-detail.html:383` has a section headed "Allergens" whose only two
  entries are "Gluten-free" and "Dairy-free". Nothing declares what is in the food.
- Dates that do not match their weekday: `mockups/home.html:536` "Fri, Jun 15" and
  `mockups/meal-planner.html:505` "Mon 28 Jul".
- Three screens show a map. It is drawn with CSS boxes, not a map: no map provider
  is used, and none has been chosen.
- Only one screen has an empty state a person can actually see
  (`mockups/order-history.html:399`). The empty-cart and empty-inbox styles exist
  but are switched off (`display: none`) and nothing uses them; empty favourites and
  a zero-result search have nothing at all.
- Two plan features are shown as if they exist with no screen behind them:
  "Share with up to 4 accounts" (`mockups/plans.html:490`) and the
  "Terms & Conditions" link (`mockups/signup.html:430`).

**Around the edges**

- No 404 page exists, so a mistyped link leaves a visitor on the hosting
  provider's error page with no way back to the gallery.
- On the gallery, 32 screens load as 32 small live pages. On a phone that is a very
  long scroll and a slow first paint; `loading="lazy"` is the only relief, and there
  is no placeholder while they load.

## Not here, on purpose

No user data of any kind. No payment integration. No real authentication. No
location services. No admin or back-office screens. No language switch — all 35 HTML
files declare `lang="en"`. No tests. No CI. No license file yet.

## Status

The last commit is dated 2026-08-11; the mockups themselves were written on
2026-07-27 and 2026-07-28. There is no tag and no release. The Pages site republishes
on each push to `main`.
