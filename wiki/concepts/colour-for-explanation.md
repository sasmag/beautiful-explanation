---
title: Colour for explanation (palettes, accessibility, contrast)
type: concept
tags: [colour, accessibility, palette, contrast, aesthetics]
sources: [raw/aesthetics/okabe-ito-palette.md, raw/aesthetics/wilke-color-in-dataviz.md, raw/aesthetics/wcag-contrast-minimum.md, raw/aesthetics/3b1b-manim-palette-and-site.md, raw/aesthetics/ciechanowski-site-css.md, raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/accessible-and-inclusive-explanations/jung-2021-visualization-alt-text.md]
updated: 2026-12-02
---
# Colour for explanation

**Principle.** In an explanation colour is a *signal channel with a small budget*, not decoration. Spend it on (1) grouping, (2) identity of a recurring thing ([semantic colour binding](semantic-colour-binding.md)), (3) highlighting; keep everything else neutral. Wilke names the same three jobs: distinguish groups, represent values, highlight ([raw](../../raw/aesthetics/wilke-color-in-dataviz.md)).

## Rules
1. **Neutral ground, few hues.** Ciechanowski uses `#F8F8F8` ground and `#444` text with about 7 muted hues; 3Blue1Brown video uses `#333333` ground with pastel-ish hues. Both avoid pure white/black extremes and pure primaries.
2. **Budget: 3-5 categories** for qualitative colour; beyond ~8 switch to direct labels (Wilke).
3. **Muted fills, strong accents.** Avoid large areas of saturated colour; reserve saturation for the 1-3 elements being highlighted, grey the rest (Wilke's accent scales).
4. **Safe categorical set.** Okabe-Ito: black #000000, orange #E69F00, sky blue #56B4E9, bluish green #009E73, yellow #F0E442, blue #0072B2, vermillion #D55E00, reddish purple #CC79A7 ([entity](../entities/okabe-ito-palette.md)). Ciechanowski's hues (red #E75B55, blue #4590ce, green #6d9c37...) are *not* CVD-safe on hue alone; he relies on position and labels (assumption).
5. **Never hue alone.** Add shape, position, direct labels or lightness difference (Wilke ch. 20: swapping two colours and adding point shapes made a figure legible in greyscale). Red-green and blue-green pairs fail for common CVD (Wilke: about 8% of males and 0.5% of females have some colour-vision deficiency; Wong 2011: as many as 8% of men and 0.5% of women of Northern European ancestry have common red-green colour blindness).
6. **Sequential scales** go dark-to-light and survive CVD; avoid rainbow for magnitude.
7. **Shade ladders.** 3b1b defines five shades A-E per hue (BLUE_A #C7E9F1 ... BLUE_E #1C758A, from default_config.yml) so a hue can appear as fill (light), stroke (mid) and text (dark) without introducing a new hue ([raw](../../raw/aesthetics/3b1b-manim-palette-and-site.md)).
8. **Legend order** equals visual order of the data; prefer direct labels over legends.

## Contrast gate (WCAG 2.2)
Text at least 4.5:1 against its ground; large text (18 pt or 14 pt bold) at least 3:1; unrounded ([raw](../../raw/aesthetics/wcag-contrast-minimum.md)). Non-text marks (chart lines, icon strokes): 3:1 under SC 1.4.11 (cited on that page, criterion not read). Computed in the fact-check pass with the WCAG formula: the 3b1b mid shades on `#333333` give BLUE_C 6.2:1, GREEN_C 5.9, YELLOW_D 8.6, GOLD_C 6.5, TEAL_C 6.7, RED_C 4.2, PURPLE_C 3.2, MAROON_C 3.2 (so all pass 3:1 for marks, but RED_C, PURPLE_C and MAROON_C fail 4.5:1 as small text); on white the same shades give 1.5-4.0:1, i.e. most fail even 3:1. Okabe-Ito on `#F8F8F8`: blue 4.9, vermillion 3.6, bluish green 3.2 pass 3:1; orange 2.1, sky blue 2.2, reddish purple 2.9, yellow 1.25 fail. A generator should compute luminance ratios and nudge lightness rather than eyeball.

## Dark mode
[Tufte CSS](../entities/tufte-css.md) ships a `prefers-color-scheme: dark` variant: bg `#151515`, text `#ddd` instead of `#fffff8`/`#111` ([raw](../../raw/aesthetics/tufte-css-source.md)). Practical rule (assumption, consistent with 3b1b practice): keep hue identity, move lightness; use the lighter shades of the ladder for strokes on dark and the darker shades on light.

## Generating it from text
Extract the *entities that recur* in the text (the quantities, parts, actors), assign each one hue from the safe set, and reuse it in prose highlights, figure marks, equations and slider thumbs. Cap at 5; the rest are grey. See [explanation design tokens](explanation-design-tokens.md).

## Accessibility cross-links (accessibility strand)
- Chartability's critical contrast test uses the same thresholds as the gate above (marks and large text above 3:1, regular text above 4.5:1) and reports
  failing it in 88% of its own audits; it also requires texture, shape or dash patterns where colour is the only cue and 1 px
  separation between touching marks ([Chartability](../entities/chartability.md)).
- Colour in text descriptions: DIAGRAM/Poet says arbitrary colours need not be named; several blind readers in Jung et al.
  wanted them named, briefly. Name colours only where they carry meaning, and then name the *thing* the colour stands for
  ([describing explanatory figures](../concepts/describing-explanatory-figures.md)). Leichte Sprache layout: dark text on light matte ground, no images behind text.
- The semantic-binding rule has a linguistic twin for easy-read text: one word for one thing ([plain language](plain-language-and-easy-read.md)).
