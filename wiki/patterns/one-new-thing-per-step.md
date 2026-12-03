---
title: One new thing per step
type: pattern
tags: [structure, sequencing, segmenting, pre-training, layered-diagrams, all-formats]
sources: [raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/mayer-2023-research-based-principles-handout.md, raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/principle-specific-meta-analyses.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md]
updated: 2026-12-03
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
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Red Blob A* goes breadth-first search, early exit, movement costs, heuristic, A*; each
  section repeats the ten-line code with the changed lines highlighted pale yellow
  ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md)). samwho re-runs one simulation scene 15 times with one change each
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md)). Polygons: 19 panels for about 1,000 words, each adding one
  rule, parameter or starting condition ([raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)). Pudding Wiki death: each of six
  scroll steps changes one thing (series, scale or set) ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md)).
  Ciechanowski Watch: 77 of 93 figures have exactly one slider ([raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md)).
- Rhythm, measured: one figure per 1.7 prose paragraphs in Ciechanowski's Watch and Engine; 8.6-19 figures per 1,000
  words on Alammar, samwho load balancing, Polygons and Ciechanowski against 1.5-2 on Distill, Pudding and Reuters.

## Evidence
- Segmenting: Mayer's 2021 median d = 0.67 over 7 of 7 tests (2023 chapter, read); independent g = 0.34
  [0.30, 0.38] over 123 effects (Rey et al. 2019, quoted in Noetel et al. 2022, read in full). Segments set by the
  instructor g = 0.41 against learner-created segments g = 0.20, so authored steps beat "let the reader chunk it".
  Pre-training: d = 0.78 over 10 of 10 tests, Mayer only, with Mayer's caveat that it may not apply to high prior
  knowledge, simple material or learner-paced lessons
  ([segmenting and pre-training](../concepts/segmenting-and-pre-training.md)).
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
