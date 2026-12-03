---
title: "Making of: Line drawing tutorial"
author: Amit Patel (Red Blob Games)
year: 2017
url: https://www.redblobgames.com/making-of/line-drawing/
type: article
accessed: 2026-12-02
fetched: full
---
Access note: redblobgames.com was not reachable; the page's Org-mode source was read in full from
https://raw.githubusercontent.com/redblobgames/making-of-line-drawing/master/index.org. The embedded step
demos (iframes) and included code files were not viewed.

Fact-check note: Fact-check 2026-12-03: the rendered page confirms D3.js v4, SVG over Canvas/WebGL, Tangle credit and "only 8 lines of code". The page says the first half of the tutorial is recreated; the number of saved steps (thirteen) was not re-counted.

## Summary
Patel rebuilds the first half of his line-drawing tutorial in thirteen saved steps to show the process
behind his interactive tutorials, using D3 v4 and SVG. The page is itself "an interactive tutorial about
making interactive tutorials". It shows how a working algorithm becomes an interactive diagram and then,
by splitting it into conceptual steps, an explanation.

## Key points
- Three stages, stated explicitly: (1) algorithm plus static diagram works; (2) reader can change inputs,
  now it is interactive; (3) "But this isn't an explanation", so break it into steps.
- Default interaction: let the reader change the inputs of the algorithm and show the outputs (here: drag
  the two endpoints).
- Two ways to decompose an algorithm for explanation: steps of the execution (used for his A* intro) or
  steps of the code (used here: lerp of numbers, lerp of points, number of steps, snap to grid). One
  diagram per step.
- Start order varies: sometimes diagram first then text, sometimes the reverse.
- Hard-code first (grid size, pixel values), parameterise only when needed.
- Separate algorithm logic from drawing logic; a redraw function called on every input change.
- Diagrams are built from visual layers (grid, track, interpolation points, drag handles, labels), each
  with create and update code; a diagram is assembled by choosing layers. Each later diagram reuses the
  earlier layers and adds one.
- No generic framework: the layer system is a few lines written per tutorial ("only 8 lines of code").
- Scrubbable numbers in prose (drag a number left/right), credited to Bret Victor's Tangle.
- Finishing touches list: handle degenerate inputs (zero-length line); clamp dragging to the grid; HSL
  colours starting at hsl(h,50%,50%); bolder look for interactive handles than for minor labels; do not
  draw grid borders; translucent overlays so lower layers stay visible; invisible larger hit area behind a
  small visible handle; larger touch targets; cursor change plus drop shadow as affordance.
- SVG chosen over Canvas/WebGL because DOM libraries make it easy to work with.
- Source is public domain.

## Short quotes (optional, each < 40 words)
- "What I most often do for interaction is let the reader change the inputs to the algorithm and then I
  show the outputs."
- "Great! Now I have an interactive diagram. But this isn't an explanation."
- "Sometimes it's easier to keep the hack than to try to build a general abstraction that's only used once."

## Why it matters for this wiki
The most explicit first-person production recipe in the strand, and directly executable by a code
generator: page skeleton, one SVG, algorithm, drag handles on inputs, redraw, decompose into steps, one
layered diagram per step, polish checklist. The distinction between "interactive" and "explanation" is a
useful quality gate.
