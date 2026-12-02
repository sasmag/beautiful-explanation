---
title: "Preattentive processing and Gestalt grouping in visualization (Healey's Perception in Visualization; Ware; Gestalt summaries)"
author: Christopher G. Healey; Colin Ware; various course authors
year: Healey page maintained since the 1990s (unverified); Ware, Information Visualization: Perception for Design, 1st ed. 2000 (unverified)
url: https://www.csc2.ncsu.edu/faculty/healey/PP/
type: article
accessed: 2026-12-02
fetched: search-snippets-only
---
Access note: Healey's page, Few's interaction-design.org chapter and Ware's books could not be opened.
Content is from search-result summaries of Healey's page, a University of Iowa course page (STAT4580
"Perception and Visualization"), UW CSE442 perception slides, a Stanford CS194H Gestalt handout, a Nature
Methods "Points of View" column on Gestalt principles (2010), and the arXiv "Deadeye" paper (2101.07048).

## Summary
Two bodies of perception research that information designers lean on. Preattentive processing: some visual
differences are detected at a glance, independent of how many other items are present. Gestalt grouping:
viewers organise marks into groups by a small set of regularities.

## Key points
- **Pop-out**: a target that differs from all distractors in one basic feature (hue, orientation, size,
  ...) is found quickly regardless of the number of distractors; that independence is the test for a
  feature being preattentive (Healey, per summary).
- **Conjunction targets do not pop out**: a target defined by a combination of features that each also
  occur among the distractors (e.g. the only red circle among red squares and blue circles) normally needs
  serial search (Healey, per summary).
- Timing figures vary by source: "usually less than 250 ms" (Deadeye paper); about 10 ms per item or
  better as the search-slope criterion (lecture slide); experiments with 100 ms displays. No single
  canonical number was verified.
- Course advice (Iowa): use preattentive features as much as possible, and recognise when they mislead.
- Ware's model is described in a secondary summary as three stages of visual processing with pop-out
  features extracted in the first stage; his notion of the reader making "visual queries" was not
  confirmed by the search (unverified).
- **Gestalt principles commonly listed for charts**: proximity, similarity, enclosure (common region),
  connection, continuity, closure. Lists differ: Nature Methods covers similarity, proximity, connection,
  enclosure; another list has proximity, similarity, closure, enclosure, continuity.
- **Relative strength**: UW slides attribute to Ware (2004) that connectedness overrules proximity, size,
  colour and shape; a Stanford handout orders the principles "by power" with uniform connectedness first
  and proximity second, and says proximity beats colour similarity for showing hierarchy. A grouping paper
  found in the same search reports a study where adding connectedness to proximity had little effect. So
  the strength ordering is contested.
- Connectedness and common region were added to the classical list by Palmer and Rock (per summary).

## Short quotes (optional, each < 40 words)
None; no primary text was read.

## Why it matters for this wiki
These are the mechanisms behind "highlight one thing" and "put the label next to the mark". They give a
generator two budgets: one pop-out channel per view for emphasis, and grouping by proximity/enclosure/
connection instead of by legend lookups.
