---
title: Red Blob Games design notes and interviews (search results only)
author: Amit Patel; Bobbie Chen (interviewer)
year: 2021-2026
url: https://www.redblobgames.com/making-of/little-things/
type: article
accessed: 2026-12-03
fetched: partial
---
Access note (original, superseded by the update below): none of these pages could be fetched (redblobgames.com, simblob.blogspot.com and the
interview host were unreachable). Content below is from web-search summaries and from how Patel's own
making-of pages (read in source) refer to them. Treat every point as (unverified) unless it cites the
making-of notes.

Related URLs seen in search results, not fetched:
- https://www.redblobgames.com/making-of/little-things/
- https://www.redblobgames.com/making-of/diagram-structure/
- https://www.redblobgames.com/making-of/diagram-design (title "Diagram Design", dated November 2022 per search)
- https://simblob.blogspot.com/2021/04/redesigning-my-circle-diagrams-part-2.html
- https://simblob.blogspot.com/2022/03/ten-years-of-red-blob-games.html
- https://www.redblobgames.com/pathfinding/a-star/making-of.html

## Fact-check update (2026-12-03)
Fetched directly: little-things, diagram-structure, diagram-design (dated 3 Nov 2022 on the page), the ten-year retrospective (blog post dated 28 Mar 2022) and the A* making-of URL (HTTP 200, not read in detail). Corrections:
- The claim "the hard part used to be making diagrams interactive; now it is designing them" is NOT in the ten-year retrospective. It is the opening of the Diagram Design page (3 Nov 2022): "When I started making interactive diagrams the hard part was making them interactive. ... Now the problem is designing the diagrams." The retrospective says Red Blob Games began in late 2011 and recounts earlier Java/Flash experiments and a 2007 post.
- "Little things" has anchors including #negative-space, #arrows, #interactivity, #hit-area, #touch-events, #easy-sliders, #islands-of-interactivity, #hsl-color (page ids checked).
- Diagram Structure: a diagram is a flow of controls -> parameters/input -> algorithm -> output -> visualisation; examples from the probability and hexagon pages.
- The Bobbie Chen interview and the hexagon-guide colour-coding claim were not re-checked and stay (unverified).

## Summary
Patel maintains a set of "making of" pages about his craft. Search summaries indicate recurring themes:
small design elements (colour, shape, controls, constrained drag handles), deciding what the reader may
vary, and separating output diagrams from calculation diagrams.

## Key points
- "Little things" page (anchors checked): a list of small design elements he uses in diagrams, including
  negative space, arrows, interactivity details and avoiding a site build step. Section anchors
  #negative-space, #arrows, #interactivity and #site-build-reduce are confirmed by links in the
  circle-drawing making-of source.
- (unverified) 2021 "Redesigning my circle diagrams" posts: good interactive design depends on deciding
  what the reader can change and what stays fixed; a separate output diagram worked better than mixing
  calculations and results. The circle-drawing making-of confirms he cites these posts for "when I build
  the abstraction first, it makes my diagrams worse".
- (unverified) Hexagonal grids guide: the three axes are colour-coded and the same colours are used for
  the variables in text and code.
- (unverified) A* making-of page: the work is messy and exploratory; no single approach for every tutorial.
- Diagram Design page (3 Nov 2022, checked): the hard part used to be making diagrams interactive; now it is designing them. (Earlier attributed wrongly to the ten-year retrospective.)
- (unverified) Interview with Bobbie Chen, "Amit Patel on making things": the biggest factor in choosing a
  project is whatever he is interested in at the time.

## Why it matters for this wiki
Pointers for a follow-up ingest once the hosts are reachable. The retrospective claim, if confirmed,
matters for this wiki's premise: when implementation gets cheap, diagram design becomes the bottleneck.
