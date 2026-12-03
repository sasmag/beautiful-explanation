---
title: Parable of the Polygons
author: Vi Hart and Nicky Case
year: 2014
url: https://ncase.me/polygons/
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03 (mobile also with `isMobile: true`). Measurements are `getComputedStyle` /
`getBoundingClientRect` values; the 19 same-origin iframes were inspected from inside. Panels were looked at
in screenshots, not played through. Screenshots inspected, not stored. Earlier text-only note:
[case-hart-parable-of-the-polygons](../explorable-explanations/case-hart-parable-of-the-polygons.md).

## Summary
A "playable post" (about 1,000 words) on Schelling's segregation model. The page is a single column of short
paragraphs alternating with 19 embedded canvases: small inline puzzles inside the text column, and six large
"playable" simulations on full-bleed dark bands. There are no headings at all. Yellow triangles and blue
squares with faces are the agents; each panel adds one rule, parameter or initial condition. It ends with
three numbered takeaways, sources and related work, donation links and translations.

## Key points
- Rhythm, measured: 14 body paragraphs and 19 figures, i.e. more figures than paragraphs; the vertical gap
  between consecutive paragraphs is 336-1,146px because a figure sits in almost every gap.
- Two figure sizes with a meaning: "mini" panels inside the 800px text column (250-810px wide, light
  background) show one rule or one case; "playable" panels on 1280px-wide bands in rgb(34,34,34), with the
  canvas 550-1050px wide, are the experiments.
- Instruction lines: every large playable is preceded by a bold, centred, 25px lower-case line that says what
  to do or look for: "run this simulation a few times. what happens?", "use the slider to adjust the shapes'
  individual bias:", "world starts segregated. what happens when you lower the bias?", "world starts
  segregated. what happens when shapes demand even the smallest bit of diversity?", "finally, a big ol'
  sandbox to play around in."
- The rule is shown as three labelled cases side by side (mini_unhappy, mini_happy, mini_bored: "unhappy: only
  1 out of 6 neighbors are like me", "happy: 2 out of 6 ... exactly 1/3", "meh: all neighbors are like me").
- Controls, from the iframes: drag a shape (all boards), "reset" on the mini panels, "START MOVIN'" and "NEW BOARD"
  buttons (red and grey, condensed type with icons) on the automatic boards, a bias slider labelled with a
  live sentence "i'll move if less than 33% of my neighbors are like me" (the number in red), a two-sided
  bias/anti-bias slider ("<10% or >80%"), and in the sandbox further sliders for triangle:square ratio and
  empty share. A live segregation-over-time graph sits beside each automatic board.
- Colour in prose is used once, decoratively (the rainbow-lettered "F R I E N D S H I P"); the shapes are
  referred to by name, not colour.
- Ending is explicit: "WRAPPING UP:" in 50px, three bold numbered lessons, a tiny closing animation, then a
  dark footer with sources (Schelling's "Dynamic Models of Segregation" and others), related reading, a list of translations and "Also Seen
  On" press links.

## Short quotes (optional, each < 40 words)
- "run this simulation a few times. what happens?"
- "See what doesn't happen? No change. No mixing back together."

## Measurements
Desktop (1280x900):
- Body text: `p` in the generic `sans-serif` (no web font), 22px / 30px (1.36), weight 100 declared; it
  rendered at normal weight on the test machine (no thin face available; screenshot). Black on
  rgb(238,238,238). Column 800px (x = 240). Characters per line: 56-79 (median about 72).
- Paragraph margins 22px; emphasis by bold full sentences ("Small individual bias can lead to large
  collective bias.") and italics.
- No H1-H4 on the page; the title lives in the intro canvas ("by vi hart + nicky case").
- Instruction lines: sans-serif 25px bold, centred.
- Figures: 19 iframes, each a canvas page: intro and outro 1280 x 550; 11 mini panels 250-810px wide (0.3-1.0x
  the text column) on the page background; 6 playables (manual 550 x 650, automatic 1050 x 600) on dark
  full-bleed bands (1.3x the text column). Captions: none; small labels are drawn inside the canvases (grey
  sans, red for the threshold number).
- Footer: dark band, text rgb(221,221,221), links rgb(153,153,153), 16-20px.
- Palette: yellow triangles, blue squares, red primary button, grey secondary button, dark bands; red for the
  live parameter in slider sentences.

Mobile (390x844, isMobile):
- No `meta viewport`: the page lays out at 1,040px and is scaled down to fit (about 0.375x), so 22px body text
  appears at roughly 8px and the shapes become small touch targets (screenshot). Without mobile emulation the
  800px column overflows a 390px window (`scrollWidth` 1,040).

## Structure
- Opening move: one bold sentence of premise ("This is a story of how harmless choices can make a harmful
  world."), then the characters ("50% Triangles, 50% Squares, and 100% slightly shapist").
- Sequence: characters -> one rule shown as three cases -> manual board ("just move them to random empty
  spots") -> result (segregated) -> neighbourhood mini panel -> automatic board with graph -> bold takeaway ->
  bias slider -> two mini boards at 33% vs 50% -> world starts segregated, lower bias: nothing happens -> one
  new rule (anti-bias) as a mini panel -> two-sided slider at large scale -> cooperation mini puzzle ->
  sandbox -> wrapping up.
- Figure introduction: a short paragraph that ends on a question or a "Well..." hand-off, then (for big
  panels) the bold instruction line, then the panel; the paragraph after starts by reacting ("And... our shape
  society becomes super segregated. Daaaaang.", "What's up with that?").
- Interaction: from the third figure on; the reader moves shapes by hand, then runs, compares, adjusts one
  slider, then two, then everything. Each prompt asks the reader to observe an outcome ("what happens?").
- Ending: numbered lessons that restate the three twists, then sources and onward links.

## Why it matters for this wiki
The measured template for the "simple rule -> surprising outcome -> lever" explorable. Patterns:
- Confirms [simulation as argument](../../wiki/patterns/simulation-as-argument.md),
  [one new thing per step](../../wiki/patterns/one-new-thing-per-step.md) and
  [guided path then sandbox](../../wiki/patterns/guided-path-then-sandbox.md) (sandbox last, explicit
  takeaways after it).
- Confirms [input-output figure](../../wiki/patterns/input-output-figure.md) ("the prose above says exactly
  what to do": an instruction line above every playable) and [contrasting cases](../../wiki/patterns/contrasting-cases.md)
  (unhappy/happy/meh; 33% vs 50% boards side by side).
- Confirms [cast and scene](../../wiki/patterns/cast-and-scene.md) (shapes with faces and moods) and
  [reactive sentence](../../wiki/patterns/reactive-sentence.md) in a variant: the slider's label is a live
  sentence with the number in red.
- Confirms [concrete hook](../../wiki/patterns/concrete-hook.md) in a story form (premise + characters, no
  importance claim).
- Partly confirms [predict then reveal](../../wiki/patterns/predict-then-reveal.md): prompts ask "what happens?"
  and set up an expectation ("Harmless, right?", "So yeah, just turn everyone's bias down to zero, right?"),
  but the reader does not commit a guess.
- Counter-example for [page system from tokens](../../wiki/patterns/page-system-from-tokens.md): no viewport
  meta, no web font, no headings; it works on desktop and degrades on phones.
