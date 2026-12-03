---
title: Olli and Data Navigator
type: entity
tags: [accessibility, screen-reader, navigation, visualization, libraries]
sources: [raw/accessible-and-inclusive-explanations/olli-and-data-navigator.md]
updated: 2026-12-02
---
# Olli and Data Navigator

Two open-source libraries that turn a chart or diagram into a navigable structure.

- **Olli** (Zong, Lee, Lundgard, Jang, Hajas, Satyanarayan; MIT Visualization Group; maintained now at umwelt-data):
  converts a Vega, Vega-Lite, [Observable Plot](observable-plot.md) or Bluefish specification into an ARIA tree view. Research basis: Zong
  et al. 2022, co-designed with a blind researcher and evaluated with 13 blind or low-vision readers. Findings: trees
  (summary at the root, details on descent) beat flat lists and tables; navigation should offer structural, spatial and
  targeted moves; preferences for verbosity and order varied widely, so make them adjustable.
- **Data Navigator** (Elavsky, Nadolskis, Moritz; CMU Data Interaction Group; note: *not* MIT): graph-based library that
  puts a semantic HTML layer over any graphic (SVG, canvas, raster), with navigation "commands" mapping keyboard,
  touch, voice and gesture to the same moves.

Why it matters: an explanation generator already holds the structure (the chart spec, or the node-edge graph behind a
[Mermaid](mermaid.md)/D2 diagram), so a navigable tree is cheap to emit, and the *annotation* branch lets a reader follow the author's
narrative or the raw data in either order. See [accessible interactive figures](../concepts/accessible-interactive-figures.md),
[annotation layer](../concepts/annotation-layer.md), [Bluefish](bluefish.md), [Vega-Lite](vega-lite.md).
Evidence status: one user study (n=13) for Olli; Data Navigator's paper was not read (homepage only).
Source: [raw note](../../raw/accessible-and-inclusive-explanations/olli-and-data-navigator.md).
