---
title: How to implement scrollytelling with six different libraries
author: Russell Samora, credited as Russell Goldenberg when the filenames were set (The Pudding)
year: 2017
url: https://pudding.cool/process/how-to-implement-scrollytelling/
type: article
accessed: 2026-12-02
fetched: partial
---
Access note: 2026-12-03 re-check of the live page confirmed the definition, the scrolljacking sentence, the
two goals, the January 2017 date and the November 2017 Scrollama update. First read from the source repository github.com/the-pudding/how-to-implement-scrollytelling
(index.html on master). The introduction and the first four library sections (Waypoints, ScrollStory,
ScrollMagic, graph-scroll.js) were read; the last two library sections and the conclusion were not. Demos
were not run.

## Summary
A January 2017 comparison of JavaScript libraries for building one specific layout: a chart that stays
fixed while blocks of text scroll past and tell it which state to show. The introduction contains a
definition of scrollytelling and its distinction from scrolljacking that later Pudding posts and the
Scrollama README build on. A November 2017 update announces the author's own library, Scrollama.

## Key points
- Definition: scrollytelling is when content, e.g. a graphic, is revealed or changed as the reader
  scrolls. It monitors scroll position; it does not alter scroll behaviour.
- Scrolljacking, by contrast, manipulates the browser's scroll mechanics with JavaScript and is "generally
  considered bad practice".
- Two goals of the reference implementation:
  1. "Scroll-to-trigger": a trigger element, here a block of text, tells the chart to update to a new state.
  2. The chart stays fixed while the text moves, and snaps back into the page flow when the section is
     entered and left, because the scroll-driven part is often not the entire story.
- Library notes: Waypoints (solid, well documented, debug add-on); ScrollStory (jQuery-based, used for some
  NYT projects, clear API, needs extra code for the fixed graphic); ScrollMagic (robust, no dependencies,
  sometimes janky); graph-scroll.js (D3 plugin by Adam Pearce, lightweight, the only one that implements
  the transition to and from a fixed graphic itself).
- Each implementation handles scrolling up as well as down: on leaving a step upwards, the chart is set
  back to the previous step.
- Update, November 2017: Scrollama, built on IntersectionObserver instead of scroll events, for
  performance.

## Short quotes
- "It does not alter scroll behavior, but simply monitors it."

## Why it matters for this wiki
Gives the canonical two-part definition of the sticky-graphic scroll pattern (trigger steps + pinned
graphic that releases at the end) and the requirement that every step be reversible. That is the minimal
contract a generated scroll explanation has to satisfy.
