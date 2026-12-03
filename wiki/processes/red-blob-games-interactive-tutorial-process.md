---
title: Red Blob Games interactive tutorial process (Amit Patel)
type: process
tags: [process, interactive-tutorial, svg, diagram-design, making-of, algorithms]
sources: [raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/production-processes/redblobgames-making-of.md, raw/interactive-articles/patel-redblobgames-secondary.md, raw/aesthetics/red-blob-games-css.md]
updated: 2026-12-02
---
# Red Blob Games interactive tutorial process

How Amit Patel ([Red Blob Games](../entities/red-blob-games.md)) turns an algorithm into an interactive
explanation. Patel is the most thoroughly self-documented maker in this wiki: two "making of" pages rebuild a
tutorial step by step (line drawing, 2017, D3; circle drawing, 2022, Vue), plus notes on diagram structure
and small design decisions.

**Source quality: good.** Both making-of pages were read from their Org-mode sources (prose complete; live demos
and code listings not viewed); the diagram-structure page in full; other pages in part.

## Steps and artefacts

| # | Step | What happens | Artefact | Source |
|---|---|---|---|---|
| 0 | Project choice | Best pages came from topics used in real projects; tutorials are scope-limited and time-unlimited, learning projects time-boxed (1-2 weeks) and kept apart | topic | [making-of note](../../raw/production-processes/redblobgames-making-of.md) |
| 1 | Skeleton | Blank page template and one blank SVG; sometimes diagram first, sometimes text first | page | [line drawing](../../raw/interactive-articles/patel-2017-making-of-line-drawing.md) |
| 2 | Algorithm + static diagram | Algorithm logic kept apart from drawing logic; hard-code first, parameterise only when needed | working static diagram | line drawing |
| 3 | Make it interactive | "let the reader change the inputs to the algorithm and then I show the outputs"; redraw everything on every change ("Erase everything and draw from scratch") | interactive diagram (controls → input → algorithm → output → visualisation) | line drawing; [diagram structure](../../raw/production-processes/redblobgames-making-of.md) |
| 4 | Decompose into an explanation | "Great! Now I have an interactive diagram. But this isn't an explanation." Split by steps of execution or steps of the code; one diagram per concept | step list; one diagram per step | line drawing; [circle drawing](../../raw/interactive-articles/patel-2022-making-of-circle-drawing.md) |
| 5 | Layered diagrams | Each diagram assembled from visual layers (grid, track, points, handles, labels), each later diagram reusing earlier layers and adding one | layer set | line drawing |
| 6 | Controls: sliders first | Sliders (about 55 lines) before drag handles (about 130 lines); direct manipulation only when it clearly pays; scrubbable numbers in prose | controls | circle drawing |
| 7 | Finishing touches | Degenerate inputs, clamping, larger invisible hit areas, bolder handles than labels, translucent overlays, no grid borders, dynamic figcaption stating current values | polished page | line drawing; circle drawing |
| 8 | Keep improving | Pages treated as "always-improving like a single-author wiki"; redesigns after publication | revised page | making-of note |

Defaults he states: "documents, not apps" (start from HTML+SVG, JavaScript powers it); copy/paste diagrams and
let them diverge rather than abstract early ("makes my diagrams worse"); few build steps so pages stay
editable for ten to twenty years.

## Iteration and testing points
- **Interactive is not yet explanation**: the explicit gate between steps 3 and 4.
- **Year-later redesign**: the distance diagram kept red on the algorithm's output; over a year after publication
  he saw that "If distances are the main idea here, then distances should draw the reader's attention" and
  removed the red fill, coloured the distance numbers and drew the true circle (circle drawing).
- **Self-critique of colour**: "too many colors" on one page, fixed by one concept per step (Little Design Things,
  partial read).
- No reader testing is documented in the pages read.

## Hardest part
On his Diagram Design page (3 Nov 2022) he writes that the hard part used to be making diagrams interactive and
is now designing them ([entity page](../entities/red-blob-games.md); [secondary note](../../raw/interactive-articles/patel-redblobgames-secondary.md)).
His central diagram-design rule: name the one concept per diagram and give it the strongest visual weight; the
diagram code "is not the algorithm".

## What transfers to generating explanations (assumption)
- The **controls → input → algorithm → output → view** decomposition with redraw-everything is a code shape an
  LLM can emit reliably ([input-output figure](../patterns/input-output-figure.md)).
- The **interactive-or-explanation gate** becomes a lint item ([editorial lint pass](../patterns/editorial-lint-pass.md)).
- **One concept per diagram, accent on that concept**: [accent on grey](../patterns/accent-on-grey.md),
  [one diagram per concept](../concepts/one-diagram-per-concept.md),
  [one new thing per step](../patterns/one-new-thing-per-step.md) (layers added one at a time).
- **Sliders before drag**, plain HTML+SVG, no build step: sound defaults for single-file output
  ([single-file portability](../concepts/single-file-portability.md), [cost of interactivity](../concepts/cost-of-interactivity.md)).
- Colour matched between text and diagram: [colour-coded vocabulary](../patterns/colour-coded-vocabulary.md).

## Related
[Common shape](common-shape.md) · [Nicky Case process](nicky-case-explorable-process.md) ·
[Distill article process](distill-article-and-review-process.md) · [Reactive sentence](../patterns/reactive-sentence.md)
