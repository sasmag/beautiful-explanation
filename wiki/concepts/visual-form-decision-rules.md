---
title: Visual form decision rules (given this content, which form)
type: concept
tags: [information-design, decision-rule, chart-selection, content-structure, generation]
sources: [raw/information-design/few-graph-selection-matrix.md, raw/information-design/holtz-from-data-to-viz.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/draco-soft-constraints.md, raw/information-design/meirelles-2013-design-for-information.md, raw/information-design/shneiderman-1996-the-eyes-have-it.md, raw/information-design/li-friends-dont-let-friends.md, raw/information-design/cleveland-mcgill-1984-and-heer-bostock-2010.md, raw/information-design/munzner-nested-model-and-vad.md, raw/data-storytelling/ft-visual-vocabulary.md]
updated: 2026-12-02
---
# Visual form decision rules

This page merges the chooser frameworks of the information-design strand into one procedure. The
frameworks ask different first questions, and a generator needs all of them, in this order:

| Step | Question | Framework that asks it |
|---|---|---|
| 1 | What **structure** does the content have? | Shneiderman's data types; Meirelles's chapters |
| 2 | What **relationship** is being asserted, i.e. what must the reader see? | Few's seven relationships; [FT Visual Vocabulary](../entities/ft-visual-vocabulary.md); Munzner's "why" |
| 3 | What **shape** does the data have (how many variables of which type, how many items)? | [From Data to Viz](../entities/from-data-to-viz.md); Wilke's directory |
| 4 | Which candidate survives the **constraints** (perception, integrity, clutter, screen)? | Cleveland-McGill; [Draco](../entities/draco.md); caveat lists |

Steps 1 and 2 come from the text; step 3 from the numbers or items in it; step 4 is mechanical.
The combined procedure is our synthesis (assumption); each table cites where its cells come from.

## Step 1: structure of the content

Merged from Shneiderman's seven data types and Meirelles's six structures
([notes](../../raw/information-design/shneiderman-1996-the-eyes-have-it.md),
[Meirelles](../../raw/information-design/meirelles-2013-design-for-information.md)). The "family of forms"
column for non-quantitative structures is from From Data to Viz's network and categoric trees where
available, otherwise ours (assumption).

| Structure | Cue in the text | Family of forms |
|---|---|---|
| Quantities about categories | numbers attached to named things | charts: go to step 2 |
| Hierarchy (tree) | "consists of", "types of", "belongs to", nesting | dendrogram / indented tree; treemap, sunburst, circle packing when leaves have sizes |
| Relations (network) | "connects", "depends on", "talks to", many-to-many | node-link diagram; adjacency matrix / heatmap when dense; arc or chord diagram; Sankey when links carry volume |
| Time | dates, "then", "after", durations | timeline; line chart when a quantity varies over time; small multiples of states |
| Space | places, layouts, anatomy | map; annotated picture or schematic |
| Space and time | movement, spread | sequence of maps; flow map |
| Text | wording itself is the object | annotated text, side-by-side passages; word-frequency forms only for corpus questions |
| Process or mechanism | "first... then", cause and effect, inputs and outputs | step sequence, flow diagram, state diagram. Not covered by this strand's sources; see [one diagram per concept](one-diagram-per-concept.md) and [progressive construction](progressive-construction.md) |

## Step 2: relationship asserted (quantitative content)

Few's seven relationships with the forms his matrix gives
([note](../../raw/information-design/few-graph-selection-matrix.md); cells marked * were not visible in
the sources consulted and are from background knowledge, unverified). The FT vocabulary's nine categories
are on [chart choice by relationship](chart-choice-by-relationship.md); FT adds *spatial* and *flow* and
calls nominal comparison *magnitude*.

| Relationship | First choice | Switch when |
|---|---|---|
| Nominal comparison | bars, sorted* | scale should not start at zero -> dots* |
| Time series | line | gaps in the series -> dots; distribution per period -> boxes |
| Ranking | sorted bars | scale should not start at zero -> dot plot; ranks change over time -> bump chart |
| Part-to-whole | bars (one per part) | the total itself matters -> stacked bar; parts change over time -> lines |
| Deviation | dot plot or bars around a reference line | combined with time -> line of differences |
| Distribution | histogram or frequency polygon*; box plot for several groups* | see step 3 for sample-size conditions |
| Correlation | scatterplot*, with trend line* | too many points -> density / hex bins (Wilke) |

Few's table-or-graph rule sits in front of all of this: if the reader needs **individual exact values**,
use a table; if the message is in the **shape** (trend, pattern, exception), use a graph.

## Step 3: shape of the data

Conditions that change the answer, with their sources:

| Condition | Consequence | Source |
|---|---|---|
| One numeric variable | histogram or density | From Data to Viz |
| Two numeric, unordered, few points | scatterplot | From Data to Viz |
| Two numeric, unordered, many points (their tooltip: more than roughly 2000) | 2D density, hex bins, contours | From Data to Viz; Wilke |
| Two numeric, one is ordered (time, dose) | line; connected scatter if both are responses | From Data to Viz; Wilke |
| x ordered | connect the dots | From Data to Viz caveat |
| More than about 5 lines | highlight one, or [small multiples](small-multiples.md) | From Data to Viz |
| One category + one value each | sorted bars or lollipop; pie or waffle only for one whole with few parts | From Data to Viz; Wilke |
| One category + several observations each | boxplot, violin, ridgeline, strip chart; not a bar of means | From Data to Viz; Li |
| Small sample per group | show every point (strip/dot); no violin, no histogram | Li |
| Possibly bimodal | no boxplot; show the distribution | Li |
| Two categorical variables, every combination exists | grouped or stacked bars, heatmap | From Data to Viz |
| Categories nested | treemap, sunburst, dendrogram | From Data to Viz |
| Many distributions or distribution over time | ridgeline | Wilke |
| Several sets of proportions | stacked bars side by side; grouped bars if few conditions; never several pies | Wilke; Li |
| Proportions by more than two grouping variables | parallel sets | Wilke |
| Paired values in the same unit | slope graph, or scatter with the x = y line | Wilke |
| Estimates with uncertainty | error bars, graded bars, bands; quantile dot plot when ease of reading matters more than precision | Wilke |
| Long category labels | horizontal bars | From Data to Viz; Draco orientation constraint |
| Binning a quantity | between 7 and 12 bins as a default range; try several | Draco; From Data to Viz |

## Step 4: constraints every candidate must pass

- **Channel fits the comparison** ([visual encoding channels](visual-encoding-channels.md)).
- **The key comparison is on a common aligned scale**
  ([graphical perception ranking](graphical-perception-ranking.md)).
- **Extent is honest** ([graphical integrity and proportional ink](graphical-integrity-and-proportional-ink.md)).
- **Sorted** by value unless the categories have their own order (From Data to Viz "order your data";
  Li on stacked bars and heatmap rows).
- **One focus, the rest grey; labels at the marks** ([layering and separation](layering-and-separation.md)).
- **Conventions respected**: time runs left to right, up is more (From Data to Viz "don't be counter
  intuitive"; Draco "Prefer time on x").
- **Fits the narrowest screen without horizontal scrolling** (Draco; and the screen rule on
  [chart choice by relationship](chart-choice-by-relationship.md)).
- **Simplest form that carries the point.** Wilke: if the story is the ranking, show the bar chart even
  when a richer plot is possible. Draco: fewer encodings preferred.

## Tie-breakers where the sources disagree

- **Pie**: forbidden (Li; From Data to Viz), excluded (Few, per background knowledge, unverified), or
  allowed for simple fractions of a single whole (Wilke; FT lists it). Rule used here: at most one pie,
  two or three slices, when the sentence is "about a third/half/quarter of X".
- **Stacked bars**: the natural part-to-whole form across several wholes (Wilke, Li) but only the bottom
  segment is on a common baseline (From Data to Viz "the issue with stacking"). Put the segment the text
  talks about at the baseline.
- **Chooser by relationship vs chooser by data shape**: FT and Few start from the message, From Data to
  Viz from the data format. For explanations generated from text the message is known and the data often
  is thin, so relationship first; data shape as the filter (assumption).

## What this strand does not give

All frameworks here are strongest for quantitative data. For mechanisms, processes and abstract concepts
they offer only the structural families in step 1. The explorable, interactive-article and visual-math
strands of this wiki carry that part.

## Related

- [Chart choice by relationship](chart-choice-by-relationship.md),
  [Nested model of visualization design](nested-model-of-visualization-design.md),
  [Design knowledge as constraints](design-knowledge-as-constraints.md)
