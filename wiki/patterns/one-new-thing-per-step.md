---
title: One new thing per step
type: pattern
tags: [structure, sequencing, segmenting, pre-training, layered-diagrams, all-formats]
sources: [raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/principle-specific-meta-analyses.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md]
updated: 2026-12-02
---
# One new thing per step

Merges "One new element per panel (isolate, then combine)", "Layered diagram series", "Cast, then play",
"Element-count step splitting", "Simplified figure before the full figure" and "Consolidation figure".

## Intent
Never show a complex system cold. First name the parts on a labelled overview, then build or run the
explanation as a sequence of states over one constant scene, each adding exactly one new element (a part,
a rule, a parameter, an automation, a layer); after a few steps, insert one figure that shows everything
built so far.

## When to use / when not
- Use for any mechanism, process, algorithm, diagram with many parts, or data figure with several layers.
- Shorten for experts: fewer, larger steps ([main line plus details](main-line-plus-details.md)).
- Not when steps carry no new element; merge them.

## How it works
1. **Cast**: a labelled overview of the parts and their names (pre-training).
2. **Element count**: list what each step introduces; split or pre-teach until only a few things are new
   for the stated audience; keep earlier states visible.
3. **Constant scene**: one base layer (grid, axes, map, anchor example); each figure reuses earlier layers
   and adds one. Same layout and colours throughout.
4. **Isolate, then combine**: teach mechanics A, B, C alone, then in combination: A, B, A+B, C, A+C, B+C,
   A+B+C.
5. **Simplified first**: a stripped subset before the full figure, starting near the raw data before
   derived quantities.
6. **Annotate the change**: the step note sits on the changed element ([accent on grey](accent-on-grey.md)).
7. **Consolidate** every three to five steps (assumption on the number) with an all-layers figure or
   recap.
8. **Reader paces** the steps where the medium allows (next button, scroll, slide advance).

## Exemplars
- [Red Blob Games](../entities/red-blob-games.md) line drawing: interpolate numbers, then points, then the number of steps, then snap to the
  grid; each diagram keeps the previous layers
  (https://www.redblobgames.com/making-of/line-drawing/).
- [Parable of the Polygons](../entities/parable-of-the-polygons.md): each panel adds exactly one element (https://ncase.me/polygons/).
- The Illustrated Transformer: one picture per step of self-attention, then a consolidation picture
  (https://jalammar.github.io/illustrated-transformer/).

## Evidence
- Segmenting (learner-paced segments): Mayer medians d = 0.70-0.82; an independent meta-analysis of 88
  comparisons finds a small-to-medium effect. Pre-training: d = 0.46-0.78 (Mayer only)
  ([segmenting and pre-training](../concepts/segmenting-and-pre-training.md); snippet-level).
- Element interactivity drives intrinsic load ([cognitive load theory](../concepts/cognitive-load-theory.md)).
- Practitioner consensus: [progressive construction](../concepts/progressive-construction.md),
  [one diagram per concept](../concepts/one-diagram-per-concept.md) (layers), Case's isolate-then-combine
  ([explorable narrative structure](../concepts/explorable-narrative-structure.md)); Wilke's simplified
  figure first ([strand: information design](../syntheses/strand-information-design.md)).
- Consolidation compensating for fragmentation is an assumption
  ([anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)).

## Generating it from text
Extract parts, dependencies and new terms; produce the overview (cast) spec; produce an ordered step list
where each step declares {new element, layers shown, highlight, caption}; reject steps with zero or more
than one new element; insert consolidation steps. The step list is the input to
[one step list, many renders](one-step-list-many-renders.md).

## Fits
Interactive: stepper or scroller over one figure. Static: small-multiple strip of states. Slides: one build
per step; a recap slide as consolidation.

## Related patterns
[Flaw-and-fix path](flaw-and-fix-path.md) · [Black-box zoom](black-box-zoom.md) ·
[Key-frame panels](key-frame-panels.md) · [One step list, many renders](one-step-list-many-renders.md)
