---
title: Hashing
author: Sam Rose (samwho.dev)
year: 2023 (page states 2023-05-24, updated 2026-10-25)
url: https://samwho.dev/hashing/
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03. Measurements are `getComputedStyle` / `getBoundingClientRect` values, including inside the Lit
web components' shadow roots; screenshots inspected, not stored. Same stylesheet as the
[load balancing note](explainer-blogs-samwho-load-balancing.md); only differences are repeated here.

## Summary
An explanation of hash functions (about 3,400 words of page text, page height about 21,900 px at 1280 wide):
what a hash function is, how to judge one (uniform distribution on a grid, avalanche effect), why it matters
(a hash map implemented step by step in JavaScript), how collisions can be manufactured (HashDoS) and how
seeds help, and finally what murmur3 looks like inside. Two named functions run through the whole piece:
`murmur3` (good) and `stringSum` (bad), each with its own colour in prose and figures. A cartoon husky,
"Haskie", voices the reader's objections in four full-bleed asides.

## Key points
- Running pair as the spine: `murmur3` and `stringSum` are compared on every figure (grid, avalanche,
  histogram, hash map, collision table). Their code-chip colours (murmur3 green, oklch 0.528 0.110 165;
  stringSum orange, oklch 0.557 0.153 48) are the line and cell colours in the figures (histogram screenshot:
  green solid line murmur3, orange dashed stringSum).
- Three datasets reused throughout: 10,000 random strings, the numbers 1 to 10,000, 10,000 common English
  words, so each new view is a contrast on familiar inputs.
- Figures start in their end state ("The grid shows the end state by default, but you can move the slider
  back"), so the untouched figure already shows the point.
- Term chips bind examples across text and figure: input keys in blue (rgb 0,114,178), hash outputs in
  magenta (oklch 0.557 0.118 346), in a list of nine word -> number pairs (e.g. "to" then 3).
- A Socratic character: Haskie (4 asides, each a full-bleed grey band wider than the column, with a drawing
  and an italic serif quote) asks the question a reader would ask ("aren't we going to create lots of
  collisions that aren't actually collisions?"); the next paragraph answers it.
- Wrong models made to fail: a "hash function" that always returns 0 is shown first as "useless"; stringSum
  looks fine on sequential numbers in the hash map, then fails with 90%+ collisions on the three datasets.
- Code is part of the explanation: 10 `pre` blocks (monospace 18.67px / 28px on rgb 245,245,244) build a hash
  map method by method; `<s-coderef>` buttons in the prose highlight a line in the code.
- Small delight details: a hero of 32 clickable bits with flip sounds and a mute toggle; the dog can be petted
  (button "Pet dog").

## Short quotes (optional, each < 40 words)
- "This is what a good hash function looks like. It isn't perfect, there's bright bits and dark bits, but broadly speaking it's quite uniform."
- "Well this is embarassing." (sic, after stringSum's avalanche demo)

## Measurements
Desktop (1280x900):
- Body: same as load balancing (Seravek stack 18.67px / 28px, column 748px). Characters per line over 15
  paragraphs: 67-96 (median about 80).
- Headings: serif stack as load balancing; 8 H2, 1 H3 ("The avalanche effect", 24px / 28.8px).
- Figures (custom elements, all 748px wide = column): 2 modulo grids (Back/Next buttons + range slider), 5
  hash-distribution grids (play, reset, range), 2 avalanche bit rows (8 clickable bits + "flip random bit"),
  1 avalanche histogram (3 radio buttons: Random / Numbers / Words), 4 hash-map figures ("Add pair" and
  reset), 1 seed comparison (seed slider, 748 x 776px), 1 interactive hero (32 bit buttons), 4 Haskie asides,
  2 code-line reference buttons. Total about 18 explanatory figures plus 4 asides.
- Chart styling (histogram screenshot): title bar "Avalanche bit flip distribution" in monospace bold, axis
  labels and ticks in monospace, horizontal grid lines, legend top right inside the frame, segmented buttons
  below the plot; frame 1px hairline, rounded corners, off-white fill.
- Haskie aside: full-bleed band (wider than the column) in light grey, label "HASKIE SAYS..." in small caps,
  drawing left, quote in italic serif about 22px.
- No captions; figures are introduced by an instruction paragraph ("Click an input bit to flip it, or use
  flip random bit to choose one at random").

Mobile (390x844):
- Column 358px, 36-45 characters per line, no horizontal overflow; grids and charts scale to the column.

## Structure
- Opening move: ubiquity ("You benefit from hash functions every day ... databases ... data structures ...
  security"), then the question "what is a hash function, and how do they work?", then a three-part road map.
  A clickable bit-flipping hero sits above the title.
- Sequence: definition -> the useless "return 0" function -> what makes one good (collisions; modulo onto a
  16-cell grid; ideal vs realistic grid) -> Haskie objection -> murmur3 vs stringSum on three datasets ->
  avalanche effect (bit rows, histogram) -> why it matters (hash map built in code, then animated) -> stringSum
  looks fine, Haskie triumphant, then fails on collision table -> manufactured collisions and seeds -> murmur3
  internals -> playground link -> conclusion with further reading -> acknowledgements.
- Figure introduction: instruction paragraph above, interpretation paragraph below; the same three datasets
  and two functions in every figure.
- Interaction: from the hero; reader clicks bits, steps a slider through outputs, scrubs grids, adds pairs to
  a hash map, drags a seed slider. Mostly direct manipulation with immediate output.
- Ending: summary sentence of what was covered, what was left out (cryptographic hashing, other use-cases),
  three annotated further-reading links, a separate playground page, acknowledgements.

## Why it matters for this wiki
Shows a good-vs-bad pair carried through every figure as the backbone of an explanation, and a character who
asks the reader's questions. Patterns:
- Confirms [contrasting cases](../../wiki/patterns/contrasting-cases.md) (murmur3 vs stringSum on the same
  three datasets, every time) and [wrong model made to fail](../../wiki/patterns/wrong-model-made-to-fail.md)
  (stringSum looks fine, then fails).
- Confirms [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) (function colours shared
  by code chips, grids and chart lines; key/hash chips).
- Confirms [input-output figure](../../wiki/patterns/input-output-figure.md) in its strict form: the untouched
  figure shows the end state; the slider lets the reader go back.
- Confirms [cast and scene](../../wiki/patterns/cast-and-scene.md) as a variant: one character voices the
  reader rather than personifying system components.
- Confirms [minimal running example](../../wiki/patterns/minimal-running-example.md) (same small datasets and
  two functions throughout) and [guided path then sandbox](../../wiki/patterns/guided-path-then-sandbox.md)
  (playground at the end, on a separate page).
- Contradicts [concrete hook](../../wiki/patterns/concrete-hook.md) partly: opens with an importance claim
  ("Hash functions are everywhere"), though the interactive hero offers something to play with first.
