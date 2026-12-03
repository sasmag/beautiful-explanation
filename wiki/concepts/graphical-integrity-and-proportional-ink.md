---
title: Graphical integrity and proportional ink
type: concept
tags: [information-design, honesty, baseline, lie-factor, misleading-charts, checklist]
sources: [raw/information-design/tufte-principles-secondary.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/li-friends-dont-let-friends.md, raw/information-design/cairo-how-charts-lie-secondary.md, raw/information-design/holtz-from-data-to-viz.md, raw/information-design/uw-visualization-curriculum-marks-encoding.md, raw/information-design/draco-soft-constraints.md]
updated: 2026-12-02
---
# Graphical integrity and proportional ink

A graphic is honest when what the eye measures matches what the numbers say. Three formulations of the
same requirement, plus a wider list of ways a correct drawing can still mislead.

## Three formulations

- **Lie factor** ([Tufte](../entities/edward-tufte.md)): size of the effect shown in the graphic divided
  by size of the effect in the data; it should be close to 1. (Definition via a secondary source, which
  also gives 0.95-1.05 as the acceptable band; unverified,
  [note](../../raw/information-design/tufte-principles-secondary.md).)
- **Principle of proportional ink** (Bergstrom and West, as stated by Wilke): "The sizes of shaded areas
  in a visualization need to be proportional to the data values they represent"
  ([note](../../raw/information-design/wilke-2019-fundamentals-of-data-visualization.md)).
- **Position versus length** (Li): a dot or line shows a value by where it is; a bar shows it by how long
  it is. Whatever has visible extent must have honest extent
  ([note](../../raw/information-design/li-friends-dont-let-friends.md)).

## Rules that follow

| Form | Rule | Source |
|---|---|---|
| Bars, filled areas | axis starts at zero; no broken axis | Wilke; Li (non-zero bars showed about 3x for a true 1.6x) |
| Dots, lines, boxplots | axis may be truncated or broken; position still reads correctly | Li; UW curriculum: zero baseline "essential for proportional comparisons of ratio values" but can be omitted for interval comparisons |
| Truncated line chart | make the truncation visible (label the baseline) | secondary Tufte distillation (unverified) |
| Circles, bubbles, icons | scale **area**, not radius or height, to the value | UW curriculum; [From Data to Viz](../entities/from-data-to-viz.md) caveat |
| Any chart | no 3D on 2D data: projection distorts sizes and the eye only partly corrects | Wilke ("Don't go 3D"); From Data to Viz |
| Dual axes | avoid: the two scales can be slid to manufacture any apparent relation | From Data to Viz; reported for Cairo |
| Radial bar charts | avoid or use a large inner radius: outer bars look bigger | From Data to Viz |
| Small multiples | identical scales, or say so in the caption | Wilke; see [small multiples](small-multiples.md) |
| Log scales | not for bars (no zero); prefer linear unless the data demand it | Draco soft constraint "Prefer not to use log scale"; bar part is an inference (assumption) |

"To cut or not to cut" the y axis is, in From Data to Viz's words, "one of the most controversial
practice in data viz". The position/length distinction resolves most cases: the controversy is about bars
(never cut) versus lines (cut when the variation that matters would otherwise be invisible, and say so).
[Draco](../entities/draco.md) encodes the same trade-off as two opposing soft constraints: prefer zero for
continuous scales, but not when the data's range is small relative to its distance from zero
([note](../../raw/information-design/draco-soft-constraints.md)).

## Honest drawing of dishonest content: Cairo's five

[Alberto Cairo](../entities/alberto-cairo.md)'s "How Charts Lie" lists five ways a chart misleads; only the
first is about drawing ([note](../../raw/information-design/cairo-how-charts-lie-secondary.md), read
through reviews):

1. poor design (the table above);
2. dubious data;
3. insufficient data (cherry-picked period, missing denominator, missing comparison);
4. concealed or confused uncertainty;
5. suggesting misleading patterns (above all, correlation shown so that it reads as cause).

Reviews add the reader's side: people see in a chart what they already expect.

## Pre-render checklist for generated explanations (assumption; our synthesis)

Content checks, before any form is chosen:

- Does the source give a baseline or comparison ("compared to what")? If not, do not invent one; show the
  number as a number.
- Is the quantity a count where a rate is needed (per person, per year)?
- Is the time window the source's, or a selection?
- Does the source state uncertainty? Then draw it (range, band, or wording), do not drop it.
- Is the relationship in the text causal, or only an association? Label accordingly
  ([chart choice by relationship](chart-choice-by-relationship.md) has the same guard rail).

Drawing checks, after:

- Every filled shape: is its area proportional to its value from a true zero?
- Every size, colour or thickness difference: does it encode something?
- Do the printed numbers add up (From Data to Viz lists "calculation errors" as a caveat of its own)?

## Related

- [Graphical perception ranking](graphical-perception-ranking.md),
  [Visual encoding channels](visual-encoding-channels.md),
  [Data-ink and chartjunk](data-ink-and-chartjunk.md)
- [Flagged simplification](flagged-simplification.md) for the non-chart analogue: say where the picture
  departs from the truth
