---
title: "Data Visualization Curriculum: Data Types, Graphical Marks, and Visual Encoding Channels; Multi-View Composition"
author: Jeffrey Heer, Dominik Moritz, Jake VanderPlas, Brock Craft (UW Interactive Data Lab)
year: undated notebooks (repository active since 2019; year not verified)
url: https://github.com/uwdata/visualization-curriculum
type: docs
accessed: 2026-12-02
fetched: partial
---
Access note: the prose cells of `altair_marks_encoding.ipynb` were read in full; the first third of
`altair_view_composition.ipynb` was read (layer and dual-axis sections). Charts were not rendered. Author
list is from the repository README ("Developed at the University of Washington by ...").

## Summary
Teaching notebooks that build statistical graphics in Altair/Vega-Lite from three ingredients: data types,
graphical marks, encoding channels. The text states which comparisons each data type supports and which
channels can carry them, then tours marks, and in a second notebook the operators for combining views.

## Key points
- Vocabulary: a visualization is a collection of **marks** (bars, lines, points); mark attributes such as
  position, shape, size, colour are **channels** that encode data values.
- **Data types and the comparison each supports**: nominal supports equality (A = B); ordinal supports
  rank order (A < B); quantitative interval supports differences (A - B); quantitative ratio (meaningful
  zero) supports proportions (A / B); temporal is a special case of quantitative with calendar semantics.
- **Channel suitability stated in the text**: nominal -> position, colour hue, shape; size on nominal data
  may suggest a rank or magnitude that does not exist. Ordinal -> position, size, colour value
  (brightness); hue is "not perceptually ordered" and less appropriate. Quantitative -> position, size,
  colour value. Shape "should only be used with nominal data". Colour defaults to a multi-hue qualitative
  scheme for nominal and to perceptually ordered gradients for ordinal and quantitative fields.
- A zero baseline "is essential for proportional comparisons of ratio values, but can be safely omitted
  for interval comparisons".
- Linear quantitative axes include zero by default "to ensure a proper baseline for comparing ratio-valued
  data"; zero can be dropped when it is meaningless or when interval comparisons are the point.
- Size on point marks maps to **area**, so the diameter follows the square root of the value.
- **Redundant encoding**: the same field on two channels (colour and shape) gives one combined legend.
- **Tooltips** as a channel for identity: the chart stays uncluttered and names appear on hover; draw
  smaller marks last (`order`) so they stay reachable.
- **Row/column facets (trellis plot)** when x and y are already taken: "Spatial position is one of the
  most powerful and flexible channels".
- Marks tour: point, circle, square, tick (strip plot), bar (zero-baseline or ranged with x/x2), line
  (slope shows rate of change; slope graphs for two time points; monotone interpolation avoids false
  extrema), area (stack zero / center = streamgraph / normalize).
- **View composition algebra**: layer, facet, concatenate, repeat. The notebook opens with the rule that
  loading ever more channels into one chart makes it cluttered and that composing several charts is the
  alternative.
- History pointers given at the end: Bertin's Semiologie Graphique (1967) started the systematic study of
  marks, encodings and data types; the same framework drives automated design tools from Mackinlay's APT
  (1986) to Voyager and Draco; nominal/ordinal/interval/ratio go back to S. S. Stevens.

## Short quotes (optional, each < 40 words)
- "using a size channel to encode nominal data might mislead us, suggesting rank-order or magnitude
  differences among values that do not exist!"
- "as the number of encoding channels increases, a chart can rapidly become cluttered and difficult to
  read."

## Why it matters for this wiki
It is the grammar a text-to-visual generator most plausibly targets (Vega-Lite): data type + mark +
channel + composition operator. The type-to-comparison-to-channel chain is a compact decision rule.
