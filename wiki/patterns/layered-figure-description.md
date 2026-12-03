---
title: Layered figure description
type: pattern
tags: [accessibility, alt-text, figure, description, data-table, all-formats]
sources: [raw/accessible-and-inclusive-explanations/lundgard-satyanarayan-2022-four-level-model.md, raw/accessible-and-inclusive-explanations/jung-2021-visualization-alt-text.md, raw/accessible-and-inclusive-explanations/w3c-wai-complex-images-tutorial.md, raw/accessible-and-inclusive-explanations/diagram-center-poet-image-description-guidelines.md, raw/accessible-and-inclusive-explanations/highcharts-accessibility-and-sonification.md, raw/accessible-and-inclusive-explanations/olli-and-data-navigator.md, raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md]
updated: 2026-12-03
---
# Layered figure description

Merges "Short alt plus visible long description plus data table", "Four-level figure description",
"Navigable structure beside the graphic" and "Per-step alt text" (description side).

## Intent
Emit every non-trivial figure as a figure element with a short alt text and a visible long description in a
fixed order (type and gist, frame, computed facts, perceived pattern, sorted data table), keeping the author's
claim in a separate, labelled caption; for complex data offer a navigable tree beside the chart.

## When to use / when not
- Use for every explanatory figure and every step state.
- A decorative image (which should be rare) gets empty alt text instead.

## How it works
1. Short alt: names the figure and says where the long description is.
2. Long description, visible, in order: (a) type and one-line gist, with "details follow"; (b) frame (title,
   axes with ranges, encodings, legend, parts); (c) facts (extrema, comparisons, ranges over which a trend
   holds), referring to data not colours; (d) pattern in lay language; (e) a data table sorted like the chart,
   with a caption.
3. Claim (Level 4) kept separate and labelled as the author's claim.
4. Diagrams: flow charts and cycles as nested or numbered lists; line labels, not line appearance.
5. Steps: each step's description says what the graphic shows now and what changed.
6. Rich data: a tree with a summary root, an encodings branch, an annotations branch and the data.

## Exemplars
- Olli and Data Navigator (https://github.com/umwelt-data/olli, https://dig.cmu.edu/data-navigator/).
- DIAGRAM Center's Poet guidelines (https://poet.bornaccessible.org/how.html).
- Highcharts accessibility module (https://www.highcharts.com/docs/accessibility/accessibility-module).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Reuters gives each annotated illustration a screen-reader description of about
  690-730 characters that walks through the numbered parts ("Annotated three-step illustration of ... In step 1,
  ...") ([raw](../../raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md)). Pudding Pockets offers a skip link before its scroll
  animation ("you can jump ahead to the final state"), a move no pattern page named yet
  ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)). Seeing Theory names its colours in the prose ("on the right in
  blue") ([raw](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md)).

## Evidence
- Lundgard and Satyanarayan 2022: blind readers (n = 30) ranked Levels 2 and 3 most useful; 63% wanted no
  author interpretation, versus 4% of sighted readers (n = 90) ([describing explanatory figures](../concepts/describing-explanatory-figures.md)).
- Jung et al. 2021: blind readers wanted chart type first, and every participant wanted the data (same page).
- W3C and Highcharts argue visible descriptions help everyone (same page); no direct study found that they help
  non-disabled learners (open, [strand: accessible and inclusive explanations](../syntheses/strand-accessible-and-inclusive-explanations.md)).
- Navigable structures: [Olli and Data Navigator](../entities/olli-and-data-navigator.md).

## Generating it from text
A generator already holds the spec: compute Levels 1-2 from the data, let the model write Level 3, take Level
4 from the plan's claim. Lint for evaluative adverbs ("only", "huge") in Levels 1-3. Add "what changed" to each
step in the steps document ([one step list, many renders](one-step-list-many-renders.md)).

## Fits
All. HTML: `figure > img/svg + figcaption` with headings, prose and table. Slides: alt on the image, long
description in notes. Static/print: caption plus appendix table.

## Experiment notes (2026-12)

This project's own observations from four generated pages, two model reviews each and simulated readers; no human reader yet ([experiment README](../../experiments/2026-12-first-four/README.md)). Every figure on the four pages had the layered "Figure n in words" description (type, frame, facts, pattern,
claim, data table), collapsed behind a visible summary (a deviation from "visible" above, chosen so the main line
stayed comparable; [shared README](../../experiments/2026-12-first-four/shared/README.md), rule 7). Observations:

- **Descriptions drifted from their figures.** On three pages a description contradicted the rendered figure: an axis
  range ([heat pump](../../experiments/2026-12-first-four/heat-pump/critique.md), Fig 2), "the narrowest column" for a column that was not narrowest ([Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md), Fig 3),
  "lower step" ([legislation](../../experiments/2026-12-first-four/german-federal-legislation/critique.md), fig 8). Each later pass that changed a headline also had to change the Claim
  line by hand. Generate the description from the same data as the figure and lint it against the rendered DOM after
  the last change (assumption).
- **Repeated figures repeated their descriptions.** Five near-identical ladder figures carried near-identical frames
  and tables; the revision kept the full frame once and wrote "The same ladder as Figure 6" for the others, with the
  data table only on the whole-lap figure ([heat pump](../../experiments/2026-12-first-four/heat-pump/critique.md), section 2.2).
- **Skimmers skip them.** The simulated hurried readers skipped all descriptions, and no scored item depended on them
  ([opportunity-cost machine round](../../experiments/2026-12-first-four/opportunity-cost/results/machine-round.md), section 4); the claim has to live in
  the title or caption as well (see [annotate the finding](annotate-the-finding.md)).
- Reviewers passed G3 in all eight reviews, even where their own notes recorded a description that contradicted its
  figure: as worded, the criterion checked that the layers exist, not that they are true. The rubric's G3 now asks
  for the second ([quality rubric](../processes/quality-rubric.md)).

## Related patterns
[Annotate the finding](annotate-the-finding.md) · [One step list, many renders](one-step-list-many-renders.md) ·
[Render, look, fix loop](render-look-fix-loop.md)
