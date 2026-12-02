---
title: Layering and separation (visual hierarchy inside a graphic)
type: concept
tags: [information-design, tufte, visual-hierarchy, emphasis, grey, labelling, static, slides]
sources: [raw/information-design/tufte-principles-secondary.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/holtz-from-data-to-viz.md, raw/information-design/preattentive-and-gestalt-secondary.md, raw/information-design/tufte-css.md]
updated: 2026-12-02
---
# Layering and separation

A graphic holds several kinds of things at once: the data, the labels, the scaffolding (axes, grid,
frames), and often context data that is there only for comparison. Layering and separation means giving
each kind its own visual weight so that they read as distinct layers, with the most important on top.
The principle is from [Tufte](../entities/edward-tufte.md)'s "Envisioning Information"; this page relies
on a secondary distillation of it
([note](../../raw/information-design/tufte-principles-secondary.md)) and on worked examples in other
sources.

## The layer stack

From front to back (ordering as given in the secondary distillation):

1. **Focus data**: the one to three marks the sentence is about. Saturated colour or black, full weight.
2. **Labels and annotations** attached to the focus data.
3. **Context data**: everything else that makes the focus interpretable. Grey, thinner, behind.
4. **Scaffolding**: axes, ticks, gridlines, panel frames. Faintest; thin grey, never black.

Two companion rules attributed to Tufte in the same source:

- **Smallest effective difference**: "Make all visual distinctions as subtle as possible, but still clear
  and effective" (quoted via the secondary source). Layers 3 and 4 should be just visible; strong
  contrast is reserved for layer 1.
- **1 + 1 = 3**: two elements placed together create a third, unintended one (the white stripe between
  two heavy lines, the shimmer of a dense grid). If that happens one of them is too heavy (attribution of
  the phrase is via the secondary source; unverified).

## Why it works

- A mark that differs from everything around it in one basic feature is found without searching
  ([preattentive pop-out](preattentive-pop-out-and-gestalt-grouping.md)). Greying the context makes
  colour that single feature. Colouring everything removes the effect.
- It is the graphic-internal form of what multimedia research calls signalling
  ([signaling and contiguity](signaling-and-contiguity.md)).

## Worked forms

- **Highlight one, keep the rest.** From Data to Viz on a 60-line chart of baby names: colour one name,
  leave the others grey; "Leaving the other lines is important since it allows you to compare Amanda to
  all other names" ([note](../../raw/information-design/holtz-from-data-to-viz.md)). The FT vocabulary
  says the same for rankings (see [chart choice by relationship](chart-choice-by-relationship.md)).
- **Grey context in every panel** of [small multiples](small-multiples.md).
- **Direct labels instead of a legend.** A legend makes the reader carry a colour from one place to
  another; a label next to the mark removes the trip. Where a legend is unavoidable, order its entries to
  match the visual order of the data (Wilke,
  [note](../../raw/information-design/wilke-2019-fundamentals-of-data-visualization.md)). For clouds of
  points, label the group (e.g. an ellipse with a name) not the points.
- **Background that recedes but anchors.** Wilke's two failure cases bracket the target: a dense dark
  grid that competes with the points, and scaffolding so faint that "the data points seem to float in
  space". Aim between.
- **On the page**, the same idea separates main text from side material: Tufte CSS uses greyscale text
  and "reserving color for specific, careful use in figures"
  ([note](../../raw/information-design/tufte-css.md); see
  [text-figure integration](text-figure-integration.md)).

## Layers as a sequence

Layers can be revealed one at a time: scaffolding and context first, then the focus series, then the
annotation. That turns one static figure into a short build for slides or a scroll-driven page
([progressive construction](progressive-construction.md), [scrollytelling](scrollytelling.md)). Wilke
gives the presentation rule: "Never jump straight to a highly complex figure; first show an easily
digestible subset." The mapping of Tufte's layers onto build steps is ours (assumption).

## Generating it from text

1. From the sentence, extract the **focus** (what is named) and the **comparison set** (what it is
   implicitly measured against: "the others", "the average", "last year").
2. Assign the focus one accent colour; draw the comparison set in a single grey.
3. Write labels at the marks; drop the legend if every focus mark has a label.
4. Set scaffolding to the lightest value that still lets the reader find a value on the axis.
5. Squint test (assumption; common design practice, no source here): blurred, only layer 1 should remain
   distinguishable.

## Related

- [Data-ink and chartjunk](data-ink-and-chartjunk.md): what to remove; this page: how to rank what stays
- [Annotation layer](annotation-layer.md)
