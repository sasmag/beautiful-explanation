---
title: ProPublica Data Style Guide (news apps and graphics)
author: ProPublica news applications team
year: not stated
url: https://github.com/propublica/guides/blob/master/news-apps.md
type: docs
accessed: 2026-12-02
fetched: partial
---
Access note: read from raw.githubusercontent.com/propublica/guides/master/news-apps.md. Sections read:
Asterisks, Browsers, Charts, Hovers, Legends, Maps, News Applications vs. Graphics, Top Matter. The other
sections (numbers, dates, style minutiae) were only seen as headings.

## Summary
An alphabetical house style guide for data graphics and news applications. Most entries are copy-style
rules; a handful state design rules about chart choice, hover, legends, maps and the introductory text
above a graphic.

## Key points
- Hovers: requiring a hover for further detail is acceptable, but not when the reader needs to see more than
  one hovered value at the same time to understand the graphic. Hovers inside running text need a visible
  symbol. Use hovers instead of asterisks and footnotes on screen.
- Touch: every hover and click event should have an analogous touch or swipe event.
- Legends: label items directly where possible; otherwise the legend must be visible whenever the chart is,
  and in the same order as the chart.
- Charts: bar for discrete quantities; stacked bar for categories and subcategories; line for continuous
  variables such as time; scatterplot for correlation; pie only for a part-to-whole with at most two
  elements; no 3-D, no donuts; say so when showing interpolated or predicted data; no partial years in
  annual trends.
- Maps: only when geography is an important variable; a map must not just reproduce population; avoid
  bubble maps.
- "Top matter" (called "guff" in-house): explanatory copy at the top, no more than four or five lines, which
  must (1) give enough background to understand the purpose, (2) tell the reader how to start using any
  interactivity, (3) say where the related story is.
- Graphics vs news applications: graphics tend to tell a single story; news applications tell many and let
  readers see how they are personally affected.

## Short quotes
- "don't use hovers when seeing more than one of them at the same time is needed to understand the app or
  graphic"

## Why it matters for this wiki
A second newsroom, more tolerant of hover than the NYT rule, gives the precise boundary: hover may carry
detail, never the comparison. The top-matter rule is a compact spec for the introduction of any generated
interactive: purpose, how to start, where the full story is. The graphic/news-app distinction clarifies
when personalisation is the point.
