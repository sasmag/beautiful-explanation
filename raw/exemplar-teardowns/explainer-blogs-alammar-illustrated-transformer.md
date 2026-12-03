---
title: The Illustrated Transformer
author: Jay Alammar
year: 2018 (page footer: "Written on June 27, 2018"; later updates on the page: July 2020, 2025)
url: https://jalammar.github.io/illustrated-transformer/
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03 (the page never reached "network idle" because of embeds; measured after the load event plus 3 s).
Measurements are `getComputedStyle` / `getBoundingClientRect` values; screenshots inspected, not stored.
Extends the earlier text-only note [alammar-2018-illustrated-transformer](../interactive-articles/alammar-2018-illustrated-transformer.md).

## Summary
A static illustrated explanation of the Transformer architecture: prose plus 36 raster figures (34 PNG, 2
animated GIF) inside the article, no interactive controls. It descends from a black box to the arithmetic of
self-attention on a two-word example, then back out to the decoder, the output layer and training. The page
has grown: a header with discussion links and a long list of translations, a 2025 note and YouTube embed for a
follow-up course, a July 2020 correction about positional encoding, and a newsletter embed.

## Key points
- Progressive zoom confirmed in the rendered order: black box -> encoders/decoders -> stack -> one encoder
  (self-attention + feed-forward) -> decoder layers -> vectors -> self-attention on "Thinking Machines".
- Colour-coded vocabulary confirmed in the rendered page: in the prose, "query vector", q1 and WQ are purple
  rgb(179,106,226); "key vector", k1, k2 and WK orange rgb(243,144,25); WV blue rgb(92,188,233); X and "#1"
  green rgb(112,191,65). The figures use the same hues (screenshot of the score figure: green x, purple q,
  orange k, blue v; the score number in yellow-green). The CSS class names are `encoder`, `decoder`,
  `context`, `step_no` and do not match the meaning of the colours in this post (class names reused from an
  earlier post; assumption).
- Numbered micro-steps in bold in the prose ("The **second step** ...", "The **third and fourth steps** ...").
- Captions carry the simplification notes and the "what to see": 18 captions in grey; e.g. "Each word is
  embedded into a vector of size 512. We'll represent those vectors with these simple boxes."
- Same instance throughout: the input "Thinking Machines" in the attention walk-through, "je suis étudiant"
  -> "i am a student" in training, "merci" -> "thanks" for the loss.
- A consolidation figure after the multi-head section ("Let me try to put them all in one visual so we can
  look at them in one place").
- Motion used twice (decoding GIFs), where the content is the step-by-step output over time.

## Short quotes (optional, each < 40 words)
- "Let's begin by looking at the model as a single black box."
- "Let me try to put them all in one visual so we can look at them in one place"
- "In this post, we will attempt to oversimplify things a bit and introduce the concepts one by one" (stated near the top)

## Measurements
Desktop (1280x900):
- Body text: `p` in Helvetica, Arial, sans-serif; 18px / 25.2px (line-height 1.4); colour rgb(34,34,34) on
  white. Column 940px (x = 170). Characters per line over 15 paragraphs: 72-117 (median about 105), i.e.
  well above the usual 45-75 range.
- Paragraph spacing: 15px top and bottom margins (gap 15px).
- Headings: H1 "The Illustrated Transformer"; 15 H2 in "Helvetica Neue", Helvetica, Arial, 24px / 40.8px bold,
  24px above, 15px below, rgb(34,34,34). Site name H1 28px weight 300, letter-spacing 1px.
- Links: rgb(65,131,196), no underline.
- Inline code: "Bitstream Vera Sans Mono", Courier, monospace, 18px, rgb(199,37,78) on rgb(249,242,244) (the
  Bootstrap-style pink code chip).
- Figures: 36 content images (plus a 200px author avatar); widths 418-940px, of which 14 at the full 940px column, 5 at 600px in a
  left-aligned `img-div`, the rest 418-893px centred. Ratio to column: 0.44-1.0. No borders, no shadows.
  Two iframes (YouTube 560 x 315, newsletter).
- Captions: 18, set as text inside the figure div below the image: 15.3px, rgb(153,153,153), centred under
  full-width figures (13) and left-aligned under the 600px figures (5). No "Figure n" numbering. 18 figures
  have no caption and rely on the sentence above.
- Spacing around figures: irregular; 15-120px above, 20-580px below (whitespace inside the PNGs adds to it).
- Figure palette (screenshots): pastel fills (light green, lilac, peach, light blue boxes) with saturated
  labels in the same hue, grey sans labels, thin black frames to group a word's column.
- Interaction: none in the article (85 pointer-cursor elements are links). The interactive attention
  visualisation is outsourced to a linked Tensor2Tensor notebook.

Mobile (390x844):
- Column 370px (10px margins), 18px / 25.2px, 32-46 characters per line. H2 line-height drops to 33.6px.
- Every figure scales to 370px wide (no horizontal scroll). Raster labels shrink with the image: a 940px
  figure is shown at 0.39x, so 20px labels render at roughly 8px (screenshot of the score figure: labels
  legible only with effort).

## Structure
- Opening move: link to the previous post (Attention), a one-sentence statement of what this post covers (the
  Transformer, a model that uses attention to speed up training; paraphrased), pointers to the paper and code, a
  2025 course note. Then "A High-Level Look": the black box.
- Sequence of sections: A High-Level Look -> Bringing The Tensors Into The Picture -> Now We're Encoding! ->
  Self-Attention at a High Level (the "it" sentence) -> Self-Attention in Detail (six steps on two words) ->
  Matrix Calculation -> The Beast With Many Heads -> Positional Encoding -> The Residuals -> The Decoder Side ->
  The Final Linear and Softmax Layer -> Recap Of Training -> The Loss Function -> Go Forth And Transform ->
  Acknowledgements.
- Figure introduction: a sentence ending in a colon or "like this:" leads straight into the image; a grey
  caption below adds the reading hint or simplification; the next paragraph moves on.
- Interaction: none; the reader's work is following the colour-coded labels across sentence, figure and
  caption.
- Ending: "I hope you've found this a useful place to start", a list of next steps (paper, talk, notebook,
  repo), a list of follow-up papers, acknowledgements.

## Why it matters for this wiki
The static control case, now measured: it works despite a wide 105-character measure and raster figures that
shrink badly on phones, which points at sequencing and colour binding as the load-bearing parts. Patterns:
- Confirms [black-box zoom](../../wiki/patterns/black-box-zoom.md) (one paragraph and one picture per level,
  same names at every level).
- Confirms [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) (q/k/v/x colours in prose
  and figure; checked in the rendered page).
- Confirms [minimal running example](../../wiki/patterns/minimal-running-example.md) ("Thinking Machines") and
  [flagged simplifications and sources](../../wiki/patterns/flagged-simplifications-and-sources.md) (captions
  name the shrinkage, a dated correction note on positional encoding).
- Confirms [one new thing per step](../../wiki/patterns/one-new-thing-per-step.md) with a consolidation figure.
- Confirms [key-frame panels](../../wiki/patterns/key-frame-panels.md): stills for the computation, motion only
  for decoding over time.
- Contradicts the measure rule in [page system from tokens](../../wiki/patterns/page-system-from-tokens.md):
  about 105 characters per line on desktop, and figure text that scales below legibility on mobile; the
  page is admired regardless (the fault the pattern prevents is real but evidently not fatal).
- Contradicts [concrete hook](../../wiki/patterns/concrete-hook.md): no puzzle at the top; the "it" sentence
  hook appears only in the fourth section.
