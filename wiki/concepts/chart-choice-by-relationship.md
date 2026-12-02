---
title: Chart choice by relationship (the FT Visual Vocabulary method)
type: concept
tags: [data-storytelling, chart-selection, visual-vocabulary, static, decision-table]
sources: [raw/data-storytelling/ft-visual-vocabulary.md, raw/data-storytelling/propublica-data-style-guide.md, raw/data-storytelling/pearce-2016-chart-diary-and-tools.md]
updated: 2026-12-02
---
# Chart choice by relationship (the FT Visual Vocabulary method)

Do not start from the data's shape or from a favourite chart. Start from the **relationship the sentence
asserts**, then pick a form built to show that relationship. The
[FT Visual Vocabulary](../entities/ft-visual-vocabulary.md) encodes this as a poster with nine categories
([note](../../raw/data-storytelling/ft-visual-vocabulary.md)). Its stated aim is to help people "recognise
the opportunities to use [charts] effectively alongside words".

## The decision table

The "cue words" column is ours (assumption): phrases in source text that signal the category. The other
columns are from the FT README.

| Relationship | What it emphasises | Cue words in text | First-choice forms |
|---|---|---|---|
| Deviation | Variation above/below a fixed reference (zero, target, long-term average) | surplus, deficit, above/below average, missed target | diverging bar, surplus/deficit filled line |
| Correlation | Relationship between two or more variables | the more... the more, linked to, goes with | scatterplot, connected scatterplot, bubble |
| Ranking | Position in an ordered list matters more than the value | top, bottom, overtook, league table | ordered bar, slope, lollipop, dot strip |
| Distribution | Values and how often they occur; shape, skew, inequality | most, typical, spread, gap, unequal | histogram, dot/barcode plot, boxplot, population pyramid |
| Change over time | Trends, short or long | rose, fell, since, peaked, trend | line, column, slope, area, calendar heatmap |
| Part-to-whole | How one entity breaks down into components | share of, made up of, majority | stacked bar, treemap, waterfall, gridplot |
| Magnitude | Size comparisons, relative or absolute; counted numbers | more than, twice as many, biggest | bar, column, paired bar, proportional symbol, isotype |
| Spatial | Precise locations or geographic patterns matter most | where, region, near, across the country | choropleth (rates), proportional symbol (counts), flow map |
| Flow | Volumes or intensity of movement between states or places | from... to, moved, switched, migrated | Sankey, chord, network |

The poster lists more forms per category (67 chart-type headings in the README, some forms listed under two categories); the full list
is in the raw note.

## Guard rails written into the vocabulary

- **Correlation**: "unless you tell them otherwise, many readers will assume the relationships you show
  them to be causal". Say so in an annotation.
- **Part-to-whole**: if the reader only cares about component sizes, use a magnitude chart instead.
- **Spatial**: use a map "only when precise locations or geographical patterns in data are more important
  to the reader than anything else". ProPublica adds: a map must not merely reproduce population density,
  and choropleths need rates, not counts
  ([note](../../raw/data-storytelling/propublica-data-style-guide.md)).
- **Change over time**: choosing the period is part of the message; it sets the context.
- **Ranking**: highlight the points of interest.
- ProPublica's blunt versions: bar for discrete quantities, line for continuous series, scatter for
  correlation, pie only for two-part wholes, no 3-D, no donuts.

## Form follows the comparison, then the screen

Pearce's diary shows the second half of chart choice, after the category is known
([note](../../raw/data-storytelling/pearce-2016-chart-diary-and-tools.md)):

- Change the form until **every item can be labelled** (bubble chart to stacked rows).
- Shrink and simplify until **the whole comparison fits one screen**, phone included (European far-right
  charts).
- Drop an encoding that is more accurate but makes the chart "too busy".
- Bucket continuous values when exact values do not matter to the point.

## One relationship per chart

A sentence that asserts two relationships (a ranking that changed over time) gets either a form that
natively combines them (slope chart, in both the ranking and change-over-time lists) or two charts.
A form appearing under two categories in the FT list is a hint that it bridges them (assumption).

## Generating it from text

1. For each claim, classify the asserted relationship into one of the nine categories. If no category
   fits, the claim probably needs a diagram, not a chart (assumption): process, structure, mechanism.
2. Pick the first-choice form; check the guard rails.
3. Decide the highlight: which one to three marks does the sentence name? Everything else is context
   (grey).
4. Write the [annotation layer](annotation-layer.md): finding headline, direct labels, the caveat if the
   category has one.
5. Check it fits the narrowest target width with labels intact; otherwise change form.

## Limits

- The vocabulary covers quantitative data. It has nothing on explanatory diagrams of mechanisms, which most
  non-data explanations need; other strands of this wiki cover those.
- It is a training aid, not a tested decision procedure; no evidence of effectiveness is given in the
  README.

## Related

- [FT Visual Vocabulary](../entities/ft-visual-vocabulary.md), [Annotation layer](annotation-layer.md)
- [One diagram per concept](one-diagram-per-concept.md)
- [Visual form decision rules](visual-form-decision-rules.md): this method combined with Few's matrix, From Data
  to Viz's data-shape trees and constraint checks; adds a structure question for non-quantitative content
- [Graphical perception ranking](graphical-perception-ranking.md),
  [Visual encoding channels](visual-encoding-channels.md)
