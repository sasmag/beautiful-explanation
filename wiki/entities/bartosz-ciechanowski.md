---
title: Bartosz Ciechanowski
type: entity
tags: [person, interactive-articles, physics, engineering, webgl, unverified]
sources: [raw/interactive-articles/ciechanowski-articles-secondary.md, raw/interactive-articles/rose-samwho-visualisations.md]
updated: 2026-12-02
---
# Bartosz Ciechanowski

Author of long interactive articles at https://ciechanow.ski/ on how physical things work, among them
Mechanical Watch (https://ciechanow.ski/mechanical-watch/), Internal Combustion Engine
(https://ciechanow.ski/internal-combustion-engine/) and GPS (https://ciechanow.ski/gps/; this URL was not seen in any source and is unverified).

**Status of this page: tentative.** His site could not be reached during research, and no interview about
his process was found. Everything below rests on third-party descriptions and search snippets
([note](../../raw/interactive-articles/ciechanowski-articles-secondary.md)) and is (unverified) unless
marked otherwise. Reading the three articles directly is the top follow-up for this strand.

## What the articles are reported to do

- **Build the thing from nothing.** Mechanical Watch is described as constructing a watch from the ground
  up: mainspring and barrel, going train, escapement, balance and hairspring, jewels, motion works, keyless
  works, date mechanism, automatic winding (unverified).
- **Minimal machine first, then repair its shortcomings.** Internal Combustion Engine reportedly starts
  with a toy that does useful work once, points out that this is unsatisfying, adds what is needed to
  repeat the cycle, and only then turns to a realistic car engine (unverified). An earlier article on
  cameras is described as going from a photon bucket to a pinhole to a lens (unverified). This is the
  pattern this wiki calls [progressive construction](../concepts/progressive-construction.md).
- **A figure for nearly every paragraph.** One reviewer counts more than 100 interactive images in
  Mechanical Watch (unverified).
- **Manipulable, physically simulated figures.** Readers rotate mechanisms and change parameters while the
  simulation responds (unverified). Whether each figure has one slider scrubbing one variable, as is
  commonly said of his work, was not confirmed.

## How they are reported to be made

- Hand-written JavaScript and WebGL without libraries; scripts are served unminified and readable
  (unverified).
- Slow cadence: "months per article" in one source, "about one a year" in another; the sources disagree
  (unverified). Compare the cost discussion in [cost of interactivity](../concepts/cost-of-interactivity.md).
- No ads, no framework, single page per topic (assumption from general reputation; not checked).

## Influence

Sam Rose reportedly cites him as the model for samwho.dev (unverified; see
[Sam Rose](sam-rose-samwho.md)).

## What to check when the site is reachable

1. Exact section order of the three articles and how each new part is motivated.
2. The ratio of figures to paragraphs and the number of controls per figure.
3. Whether controls are mostly a single slider, and what the slider binds to (time, a parameter, an
   exploded-view amount).
4. How colour is used to tie words in the prose to parts in the figure.
5. How each article opens and ends.

## Related

- [Progressive construction](../concepts/progressive-construction.md)
- [Anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)
- [Interaction vocabulary](../concepts/interaction-vocabulary.md)
- [Strand overview](../syntheses/strand-interactive-articles.md)
