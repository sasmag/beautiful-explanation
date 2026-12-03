---
title: Visual encoding channels (marks, channels and what each can express)
type: concept
tags: [information-design, encoding, bertin, channels, data-types, decision-rule]
sources: [raw/information-design/bertin-1967-and-mackinlay-1986-secondary.md, raw/information-design/uw-visualization-curriculum-marks-encoding.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/draco-soft-constraints.md, raw/information-design/munzner-nested-model-and-vad.md]
updated: 2026-12-02
---
# Visual encoding channels

Every chart, and most diagrams, can be described as **marks** (points, lines, bars, areas, text) whose
visual attributes, the **channels**, carry data: position, length, size, lightness, hue, shape,
orientation, texture. Choosing a visual form is choosing which piece of content goes on which channel.
The idea starts with [Jacques Bertin](../entities/jacques-bertin.md)'s "visual variables" (1967) and is
the grammar underneath ggplot2 ("aesthetics", Wilke) and [Vega-Lite](../entities/vega-lite.md) ("encoding channels", UW curriculum)
([Bertin note](../../raw/information-design/bertin-1967-and-mackinlay-1986-secondary.md),
[Wilke note](../../raw/information-design/wilke-2019-fundamentals-of-data-visualization.md),
[UW note](../../raw/information-design/uw-visualization-curriculum-marks-encoding.md)).

## The rule: a channel must be able to express the comparison the content needs

The UW curriculum states the chain most cleanly. Ask what comparison the content supports, then use only
channels in which that comparison is visible:

| Kind of content | Comparison it supports | Channels that show it | Channels that mislead |
|---|---|---|---|
| Nominal (names, categories) | same / different | position (grouping), hue, shape | size, lightness: they suggest an order or magnitude that is not there |
| Ordinal (ranked categories) | before / after | position, size, lightness | hue: "not perceptually ordered"; shape |
| Quantitative, interval | how far apart | position, size, lightness | hue, shape |
| Quantitative, ratio (real zero) | how many times | position or length **from a zero baseline**, area | anything without a visible zero |
| Temporal | when, how long | position, by convention on x | - |

Two named principles formalise this (Mackinlay 1986; restated by Munzner; both read only through secondary
summaries, see the notes):

- **Expressiveness**: the form should show all of the relationships in the content and nothing that is
  not in it. A size difference on unordered categories violates it.
- **Effectiveness**: among the forms that pass, give the most important piece of content the channel
  people read most accurately. For quantities that order is the
  [graphical perception ranking](graphical-perception-ranking.md): aligned position first, then length,
  angle, area, and colour last.

Wilke's version of the split: position, size, colour and line width can carry continuous data; shape and
line type "can usually only represent discrete data".

## Bertin's four questions per channel

Bertin asked of each variable whether it is *selective* (can I isolate one category at a glance),
*associative* (can I still see a group across variation in this variable), *ordered*, *quantitative*.
The usable core, on which the secondary tables agree: position does everything; size and lightness order
(size also quantifies) but they change how visible a mark is; shape only names, and is poor for isolating
a group at a glance; hue names and isolates but does not order. The tables found disagree on texture and
orientation, and the original table was not consulted
([note](../../raw/information-design/bertin-1967-and-mackinlay-1986-secondary.md)).

## A machine-readable version of the preference order

[Draco](../entities/draco.md)'s default weights rank channel choices per data type; lower penalty is
better ([note](../../raw/information-design/draco-soft-constraints.md); cost reading is an assumption):

- continuous field: x 0, y 0, size 1, colour 10, text 20
- ordered field: y 0, x 1, colour 8, size 10, row/column facet 10, text 32
- nominal field: y 0, x 3, row facet 7, colour 10, column facet 10, shape 11, text 12

Plus: use positional channels before any non-positional one; avoid more than one non-positional channel;
keep the number of encodings low; do not put a high-cardinality nominal field on colour or shape.

## Practical consequences

- **Position is the scarce resource.** Decide first what goes on x and y; that is the comparison the reader
  will make most accurately. When both are taken and another categorical dimension matters, repeat the
  plot per category ([small multiples](small-multiples.md)) before reaching for a third channel.
- **Colour has two jobs that must not be mixed**: hue for naming, lightness for ordering. A rainbow for
  a quantity breaks this; so does a diverging scale on one-directional data
  ([Li note](../../raw/information-design/li-friends-dont-let-friends.md)).
- **Colour needs area.** If the main variable sits on colour, the coloured marks must be large (heatmap
  cells, not thin lines) (Wilke, citing Stone et al. 2014).
- **Redundant encoding** (the same content on two channels, e.g. hue and shape, or hue and a direct
  label) costs nothing in expressiveness and protects against colour-vision deficiency and greyscale
  (Wilke; UW).
- **Size on point marks means area**, so radius scales with the square root; scaling radius linearly
  overstates differences (UW; [From Data to Viz](../entities/from-data-to-viz.md) caveat "radius or
  area").

## Beyond charts (assumption)

The same test applies to explanatory diagrams. If boxes in an architecture diagram differ in size, readers
will read importance; if arrows differ in colour, readers will look for categories. Any visible variation
that maps to nothing in the content is a false statement in Bertin's sense. This extension to diagrams is
ours, not from the sources.

## Generating it from text

1. List the entities and attributes the passage talks about; type each as nominal, ordinal, quantitative
   (interval or ratio) or temporal.
2. Identify the one comparison the sentence makes; put its two sides on position.
3. Assign remaining attributes down the preference order; stop at one non-positional channel if possible.
4. Check expressiveness in reverse: for every visible variation in the draft, name the content it encodes.
   Delete or neutralise the rest.

## Related

- [Graphical perception ranking](graphical-perception-ranking.md),
  [Visual form decision rules](visual-form-decision-rules.md),
  [Chart choice by relationship](chart-choice-by-relationship.md)
- [Preattentive pop-out and Gestalt grouping](preattentive-pop-out-and-gestalt-grouping.md)
- [Design knowledge as constraints](design-knowledge-as-constraints.md)
