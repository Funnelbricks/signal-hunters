# Signal Hunters concept site Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A 4-page static concept site for Signal Hunters, live on GitHub Pages.
**Architecture:** Clearpath recipe: stdlib `build.py` renders pages from Python strings, inlines CSS, writes `*.html`; `js/site.js` drives nav + animations.
**Tech Stack:** Python 3 stdlib, plain CSS/JS/SVG, self-hosted Roboto + JetBrains Mono, Phosphor SVG icons.
**Spec:** `docs/superpowers/specs/2026-12-07-signal-hunters-site-design.md`

## Global Constraints
- No em/en dashes anywhere in output (build asserts).
- Every UI company/amount/score labelled `Voorbeeld`; no invented clients, reviews, percentages, prices.
- One accent `--blue: #03439b` in `:root`; nothing else hardcodes blue.
- `<meta name="robots" content="noindex">` on every page.
- Full-width wrap `calc(100% - 2*clamp(20px,4.5vw,88px))`; footer carries "Powered by Funnelbricks".
- Reduced motion = static final state.

## Review Focus
1. Phone 390px: hero feed panel and bento must not overflow horizontally (check `scrollWidth == innerWidth`).
2. Reduced motion: story panel shows act 3, radar static.
3. Empty `CAL`: contact page shows a placeholder, not a broken iframe.
4. Mobile menu open + scroll: nav must not hide.
5. Keyboard: story tabs reachable and switch acts with Enter/arrow keys.

---

### Task 1: Skeleton + build
**Files:** Create `build.py`, `css/site.css`, `css/fonts.css`, `js/site.js`, `fonts/*.woff2`, `icons/*.svg`, `img/funnelbricks.svg`, `img/mark.svg` (placeholder text mark in `--blue`), `.nojekyll`.
- [ ] Copy from `C:/Claude Code/clearpath-advisory`: `page()` shell, `icon()`, `pill()`, nav/footer markup, build `__main__` (icon inlining, dash + missing-ref asserts, sitemap/robots), nav scroll logic in site.js. Drop i18n, legal, cookie banner, LDJSON.
- [ ] Fonts from `cdn.jsdelivr.net/npm/@fontsource/roboto/files/roboto-latin-{400,500,700}-normal.woff2` and `@fontsource/jetbrains-mono/files/jetbrains-mono-latin-500-normal.woff2`.
- [ ] `PAGES` with 4 slugs: `index`, `hoe-het-werkt`, `sectoren`, `contact`.
- [ ] Verify: `python build.py` prints `built 4 pages`. Commit.

### Task 2: Home
- [ ] Hero `[data-dark]`: radar SVG (rotating conic sweep via CSS), pings, feed panel `.feed` with 4 example rows (company, signal, score) sorted by score, JS inserts a new top row every ~4s.
- [ ] Statement section, old vs new pattern, story panel `[data-story]` with `data-act=1|2|3`, tabs `role=tab` + arrow keys, 6s per act.
- [ ] Bento of 5 signal types, sectors marquee.
- [ ] Verify: build + screenshot 1440 and 390. Commit.

### Task 3: Hoe het werkt + Sectoren
- [ ] Dark page header, 3 steps with numbered list, detail card (Wat is er veranderd / Waarom jouw kans / Voorzet + "Één klik" button).
- [ ] Sectoren: 4 sector blocks with example signals.
- [ ] Verify: build + screenshots. Commit.

### Task 4: Contact/demo
- [ ] Hero with booking box (`CAL` empty -> placeholder), proof points, pipeline check (5 checkboxes -> SVG score ring), expect cards, FAQ `<details>`.
- [ ] Verify: build, tick boxes in browser, ring updates. Commit.

### Task 5: Publish
- [ ] `gh auth switch -u Funnelbricks` -> `gh repo create Funnelbricks/signal-hunters --public --source=. --push` -> enable Pages -> add Semdesnoo collaborator -> `gh auth switch -u Semdesnoo` -> accept invite.
- [ ] Poll `pages/builds/latest` until `built`; curl all 4 pages 200; Review Focus checks on the live URL. Vault: logboek line.
