---
title: Red Blob Games "making of" pages and Amit Patel interviews
author: Amit Patel (Red Blob Games); interview by Bobbie Chen
year: 2017-2022
url: https://www.redblobgames.com/making-of/diagram-structure/
type: article
accessed: 2026-12-02
fetched: partial (diagram-structure read in full; line-drawing making-of first sections; "Little Design Things" first part; "Ten Years" post; Digital Seams interview first half)
---
## Summary
Patel documents how he builds interactive tutorials, and how he chooses and sustains projects.

## Key points
- Structural model of an interactive diagram: controls -> input -> algorithm -> output -> visualisation.
  Advice: start with the easiest strategy, "erase everything and draw from scratch" and "run the algorithm
  again each time"; optimise only when too slow. Manual linking of dependent diagrams was error prone (hexagon
  page), leading to an observer pattern and later reactive approaches.
- Line-drawing making-of: begins with a blank page template and one blank SVG; sometimes diagram first,
  sometimes text first; layered diagrams (SVG layers stacked) with draggable handles and scrubbable numbers.
- Design heuristics collected in "Little Design Things": inline legends (small SVG in the text), colours in
  text/code matched to diagram, negative space instead of borders; admits "too many colors" on BFS page and
  suggests one concept per step.
- Project selection: his best pages came from topics used in real projects; learning projects are
  timeboxed (1-2 weeks, scope unlimited) and kept apart in /x/; tutorial projects are scope-limited,
  time-unlimited.
- From a search summary (not read in the page): early on making diagrams interactive was the hard part,
  later designing the diagrams was harder (unverified here).
- Treats published pages as "always-improving like a single-author wiki".

## Short quotes (optional, each < 40 words)
- "Erase everything and draw from scratch" is listed as the easiest approach to updating (from the diagram-structure post).

## Why it matters for this wiki
Gives a decomposition of one interactive diagram into state, algorithm and view that a generator can emit,
and the "redraw everything" default is the right simplicity for LLM-written code. Relates to
wiki/entities/red-blob-games.md.
