---
title: Black-box zoom
type: pattern
tags: [structure, sequencing, architecture, overview, zoom, all-formats]
sources: [raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/static-visual-formats/brown-c4-model.md, raw/information-design/shneiderman-1996-the-eyes-have-it.md, raw/explanation-structure/minto-pyramid-principle.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md]
updated: 2026-12-03
---
# Black-box zoom

Merges "Black-box zoom", "Zoom-level diagram set" and "Overview with locator, then authored zooms".

## Intent
Show the whole system as one box with its input and output, then open it one level per step, with one
short paragraph and one picture per level, identical names and notation at every level, and a locator that
shows where the reader is.

## When to use / when not
- Use for fixed architectures whose parts make sense only by their role in the whole: a model architecture,
  a software system, an organisation, a pipeline, a legal procedure.
- Use [flaw-and-fix path](flaw-and-fix-path.md) instead when the thing was invented to solve a sequence of
  problems. They combine: zoom to locate the hard part, then assemble the hard part from a minimal example.
- Not for flat content with no nesting.

## How it works
1. Level 0: the system as one box; input and output shown concretely (the anchor example).
2. Open one level: its parts as boxes, still with the same input flowing through.
3. Choose one part to open next; others stay closed and greyed.
4. At each level: title stating type and scope, one paragraph, one picture.
5. Keep names, colours and shapes identical across levels; a mini-map (locator) shows the current position.
6. End back on the annotated whole.

## Exemplars
- The Illustrated Transformer: "Let's begin by looking at the model as a single black box", then encoder and
  decoder, the stack, one encoder's sub-layers, the vectors, the steps inside self-attention
  (https://jalammar.github.io/illustrated-transformer/).
- C4 model for software architecture: context, containers, components, code, one diagram per level, with a
  key for every shape (https://c4model.com/).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): the zoom order of the Illustrated Transformer is confirmed in the rendered page
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md)). Reuters boxes the winch on a small drone and enlarges
  it below ([raw](../../raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md)). Ciechanowski shows the whole movement first, then builds
  bottom-up rather than opening levels ([raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md)).

## Evidence
- Documented practice: [progressive construction](../concepts/progressive-construction.md) (variant B),
  [C4 model](../entities/c4-model.md) and its review checklist.
- Shneiderman's "overview first, zoom and filter, then details-on-demand" is a design mantra for data
  displays; applying it to exposition is an assumption
  ([visual information-seeking mantra](../concepts/visual-information-seeking-mantra.md)).
- Minto's pyramid is the textual analogue: a governing thought with groups one level below
  ([answer-first structures](../concepts/answer-first-structures.md)).
- Pre-training (name the parts before the process) is the learning-science support for the overview
  ([segmenting and pre-training](../concepts/segmenting-and-pre-training.md)).

## Generating it from text
Extract the containment tree of the system (part-of relations) and the data or control flow at each level.
Pick the path to zoom along (the part the text spends most words on, or the reader's question). Emit one
diagram spec per level with shared IDs for elements so names and colours persist, plus a locator spec.

## Fits
Static: a series of diagrams with a locator inset. Slides: one level per slide. Interactive: click to open a
box, with breadcrumb.

## Related patterns
[One new thing per step](one-new-thing-per-step.md) · [Grammar diagram from triples](grammar-diagram-from-triples.md) ·
[Main line plus details](main-line-plus-details.md)
