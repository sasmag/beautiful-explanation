---
title: Graphical perception ranking (Cleveland and McGill)
type: concept
tags: [information-design, perception, evidence, encoding, charts]
sources: [raw/information-design/cleveland-mcgill-1984-and-heer-bostock-2010.md, raw/information-design/bertin-1967-and-mackinlay-1986-secondary.md, raw/information-design/li-friends-dont-let-friends.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/holtz-from-data-to-viz.md]
updated: 2026-12-02
---
# Graphical perception ranking

People decode some visual encodings of quantity more accurately than others. William Cleveland and Robert
McGill (1984) named the "elementary perceptual tasks" a reader performs on a graph and ordered them by
accuracy, using experiments in which subjects estimated what percentage one marked value was of another.
The papers were not readable from this session; the content here rests on summaries
([note](../../raw/information-design/cleveland-mcgill-1984-and-heer-bostock-2010.md)).

## The ordering (most to least accurate, as reported)

1. Position along a common scale (dots or bar tops against one axis)
2. Position on identical but non-aligned scales (the same axis repeated in separate panels)
3. Length, direction, angle
4. Area
5. Volume, curvature
6. Shading, colour saturation

Heer and Bostock (2010) repeated the experiments with crowdsourced participants and report that the
ranking largely held; they added area judgments for rectangles and circles (treemaps, bubble charts).

## What follows from it

| If the reader must compare... | Prefer | Avoid | Why |
|---|---|---|---|
| several amounts | bars or dots on one axis, sorted | pie, donut, bubbles | position on a common scale beats angle and area |
| parts across two or more wholes | stacked bars side by side, or grouped bars | several pies | lengths side by side beat angles in separate circles ([Li](../../raw/information-design/li-friends-dont-let-friends.md)) |
| the same measure across groups | panels sharing one axis ([small multiples](small-multiples.md)) | panels with independent axes | rank 2 only works if the scales are identical |
| a third quantity on a scatterplot | accept a rough reading (size or colour) | expecting exact reading from bubble size | area and saturation sit at the bottom |
| values in a stacked chart | put the series that matters on the baseline | reading a middle band | only the bottom series is on a common scale (inference from the ranking; assumption) |

Cleveland and McGill's own proposals were dot charts, grouped dot charts and framed-rectangle charts as
replacements for pies and similar forms (per summary).

## Position versus length: the zero-baseline rule

A dot encodes a value by position only; a bar encodes it by position of its end **and** by its length.
So a bar's axis must start at zero or the two readings contradict each other, while a dot or line chart
may use a truncated axis. Li's example: a non-zero-based bar chart made one bar look about 3 times
another when the real ratio was about 1.6. See
[graphical integrity and proportional ink](graphical-integrity-and-proportional-ink.md).

## Limits and disagreements

- **It ranks one task.** The experiments measure precise ratio estimation between two marked values.
  An explanation often needs something else: seeing that a part is about a quarter, seeing a trend,
  remembering the picture. Wilke keeps the pie for exactly one job: emphasising simple fractions such as
  1/2, 1/3, 1/4, and for very small datasets
  ([note](../../raw/information-design/wilke-2019-fundamentals-of-data-visualization.md)).
- **Averages hide people.** A reanalysis ("The Risks of Ranking", arXiv 2212.10533) argues the average
  ranking does not hold for every individual; other reported work finds it does not predict discrimination
  tasks (unverified beyond search summaries).
- **Differences between neighbouring ranks are often small** (course summary), so the ranking should
  break ties, not override a form that matches the message.
- [From Data to Viz](../entities/from-data-to-viz.md) states the pie objection flatly ("The human eye is
  bad at reading angles"); Wilke and, by report, Few's opponents in the chartjunk debate are more
  permissive. The disagreement is about which task the reader has, not about the data.

## Generating it from text

Before choosing a form, write down the judgment the reader must make ("A is bigger than B", "A is about
twice B", "A is a third of the whole", "A rises then falls"). If it is a magnitude comparison, the two
things compared must end up on one aligned scale. If it is a simple fraction of one whole, a single pie or
a waffle grid is acceptable. Never ask for a comparison between two angles or two areas in different
places.

## Related

- [Visual encoding channels](visual-encoding-channels.md),
  [Visual form decision rules](visual-form-decision-rules.md),
  [Chart choice by relationship](chart-choice-by-relationship.md)
