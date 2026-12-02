---
title: Financial Times Visual Vocabulary (README of the poster project)
author: Financial Times graphics team (Chart Doctor)
year: 2016 onwards (README undated; the background column it links is an FT article whose date was not checked)
url: https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary
type: docs
accessed: 2026-12-02
fetched: full
---
Access note: README read in full from raw.githubusercontent.com/Financial-Times/chart-doctor/main/
visual-vocabulary/README.md; the README of the companion template repository
(ft-interactive/visual-vocabulary) was read too. The poster PDF, the web version and the linked FT Chart
Doctor columns were not opened.

## Summary
The Visual Vocabulary is a poster and website that helps journalists and designers choose a chart type by
first naming the relationship in the data they want to show. The README reproduces the poster's content:
nine relationship categories, each with a one-paragraph description, example FT uses, and a list of chart
types with a one-line note on when each fits. It also carries a reading list per chart type.

## Key points
- Purpose as stated: it sits "at the core of a newsroom-wide training session aimed at improving chart
  literacy" and is "not an attempt to teach everyone how to make charts, but how to recognise the
  opportunities to use them effectively alongside words". Inspired by the Graphic Continuum (Jon Schwabish
  and Severino Ribecca).
- The nine categories and their guidance:
  - Deviation: variations (+/-) from a fixed reference point (zero, a target, a long-term average).
    Charts: diverging bar, diverging stacked bar, spine, surplus/deficit filled line.
  - Correlation: relationship between two or more variables; warns that readers will assume causality
    unless told otherwise. Charts: scatterplot, line + column, connected scatterplot, bubble, XY heatmap.
  - Ranking: position in an ordered list matters more than the value; "Don't be afraid to highlight the
    points of interest." Charts: ordered bar/column, ordered proportional symbol, dot strip plot, slope,
    lollipop.
  - Distribution: values and how often they occur; the shape can make inequality memorable. Charts:
    histogram, boxplot, violin, population pyramid, dot strip, dot plot, barcode plot, cumulative curve.
  - Change over time: emphasise trends; choosing the right period gives context. Charts: line, column,
    line + column, stock price, slope, area, fan chart (projection), connected scatterplot, calendar
    heatmap, Priestley timeline, circle timeline, seismogram.
  - Part-to-whole: how one entity breaks down; if only the component sizes matter, use a magnitude chart
    instead. Charts: stacked column, proportional stacked bar, pie, donut, treemap, Voronoi, arc, gridplot,
    Venn, waterfall.
  - Magnitude: size comparisons, relative or absolute, usually counted numbers. Charts: column, bar, paired
    column/bar, proportional stacked bar, proportional symbol, isotype (pictogram), lollipop, radar,
    parallel coordinates.
  - Spatial: "Used only when precise locations or geographical patterns in data are more important to the
    reader than anything else." Charts: choropleth (rate/ratio), proportional symbol (count/magnitude),
    flow map, contour map, equalised cartogram, scaled cartogram, dot density, heat map.
  - Flow: volumes or intensity of movement between states or places. Charts: Sankey, waterfall, chord,
    network.
- Further reading sections exist for uncertainty, animation, interactivity, map projections and colour. The
  interactivity list links the Chart Doctor column "Why the FT creates so few clickable graphics" and
  Gregor Aisch's "In defense of interactive graphics" side by side.
- The companion repository offers D3 templates as "starting points for static graphics to be further
  refined through Illustrator".

## Short quotes
- "Be mindful that, unless you tell them otherwise, many readers will assume the relationships you show
  them to be causal"

## Why it matters for this wiki
It is a ready-made, text-encoded decision table from "what relationship does this sentence assert" to
"which chart form". For generation from text, the category is something an LLM can extract from a claim
("X rose", "A is larger than B", "most of Y is Z") before any rendering choice is made. The FT's own
workflow (template, then manual refinement of a static graphic) again shows the static-first habit.
