---
title: Mike Bostock
type: entity
tags: [person, d3, scrollytelling, newsroom]
sources: [raw/data-storytelling/bostock-2014-how-to-scroll.md, raw/data-storytelling/vallandingham-2015-so-you-want-to-build-a-scroller.md, raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md, raw/data-storytelling/pearce-2016-chart-diary-and-tools.md]
updated: 2026-12-03
---
# Mike Bostock

Creator of the D3 JavaScript library, which most of the newsroom graphics in this strand are built with
(Pearce's diary and the Pudding posts use it throughout). In this strand he appears as the author of the
essay that set the rules for scroll-driven stories. The essay was read in full on 2026-12-03. Biography is
kept minimal: he was a graphics editor at the New York Times in 2014 (per Wikipedia) and announced his leave from the Times in May 2015 (per Wikipedia's citation of his tweet).

## "How To Scroll" (3 November 2014)

The essay introduces itself as "five rules for employing scrolling effectively". The five rule headings,
verbatim:

1. Prefer scrolling to clicking.
2. Allow rapid, incremental, reversible scrolling.
3. Provide instantaneous, consistent feedback.
4. Avoid unwanted disruptions.
5. Support standard keyboard controls.

Main points:

- Scrolling is linear and nearly effortless; clicking a tab or stepper "requires greater deliberation".
  Better still, avoid hiding content at all.
- Too much change to scrolling "risks confusing or frustrating readers" (scrolljacking). He argues against
  snapping scroll to fixed screens (over-sensitive wheel handling, lost scroll bar and keyboard) and for
  keeping native scrolling while the display adapts via position-fixed elements and scroll thresholds.
- "Rapid, incremental, reversible scrolls are more usable than slow, animated swipes."
- If nothing moves when the reader scrolls, the page feels laggy; keep some visible content scrolling
  normally at all times.
- Full-screen designs with no scrolling affordance fail because readers may not know they can scroll.
- Do not autoplay animation or video merely because it scrolled into view; cue it or isolate it.
- Do not break the standard keyboard shortcuts or browser history navigation.

## Reception

- Jim Vallandingham calls it "a wonderful set of best practices" and builds his scroller tutorial on it.
- Robert Kosara, arguing against scrollytelling in 2016, still tells readers who must scroll: "read - and
  heed - Mike Bostock's How to Scroll. But even better: don't." (checked against the post).
- [The Pudding](the-pudding.md)'s definition of scrollytelling ("does not alter scroll behavior, but simply monitors it") and
  Scrollama's design are consistent with the rules ([Scrollama](scrollama.md)).

## Why he matters here

The five rules are the acceptance criteria this wiki uses for scroll-driven output
([Scrollytelling](../concepts/scrollytelling.md)). Other relevant work (D3 itself, Observable, his essays
on visualising algorithms) was not researched in this strand and may be covered elsewhere in the wiki.

## To do

Bostock's other work (D3, Observable, visualising algorithms) is not covered in this strand.
