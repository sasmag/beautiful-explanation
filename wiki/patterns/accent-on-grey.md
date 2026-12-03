---
title: Accent on grey
type: pattern
tags: [visual-form, colour, emphasis, signaling, layering, all-formats]
sources: [raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/mayer-2023-research-based-principles-handout.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/tufte-principles-secondary.md, raw/information-design/preattentive-and-gestalt-secondary.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/aesthetics/wilke-color-in-dataviz.md, raw/learning-science/principle-specific-meta-analyses.md]
updated: 2026-12-03
---
# Accent on grey

Merges "Highlight and grey", "Accent on grey (highlight one, keep the rest)", "Accent-on-grey
highlighting", "One emphasis per view", "One diagram per concept, one accent colour" and "Layered figure
(focus, labels, context, scaffolding)".

## Intent
In each figure state, draw the one to three marks the sentence is about in a single reserved accent colour
at full weight, and everything they are compared against in grey, so the focus pops out while the context
stays available. Rank all ink: focus, labels, context, scaffolding.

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

## Generating it from text
Extract from each step's sentence the focus set (entities named) and the comparison set; colour the focus
with the accent token and render all else with grey tokens. Lint: exactly one accent hue per view (bound
concept colours from [colour-coded vocabulary](colour-coded-vocabulary.md) excepted), accent present on at
least one mark, scaffolding lighter than context. A two-second glance test by a VLM critic can check that X
is seen first (assumption).

## Fits
All. Slides: highlight changes per build on the same chart. Interactive: hover may move the accent, but the
default state already carries the authored one.

## Related patterns
[Annotate the finding](annotate-the-finding.md) · [Colour-coded vocabulary](colour-coded-vocabulary.md) ·
[Small multiples with shared scale](small-multiples-shared-scale.md)
