---
title: Scrollama README (v3.2.0)
author: Russell Samora (earlier Russell Goldenberg)
year: version 3.2.0; release year not stated in the README
url: https://github.com/russellsamora/scrollama
type: docs
accessed: 2026-12-02
fetched: full
---
Access note: README read from raw.githubusercontent.com/russellsamora/scrollama/main/README.md. The linked
example pages (russellsamora.github.io) were not reachable.

## Summary
Scrollama is a small JavaScript library for scroll-driven stories. It detects which "step" element has
crossed a trigger line in the viewport using IntersectionObserver and calls back; everything visual is left
to the author. The README documents the API, lists standard layouts and a set of published stories that
use it.

## Key points
- Stated motivation: scrollytelling is complicated to implement and hard to make performant; the library
  offers a simple interface and uses IntersectionObserver in favour of scroll events.
- Model: an ordered list of step elements; an `offset` (0 to 1 of viewport height, or pixels; default 0.5)
  defines the trigger line.
- Callbacks: `onStepEnter` and `onStepExit` receive `{ element, index, direction }` with direction "up" or
  "down"; `onStepProgress` gives 0 to 1 progress through a step when `progress: true`.
- Since 2.0 the library no longer handles pinning the graphic; it tells authors to use CSS
  `position: sticky` and links The Pudding's post on it.
- Listed example layouts: basic step triggers; progress; sticky graphic side by side; sticky graphic with
  text overlay; custom per-step offset; a mobile pattern that uses a pixel offset so the trigger does not
  jump when scroll direction changes; iframe embed.
- Tip: avoid viewport-height units (vh) in CSS, because scrolling on mobile changes vh and fires resize.
- "Scrollama in the wild" lists stories from ProPublica, The Pudding ("Women's Pockets are Inferior",
  "Life After Death on Wikipedia"), Politico, The Washington Post, Vox, The Wall Street Journal, Science,
  elDiario.es, Stuff, plus individual authors (Jared Wilber's "The Permutation Test", Nadieh Bremer).
- Alternatives named: GSAP ScrollTrigger, Waypoints, ScrollMagic, graph-scroll.js, ScrollStory, enter-view.

## Why it matters for this wiki
The API is the smallest useful abstraction of a scroll-driven explanation: steps, a trigger line, enter and
exit with direction, optional progress. A generator can target exactly this shape (an ordered list of
steps, each naming a graphic state) whether or not it uses the library. The "in the wild" list is a ready
set of exemplars across newsrooms.
