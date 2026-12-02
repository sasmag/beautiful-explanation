---
title: Friends Don't Let Friends Make Bad Graphs
author: Chenxin Li (GitHub user cxli233)
year: undated README (Zenodo DOI 10.5281/zenodo.7542491; year not checked)
url: https://github.com/cxli233/FriendsDontLetFriends
type: article
accessed: 2026-12-02
fetched: partial
---
Access note: README.md fetched from raw.githubusercontent.com. All section headings were read; sections
1, 9 and 10 were read in full. Images were not viewed.

## Summary
An opinionated, example-driven list of chart mistakes common in scientific papers, each with a side-by-side
bad/better figure and R code. Each item is phrased as "Friends don't let friends ...".

## Key points
- Headings (the rule list): no bar plots for means separation; no violin plots for small sample sizes; no
  bidirectional (diverging) colour scales for unidirectional data; no "bar plot meadow"; no heatmap
  without considering reordering rows and columns; no heatmap without checking outliers; check the data
  range at each factor level; try different layouts for network graphs; do not confuse position-based with
  length-based visualizations; no pie charts; no concentric donuts; no red/green and rainbow colour scales;
  reorder stacked bar plots; do not mix stacked bars and means separation; no histogram for small sample
  sizes; no boxplot for bimodal data.
- **Bars hide distributions**: two groups with similar mean and standard deviation can have quite
  different distributions; the item cites Weissgerber et al. 2015 (PLOS Biology).
- **Position vs length**: in dot, line and box plots the value is a position along the axis; in a bar plot
  the value is the bar's length. A bar chart with a non-zero base made one bar look about 3x another when
  the true ratio of means was nearer 1.6x. Broken axes are acceptable for position-based charts, dangerous
  for bars.
- **Pie and donut**: comparing between two pies is very hard; a donut encodes arc length, so unrolling it
  into stacked bars side by side makes groups comparable.

## Short quotes (optional, each < 40 words)
- "In bar plots, values are represented by the distance from the x axis, and thus the length of the bar."

## Why it matters for this wiki
A compact negative checklist with the reasoning attached, and a clear statement of the position/length
distinction that decides when a zero baseline is mandatory.
