---
title: Red Blob Games (Amit Patel)
type: entity
tags: [person, interactive-tutorials, algorithms, process, svg, diagram-design]
sources: [raw/aesthetics/red-blob-games-css.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/interactive-articles/patel-redblobgames-secondary.md, raw/production-processes/redblobgames-making-of.md, raw/exemplar-teardowns/red-blob-and-distill-hexagons.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md]
updated: 2026-12-03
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

- **Documents, not apps.** He starts from HTML and SVG and lets JavaScript power it, and reduces build
  steps so pages stay updatable in "ten or twenty years" (his little-things page, sections 4.3-4.4; he does add
  some fast build steps he controls, so "no build step" is too absolute; correction 2026-12-03).
- **Diagram code is not the algorithm.** "The point of the diagram is help the reader understand the
  concepts. It's not to demonstrate that I know how to implement the algorithm."
- **Early abstraction makes diagrams worse**, because the author starts serving the abstraction instead of
  the best diagram for each situation. No general diagram framework; a per-tutorial layer system of a few
  lines.
- **Self-correction.** He reports realising more than a year after publication that a diagram about
  distances was dominated by the red colour of the algorithm's output, and redesigned it.
- **Cost of direct manipulation**, with numbers: about 130 lines of JavaScript with drag handles versus
  about 55 with sliders for the same diagrams.
- On the Diagram Design page (3 Nov 2022, https://www.redblobgames.com/making-of/diagram-design/) he writes that
  the hard part used to be making diagrams interactive and is now designing them (checked 2026-12-03; an
  earlier draft attributed this to the ten-year retrospective, which does not say it)
  ([secondary note](../../raw/interactive-articles/patel-redblobgames-secondary.md)).

## Signature techniques

- Draggable handles on the inputs, with an invisible larger hit area.
- Scrubbable numbers inside sentences (after [Bret Victor](bret-victor.md)'s [Tangle](tangle.md)).
- Layered diagrams with a "show layers" view.
- Colour reserved for the concept in focus; grid lines drawn in the background colour.
- Captions generated from the current state of the diagram.
- (unverified) Colour-coding axes and the matching variables in text and code in the hexagonal grid guide.

## Not yet read

The A* making-of page and the interview on "making things" have not been read (the other "making of" pages were fetched on 2026-12-03 and skimmed); see the
[secondary note](../../raw/interactive-articles/patel-redblobgames-secondary.md).

## Related

- [One diagram per concept](../concepts/one-diagram-per-concept.md)
- [Interaction vocabulary](../concepts/interaction-vocabulary.md)
- [Cost of interactivity](../concepts/cost-of-interactivity.md)
- [Anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)

## Diagram structure and project selection (strand: production-processes)
Diagram = controls, input, algorithm, output, visualisation; default to redraw-everything and re-run, then
optimise; timeboxed learning projects kept apart from scope-limited tutorials; pages treated as
"always-improving" ([note](../../raw/production-processes/redblobgames-making-of.md)). Generator
relevance: [llm-mirror-of-human-production](../concepts/llm-mirror-of-human-production.md).

## Stylesheet as design system (aesthetics strand)
Fluid measure token (66 characters), font-size derived from width, line-height 1.5x, one line of margin between blocks, a single `--hue` per page, serif body with sans headings. See [typography](../concepts/typography-for-long-form-reading.md) and [raw note](../../raw/aesthetics/red-blob-games-css.md).

## Teardown (2026-12-03)
Both tutorials were rendered and measured in a real browser
([hexagons note](../../raw/exemplar-teardowns/red-blob-and-distill-hexagons.md),
[A* note](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md)). They share one stylesheet: serif body
("Iowan Old Style" stack) at 20px / 30px in a 660px column (about 70 characters per line), one line (30px)
between paragraphs and around figures, sans headings on a red band, link and accent colour rgb(172,57,57), and
a font size that scales with the viewport (13.9px at 390px wide). Figures are at most the column width (A*: 660px
or half-width pairs; hexagons: 200-522px, often floated beside the text), mostly uncaptioned, introduced by an
instruction in the sentence above. The colour-coding of `q`/`r`/`s` across prose, code and diagrams in the
hexagon guide is now confirmed (green, blue, magenta), and A* binds `frontier`, `neighbors`, `reached`, start and
goal by colour and inline icon across prose, code and figure. Interaction is cheap and repeated: hover, toggles
inside sentences, radio buttons, step and scrub controls, dragging start, goal and walls. The hexagon guide is a
reference matrix (operation x coordinate system) that opens with scope, not a hook; A* is a one-change-per-section
narrative that opens with a working demo.

