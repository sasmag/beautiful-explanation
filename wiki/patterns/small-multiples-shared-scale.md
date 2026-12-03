---
title: Small multiples with shared scale
type: pattern
tags: [visual-form, comparison, small-multiples, data, static]
sources: [raw/information-design/uw-visualization-curriculum-marks-encoding.md, raw/information-design/tufte-principles-secondary.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/holtz-from-data-to-viz.md, raw/information-design/draco-soft-constraints.md, raw/tooling/observable-plot-docs.md, raw/tooling/vega-lite-docs.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md]
updated: 2026-12-03
---
# Small multiples with shared scale

Merges "Small multiples with shared scales" and "Word-sized graphic in the sentence or table row".

## Intent
Repeat one small panel per case, time step or condition on identical axes in a meaningful order, so the
reader learns to read one panel and then only looks for what differs; optionally repeat all series in grey
in each panel to restore cross-panel comparison.

## When to use / when not
- Use when x and y are taken and one more categorical dimension matters (facet before adding colour, size or
  shape); when overlays would tangle (more than about five series); as the static replacement for
  animation (panels as frames); for the upper rungs of [slider becomes axis](slider-becomes-axis.md); for
  [contrasting cases](contrasting-cases.md).
- Not when the reader must compare exact values across panels: put them on one common axis instead (sorted
  bars or dots).

## How it works
1. Same mark, same scales, same size in every panel (free scales only with an explicit warning).
2. Order panels meaningfully (by value, time or the variable of interest), not alphabetically.
3. Label each panel directly; headline states the pattern across panels.
4. Optional: all series in grey in every panel, the panel's own series in the accent colour.
5. Word-sized variant: a tiny frameless chart next to the number it qualifies, in a sentence or table row,
   so label, value and trend form one graphic.

## Exemplars
- Wilke shows a grid with one panel per year over about a century
  ([raw note](../../raw/information-design/wilke-2019-fundamentals-of-data-visualization.md)).
- Victor's third rung uses small multiples when the overlay becomes unreadable
  (https://worrydream.com/LadderOfAbstraction/).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Pudding Pockets shows two sets of four panels (women's and men's, skinny and straight),
  each 200x250 px in a 900 px row, with buttons to highlight the average, biggest or smallest outline
  ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)). Red Blob A* pairs and triples half-width canvases with title labels
  ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md)). Momentum uses small multiples of 122 and 170 px
  ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md)). On a phone the Pockets grid drops to two columns.

## Evidence
- Design canon and perception ranking: cross-panel comparison is position on identical non-aligned scales,
  one step below a shared axis ([small multiples](../concepts/small-multiples.md),
  [graphical perception ranking](../concepts/graphical-perception-ranking.md)); [Draco](../entities/draco.md) encodes a soft
  constraint against facets for summary tasks.
- Identical scales across panels as an integrity rule ([graphical integrity and proportional ink](../concepts/graphical-integrity-and-proportional-ink.md)).
- Static stills can match animation for many purposes ([animation versus static graphics](../concepts/animation-versus-static-graphics.md)).
- Tufte's sparklines are known here only secondarily; rules unverified
  ([strand: information design](../syntheses/strand-information-design.md)).

## Generating it from text
In a channel-mapping spec ([Vega-Lite](../entities/vega-lite.md), [Observable Plot](../entities/observable-plot.md)) small multiples are a facet channel: emit the facet
field and a sort order, fix the scales, and let the renderer lay out the grid. For non-data panels (states of
a process, cases), emit a panel list sharing one base scene.

## Fits
Static: native. Slides: the grid as a single slide, or panels built up one by one. Interactive: hover in one
panel highlights the same item in all.

## Related patterns
[Contrasting cases](contrasting-cases.md) · [Key-frame panels](key-frame-panels.md) ·
[Accent on grey](accent-on-grey.md) · [Form from the question](form-from-the-question.md)
