---
title: Accent on grey
type: pattern
tags: [visual-form, colour, emphasis, signaling, layering, all-formats]
sources: [raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/mayer-2023-research-based-principles-handout.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/tufte-principles-secondary.md, raw/information-design/preattentive-and-gestalt-secondary.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/aesthetics/wilke-color-in-dataviz.md, raw/learning-science/principle-specific-meta-analyses.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md]
updated: 2026-12-03
---
# Accent on grey

Merges "Highlight and grey", "Accent on grey (highlight one, keep the rest)", "Accent-on-grey
highlighting", "One emphasis per view", "One diagram per concept, one accent colour" and "Layered figure
(focus, labels, context, scaffolding)".

## Intent
In each figure state, draw the one to three marks the sentence is about in a single reserved accent colour
at full weight, and everything they are compared against in grey, so the focus pops out while the context
stays available. Rank all ink: focus, labels, context, scaffolding. When the sentence names several bound
entities (parts, roles), each keeps its bound hue and only the rest goes grey: multi-accent on grey, up to
about five hues at once, as Ciechanowski does.

## When to use / when not
- Use on every figure that serves a claim; it is the visual form of "one figure, one concept".
- When novices are overwhelmed by context, remove it first and add it back in a later step
  ([one new thing per step](one-new-thing-per-step.md)); whether grey context suits novices is open.
- Not for exploratory overviews where no mark is privileged.

## How it works
1. Write "this figure is about X". If X is two things, make two figures.
2. Spend the single bold colour only on X; Patel uses red for the main concept.
3. Layer stack: focus data (saturated, full weight) -> labels -> context data (grey, thinner, behind) ->
   scaffolding (axes, grid, frames: faintest; grid as negative space when it is only context).
4. Smallest effective difference: layers 3 and 4 just visible.
5. Do not inherit styling from the previous figure: the redesign check is whether the accent sits on the
   concept or on the output.
6. Optionally reveal the layers one at a time as a build.

## Exemplars
Measured in a browser on 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)):
- Single accent: Pudding's Wiki death, one purple `rgb(153,50,204)` for callouts and the comparison events on
  near-black and grey ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md), https://pudding.cool/2018/08/wiki-death/);
  Distill momentum, an orange iterate path on grey-blue contours, and equations with focus terms black and the rest
  `rgb(170,170,170)` ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md), https://distill.pub/2017/momentum/);
  Ciechanowski's engine plots, the traced curve red and the rest light grey
  ([raw](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md), https://ciechanow.ski/internal-combustion-engine/).
- Two accents: Pudding Pockets, women red and men yellow over 80 pale blue-grey pocket outlines; the scroll goes grey
  crowd, then the two averages in colour, then the overlay ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)).
- Multi-accent on grey: Ciechanowski's Mechanical Watch colours up to five named parts at once in their prose hues and
  draws the rest of the movement pale grey ([raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md)). This contradicts the
  single-accent wording above; the pattern now allows it for bound entities.
- Weak or absent: Seeing Theory uses two full-weight hues (theory, observation) with no grey context layer
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md)).
- [Red Blob Games](../entities/red-blob-games.md) circle drawing: red tile fill removed from the output, red reassigned to the radius measure
  line, the concept being taught (https://www.redblobgames.com/making-of/circle-drawing/).
- Wilke's accent colour scales in "Fundamentals of Data Visualization" (https://clauswilke.com/dataviz/color-pitfalls.html).

## Evidence
- Signaling: independent pooled g = 0.43 over 209 effects (Schneider et al. 2018, quoted in Noetel et al. 2022,
  read in full); Mayer's own median d = 0.70 over 26 of 28 tests (2023 chapter, read). Mayer advises using cues
  "sparingly"; effects may be larger for novices and complex material, though reviews disagree on prior knowledge
  ([signaling and contiguity](../concepts/signaling-and-contiguity.md)).
- Pre-attentive pop-out of a single distinct hue ([preattentive pop-out and Gestalt grouping](../concepts/preattentive-pop-out-and-gestalt-grouping.md); secondary sources).
- Tufte's layering and separation, via a secondary distillation ([layering and separation](../concepts/layering-and-separation.md)).
- Patel's redesign as documented practice ([one diagram per concept](../concepts/one-diagram-per-concept.md)).
- Wilke: use few colours, grey for context ([colour for explanation](../concepts/colour-for-explanation.md)).
- Practice: grey context with one to five strong hues appears on at least 6 of 16 admired pages measured in a browser
  ([exemplar teardowns](../syntheses/exemplar-teardowns.md)). Admired context greys are often below the 3:1 graphics minimum (Distill's equation grey #AAA is 2.2:1 on
  white, computed); the default tokens use #8C8C8C (3.2:1) for context that carries data and lighter greys only for
  scaffolding ([page system from tokens](page-system-from-tokens.md#default-token-set-derived-from-the-teardowns)).

## Generating it from text
Extract from each step's sentence the focus set (entities named) and the comparison set; colour the focus
with the accent token (or each focus entity with its bound hue) and render all else with grey tokens. Lint: at
most one free accent hue per view, at most five hues in all (bound concept colours from
[colour-coded vocabulary](colour-coded-vocabulary.md) included), accent present on at
least one mark, scaffolding lighter than context. A two-second glance test by a VLM critic can check that X
is seen first (assumption).

## Fits
All. Slides: highlight changes per build on the same chart. Interactive: hover may move the accent, but the
default state already carries the authored one.

## Related patterns
[Annotate the finding](annotate-the-finding.md) · [Colour-coded vocabulary](colour-coded-vocabulary.md) ·
[Small multiples with shared scale](small-multiples-shared-scale.md)
