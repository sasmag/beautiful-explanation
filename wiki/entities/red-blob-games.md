---
title: Red Blob Games (Amit Patel)
type: entity
tags: [person, interactive-tutorials, algorithms, process, svg, diagram-design]
sources: [raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/interactive-articles/patel-redblobgames-secondary.md]
updated: 2026-12-02
---
# Red Blob Games (Amit Patel)

Amit Patel publishes interactive tutorials on algorithms and maths for game developers at
https://www.redblobgames.com/ (A* pathfinding, hexagonal grids, line and circle drawing, map generation).
He is the practitioner in this strand who has documented his own process most thoroughly, in "making of"
pages that rebuild a tutorial step by step:

- Line drawing, D3, imperative style, 2017: https://www.redblobgames.com/making-of/line-drawing/
  ([note](../../raw/interactive-articles/patel-2017-making-of-line-drawing.md))
- Circle drawing, Vue, declarative style, 2022: https://www.redblobgames.com/making-of/circle-drawing/
  ([note](../../raw/interactive-articles/patel-2022-making-of-circle-drawing.md))

## The process, as he describes it

1. **Page skeleton** with one empty SVG.
2. **Draw the static situation** (a grid). Hard-code sizes; parameterise later only if needed.
3. **Implement the algorithm and show its output** in the diagram.
4. **Make the inputs manipulable.** "What I most often do for interaction is let the reader change the
   inputs to the algorithm and then I show the outputs." Start with sliders because they are free; move to
   dragging the object itself when it is a position or size.
5. **Stop and notice it is not yet an explanation.** An interactive output diagram shows what the
   algorithm does, not why.
6. **Decompose** into the steps of the execution (A*) or the steps of the code (line drawing: interpolate
   numbers, interpolate points, choose the number of steps, snap to grid).
7. **One diagram per concept**, each assembled from shared visual layers plus one new layer, each designed
   so that the concept, not the output, draws the eye. See
   [one diagram per concept](../concepts/one-diagram-per-concept.md).
8. **Polish pass** from a checklist: degenerate inputs, clamped dragging, bigger touch targets, cursor and
   shadow affordances, translucent overlays, muted grid.
9. **Refactor late.** Copy and paste diagrams and let them diverge; extract shared code only after seeing
   what is truly common.

## Positions worth recording

- **Documents, not apps.** He starts from HTML and SVG and lets JavaScript power it, and avoids a build
  step so pages stay editable for 20 years (circle-drawing note).
- **Diagram code is not the algorithm.** "The point of the diagram is help the reader understand the
  concepts. It's not to demonstrate that I know how to implement the algorithm."
- **Early abstraction makes diagrams worse**, because the author starts serving the abstraction instead of
  the best diagram for each situation. No general diagram framework; a per-tutorial layer system of a few
  lines.
- **Self-correction.** He reports realising more than a year after publication that a diagram about
  distances was dominated by the red colour of the algorithm's output, and redesigned it.
- **Cost of direct manipulation**, with numbers: about 130 lines of JavaScript with drag handles versus
  about 55 with sliders for the same diagrams.
- (unverified) In a ten-year retrospective he says the hard part moved from making diagrams interactive to
  designing them ([secondary note](../../raw/interactive-articles/patel-redblobgames-secondary.md)).

## Signature techniques

- Draggable handles on the inputs, with an invisible larger hit area.
- Scrubbable numbers inside sentences (after Bret Victor's Tangle).
- Layered diagrams with a "show layers" view.
- Colour reserved for the concept in focus; grid lines drawn in the background colour.
- Captions generated from the current state of the diagram.
- (unverified) Colour-coding axes and the matching variables in text and code in the hexagonal grid guide.

## Not yet read

The "little things", "diagram design" and "diagram structure" pages, the A* making-of and the interview on
"making things" could not be fetched; see the
[secondary note](../../raw/interactive-articles/patel-redblobgames-secondary.md).

## Related

- [One diagram per concept](../concepts/one-diagram-per-concept.md)
- [Interaction vocabulary](../concepts/interaction-vocabulary.md)
- [Cost of interactivity](../concepts/cost-of-interactivity.md)
- [Anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)
