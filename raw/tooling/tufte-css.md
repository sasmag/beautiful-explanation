---
title: Tufte CSS
author: Dave Liepmann (now an Edward Tufte project)
year: 2026
url: https://edwardtufte.github.io/tufte-css/
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Documentation page that is itself a Tufte CSS demo.

## Key points
- Styles web articles with Tufte's ideas: simplicity, sidenotes, tight integration of graphics and text, careful typography (ET Book fonts).
- Setup: copy tufte.css and et-book fonts; `<article>` with `<section>`; h1 title, h2 sections, h3 only. Heading advice (confirmed in the docs source 2026-12-03, in a passage that uses a block quote about the Feynman lectures covering all of physics in 1800 pages): "If you feel the urge to reach for a heading of level 4 or greater, consider redesigning".
- Features on page: sidenotes (no jump to page foot), margin notes, epigraphs, full-width figures.
- Authors' caveat: "The web is not print"; it is "a starting point, not a design goal".

## Why it matters for this wiki
Smallest-effort route to an editorial look in generated HTML: one stylesheet, semantic markup, sidenote layout that supports text-figure integration.
