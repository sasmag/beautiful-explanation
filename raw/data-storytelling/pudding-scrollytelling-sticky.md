---
title: Easier scrollytelling with position sticky
author: Elaina Natario and Russell Samora (The Pudding; Samora was formerly credited as Russell Goldenberg)
year: 2018 (June 2018, per the byline on the live page)
url: https://pudding.cool/process/scrollytelling-sticky/
type: article
accessed: 2026-12-03
fetched: full
---
Access note: first read 2026-12-02 from the source repository github.com/the-pudding/blog_scrollytelling-sticky
(template-data/copy.json, which holds the article copy); author and date were added on 2026-12-03 from the live page
pudding.cool/process/scrollytelling-sticky/. The three code listings (HTML, CSS, JS) are
separate partials and were not read; the two live demos were not run.

## Summary
A short technical post arguing that the hardest part of scroll-driven stories, keeping the graphic pinned
for the duration of its steps and releasing it afterwards, should be handed to CSS `position: sticky`
instead of JavaScript.

## Key points
- Names the pattern: the "sticky graphic pattern": the graphic scrolls into view, becomes stuck for a
  number of steps, then unsticks when the steps end.
- With `position: sticky` the pinning needs a couple of CSS lines; JavaScript is left with one job,
  detecting which step is active (any trigger library works: enter-view, Waypoints, Scrollama).
- A sticky element sticks only within the bounds of its parent, so one page can hold several independent
  scroll sections without them overlapping.
- Two layout variants are demonstrated: side-by-side (text column next to the graphic) and overlay (text
  boxes scroll over a full-width graphic).
- Why not JavaScript: scroll listeners can hurt performance and fall out of sync with fast scrolling, so the
  graphic jumps into place instead of locking smoothly.
- Graceful degradation: a browser without support leaves the element static in source order; `@supports
  (position: sticky)` allows a fallback layout.

## Short quotes
- "This means less bugs, less maintenance, and more happiness."

## Why it matters for this wiki
It reduces the pinned-graphic layout to plain HTML and CSS, which is what a generated single-file page
should use. The source-order fallback matters too: if the markup is text step, graphic, text step in
reading order, the page still reads correctly with scripts or sticky support missing.
