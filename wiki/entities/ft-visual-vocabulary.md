---
title: FT Visual Vocabulary
type: entity
tags: [tool, chart-selection, financial-times, poster, training]
sources: [raw/data-storytelling/ft-visual-vocabulary.md, raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md]
updated: 2026-12-02
---
# FT Visual Vocabulary

A poster and website by the Financial Times graphics team that helps "designers and journalists to select
the optimal symbology for data visualisations". Repository:
https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary ; D3 templates:
https://github.com/ft-interactive/visual-vocabulary . The README says the poster exists in English,
Japanese, and traditional and simplified Chinese.

## What it is

- Nine columns, one per **data relationship**: deviation, correlation, ranking, distribution, change over
  time, part-to-whole, magnitude, spatial, flow.
- Each column has a short description of when the relationship is the point, typical FT uses, and a list
  of chart forms with a one-line note each (67 chart-type headings in the README).
- Inspired by the Graphic Continuum by Jon Schwabish and Severino Ribecca.

## What it is for

It sits "at the core of a newsroom-wide training session aimed at improving chart literacy". The stated
goal is not to teach everyone to make charts but to recognise "the opportunities to use them effectively
alongside words". It is a tool for writers as much as for designers.

## How the FT uses the templates

The companion repository describes its D3 examples as "starting points for static graphics to be further
refined through Illustrator": generate, then hand-finish, the same habit as at the
[NYT graphics desk](nyt-graphics.md).

## The FT and interactivity

The README's reading list on interactivity pairs the FT's own Chart Doctor column "Why the FT creates so
few clickable graphics" with Gregor Aisch's "In defense of interactive graphics". The column's body could
not be read; its title alone places the FT with the
[static-first](../concepts/static-first-visual-storytelling.md) newsrooms.

## Use in this wiki

The method is written up as [Chart choice by relationship](../concepts/chart-choice-by-relationship.md),
with a decision table from cue words in text to chart forms.

## Limits

Quantitative charts only; no guidance on diagrams of processes or mechanisms. A training aid, not an
evaluated procedure.
