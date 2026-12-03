---
title: Accessibility checks for generated explanations (a render-validate-repair checklist)
type: concept
tags: [accessibility, qa, axe-core, llm-judge, checklist, generation]
sources: [raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md, raw/accessible-and-inclusive-explanations/lundgard-satyanarayan-2022-four-level-model.md, raw/accessible-and-inclusive-explanations/jung-2021-visualization-alt-text.md, raw/accessible-and-inclusive-explanations/netzwerk-leichte-sprache-regelwerk.md, raw/accessible-and-inclusive-explanations/microsoft-accessible-powerpoint.md, raw/accessible-and-inclusive-explanations/readability-formulas-limits.md]
updated: 2026-12-02
---
# Accessibility checks for generated explanations

A checklist for the [render-validate-repair loop](render-look-fix-loops.md). Thresholds are quoted from the cited
sources; the split into automatic and judged checks is this wiki's (assumption). axe-core, WAVE, HTML CodeSniffer and
Accessibility Insights are named in [Chartability](../entities/chartability.md) as tools; their rule sets were not read in this strand, so "axe-core
catches X" is stated only where the check is standard (contrast, names, roles) and should be confirmed by running it.

## A. Automatic (run in a headless browser after render)
| Check | Rule / threshold | Source |
|---|---|---|
| Text contrast | >= 4.5:1; large text >= 3:1 | Chartability, [colour](colour-for-explanation.md) |
| Mark/graphic contrast | >= 3:1 against ground | Chartability |
| Colour-only encoding | each hue-coded series also has label, shape, texture or direct label (render greyscale and CVD simulation and compare discriminability) | Chartability; [Wilke](colour-for-explanation.md) |
| Minimum text size | nothing under 12 px / 9 pt; slides 18 pt+ | Chartability; Microsoft |
| Every `<img>`/SVG figure has a name or is marked decorative; complex figures have a linked long description | | W3C complex images |
| Figure structure | `figure` with `figcaption` and visible description; data table present for charts | Highcharts; Jung |
| Heading outline | one h1, no skipped levels; every slide has a unique title | Microsoft |
| Controls | native or ARIA-correct; sliders have `aria-valuenow/min/max` and `aria-valuetext`; label present | APG |
| Keyboard | script Tab/Shift-Tab/Arrows/Enter/Space/Esc: every control reachable and operable; visible focus >= 2 px; no keyboard trap; targets >= 24x24 px | Chartability; WCAG 2.2 |
| Drag alternative | every draggable has a click or numeric alternative | WCAG 2.5.7 |
| Live regions | each computed output sits in `aria-live`/`role=status` created empty before first update; atomic | MDN |
| Motion | under emulated `prefers-reduced-motion: reduce`: no transform/opacity transitions longer than 0, no autoplay, no parallax; animations over 5 s that start automatically have pause (2.2.2); animations over 2 s controllable | WCAG 2.3.3, 2.2.2; Chartability |
| Flashing | no more than 3 flashes per second (WCAG 2.3.1; not read in this strand, PEAT is named by Chartability) | (unverified) |
| Zoom/reflow | at 200% zoom and 320 px width no horizontal scroll for text; text-spacing overrides do not clip | Chartability (reflow, text spacing) |
| Easy-read layout (if level=easy) | left-aligned, line height >= 1.5, size >= 14 pt, no justified text, no background images behind text, no end-of-line hyphenation | Leichte G1-G17 |
| Language | `lang` set; sentence-length and subordinate-clause markers within level thresholds | Leichte S1/S4 |
| Readability score | flag only (grade above 9 per Chartability), never optimise | readability note |
| Scroll steps | each step reachable by Tab or Next button; works with JS-off linear fallback | Chartability |

## B. LLM-judged (give the judge the rendered DOM text, the alt/description and the figure spec, not only a screenshot)
1. **Description order:** type and gist first, then frame, facts, pattern, then data, with the claim separate
   ([describing figures](describing-explanatory-figures.md)).
2. **Description honesty:** every number in the description matches the data table or spec (compare programmatically where
   possible); no evaluative adverbs ("only", "very large"); no colour-only references; data referred to, not visuals.
3. **No duplication:** alt text does not repeat the adjacent caption or paragraph.
4. **Takeaway title:** chart titles state the finding or are paired with a label; purpose and "how to read this" stated (Chartability).
5. **Terms and metaphors:** every coined term defined at first use; every metaphor explained adjacent; same word for the same
   thing ([cognitive accessibility](cognitive-accessibility.md)).
6. **One idea per sentence / unit;** paragraph length; lists used for 3+ parallel items.
7. **Step descriptions** in scrollytelling state what changed.
8. **Static twin:** each animated step is understandable from before/after stills ([motion](motion-and-transition-design.md)).
9. **Easy-read only:** figurative language, percentages, questions in text, cross-references (Leichte W12, Z3, T3, T4).
Known limit: judge models correlate only moderately with humans in the [loop page](render-look-fix-loops.md); and
ISO 24495-1 and Leichte Sprache require reader testing, which no judge replaces. Chartability also warns it cannot be
"passed 100%": report failures and risks, not a score.

## Repair hints
Contrast: nudge lightness, not hue. Missing description: regenerate from the spec, do not paraphrase the caption. Motion:
replace transitions with cuts or cross-fades. Colour-only: add direct labels first (also better explanation design).
