---
title: From Data to Viz (decision trees and caveat gallery; read from the site's source repository)
author: Yan Holtz and Conor Healy (Healy's co-authorship from memory, unverified)
year: 2018 onwards (start year unverified)
url: https://github.com/holtzy/data_to_viz
type: docs
accessed: 2026-12-02
fetched: partial
---
Access note: data-to-viz.com was not reachable. Read from raw.githubusercontent.com/holtzy/data_to_viz/master/:
README.md (full); text labels and tooltips extracted from the decision-tree SVGs in
`components/home/data/trees.ts` (labels complete, but the parent-child wiring of the SVG was reconstructed
from label order and may contain errors); card titles and blurbs in `app/caveats/page.tsx`; text of the
pie-chart and spaghetti-plot caveat pages (partial).

## Summary
A chart chooser that starts from the **format of the input data**, not from the message. The home page
offers six decision trees (Numeric, Categoric, Num & Cat, Maps, Network, Time series). Each leaf is a chart
type with its own page; a parallel gallery lists common pitfalls ("caveats") with workarounds.

## Key points
- README: the site "classifies most of the chart types based on their input data format" and comes "in the
  form of a decision tree leading to a set of potentially appropriate visualizations".
- **Numeric tree** (branch labels as extracted): one numeric variable -> histogram, density plot; two
  numeric variables -> not ordered, few points: box plot, histogram, scatter plot; not ordered, many
  points: violin, density, scatter with marginal distribution, 2D density; ordered: connected scatter,
  area, line; three numeric variables -> not ordered: box plot, violin, bubble plot, 3D scatter or surface;
  ordered: stacked area, stream graph, line, area (small multiples); several numeric -> not ordered: box
  plot, violin, ridgeline, PCA, correlogram, heatmap, dendrogram; ordered: stacked area, stream graph,
  line, area (small multiples). The "many points" tooltip puts the threshold at roughly 2000 points.
- **Categoric tree**: one categorical variable -> barplot, lollipop, waffle, word cloud, doughnut, pie,
  treemap, circular packing; two or more -> "two independent lists" (Venn diagram), "nested" (treemap,
  circular packing, sunburst, barplot, dendrogram), "subgroup" i.e. every combination possible (grouped
  scatter, heatmap, lollipop, grouped barplot, stacked barplot, parallel plot, spider plot, Sankey), or an
  adjacency structure (network, chord, arc, Sankey, heatmap).
- **Num & Cat tree**: one numeric + one categoric -> one observation per group (boxplot is listed here in
  the extract; lollipop, doughnut, pie, word cloud, treemap, circular packing, waffle) vs several
  observations per group (boxplot, violin, ridgeline, density, histogram); one categoric + several numeric
  -> no order (grouped scatter, 2D density, boxplot, violin, PCA, correlogram) vs one numeric is ordered
  (stacked area, area, stream graph, line, connected scatter) vs one value per group (grouped scatter,
  heatmap, lollipop, grouped/stacked barplot, parallel plot, spider plot, Sankey); several categoric + one
  numeric -> subgroup / nested / adjacency, each split by one vs several observations per group.
- **Maps**: map, connection map, choropleth, hexbin map, bubble map. **Network**: network, chord, arc,
  Sankey, heatmap, hive; nested or hierarchical -> dendrogram, treemap, circular packing, sunburst, Sankey;
  with values on edges -> dendrogram, Sankey, chord, hierarchical edge bundling. **Time series**: one
  series -> boxplot, violin, ridgeline, area, line, barplot, lollipop; several series -> boxplot, violin,
  ridgeline, heatmap, line, stacked area, stream graph.
- The chart portfolio is also grouped by purpose: Distribution, Correlation, Ranking, Part of a whole,
  Evolution, Map, Flow.
- **Caveat gallery** (titles and blurbs): order your data; to cut or not to cut the Y axis ("one of the
  most controversial practice in data viz"); the spaghetti chart; pie chart ("The human eye is bad at
  reading angles"); play with histogram bin size; boxplots hide sample size and distribution; error bars on
  barplots; too many distributions; overplotting; rainbow palette; faceting horizontal or vertical; don't
  be counter-intuitive (respect conventions); dual axes; calculation errors; radial barplots distort (outer
  bars look bigger); connect your dots when x is ordered; colour that communicates nothing; bubble size by
  area not radius; flip the chart when axis labels are long; 3D; aspect ratio; stacking; mental arithmetic;
  area is a poor metaphor; grouped bars must be grouped; de-clutter; mind your legend ("you should worry if
  you have 14 groups"); consistency between charts.
- **Spaghetti plot page**: a line chart with more than a few groups ("~5?") is hard to read. Workarounds:
  highlight the one group of interest and keep the others as context; small multiples; or small multiples
  with all other lines repeated faintly in each panel.
- **Pie page**: alternatives are a barplot, a lollipop plot for many values, or a treemap if the goal is to
  describe what the whole is made of. Listed aggravations: 3D, legend aside, percentages not summing to
  100, too many items, exploded pies.

## Short quotes (optional, each < 40 words)
- "Leaving the other lines is important since it allows you to compare Amanda to all other names."

## Why it matters for this wiki
A second, complementary chooser to the FT Visual Vocabulary: FT asks "which relationship does the sentence
assert?", this one asks "what shape does the data have?". A generator needs both questions. The caveat
list is a ready-made negative checklist.
