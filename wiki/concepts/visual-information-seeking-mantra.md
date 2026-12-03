---
title: Visual information-seeking mantra (overview first, zoom and filter, details on demand)
type: concept
tags: [information-design, shneiderman, interaction, overview, navigation, interactive-html]
sources: [raw/information-design/shneiderman-1996-the-eyes-have-it.md, raw/information-design/uw-visualization-curriculum-marks-encoding.md, raw/information-design/tufte-principles-secondary.md, raw/information-design/meirelles-2013-design-for-information.md, raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md]
updated: 2026-12-02
---
# Visual information-seeking mantra

"Overview first, zoom and filter, then details-on-demand." [Ben Shneiderman](../entities/ben-shneiderman.md) offered this in 1996 as a
starting point for designing interfaces to large information collections
([note](../../raw/information-design/shneiderman-1996-the-eyes-have-it.md); paper read only through its
abstract and summaries). The third clause already has its own page:
[details on demand](details-on-demand.md).

## The taxonomy around the mantra

**Seven tasks**: overview (see the whole collection), zoom (in on items of interest), filter (out
uninteresting items), details-on-demand (select an item or group and get its details), relate (see
relationships among items), history (keep the actions so they can be undone or replayed), extract (pull
out a subset).

**Seven data types**: 1-dimensional (lists, text), 2-dimensional (maps, layouts), 3-dimensional (objects
in space), temporal, multi-dimensional (items with many attributes), tree, network. Examples in
parentheses are from background knowledge (unverified).

The type list is close to the chapter structure [Isabel Meirelles](../entities/isabel-meirelles.md) chose
for "Design for Information" seventeen years later (trees, networks, time, maps, spatio-temporal, text),
which suggests it is a stable first cut of "what kind of content is this"
([note](../../raw/information-design/meirelles-2013-design-for-information.md)).

## What transfers to explanations, and what does not

The mantra was written for **exploration**: a user with their own question and a collection too big to
see at once. An explanation has an author's point and a guided path. So:

- **Transfers: the order.** Show the whole first so every later detail has a place to land. In an
  explanation the overview is a single picture of the entire subject (the full pipeline, the whole map,
  the complete timeline) before any part is enlarged. Tufte's micro/macro reading is the static version:
  one shape from afar, every detail legible up close
  ([note](../../raw/information-design/tufte-principles-secondary.md)).
- **Transfers: details on demand** as the answer to mixed audiences (see that page).
- **Transfers with a change: zoom and filter become authored steps.** The author, not the reader, decides
  where to zoom. This is the stepper or scroller of [scrollytelling](scrollytelling.md), and the
  "author-driven then reader-driven" shape of the
  [martini glass structure](martini-glass-structure.md).
- **Does not transfer by default: free exploration as the main mode.** This wiki's other strands record
  that many readers do not interact ([cost of interactivity](cost-of-interactivity.md),
  [interaction as a cost](interaction-as-a-cost.md)). Overview-first is safe; relying on the reader to
  zoom and filter their way to the point is not.
- **History** maps onto something explanations need: a visible trace of where the reader is and has been
  (step indicator, persistent mini-map of the overview) (assumption).

A caution from within visualization research: an overview is not always the right start; for very large
or unfamiliar collections a search-first, context-later approach has been argued (attributed from
background knowledge to van Ham and Perer's "search, show context, expand on demand"; unverified, no
source consulted).

## How it shows up in each target format (assumption)

| Format | Overview | Zoom / filter | Details |
|---|---|---|---|
| Interactive HTML | sticky overview graphic or mini-map | scroll or step-driven focus; optional filter controls after the narrative | tooltip, tap-to-expand, margin note |
| Static page | one full-width figure of the whole | [small multiples](small-multiples.md) or inset enlargements with a locator | margin notes, annotated callouts |
| Slides | "map" slide shown at the start and re-shown with the current part highlighted | one slide per zoom level | backup slides, speaker notes |

The UW curriculum shows the minimal interactive version in chart terms: keep the chart uncluttered and
put identity in a tooltip; draw small marks last so they stay reachable
([note](../../raw/information-design/uw-visualization-curriculum-marks-encoding.md)).

## Generating it from text

1. Derive the overview from the text's own structure: its top-level parts become the regions of one
   picture.
2. For each part, produce the zoomed view and keep a locator showing where it sits in the overview.
3. Classify every remaining sentence as main line or detail; details go on demand.
4. End on the overview again, now fully annotated (assumption).

## Related

- [Details on demand](details-on-demand.md), [Ladder of abstraction](ladder-of-abstraction.md)
- [Nested model of visualization design](nested-model-of-visualization-design.md)
