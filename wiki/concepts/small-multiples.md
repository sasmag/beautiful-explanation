---
title: Small multiples
type: concept
tags: [information-design, tufte, comparison, faceting, layout, static, slides]
sources: [raw/information-design/tufte-principles-secondary.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/uw-visualization-curriculum-marks-encoding.md, raw/information-design/holtz-from-data-to-viz.md, raw/information-design/draco-soft-constraints.md, raw/information-design/cleveland-mcgill-1984-and-heer-bostock-2010.md]
updated: 2026-12-02
---
# Small multiples

The same small graphic repeated in a grid, one panel per category, time step or condition, with identical
design and scales. The reader learns to read one panel and then only has to look for what differs. The
term is [Tufte](../entities/edward-tufte.md)'s; statistics calls it a trellis plot, [Vega-Lite](../entities/vega-lite.md) and ggplot2
call it faceting ([UW note](../../raw/information-design/uw-visualization-curriculum-marks-encoding.md)).
Tufte ties it to the question behind all quantitative reasoning, "Compared to what?" (quote via a
secondary source, [note](../../raw/information-design/tufte-principles-secondary.md)).

## When to use

- **x and y are taken and one more categorical dimension matters.** Facet before adding colour, size or
  shape: "Spatial position is one of the most powerful and flexible channels" (UW).
- **Overlay would tangle.** A line chart with more than about five series is a "spaghetti plot"
  ([From Data to Viz](../entities/from-data-to-viz.md)). Split into one panel per series.
- **You were about to add a second axis, a stack, or a second line.** The secondary Tufte distillation
  suggests asking each time whether two small charts side by side would be clearer.
- **A process or state at several moments.** The static replacement for animation: panels as frames, read
  left to right (assumption; consistent with this wiki's
  [animation versus static graphics](animation-versus-static-graphics.md)).
- **Very large numbers of subsets.** Wilke shows a grid with one panel per year over about a century;
  each panel is tiny but the pattern across panels is the message
  ([note](../../raw/information-design/wilke-2019-fundamentals-of-data-visualization.md)).

## When not

- The reader must compare **exact values across panels**. Cross-panel comparison is "position on
  identical non-aligned scales", one step below a shared axis in the
  [graphical perception ranking](graphical-perception-ranking.md). [Draco](../entities/draco.md)'s version: "Prefer not to use row
  and column for summary tasks as it makes it difficult to compare"
  ([note](../../raw/information-design/draco-soft-constraints.md)). Overlay the two or three series that
  must be compared instead.
- So many panels that the grid needs horizontal scrolling (Draco penalises this heavily).
- Each panel would hold one number. Then it is a table or a bar chart.

## Rules for building them

1. **Same axis ranges in every panel.** "The human mind expects this to be the case" (Wilke). If scales
   must differ, say so in the caption. Independent scales silently turn a comparison of sizes into a
   comparison of shapes.
2. **Order panels by a principle** the reader can guess: time, magnitude of the thing shown, a natural
   order of the categories. "Always arrange the panels in a small multiples plot in a meaningful and
   logical order" (Wilke). Alphabetical is rarely it.
3. **Give panels a frame or background and bars a baseline.** Wilke's counter-example of an
   over-minimal grid: unframed facets where one cannot see which bar belongs to which panel.
4. **Orientation follows the comparison.** Panels in a row share the y axis, so heights compare; panels in
   a column share the x axis, so horizontal positions (timing) compare. From Data to Viz lists "faceting:
   horizontal or vertical?" as a choice with consequences; the rule as phrased here is our reading
   (assumption).
5. **Label once.** Shared axis titles on the outer edge; panel title = the category name; no legend.
6. **Small multiples are not compound figures.** Different chart types arranged together to make one
   point are a compound figure and need panel letters and a consistent visual language (Wilke).

## The hybrid that fixes the main weakness

From Data to Viz's third option for spaghetti plots: in each panel draw **all** series in light grey and
the panel's own series in colour. Every panel keeps the common context, so cross-panel comparison is
restored without the tangle. This also is a direct use of
[layering and separation](layering-and-separation.md).

## Generating it from text

Trigger: the passage describes the same kind of thing for several cases ("in each region", "for every
algorithm", "before, during, after"). Extract the repeated structure once as a panel template, the cases
as the facet variable, and the principle for ordering them. Fits static output and slides well (a slide
can also step through panels and end on the full grid; assumption); in interactive HTML the grid can
double as navigation: click a panel to enlarge
([visual information-seeking mantra](visual-information-seeking-mantra.md)).

## Related

- [Visual encoding channels](visual-encoding-channels.md), [Linked representations](linked-representations.md)
- [Progressive construction](progressive-construction.md)
