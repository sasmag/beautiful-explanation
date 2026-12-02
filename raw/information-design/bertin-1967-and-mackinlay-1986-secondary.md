---
title: "Semiologie Graphique / Semiology of Graphics (1967, English 1983) and Automating the Design of Graphical Presentations of Relational Information (1986)"
author: Jacques Bertin; Jock Mackinlay
year: 1967; 1986
url: https://axismaps.com/guide/visual-variables
type: book
accessed: 2026-12-02
fetched: search-snippets-only
---
Access note: no primary text was read. Sources are search-result summaries of the Axis Maps cartography
guide, Roth's encyclopedia entry on visual variables, a TU Graz survey, Pisa and Stony Brook lecture
slides, a Wikipedia article, the SIGGRAPH education page on APT, and the pointers in the UW visualization
curriculum (see uw-visualization-curriculum note). Mackinlay's paper appeared in ACM Transactions on
Graphics (DOI 10.1145/22949.22950).

## Summary
Bertin catalogued the ways a mark on a plane can vary and asked, for each, what kind of relationship the
eye can read from it. Mackinlay turned that into a procedure: generate candidate graphics, discard those
that cannot express the data, rank the rest by how well people read them.

## Key points
- **The variables**: two planar dimensions (position x, y) plus the "retinal" variables size, value
  (lightness), texture (grain), colour (hue), orientation, shape. Secondary sources count either seven
  (location as one) or eight.
- **Four levels of organisation / perceptual properties**: selective (can I isolate all marks of one
  kind at a glance?), associative (can I group marks across variation in this variable?), ordered (do I
  see a rank?), quantitative (can I estimate a ratio?).
- **Assignments on which the secondary sources agree**: position supports everything; size and value are
  ordered (size also quantitative), and are "dissociative" (they change the visibility of marks); shape is
  nominal only and, per Axis Maps, the one variable Bertin considered never selective; hue and orientation
  are not ordered.
- **Assignments on which they disagree**: selectivity/associativity of texture, orientation and size
  differ between the tables found. The search summary recommends checking Bertin's own table of properties
  of the retinal variables before relying on any single secondary table. Not resolved here.
- Axis Maps relays Bertin's caution that quantitative perception gives an approximation, not a precise
  measurement.
- Later authors extended the list (for example with colour saturation, arrangement, crispness,
  transparency; per Roth, unverified in detail).
- **Mackinlay's APT**: *expressiveness* criteria decide whether a graphical language can express exactly
  the desired information; *effectiveness* criteria order the expressible designs by how well they exploit
  the output medium and the human visual system, so the best design is tried first. A secondary source
  describes it as codifying Bertin's semiology into operators.
- (unverified, from background knowledge) Mackinlay extended the Cleveland-McGill ranking to three
  separate rankings for quantitative, ordinal and nominal data: position is first in all three; length,
  angle, slope, area rank high only for quantitative data; hue ranks high for nominal and low for
  quantitative; shape is usable only for nominal.

## Short quotes (optional, each < 40 words)
None; no primary text was read.

## Why it matters for this wiki
The "match the channel to the kind of relationship" rule that every later source repeats starts here.
For generation it reduces to a lookup: content relationship (same/different, order, how much) -> allowed
channels.
