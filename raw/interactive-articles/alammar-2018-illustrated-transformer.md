---
title: The Illustrated Transformer
author: Jay Alammar
year: 2018
url: https://jalammar.github.io/illustrated-transformer/
type: example
accessed: 2026-12-02
fetched: partial
---
Access note: jalammar.github.io was unreachable; the post's Markdown source was read from
https://raw.githubusercontent.com/jalammar/jalammar.github.io/master/_posts/2018-06-27-illustrated-transformer.md.
Read closely up to "Matrix Calculation of Self-Attention", plus "The Beast With Many Heads", "The Decoder
Side", "Recap Of Training" and the ending; remaining sections by heading. The images themselves were not
seen; their roles are inferred from file names, captions and surrounding text.

Fact-check note: Fact-check 2026-12-03: the rendered page was fetched. The header lists translations (13 links) and "Featured in courses at Stanford, Harvard, MIT, Princeton, CMU and others" and an update that the post became a book; the rendered HTML has 40 img tags versus 37 in the Markdown source (so the density figure is approximate); section headings match. Still not viewed: the images.

## Summary
A static (not interactive) illustrated walkthrough of the Transformer architecture. Its method is
progressive zoom: begin with the model as one black box and open it one level at a time, a new picture at
every level, carrying one tiny concrete example through the numeric details.

## Key points
- Section order: A High-Level Look; Bringing The Tensors Into The Picture; Now We're Encoding!;
  Self-Attention at a High Level; Self-Attention in Detail; Matrix Calculation of Self-Attention; The Beast
  With Many Heads; Representing The Order of The Sequence Using Positional Encoding; The Residuals; The
  Decoder Side; The Final Linear and Softmax Layer; Recap Of Training; The Loss Function; Go Forth And
  Transform.
- Density: about 4,600 words in the source file and 37 image tags (counted from the source), so roughly
  one picture per 125 words. Two of the images are animated GIFs, both in the decoder section where a
  process unfolds over time.
- Zoom sequence at the start: black box (sentence in, translation out) -> encoders and decoders -> stack of
  six -> inside one encoder (two sub-layers) -> vectors flowing through. Each step is one short paragraph
  plus one image.
- High-level before detail for the hard part: "Self-Attention at a High Level" uses the sentence "The
  animal didn't cross the street because it was too tired" and the question what "it" refers to, before
  any arithmetic.
- Detail is given as numbered steps (first step ... sixth step), each with its own figure, on a two-word
  input ("Thinking Machines"), then restated in matrix form.
- Colour-coded vocabulary: the Markdown wraps terms in spans with classes such as "encoder", "decoder",
  "context" so that words in the prose take the colour of the corresponding element in the figures.
- Figures simplify dimensions and say so in the caption (512-dimensional embedding drawn as 4 boxes, 64 as
  3 boxes).
- Consolidation figures: after multi-head attention, "Let me try to put them all in one visual"; a
  "Recap Of Training" section with a toy six-word vocabulary.
- Admits the reader's likely state in first person ("I had personally never came across the concept").
- Ends with next steps and a reading list.
- Reach: the page header lists translations into many languages and use in courses at Stanford, Harvard,
  MIT and others; later expanded into a book chapter and a short course (per the page's own update notes).

## Short quotes (optional, each < 40 words)
- "Let's begin by looking at the model as a single black box."
- "Don't be fooled by me throwing around the word \"self-attention\" like it's a concept everyone should be
  familiar with."

## Why it matters for this wiki
Proof that a widely adopted visual explanation needs no interactivity: only a strict zoom order, one image
per conceptual step, a single tiny running example and consistent colour between text and figure. This is
the most directly reproducible structure for static and slide outputs, and each "step + figure" unit maps
one-to-one onto a slide.
