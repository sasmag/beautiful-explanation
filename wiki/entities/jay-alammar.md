---
title: Jay Alammar and The Illustrated Transformer
type: entity
tags: [person, static-illustration, machine-learning, progressive-zoom, slides]
sources: [raw/interactive-articles/alammar-2018-illustrated-transformer.md]
updated: 2026-12-02
---
# Jay Alammar and The Illustrated Transformer

Jay Alammar writes illustrated explanations of machine-learning models at https://jalammar.github.io/.
"The Illustrated Transformer" (2018, https://jalammar.github.io/illustrated-transformer/) became a
standard introduction to the architecture: its own header lists translations into many languages and use
in university courses, and it was later expanded into a book chapter
([note](../../raw/interactive-articles/alammar-2018-illustrated-transformer.md)).

It belongs in this strand as the control case: it is **not interactive**. It is prose plus static images
and two animated GIFs. Its success shows how much of what makes an explanation work is ordering and
picture design, not interaction.

## How the article is built

- **Progressive zoom.** Black box (sentence in, translation out), then encoders and decoders, then the
  stack, then inside one encoder, then the vectors that flow through it. One short paragraph and one image
  per level.
- **High level before detail, twice.** Self-attention gets an intuition section built on one sentence
  ("The animal didn't cross the street because it was too tired": what does "it" refer to?) before the
  arithmetic section.
- **Numbered micro-steps.** The calculation is given as first to sixth step, each with a figure, on a
  two-word input.
- **Same thing again in the denser notation.** After the per-vector walk-through the same computation is
  shown in matrix form, with the remark that this is how it is actually implemented.
- **Colour-coded vocabulary.** Terms in the prose are wrapped in classes ("encoder", "decoder", "context")
  so that a word has the colour of its box in the figures.
- **Honest simplification.** Captions say when a figure shrinks reality (512 dimensions drawn as 4 boxes).
- **Consolidation figures.** After several partial figures, one image gathers them ("put them all in one
  visual"); a recap section precedes the training discussion.
- **Density.** About one image per 125 words (4,600 words, 37 images in the source). Animation is used
  only twice, for the decoder producing output over time.
- **Voice.** First person, admits prior confusion, addresses the reader's likely state.

## Why it travels well

Each "paragraph + figure" unit is self-contained, so the article can be cut into slides or quoted figure
by figure in courses (assumption about cause; the course use itself is stated on the page). This is the
closest exemplar in the strand to this wiki's static and slide targets.

## Related

- [Progressive construction](../concepts/progressive-construction.md) (zoom is its top-down variant)
- [Linked representations](../concepts/linked-representations.md)
- [Anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)
- [Cost of interactivity](../concepts/cost-of-interactivity.md)
