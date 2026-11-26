# Dyal Webshop Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Static, accessible (WCAG 2.2 AA, WAVE AIM ≥ 9.0) mock webshop for the fictional app "Dyal", deployed on GitHub Pages, meeting all 19 grading criteria.

**Architecture:** Plain multi-page HTML in `site/` with one shared stylesheet and three small vanilla-JS modules (consent, forms, jingle). The builder creates structure, data tables and behavior; the **student writes all prose** into marked placeholders. A pytest suite in `tests/` parses the HTML and enforces the grading checklist structurally; WAVE/axe are run manually against the deployed site.

**Tech Stack:** HTML5, CSS (custom properties, no framework), vanilla JS (ES modules, no build), Python 3 + Pillow (media prep), pytest (structure checks), GitHub Actions → GitHub Pages.

**Spec:** `docs/superpowers/specs/2026-11-26-dyal-webshop-design.md`

## Global Constraints

- Deadline 06.12.2026 23:59 — no late submission.
- **Division of labour:** builder never writes prose (legal texts, marketing, About us). Every prose slot is `<p class="placeholder">[PLATZHALTER: …what the student must write…]</p>` with the required content points in an HTML comment `<!-- CHECKLIST: … -->` directly above. Builder MAY fill pure data tables (tariffs, cookie table, credits, Nizza classes, Impressum data fields).
- Commits only after the student approves each one (ask before every `git commit`). Small commits.
- **Never commit** `doc/`, root `assets/` (originals), `.idea/`.
- No external requests at runtime: no CDN, no remote fonts, no analytics script. All `src`/stylesheet `href` relative.
- Every page: `<html lang="de">`, unique `<title>` ending in ` – Dyal`, exactly one `<h1>`, `<meta name="robots" content="noindex">`, skip link, demo notice, identical footer.
- Colours: background `#040406`, text `#FFFFFF` / muted `#C9CDD6`, accent Dyal-Blau `#00A8FE` (RGB 0/168/254). Blue never as text on light backgrounds.
- Product never computes insulin doses ("kein Medizinprodukt").
- Fictional data: email domain `dyal.example` (RFC 2606, cannot belong to anyone); phone numbers in the fictional range `+43 1 000 00 0x`.
- German UI copy, English code/identifiers/commit messages.

## Review Focus

1. **Keyboard-only user** opens the cookie banner, tabs through it and the page → banner reachable first, does not trap focus, never obscures the focused element (WCAG 2.4.11). Test: Task 5 Step 1 (`test_banner_is_first_focusable_region`) + manual Step 6.
2. **Visitor at 320 px / 200 % zoom** → no horizontal scroll, nav still usable. Manual check in Task 3 Step 6 and Task 9 Step 3.
3. **Form submitted empty or with invalid e-mail** → errors as text, linked via `aria-describedby`, focus moves to first invalid field, no page reload loss. Test: Task 6 Step 1.
4. **Visitor with `prefers-reduced-motion`** → no animated transitions. Test: Task 3 Step 1 (`test_css_respects_reduced_motion`).
5. **Visitor with JS disabled** → all content readable, banner absent, forms show the static demo notice instead of failing silently. Test: Task 5 Step 1 (`test_banner_markup_hidden_without_js`) + manual Task 9.

---

## File Structure

```
.gitignore                     # doc/, assets/, .idea/, __pycache__/, .pytest_cache/
.github/workflows/pages.yml    # deploys site/ only
tools/prepare_media.py         # originals (assets/) -> site/assets/ web versions
tests/conftest.py              # page loading helpers
tests/test_structure.py        # per-page + cross-page checks
tests/test_content.py          # grading-criteria checks per page
tests/test_media.py            # processed media checks
site/
  index.html shop.html checkout.html about.html lizenz.html datenschutz.html
  impressum.html kontakt.html barrierefreiheit.html credits.html 404.html
  css/style.css
  js/consent.js js/forms.js js/jingle.js
  assets/img/food-1.webp … food-6.webp, logo.png, bildmarke.svg
  assets/audio/dyal-jingle.m4a
  assets/fonts/exo2-*.woff2, OFL.txt
docs/superpowers/{specs,plans}/   # stays in repo, not deployed
```

---

### Task 1: Repository, test harness, deploy pipeline

**Files:**
- Create: `.gitignore`, `.github/workflows/pages.yml`, `tests/conftest.py`, `tests/test_structure.py`, `site/index.html` (minimal stub)

**Interfaces:**
- Produces: `conftest.py` fixtures/helpers used by every later test:
  - `SITE: pathlib.Path` (= repo/`site`)
  - `PAGES: list[str]` — the 11 html filenames above
  - `parse(name: str) -> bs`-like object. Use stdlib only: implement `load(name) -> Page` where `Page` has `.html: str`, `.find_all(tag: str, **attrs) -> list[dict]` (each dict = attrs + `"text"`), `.ids: set[str]`. Built on `html.parser.HTMLParser`.
  - `existing_pages() -> list[str]` — PAGES filtered to files that exist (lets tests run while pages are added incrementally; Task 4 adds `test_all_pages_exist`).

- [ ] **Step 1:** `git init`, create `.gitignore` with exactly: `doc/`, `assets/`, `.idea/`, `__pycache__/`, `.pytest_cache/`. Verify: `git status --short` lists neither `doc/` nor `assets/`.
- [ ] **Step 2: Write failing tests** in `tests/test_structure.py`, parametrized over `existing_pages()`:
  - `test_lang_de` — `<html lang="de">`
  - `test_title_suffix` — title ends with `" – Dyal"`; `test_titles_unique` across pages
  - `test_single_h1`
  - `test_noindex` — meta robots `noindex`
  - `test_skip_link` — first `<a>` in body has `href="#main"` and an element `id="main"` exists on `<main>`
  - `test_no_external_resources` — every `script[src]`, `img[src]`, `audio/source[src]`, `link[rel=stylesheet|icon|preload][href]` is relative (no `//`, no `http`)
  - `test_internal_links_resolve` — every `a[href]` without scheme points to an existing file in `site/` (fragment `#x` must exist in target's ids)
- [ ] **Step 3:** Run `python -m pytest tests -q` → FAIL (no `site/index.html`).
- [ ] **Step 4:** Create minimal valid `site/index.html` satisfying the tests (skip link, `<main id="main">`, one h1 "Dyal", noindex, title "Start – Dyal").
- [ ] **Step 5:** Run `python -m pytest tests -q` → PASS.
- [ ] **Step 6:** Create `.github/workflows/pages.yml`: on push to `main` + `workflow_dispatch`; jobs use `actions/configure-pages@v5`, `actions/upload-pages-artifact@v3` with `path: site`, `actions/deploy-pages@v4`; permissions `pages: write`, `id-token: write`, `contents: read`.
- [ ] **Step 7:** Ask student for approval, then commit: `chore: set up repo, structure tests and pages deploy`.
- [ ] **Step 8 (student, with builder guidance):** create **public** GitHub repo `dyal-webshop`, `git remote add origin`, push, set *Settings → Pages → Source: GitHub Actions*. Verify: Actions run green, `https://<user>.github.io/dyal-webshop/` shows the stub.

### Task 2: Media pipeline

**Files:**
- Create: `tools/prepare_media.py`, `tests/test_media.py`, `site/assets/img/bildmarke.svg`, `site/assets/fonts/*`
- Output (generated, committed): `site/assets/img/food-1..6.webp`, `site/assets/img/logo.png`, `site/assets/audio/dyal-jingle.m4a`

**Interfaces:**
- Produces: asset paths above (exact filenames are used by Tasks 3, 4, 7, 8).
- `prepare_media.py` CLI: `python tools/prepare_media.py` (reads `assets/`, writes `site/assets/`; idempotent).

- [ ] **Step 1: Write failing tests** in `tests/test_media.py`:
  - `test_food_images_exist` — `food-1.webp` … `food-6.webp`
  - `test_food_max_width` — each width ≤ 1200
  - `test_no_exif` — `Image.open(p).getexif()` is empty for every webp
  - `test_no_black_bars` — for food-4..6, mean luminance of top and bottom 4 px rows > 12
  - `test_logo_and_jingle_present` — `logo.png`, `audio/dyal-jingle.m4a` (byte-identical to `assets/sound/Video Project 9.m4a`)
  - `test_bildmarke_svg` — parses as XML, has `viewBox`, `role="img"`, a `<title>`, fill/stroke `#00A8FE`, contains no `<text>`
  - `test_font_license` — `fonts/OFL.txt` exists and ≥1 `.woff2`
- [ ] **Step 2:** Run `python -m pytest tests/test_media.py -q` → FAIL.
- [ ] **Step 3:** Implement `prepare_media.py`. Crop boxes on originals (pixels, `(left, top, right, bottom)`), then resize to width 1200 (LANCZOS), save WebP quality 80 without `exif=`:
  - `1.jpg`: no crop · `2.jpg`: `(0, 300, 2160, 2880)` (removes STAEDTLER marker) · `3.jpg`: `(0, 340, 1242, 2208)` (removes third person's hand) · `4–6.jpg`: `(0, 492, 1179, 2064)` (removes screenshot bars)
  - Apply `ImageOps.exif_transpose` before cropping. Copy logo and jingle (rename).
- [ ] **Step 4:** Hand-draw `bildmarke.svg`: the wave + three speed lines from `assets/logo.png` without lettering, single colour `#00A8FE`, `viewBox="0 0 120 40"`, `role="img"`, `<title>Dyal Bildmarke</title>`. Open logo and SVG side by side to compare.
- [ ] **Step 5:** Fonts: download **Exo 2** (SIL OFL) woff2 for latin, weights 400, 700 and 700-italic (e.g. via google-webfonts-helper, one-time download) into `site/assets/fonts/` as `exo2-400.woff2`, `exo2-700.woff2`, `exo2-700i.woff2`; download `OFL.txt` from `github.com/google/fonts/tree/main/ofl/exo2`.
- [ ] **Step 6:** Run `python tools/prepare_media.py && python -m pytest tests/test_media.py -q` → PASS. Visually open food-2 and food-3 to confirm marker/hand are gone.
- [ ] **Step 7:** Ask approval, commit: `feat: add media pipeline, processed images, brand svg and font`.

### Task 3: Design system, base layout, start page

**Files:**
- Create: `site/css/style.css`
- Modify: `site/index.html`
- Modify: `tests/test_structure.py`

**Interfaces:**
- Produces the **page template** every later page copies verbatim (head, header, footer). Header: logo link (`assets/img/logo.png`, alt `"Dyal – zur Startseite"`), `<nav aria-label="Hauptnavigation">` with Start, Shop, Über uns (`about.html`), Kontakt; current page link gets `aria-current="page"`.
- Footer (`<footer>`, `<nav aria-label="Rechtliches">`), links in this order: Impressum, Datenschutz, Barrierefreiheit, Lizenz, Medien & Credits, Kontakt, and `<button type="button" data-consent-open>Cookie-Einstellungen</button>`.
- Demo notice: `<p class="demo-notice" role="note">` as first element inside `<header>`: "Fiktives Studienprojekt von [NAME] (TU Wien, VU Daten- und Informatikrecht) – kein echtes Unternehmen, keine echten Käufe." `[NAME]` stays for the student.
- CSS classes later tasks use: `.container`, `.btn`, `.btn--primary`, `.btn--secondary`, `.card`, `.grid`, `.placeholder` (visibly highlighted dashed box), `.visually-hidden`, `.table-wrap` (horizontal scroll container with `tabindex="0"` + `role="region"` + `aria-label` in HTML), `.form-field`, `.error`.

- [ ] **Step 1: Write failing tests:**
  - `test_footer_identical` — footer `a[href]` list identical (same order) on all existing pages
  - `test_index_legal_links` — index footer contains `impressum.html`, `datenschutz.html`, `barrierefreiheit.html` (criteria 2, 11, 18)
  - `test_demo_notice` — every page has `.demo-notice`
  - `test_img_alt` — every `<img>` has a non-empty `alt` (all images on this site carry meaning)
  - `test_css_respects_reduced_motion` — `style.css` contains `@media (prefers-reduced-motion: reduce)`
  - `test_css_focus_visible` — `style.css` contains `:focus-visible` rule with `outline`
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Write `style.css`: `@font-face` for the three Exo 2 files (`font-display: swap`), custom properties for the Global Constraints colours, base font-size 1.125rem / line-height 1.6, focus ring `3px solid #00A8FE` + offset, min target size 44×44 for buttons/nav links, layout with `max-width: 72rem`, mobile-first, no fixed heights, reduced-motion block disabling transitions.
- [ ] **Step 4:** Build `index.html` from the template: hero (h1 "Dyal", claim placeholder, CTA `.btn--primary` → `shop.html`), feature section (3 cards: Rezepte, Sportplaner, Meal & Move Planner — card bodies are placeholders), food gallery `<figure>`s with `food-1..6.webp` (`width`/`height` attrs, `loading="lazy"` except first), alt texts written by builder (descriptive, factual — alt text is accessibility data, not prose), each `<figcaption>`: "Foto: [NAME]", tariff teaser linking to `shop.html`.
- [ ] **Step 5:** Run `python -m pytest tests -q` → PASS.
- [ ] **Step 6:** Manual: open `site/index.html` in browser at 320 px and 200 % zoom (no horizontal scroll), tab through (skip link visible on focus, focus always visible).
- [ ] **Step 7:** Ask approval, commit: `feat: add design system, page template and start page`.

### Task 4: Page skeletons with placeholders and data tables

**Files:**
- Create: `shop.html`, `about.html`, `lizenz.html`, `datenschutz.html`, `impressum.html`, `kontakt.html`, `barrierefreiheit.html`, `credits.html`, `checkout.html`, `404.html` (all in `site/`)
- Create: `tests/test_content.py`

**Interfaces:**
- Consumes: page template + CSS classes (Task 3), asset paths (Task 2).
- Produces section ids that tests, forms and the student rely on (below). Form markup for Task 6: `<form id="contact-form">`, `<form id="checkout-form">`, each with `novalidate`, fields wrapped in `.form-field`, every field has `<label for>`, an empty `<p class="error" id="<field>-error" hidden>`, `aria-describedby="<field>-error"`, appropriate `autocomplete`; a `<div class="form-status" role="status" aria-live="polite">`.

Required ids/content per page (prose = placeholder + CHECKLIST comment; data = filled by builder):

| Page | ids | Builder fills |
|---|---|---|
| shop | `tarife` | tariff comparison `<table>` (caption, `scope` headers) with exact values from spec §2 (0 €; 6,99 €/Monat; 49,99 €/Jahr; 14 Tage gratis; 30 vs 300+ recipes; 30 days vs unlimited log; planner/export rows; 1 vs 3 devices); buttons → `checkout.html?plan=free|monthly|yearly` |
| about | `story`, `marken`, `wortmarke`, `bildmarke`, `farbmarke`, `nizza`, `recherche`, `jingle` | Wortmarke shown as plain text `DYAL`; Bildmarke = `bildmarke.svg`; Farbmarke = colour swatch + `#00A8FE` / RGB 0 168 254 / Pantone (look up nearest, e.g. via a HEX→Pantone table); Nizza `<table>`: Klasse 9, 42, 44 with official class headings copied from TMclass/WIPO Nice (12th ed.) |
| lizenz | `nutzungsrechte`, `vorbehaltene-rechte`, `haftung`, `laufzeit-kuendigung`, `ruecktritt`, `kein-medizinprodukt` | — (all prose) |
| datenschutz | `verantwortlicher`, `dsb`, `datenkategorien`, `verarbeitungen`, `cookies`, `betroffenenrechte`, `beschwerde` | `datenkategorien`: `<ul>` with the 7 categories from spec §6.2; `verarbeitungen`: `<table>` Prozess/Zweck/Rechtsgrundlage/Speicherdauer/Empfänger with the 6 processes from spec §6.2; `cookies`: `<table>` Name/Anbieter/Zweck/Speicherdauer/Kategorie with `dyal_consent` (12 Monate), `dyal_session` (Sitzungsende), `_dyal_an` (13 Monate, nur nach Einwilligung) |
| impressum | `impressum-daten` | `<dl>`: Medieninhaber (Dyal GmbH), Geschäftsführer ([NAME]), Anschrift (fictional Vienna address), Telefon, E-Mail (`office@dyal.example`), Firmenbuchnummer (`FN 000000x`), Firmenbuchgericht (Handelsgericht Wien), UID (`ATU00000000`), Unternehmensgegenstand, Mitgliedschaft (Wirtschaftskammer Wien), Gewerbe + Aufsichtsbehörde, Blattlinie (prose placeholder), OS-Plattform link |
| kontakt | `kontaktdaten`, `contact-form` | address/e-mail; form fields name, email, nachricht (+ privacy notice placeholder) |
| barrierefreiheit | `erklaerung`, `stand`, `erstellung`, `feedback`, `durchsetzung` | — (prose) |
| credits | `medien` | `<table>` Medium/Datei/Urheber/Quelle/Lizenz bzw. Rechtsgrundlage/Datum/Bearbeitung — one row per file in `site/assets/img`, `audio`, `fonts` with values from spec §6.6 |
| checkout | `checkout-form` | fields name, email, strasse, plz, ort, zahlungsart (`<fieldset>` radios: Kreditkarte (Demo), PayPal (Demo), SEPA (Demo) — no card number fields), checkboxes `agb` (Lizenzbedingungen, links lizenz.html), `art9` (explicit consent health data), `fagg` (consent to early performance + acknowledgement of losing withdrawal right); selected plan shown from `?plan=` |
| 404 | — | short text + link home |

External DSB: invent a name, verify by web search that no real Austrian company with that name exists, use `dsb@<name>.example`.

- [ ] **Step 1: Write failing tests** in `tests/test_content.py`:
  - `test_all_pages_exist`
  - `test_required_ids` — parametrized table above
  - `test_datenkategorien_min_5` — ≥ 5 `li` in `#datenkategorien` (criterion 13)
  - `test_cookie_table_complete` — every row in `#cookies table` has non-empty Zweck and Speicherdauer cells (criterion 15)
  - `test_dsb_contact` — `#dsb` contains an `a[href^="mailto:"]` (criterion 16)
  - `test_impressum_fields` — `dt` texts include Medieninhaber, Anschrift, E-Mail, Mitgliedschaft (criterion 19)
  - `test_nizza_headings` — `#nizza` table rows contain "Klasse 9", "Klasse 42" each followed by non-empty heading cell (criterion 9)
  - `test_three_brand_forms` — `#wortmarke`, `#bildmarke`, `#farbmarke` each present and non-empty (criterion 8)
  - `test_credits_cover_all_media` — every file in `site/assets/img|audio|fonts` (except OFL.txt) appears in `credits.html` (criteria 5, 6)
  - `test_form_labels` — every `input`/`select`/`textarea` except `type=hidden|submit` has a matching `<label for>` or is inside a `<fieldset>` with `<legend>` (radios/checkboxes)
  - `test_tables_have_headers` — every `<table>` has `<caption>` and `<th scope>`
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Create the pages per table and template.
- [ ] **Step 4:** Run `python -m pytest tests -q` → PASS.
- [ ] **Step 5:** Ask approval, commit in two commits: `feat: add legal page skeletons` (lizenz, datenschutz, impressum, barrierefreiheit, credits) and `feat: add shop, checkout, about and contact skeletons`.

### Task 5: Cookie consent

**Files:**
- Create: `site/js/consent.js`
- Modify: all pages (banner markup before `<header>`, `<script type="module" src="js/consent.js">`), `tests/test_structure.py`

**Interfaces:**
- Banner markup: `<section id="consent-banner" aria-labelledby="consent-title" hidden>` with h2 `id="consent-title"`, link to `datenschutz.html#cookies`, buttons `data-consent="all"` and `data-consent="necessary"` (both exactly `class="btn btn--secondary"`, equal prominence), `data-consent="settings"` revealing a checkbox "Statistik (Demo)".
- `consent.js` exports nothing; on load: reads cookie `dyal_consent` (value `necessary` | `all`); if absent → unhide banner. Clicking a choice sets `document.cookie = "dyal_consent=<v>; max-age=31536000; path=/; SameSite=Lax; Secure"`, hides banner, moves focus to `#main`. Any `[data-consent-open]` reopens it and focuses its heading (`tabindex="-1"`). No analytics code ever runs and `all` sets no extra cookie; the cookie table marks `_dyal_an` and `dyal_session` as "(im Demo nicht gesetzt)" so it stays truthful.

- [ ] **Step 1: Write failing tests:**
  - `test_banner_on_every_page` — `#consent-banner` with `hidden` attr (also covers `test_banner_markup_hidden_without_js`)
  - `test_banner_is_first_focusable_region` — banner appears in DOM before `<header>` but after the skip link
  - `test_consent_buttons_equal` — `all` and `necessary` buttons have identical `class`
  - `test_cookie_table_matches_js` — cookie name and max-age in `consent.js` match the `dyal_consent` row (12 Monate ⇔ 31536000)
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement banner markup on all pages and `consent.js`; add note "(im Demo nicht gesetzt)" to `_dyal_an` and `dyal_session` rows.
- [ ] **Step 4:** Run `python -m pytest tests -q` → PASS.
- [ ] **Step 5:** Manual (local server `python -m http.server -d site`): first visit shows banner; keyboard: Tab from skip link reaches banner buttons; choose → banner gone, reload → stays gone; footer button reopens; DevTools shows cookie with 1-year expiry.
- [ ] **Step 6:** Manual: with banner open, tab through page — focused elements never hidden beneath it (banner is in normal flow at top, not fixed overlay).
- [ ] **Step 7:** Ask approval, commit: `feat: add accessible cookie consent`.

### Task 6: Mock forms (contact, checkout)

**Files:**
- Create: `site/js/forms.js`
- Modify: `kontakt.html`, `checkout.html`, `tests/test_content.py`

**Interfaces:**
- Consumes form markup contract from Task 4.
- `forms.js` (module) attaches to `#contact-form` and `#checkout-form` if present. On submit: `preventDefault`; validate required fields (non-empty; email matches `/^[^\s@]+@[^\s@]+\.[^\s@]+$/`; required checkboxes checked; one radio chosen); for each invalid field set `aria-invalid="true"`, unhide its `.error` with German message ("Bitte geben Sie Ihre E-Mail-Adresse an." / "Bitte geben Sie eine gültige E-Mail-Adresse an, z. B. name@beispiel.at." / "Bitte bestätigen Sie …"), focus first invalid field. If valid: clear errors, write to `.form-status`: contact → "Demo: Ihre Nachricht wurde nicht gesendet, da dies ein fiktiver Shop ist."; checkout → "Demo: Bestellung von <Plan> simuliert – es wurde nichts bezahlt." Checkout reads `?plan=` (`free|monthly|yearly`, default `monthly`) into the visible plan summary.
- Without JS: a `<noscript>` inside each form says the form is a demo and cannot be sent.

- [ ] **Step 1: Write failing tests** (static):
  - `test_forms_have_status_region` — `.form-status[role=status][aria-live=polite]` in both forms
  - `test_error_elements_linked` — every required field's `aria-describedby` id exists and has class `error`
  - `test_forms_noscript_notice`
  - `test_checkout_required_checkboxes` — `agb`, `art9`, `fagg` exist with `required`
- [ ] **Step 2:** Run → FAIL. **Step 3:** Implement. **Step 4:** Run → PASS.
- [ ] **Step 5:** Manual: submit empty → focus on first field, error text read by NVDA; invalid email; valid → status message announced; `checkout.html?plan=yearly` shows "Premium – Jahresabo 49,99 €".
- [ ] **Step 6:** Ask approval, commit: `feat: add accessible mock contact and checkout forms`.

### Task 7: Jingle player

**Files:**
- Create: `site/js/jingle.js`
- Modify: `about.html`, `tests/test_content.py`

**Interfaces:**
- Markup in `#jingle`: `<button type="button" id="jingle-play" class="btn btn--secondary">Dyal-Jingle abspielen</button>` + `<audio id="jingle-audio" src="assets/audio/dyal-jingle.m4a" preload="none"></audio>` + a text description placeholder (student writes: what one hears, e.g. the notes).
- `jingle.js`: click → `audio.currentTime = 0; audio.play()`; button text toggles to "Jingle wird abgespielt…" while playing (`aria-live` not needed — 0.87 s). Without JS, `<audio controls>` fallback: render `<audio controls>` and let JS remove `controls` + show button (progressive enhancement).

- [ ] **Step 1: Failing tests:** `test_jingle_not_autoplay` (no `autoplay` attr anywhere in site), `test_jingle_has_description` (`#jingle` contains a `p` besides the button).
- [ ] **Step 2:** Run → FAIL. **Step 3:** Implement. **Step 4:** Run → PASS. **Step 5:** Manual: plays on click/Enter/Space, works without JS via controls.
- [ ] **Step 6:** Ask approval, commit: `feat: add click-to-play jingle`.

### Task 8: Student writes the texts; builder reviews

**Files:**
- Modify: all `.placeholder` slots (student), `tests/test_content.py`

- [ ] **Step 1: Write the gate test** `test_no_placeholders_left` — no element with class `placeholder` and no `[PLATZHALTER` / `[NAME]` text in any page. Mark `@pytest.mark.final` and run it only with `-m final`.
- [ ] **Step 2:** Run `python -m pytest tests -m final -q` → FAIL (lists every open slot — this is the student's to-do list).
- [ ] **Step 3 (student):** write texts page by page following each CHECKLIST comment; remove `class="placeholder"`; commit per page (own commits = authorship evidence).
- [ ] **Step 4 (builder, per page the student finishes):** review against spec §6 and the grading table; report gaps as a list (missing mandatory point, wrong legal basis, inconsistent facts like "berechnet Dosis"). **Do not rewrite** the student's text.
- [ ] **Step 5:** Run `python -m pytest tests -m final -q` → PASS, then full suite `python -m pytest tests -q` → PASS.

### Task 9: Deploy and accessibility audit

- [ ] **Step 1:** Push `main`; Actions deploy green; open `https://<user>.github.io/dyal-webshop/` in a private window.
- [ ] **Step 2:** WAVE (wave.webaim.org) on **every** page URL: record AIM score, Errors, Contrast Errors in a table in the final report. Target AIM ≥ 9.0, 0 errors, 0 contrast errors. Fix (builder fixes markup/CSS; text issues go back to student) and redeploy until met.
- [ ] **Step 3:** axe DevTools + Lighthouse Accessibility on every page: no critical/serious, Lighthouse 100. Re-check 320 px / 200 % zoom on the live site.
- [ ] **Step 4:** Keyboard-only walkthrough of the full purchase flow (index → shop → checkout → submit) and contact form; NVDA spot check on index, checkout, datenschutz.
- [ ] **Step 5:** JS disabled (DevTools → Disable JavaScript): every page readable, no banner, noscript notices shown, jingle via native controls.
- [ ] **Step 6:** Walk through the 19-row grading checklist (spec §1 / `doc/IMG_0757–0760.jpg`) against the live site and tick each row; update the date in `barrierefreiheit.html#erstellung` to the audit date (student text).
- [ ] **Step 7:** Ask approval, commit any fixes: `fix: resolve accessibility audit findings`. Hand the live URL to the student for TUWEL submission before 06.12.2026 23:59.
