# Shared page system for the four experiment pages

Status (2026-12-03): v1, built before any page is rendered. Checked only on `template.html` in headless Chromium,
not on readers. It applies the owner's decision G3 ("eine frei lizenzierte Text-Schrift einbetten",
[review sheet](../review-sheet.md#entscheidungen-des-owners-2026-12-03)) and the default token set with its
serif variation axis from [page system from tokens](../../../wiki/patterns/page-system-from-tokens.md#default-token-set-derived-from-the-teardowns).
Marks as there: (m) measured on an admired page ([exemplar teardowns](../../../wiki/syntheses/exemplar-teardowns.md)),
(c) computed here, (s) our choice.

| File | What it is | Size |
|---|---|---|
| `page-system.css` | tokens and all shared rules | 29.5 KB |
| `fonts.css` | three `@font-face` rules with base64 WOFF2 data URIs (generated, do not edit) | 132.7 KB |
| `template.html` | page skeleton showing every component | 14.3 KB |
| `inline.py` | makes a page self-contained by inlining the two CSS files | 2.5 KB |
| `fonts/Literata-*-latin.woff2` | the subset font files the data URIs are made from (Regular 31,780 B, Italic 32,480 B, Bold 34,464 B; 98,724 B together) | 96.4 KB |
| `fonts/OFL.txt` | the font's licence, unchanged | 4.4 KB |
| `fonts/build-fonts.py` | rebuilds the subsets and `fonts.css` from the upstream files | 4.2 KB |

A page inlined from the template is 176 KB, of which fonts 133 KB and page system 29 KB.

## 1. Font: Literata 3, embedded

**Choice.** Literata (TypeTogether), the serif Google describes as made for "digital text", originally the brand
typeface of Google Play Books, with optical sizes for "headline, paragraph, and caption text" (Google Fonts
`DESCRIPTION.en_us.html` for Literata, read 2026-12-03). One family is used for prose, headings, figure labels and
controls, as in the token set's "one family" rule; no sans is embedded.

**Why Literata and not the other candidates** (all checked 2026-12-03 in the Google Fonts repository, `ofl/<name>/`):

| Candidate | Reserved Font Name in its OFL copyright line | λ, arrows, subscripts (needed for L = λW and figure arrows) | Verdict |
|---|---|---|---|
| Literata | none | yes (Greek, ←↑→↓, ₀₁₂, ≈ ≤ ≥) | chosen |
| Newsreader (measured on Reuters) | none | no λ, no arrows, no subscripts | λ would fall back to another font inside the kanban formula |
| Source Serif 4 | none in the Google Fonts file | yes | not chosen: Adobe's Source family has carried the reserved name "Source" elsewhere (the Source Sans 3 file in the same repository declares it); not checked for Source Serif 4 upstream |
| IBM Plex Sans (token set default) | "Plex" (see the [pattern page](../../../wiki/patterns/page-system-from-tokens.md)) | not checked | subsetting may count as a modification that triggers the reserved name; avoided |
| Public Sans (considered as a label sans) | none | no λ, no arrows | not embedded; labels use Literata |

Literata declares no Reserved Font Name ("Copyright 2017 The Literata Project Authors
(https://github.com/googlefonts/literata)", first line of `fonts/OFL.txt`), so the subset may keep the name. The
Google Fonts copy of the licence is identical to the one in `googlefonts/literata` (compared byte for byte after
removing carriage returns).

**Source files.** `Literata[opsz,wght].ttf` (SHA-256 `b41138c9...6f274440`) and `Literata-Italic[opsz,wght].ttf`
(SHA-256 `d483dfae...d1fcd465`) from https://github.com/google/fonts/tree/main/ofl/literata, downloaded 2026-12-03.
The repository's `METADATA.pb` names upstream commit `0c2761b727a1b3a7cffd313c37f0f5163dfc7a63` of
`googlefonts/literata`. Font version string: "Version 3.103".

**What was done to them** (`fonts/build-fonts.py`, fontTools 4.69.1 with brotli):

- Static instances: Regular (wght 400), Italic (400), Bold (700), all at optical size 12, the font's own default text
  instance. One optical size serves 13-19 px text; the 19 px body is a little sturdier than a "true" opsz 19 (s).
- Subset to the Google Fonts "latin" range plus Greek α-ω, Δ Σ Ω, super- and subscripts U+2070-209F, arrows
  U+2190-2193 and ⇒, ∑ √ ∞ ≈ ≠ ≤ ≥. Not included: Latin Extended-A (ł, ő, č ...), Cyrillic, ↔, check marks. A missing
  glyph falls back to Georgia or the system serif.
- OpenType features kept: kern, liga, clig, calt, ccmp, locl, mark, mkmk, case, lnum, onum, tnum, pnum, frac, numr,
  dnom, sups, subs, sinf, smcp, c2sc, zero. Default figures are proportional lining; small caps are real
  (`font-variant-caps: all-small-caps`, used by flags and description labels).
- All name records kept (copyright and licence strings travel with the font). DSIG and STAT dropped.
- Total embedded: 98,724 bytes WOFF2, 132,657 bytes as base64 in `fonts.css`. Under the 250 KB budget.

**Licence duties (SIL OFL 1.1).** The modified fonts stay under the OFL; `fonts/OFL.txt` travels with them in this
folder; the fonts are not sold by themselves. The page footer credits the font (template). Whether the OFL text must
also be inside each single-file page is not settled here; the template's footer names the licence (assumption: that
plus this folder is enough for an experiment that is not distributed beyond the readers).

**Measured with the embedded font** (c, headless Chromium, `template.html` plus a 900-character paragraph from the
inputs): at 1280 px, 19 px / 30.4 px, column 627 px, 66 characters per line; at 390 px, 17 px / 27.2 px, column
348 px, 39 characters per line, no horizontal overflow; all three faces report `loaded`
(Italic loads when first used); smallest rendered SVG text 12.9 px (desktop) and 12.4 px (phone).
x-height: Literata 0.507 em (c, OS/2 table), so 19 px Literata has a 9.6 px x-height; Reuters' Newsreader Text at
20.93 px about 8.9 px (c, from the Google Fonts Newsreader file at its default optical size; Reuters serves the
static "Text" cut, so approximate). That is why the body stops at 19 px, not 20 px.

## 2. Tokens

All in `:root` in `page-system.css`. The root element carries the body size, so `rem` = body size everywhere
(captions and tables share the same measure).

**Type and measure**

| Token | Value | Basis |
|---|---|---|
| `--font-body`, `--font-head`, `--font-label` | "Literata", Georgia, "Times New Roman", serif | owner G3; one family (s) |
| `--size` | clamp(17 px .. 19 px), 19 px from about 845 px viewport | (s) via x-height, see above |
| `--leading` | 1.6 | (m) Ciechanowski; 12 of 16 pages 1.5-1.7 |
| `--measure` | 33rem (627 px at 19 px) | (c) mean Literata advance 0.473 em over the four inputs; renders 66 cpl. (m) Red Blob Games 33em |
| `--gutter` | 1.25rem | (s) 39 cpl at 390 px |
| `--h1` / `--h2` / `--h3` | 2.1 / 1.4 / 1.12 em, weight 700, leading 1.2 | (s); (m) leading Ciechanowski |
| `--label-size` | 0.8rem (15.2 px desktop, 13.6 px phone) | (s) captions, notes, tables |
| `--label-px` | 15px | (s) SVG labels in user units |
| `--label-min` | 12px | (s) lint floor |

**Space**: `--space-para` 1.1em; `--space-fig-above` 1.9em and `--space-fig-below` 1.7em (m Ciechanowski);
`--space-h2-above` 2.6em (s), `--space-h2-below` 0.5em (m Reuters). Grid items do not collapse margins, so headings,
figures and the prediction panel subtract `--space-para` from their top margin.

**Colour roles** (ratios c against the ground; same values as the pattern page unless noted)

| Token | Light (#F8F8F8) | Role |
|---|---|---|
| `--ground` / `--ground-raised` | #F8F8F8 / #FFFFFF | page / boxes, prediction panel |
| `--ink` | #444444, 9.2:1 | body text |
| `--ink-head` | #333333, 11.9:1 | headings, finding annotations, focus ring |
| `--ink-soft` | #666666, 5.4:1 | captions, flags, notes, axis titles, link underline |
| `--ink-mute` | #717171, 4.6:1 | de-emphasised terms (`.ctx`) |
| `--context` | #8C8C8C, 3.2:1 | grey context marks |
| `--scaffold` / `--rule` | #D0D0D0 / #DCDCDC | gridlines, tracks / hairlines; decoration only |
| `--accent` | = `--c2-mark` | the one highlight when no bound hue applies; thresholds |

**Bound hues** (Okabe-Ito; at most five visible per view; one-off items stay grey)

| Hue | `-mark` (lines, fills, knobs) | `-text` (coloured words) | `-tint` (areas behind ink text) |
|---|---|---|---|
| c1 blue | #0072B2, 4.9:1 | #0072B2, 4.9:1 | #CBE0EB |
| c2 vermillion | #D55E00, 3.6:1 | #C24D00, 4.5:1 | #F2DCCB |
| c3 bluish green | #009E73, 3.2:1 | #00835A, 4.5:1 | #CBE8E0 |
| c4 reddish purple | #C875A3, 3.0:1 | #A75885, 4.5:1 | #EFE0E9 |
| c5 orange | #C78100, 3.0:1 | #A66200, 4.5:1 | #EFE3CB |

Changes against the pattern page: the c4 and c5 tints are recomputed as 18 % of the mark on the ground (the page
lists #F0E1E9 and #F5E8CB; c5 was not an 18 % mix). Ink on every tint is 7.1:1 or more; a hue's own text shade on its
tint is only 3.6-4.0:1, so tinted chips carry ink text.

**Colour-vision check** (c, Python package colorspacious 1.1.2, Machado et al. 2009 model at full severity, distance
in CAM02-UCS; larger is more distinct, normal vision c2-c5 = 13.6): c2/c5 nearly merge for deuteranopes (4.2) and are
close for protanopes (8.9); c3 and c4 sit near the grey context for deuteranopes (6.8, 7.3); c4/c5 are close for
tritanopes (6.0). Consequences: every coloured mark also has a label, shape or position (already the
[colour-coded vocabulary](../../../wiki/patterns/colour-coded-vocabulary.md) lint), and c2 and c5 never separate two
things by colour alone in one view. This affects the legislation plan, which uses c5 (government) and c2 (thresholds)
together: thresholds are lines with text labels, the government a labelled icon.

**Dark mode**: opt-in only (`<html data-theme="auto">` follows the system, `"dark"` forces it), ground #1B1B1D,
all inks and hue text shades at 4.5:1 or more, marks at 3:1 or more (c). The experiment pages leave it off so every
reader sees the same page (s).

**Figure widths** (`--w-*`, multiples of the column): narrow 0.64 (m Ciechanowski), column 1 (m samwho, A*), wide
1.4 (m Reuters), full = viewport (hero or main experiment only, at most two). Implemented as a breakout grid on
`.page`; on a phone the wide tracks are 0 px and every class takes the column.

**Controls and motion**: `--knob` 28px (s; Ciechanowski 40 px), `--track` 4px (m), `--knob-rest` #777777 (m),
`--knob-color` per slider = the `--cN-mark` of what it moves; `--motion-stage` 1s, `--motion-reveal` 150ms, both 0
under `prefers-reduced-motion: reduce`, which also cuts every transition and animation.

## 3. How renderers must use it

1. **Start from `template.html`.** Copy it to `<text>/page-v1.src.html`. Keep the two `<link ... data-inline>` tags.
   Then run `python3 -I ../shared/inline.py page-v1.src.html page-v1.html`. The script inlines both CSS files and
   refuses to write a page that still loads anything from the network. **Never paste or retype base64 font data.**
   The baseline text (protocol step 7) uses the same template and inliner, without figures.
2. **Tokens only.** Page CSS goes in the page's own `<style>` after the links and uses `var(--...)`. No new
   colours, fonts, font sizes or widths. Hue order is fixed per page by the plan (section 6 of each plan).
3. **Markup.** `<main class="page">`, then `header`, `section`s (one level; they are subgrids) and `footer`. Every
   figure is `<figure class="w-narrow|w-column|w-wide|w-full">`.
4. **Text-figure unit.** The sentence above the figure names the coloured parts and ends with a colon; then the figure;
   then a "Notice ..." paragraph. Captions state the figure's claim; instructions stay in the sentence above.
5. **Colour binding.** Words: `<span class="c1">`. Ambiguous terms: `<span class="chip c1">`. SVG: `fill-c1`,
   `stroke-c1`, `tint-c1`, `<text class="c1">`, grey `fill-context`/`stroke-context`, `stroke-scaffold`, `threshold`,
   `dashed` for "not real" (expectations, ghosts). Mark strokes are 2 px.
6. **SVG size and labels.** Author the `viewBox` at the class's desktop width so 1 unit = 1 px: narrow 400, column 630,
   wide 880; phone twins 360. Labels at 15 units (`small` 13, `big` 19). On a phone a column figure shrinks to 0.55x,
   so the CSS scales its text by 1.5 (`--fig-text-scale`): leave room for labels 1.5 times as long. Wide and full
   figures with text need a phone twin: two SVGs in one figure, `class="layout-wide"` and `class="layout-narrow"`
   (switched at 36em). Lint: no rendered figure text under 12 px at 390 px.
7. **Accessibility per figure** ([layered figure description](../../../wiki/patterns/layered-figure-description.md)):
   `role="img"`, `aria-labelledby` the `<title>` (short alt), `aria-describedby` the caption; then
   `<details class="figure-description">` with layers Type, Frame, Facts, Pattern (`.desc-level` labels), a data
   table, and the author's claim (`.authors-claim`). Deviation (s): the description is collapsed behind a visible
   summary ("Figure N in words"), not open, so the main line and the page-vs-baseline word count stay comparable;
   a renderer may add `open`.
8. **Main line plus details.** `<details class="more">` with `<span class="more-kind">Details</span>` in the summary.
   Sidenotes: `<span class="sidenote" role="note">` inside the paragraph, short, one per paragraph, not beside a wide
   figure; in the margin from 72em up, inline below the line otherwise.
9. **Fact binding** ([owner decision 3](../../../wiki/syntheses/owner-decisions.md)). Every flag is a word linked to
   its ledger row: `<a class="flag flag-added" href="#claim-C23">added</a>`; also `flag-assumption`,
   `flag-invented`, `flag-simplified`; in SVG `<text class="flag-svg">`. Flags spend no hue. The page ends with
   `<section class="ledger" id="claims">`: one row per claim, `id="claim-<ID>"` with the plan's ledger ID, status one
   of input / added / assumption / invented. Map plan codes: IN = input, ADD = added, ASM = assumption,
   INV = invented. Rows stack on a phone.
10. **Interaction** (at most one or two elements, [owner decision 2](../../../wiki/syntheses/owner-decisions.md)):
    `.predict` panel with `button.choice` (`aria-pressed`), `.reveal[hidden]` that receives focus; sliders as native
    `<input type="range">` with `--knob-color`, readouts in `<output aria-live="polite">`; action links as
    `<button class="action">`. Each has a no-JS path: `.js-only` and `.no-js-only` (the template's head script swaps
    `no-js` for `js`).
11. **Focus** is a 2 px ink-head ring on `:focus-visible` for every control; do not remove it.
12. **Checks before handing over** (protocol steps 3-4): the inliner passes; the page opens offline without console
    errors; 60-80 cpl at 1280 px and 35-45 at 390 px; no horizontal overflow at 390 px; no figure text under 12 px;
    five bound hues at most per view; every coloured mark labelled.

## 4. Open points

- Not tested on readers: Literata, its size and the collapsed descriptions are untested choices (s).
- No measured exemplar uses Literata; the size was matched by x-height to the measured pages, not by eye.
- Latin Extended-A is not embedded; names such as "Sjøberg" are covered (ø is Latin-1), Polish or Czech names are not.
- The plans' section 6 still says "system fonts" or "IBM Plex"; they were not changed here (task scope). The token
  names they use (`--c1`..`--c5`, `--context`, `--scaffold`, width classes) are all kept, so the hue assignments in
  the plans apply unchanged.
