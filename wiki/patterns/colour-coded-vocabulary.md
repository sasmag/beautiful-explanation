---
title: Colour-coded vocabulary
type: pattern
tags: [visual-form, aesthetics, colour, linking, dual-coding, all-formats]
sources: [raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/3b1b-manim-palette-and-site.md, raw/aesthetics/okabe-ito-palette.md, raw/aesthetics/wilke-color-in-dataviz.md, raw/aesthetics/wcag-contrast-minimum.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/data-storytelling/zhi-2019-linking-and-layout.md, raw/learning-science/clark-paivio-1991-dual-coding.md]
updated: 2026-12-02
---
# Colour-coded vocabulary

Merges "Colour-coded vocabulary", "Semantic colour binding", "Text-mark linking", "Referent image per
term", "Shade ladder per hue", "Redundant coding" and "Contrast gate".

## Intent
Give each recurring entity one colour (and one consistent picture) and use it for the word in the prose,
the symbol in the formula, the shape in the figure and the control that changes it, fixed for the whole
piece, so prose and picture read as one object.

## When to use / when not
- Use when three or more entities recur across text, formulas and figures.
- At most 4-5 bound hues per page; everything else grey. One-off items get no colour.
- Never encode identity by hue alone; add a label, shape or position.
- Do not reuse a bound hue for emphasis, links or decoration.

## How it works
1. Entity table: entity -> hue token, shape or icon, where it appears (prose, formula, figure, code,
   control).
2. Define the binding at first appearance: coloured word next to coloured mark, never only in a legend.
3. Shade ladder per hue (light fill, mid stroke, dark text) so one hue serves all roles on light and dark
   grounds.
4. Choose a CVD-safe base (Okabe-Ito) and check contrast: 4.5:1 for text, 3:1 for large text and marks;
   adjust lightness, add dark outlines for yellow and orange on light grounds.
5. Optional interaction: selecting a word highlights its mark and vice versa ([linked dual view](linked-dual-view.md)).
6. Each key term gets one consistent picture or diagram convention; a figure that answers no question the
   text cannot is decoration and is cut.

## Exemplars
- Ciechanowski's Mechanical Watch: inline colour classes in prose matched to slider colours per action
  (https://ciechanow.ski/mechanical-watch/).
- The Illustrated Transformer colours words like their boxes (https://jalammar.github.io/illustrated-transformer/).
- 3Blue1Brown's named colour constants with A-E shade ladders
  (https://github.com/3b1b/manim/blob/master/manimlib/default_config.yml).

## Evidence
- Signaling and dual coding support the direction; no study isolates colour-matching itself
  ([semantic colour binding](../concepts/semantic-colour-binding.md), [signaling and contiguity](../concepts/signaling-and-contiguity.md),
  [dual coding theory](../concepts/dual-coding-theory.md)).
- Zhi et al.: explicit text-chart linking raised engagement and, in a slide layout, recall (abstract-level)
  ([annotation layer](../concepts/annotation-layer.md)).
- Shared colour is the cheapest kind of link ([linked representations](../concepts/linked-representations.md)).
- Palette and contrast numbers: [colour for explanation](../concepts/colour-for-explanation.md),
  [Okabe-Ito palette](../entities/okabe-ito-palette.md), [explanation design tokens](../concepts/explanation-design-tokens.md)
  (computed contrasts for each Okabe-Ito hue on #F8F8F8).
- Tension: Ciechanowski's red/green/blue inline hues are unsafe for CVD on hue alone
  ([strand: aesthetics](../syntheses/strand-aesthetics.md)).

## Generating it from text
Mechanical once the entity table exists: list recurring terms, assign hue tokens (`--c-force`), wrap mentions
in spans with the token class, render figures from the same tokens. Lint: every figure colour appears in the
text and vice versa; no more than five bound hues; contrast passes; each coloured mark also has a label or
shape.

## Fits
All; slides and static benefit most because colour is their only linking channel.

## Related patterns
[Accent on grey](accent-on-grey.md) · [Linked dual view](linked-dual-view.md) ·
[Page system from tokens](page-system-from-tokens.md) · [Concreteness fade](concreteness-fade.md)
