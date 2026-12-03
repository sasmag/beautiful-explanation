---
title: Introduction to the A* Algorithm
author: Amit Patel (Red Blob Games)
year: 2014 (page states "Created 26 May 2014, updated Aug 2014, Feb 2016, Jun 2016, Jun 2020, Jul 2023")
url: https://www.redblobgames.com/pathfinding/a-star/introduction.html
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03. Values from `getComputedStyle` / `getBoundingClientRect`; screenshots inspected, not stored.

## Summary
A narrative tutorial (about 2,700 words of page text) that builds A* from breadth-first search by adding one
idea per section on the same kind of grid map: represent the map as a graph, breadth-first search, early
exit, movement costs (Dijkstra), heuristic (greedy best-first), then A* as the combination. Each step has an
animated or steppable canvas figure and the matching ten-line code, with variables coloured as in the figure.

## Key points
- Opening move: one sentence of definition, then an interactive result: "Move the blob (start point) and
  cross (end point) to see the shortest path found by the A* Algorithm", with inline icons of the blob and
  cross in the sentence, followed by the full-width map figure. Then a three-item list names the algorithm
  family, each with an icon of its frontier shape.
- Input/output framing before mechanism: "The first thing to do when studying an algorithm is to understand
  the data. What is the input? What is the output?" Inline buttons in those sentences ("this other one",
  "made of graph nodes and edges", "doorways into edges", "a pathfinding grid") switch the map figure
  between representations.
- Sequence: Representing the map -> Breadth First Search -> Early exit -> Movement costs -> Heuristic search
  -> The A* algorithm -> More. Each section adds exactly one change to the previous algorithm; the code is
  repeated with the changed lines highlighted in pale yellow.
- Colour-coded vocabulary across prose, code, inline icons and figure: `frontier` blue (rgb(64,106,191)),
  "a location"/`current` lighter blue, `neighbors`/`next` green (rgb(46,107,77)), `reached`/`came_from`
  brown (rgb(143,102,61)), `cost_so_far` plum (rgb(133,71,92)), `start` red with the blob icon, `goal`
  magenta with the cross icon. The step list for breadth-first search uses small tile icons that match the
  figure's tiles.
- Comparisons are side-by-side pairs or triples at half width (Without / With early exit; Breadth First
  Search / Dijkstra's Algorithm; Dijkstra / Greedy Best-First; Dijkstra / Greedy Best-First / A*), each with
  a short title label above.
- Ending: a "More" section of questions and answers ("What about optimal paths?", "What about
  performance?", "What about non-maps?"), stating the trade-offs between the algorithms, then links to
  further notes and what A* does not handle.

## Short quotes (optional, each < 40 words)
- "The first thing to do when studying an algorithm is to understand the data. What is the input? What is
  the output?"
- "Step through to see the expansion process:"

## Measurements
Desktop (1280x900):
- Same stylesheet as the hexagon guide: `p` "Iowan Old Style", Cambria, Georgia, serif, 20px / 30px,
  rgb(51,51,51) on white; single centred column 660px wide (left edge 310px); 65-78 characters per line
  (median about 71); 30px between paragraphs.
- H1 40px bold white on a dark red banner; H2 25px/30px bold white on a dark red band 810px wide that bleeds
  75px either side of the text column; no H3 in the body.
- Links rgb(172,57,57), underline tint rgb(214,194,194). Imperative instructions set in bold inside the
  paragraph ("Start the animation", "Step through to see the expansion process").
- Figures: 19 `figure` elements, 21 canvases and 1 image wider than 120px, no SVG. Widths: 660px (1.0x the
  text column) for single figures, 317-320px for pairs and triples. 30px above and below each figure (one
  line).
- Captions: 13 `figcaption`s, all short titles ("Breadth First Search", "Greedy Best-First"), 15px/16.5px
  Avenir Next stack, centred, set above the figure they name.
- Code: 10 `pre` blocks with dashed hairline rules above and below, no background, changed lines
  highlighted pale yellow; 6 inline icons inside prose and code.
- Controls: 5 range sliders used as time scrubbers, 15 buttons (Start animation, Step backward / forward,
  arrows), 4 inline text buttons in prose; drag of start, goal and walls on the canvas.

Mobile (390x844):
- `p` 13.9px / 20.85px, column 354px, 51-61 characters per line; H1 27.8px, H2 17.375px.
- Figures shrink to the column (354px; pairs 170px each, triples 121px); no horizontal overflow of the
  document. Slider and buttons stay under each figure and remain usable in the screenshot.

## Structure
- Opening move: working result first (drag start and goal, see the path), then a named family of
  algorithms, then input and output before any mechanism.
- Sequence of sections: one change per section on the same map type, each with figure + code diff.
- Figure introduction: the sentence ending in a colon directly above the figure states the action and what
  to watch ("Start the animation to see how the frontier expands more slowly through the forests ...:").
- Where interaction appears and what it asks: in every section; the reader drags start, goal or walls,
  scrubs or steps through the expansion, and is invited to break things ("Try opening a hole in the wall in
  various places"). Interaction is either input-to-output (drag) or time control (step, scrub, play).
- Ending: Q&A on trade-offs and scope, pointers onward; no recap figure.

## Why it matters for this wiki
The closest existing example of the narrative "build the algorithm one change at a time" form with
measured typography identical to the hexagon guide. Patterns:
- Confirms [one new thing per step](../../wiki/patterns/one-new-thing-per-step.md) (BFS -> early exit ->
  costs -> heuristic -> A*, highlighted code diffs).
- Confirms [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) in its strongest
  observed form (prose, code, inline icons and figure share colours and pictures).
- Confirms [input-output figure](../../wiki/patterns/input-output-figure.md) (the untouched hero already
  shows a path; instructions directly above) and [black-box zoom](../../wiki/patterns/black-box-zoom.md)
  in spirit (input and output named before the inside is opened).
- Confirms [contrasting cases](../../wiki/patterns/contrasting-cases.md) (matched side-by-side runs that
  differ in one rule).
- Consistent with [key-frame panels](../../wiki/patterns/key-frame-panels.md)' rule that motion is
  reader-driven (step buttons and scrub sliders), though it animates rather than showing numbered stills.
- Partly contradicts [concrete hook](../../wiki/patterns/concrete-hook.md): it opens with a working demo,
  not a puzzle; the demo itself is the hook.
