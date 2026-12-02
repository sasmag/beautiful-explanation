---
title: From Data to Viz
type: entity
tags: [information-design, project, chart-chooser, decision-tree, caveats]
sources: [raw/information-design/holtz-from-data-to-viz.md]
updated: 2026-12-02
---
# From Data to Viz

A website by Yan Holtz (data-to-viz.com; source at https://github.com/holtzy/data_to_viz) that "classifies
most of the chart types based on their input data format" and presents the classification as decision
trees. Read through the repository, not the live site
([note](../../raw/information-design/holtz-from-data-to-viz.md)).

## Structure

- **Six trees** by data format: Numeric, Categoric, Numeric & Categoric, Maps, Network, Time series.
  Branching questions are of the kind: how many variables; ordered or not; few or many points; one or
  several observations per group; nested, crossed ("subgroup") or adjacency structure.
- **Roughly 35 to 40 chart pages** (count from the repository data files) grouped also by purpose: distribution, correlation, ranking, part of a whole,
  evolution, map, flow.
- **A caveat gallery** of about thirty pitfalls, each with a demonstration and a workaround.
- A "story" per data format: a worked analysis on a real dataset.

## How it complements the other choosers

| Chooser | First question | Best at |
|---|---|---|
| [FT Visual Vocabulary](ft-visual-vocabulary.md) | which relationship is the text asserting? | pairing a chart with a sentence |
| [Stephen Few](stephen-few.md)'s matrix | which relationship, and bars / lines / points / boxes? | a minimal, conservative set |
| From Data to Viz | what does the data table look like? | not overlooking a form; conditions like sample size and nesting |
| [Draco](draco.md) | which encoding has the lowest penalty? | mechanical checking |

All four are combined on [Visual form decision rules](../concepts/visual-form-decision-rules.md).

## Caveats most relevant to generated charts

Order your data; spaghetti plot (highlight one or use small multiples); pie (angles are read poorly; use
bars, lollipop or treemap); dual axes; bubble area not radius; boxplots and mean-bars hide the
distribution; overplotting; rainbow palette; colour that encodes nothing; long labels (flip the chart);
too many legend groups; consistency between charts; "don't be counter intuitive".

## Limits

- The trees end in *sets* of candidate charts; the choice within a set is left to the reader.
- It is practitioner guidance; pages link to further reading but the site does not present evidence for
  its recommendations (as far as the parts read show).

## Related

- [Claus Wilke](claus-wilke.md), [Chart choice by relationship](../concepts/chart-choice-by-relationship.md)
