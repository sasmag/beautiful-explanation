---
title: Markov Chains (Explained Visually)
author: Victor Powell, with text by Lewis Lehe
year: 2014 (index lists "EV 2 - 2014/11/07")
url: https://setosa.io/ev/markov-chains/
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03 (mobile also with `isMobile: true`). Measurements are `getComputedStyle` /
`getBoundingClientRect` values; the matrix hover was tested with the mouse. Screenshots inspected, not stored.
Earlier text-only note: [setosa-explained-visually](../interactive-articles/setosa-explained-visually.md).

## Summary
A short interactive explanation (about 760 words of page text including chrome) of Markov chains. It defines
the idea with a baby's states, shows an animated two-state chain, adds a linked transition matrix, contrasts
real weather data with a coin-flip simulation and a "sticky" two-state chain, names PageRank as a large
application, and ends with a playground. In the test the playground iframe stayed blank: it is loaded from an
`http://` URL inside an `https://` page (`http://setosa.io/markov/playground.html`), which browsers block as
mixed content (inference from the URL; the console was not checked).

## Key points
- Watch before touch, confirmed: the first figure (two-state chain A/B with a moving ball) has only a speed
  slider.
- Linked dual view, confirmed: diagram left, 3x3 matrix right (header cells coloured by state); hovering the
  P(B|A) cell fades the other arrows and leaves the A -> B arrow highlighted (screenshot). Each cell has its
  own slider (4 range inputs) and a live label "P(A|A): 0.50".
- One colour per state across every representation: d3 category10 blue rgb(31,119,180) and orange
  rgb(255,127,14) for A/B in the diagram, the matrix headers and cells, and for R/S in the animated weather
  letter sequences. The prose never names the colours.
- "Did you notice?" contrast: a real sequence of R and S (sticky), then a 50% coin-flip simulation (jumpy), then
  a two-state chain with 0.9 stay probability that reproduces the stickiness.
- Short and flat: one H1, no section headings, 10 paragraphs, 3 SVG figures (1000 x 230 each) plus the
  weather tickers and the playground iframe (1000 x 500).

## Short quotes (optional, each < 40 words)
- "So, in the matrix, the cells do the same job that the arrows do in the diagram."
- "Did you notice how the above sequence doesn't look quite like the original?"

## Measurements
Desktop (1280x900):
- Body text: `p` in Lato, sans-serif; 18px, line-height `normal` (about 22px measured between baselines in
  the screenshot, i.e. about 1.2), weight 300, rgb(34,34,34) on white. Column 1000px (x = 140). Characters
  per line: 95-127 (median about 104), far above the usual range.
- Paragraph margins 18px top and bottom.
- Title: H1 "Markov Chains" Lato 96px weight 400; "Explained Visually" as H3 24px weight 100 grey
  rgb(193,192,193); author line 18px. Tweet button under the title.
- Links: rgb(231,76,60) (red), underlined. Subscribe button in the same red.
- Figures: 3 SVGs 1000 x 230px (= text column, ratio 1.0); playground iframe 1000 x 500. No captions, no
  `figure` elements. Gap text-to-figure 18px (figures sit directly under the paragraph that introduces them).
- Controls: 3 speed sliders (browser-default range inputs, 129px), 4 cell sliders (69px), hover on matrix
  cells, links in the prose that load presets into the playground ("ex1, ex2, ex3 or generate one
  randomly").
- Animation: the chain diagrams and the R/S letter sequences animate continuously from load (letters scroll
  in and fade).
- After the content: mailing-list form and a Disqus comments iframe (with ads).

Mobile (390x844, isMobile):
- `meta viewport` is `width=1100`: the page lays out at 1,100px and is scaled to about 0.35x, so 18px text
  appears at roughly 6-7px (screenshot); the matrix sliders become tiny. Without mobile emulation the 1000px
  column overflows (`scrollWidth` 1,024).

## Structure
- Opening move: a definition with an everyday anchor ("a baby's behavior ... 'playing,' 'eating', 'sleeping,'
  and 'crying'"), then "A simple, two-state Markov chain is shown below."
- Sequence: definition -> two-state chain (watch) -> 4 transitions explained -> transition matrix linked to the
  diagram -> matrices grow quadratically -> real weather pattern -> coin-flip simulation -> "did you notice?"
  -> sticky chain -> PageRank -> playground -> project link, mailing list.
- Figure introduction: one sentence directly above ("A simple, two-state Markov chain is shown below.") and
  the paragraph after explains what was seen.
- Interaction: speed sliders from the first figure; hover and sliders on the matrix in the second; the reader
  is asked to notice a difference (third/fourth figure) rather than to manipulate; free play at the end with
  presets and validation (text turns red if rows do not sum to 1, per the page).
- Ending: playground and a pointer to a fullscreen version; no summary.

## Why it matters for this wiki
The short form measured: five beats, one colour per state across three representations, and a playground
that has since broken. Patterns:
- Confirms [linked dual view](../../wiki/patterns/linked-dual-view.md) (hover a matrix cell, its arrow
  highlights; verified) and [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) in
  figures only (the prose does not use the colours).
- Confirms [contrasting cases](../../wiki/patterns/contrasting-cases.md) and [wrong model made to fail](../../wiki/patterns/wrong-model-made-to-fail.md)
  (independent coin flips cannot produce the sticky real sequence; the chain fixes it).
- Confirms [guided path then sandbox](../../wiki/patterns/guided-path-then-sandbox.md) (watch-only first,
  presets in the playground), but the sandbox no longer loads over https: a longevity warning for embedded
  third-page widgets.
- Confirms [concrete hook](../../wiki/patterns/concrete-hook.md) weakly (everyday anchor inside the
  definition, no puzzle).
- Contradicts [page system from tokens](../../wiki/patterns/page-system-from-tokens.md) on measure (about 104
  characters per line, line-height about 1.2) and mobile (fixed 1100px viewport).
