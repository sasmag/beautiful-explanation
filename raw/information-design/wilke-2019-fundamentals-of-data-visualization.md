---
title: Fundamentals of Data Visualization (book source, selected chapters)
author: Claus O. Wilke
year: 2019 (O'Reilly; book source kept on GitHub)
url: https://github.com/clauswilke/dataviz
type: book
accessed: 2026-12-02
fetched: partial
---
Access note: read from the R Markdown sources at raw.githubusercontent.com/clauswilke/dataviz/master/.
`aesthetic_mapping.Rmd` and `directory_of_visualizations.Rmd` were read in full (prose only, code stripped).
`proportional_ink.Rmd`, `balance_data_context.Rmd`, `multi-panel_figures.Rmd`, `redundant_coding.Rmd`,
`telling_a_story.Rmd` and `visualizing_proportions.Rmd` were read in part (opening sections plus targeted
passages). Figures were not rendered, so nothing here depends on seeing them. The rendered book
(clauswilke.com/dataviz) was not reachable from this session.

## Summary
A textbook that explains figure making independent of software. Part I describes every chart as a mapping
of data values onto "aesthetics" via scales and then gives a directory of chart types organised by what is
being shown. Part II states principles of figure design (proportional ink, overlapping points, colour
pitfalls, redundant coding, multi-panel figures, titles and captions, balancing data and context, 3D).
Part III covers practical matters and closes with "telling a story and making a point".

## Key points
- **Aesthetics and scales.** Every visualization maps data values onto quantifiable features of the
  graphic: position, shape, size, colour, line width, line type. Position, size, colour and line width can
  carry continuous data; shape and line type "can usually only represent discrete data". A scale must be
  one-to-one or the figure is ambiguous.
- **Data types table.** quantitative continuous, quantitative discrete, qualitative unordered (factor),
  qualitative ordered (ordered factor), date/time, text; each paired with a continuous or discrete scale.
- **Swap the mapping to change the message.** The same temperature data is shown once as lines
  (temperature on y, location on colour) and once as a heatmap of squares (temperature on colour). When
  the key variable goes on colour, the coloured areas must be large enough to read (he cites Stone et al.
  2014).
- **Directory of visualizations**, organised by purpose:
  - Amounts: bars (vertical or horizontal), dots at the bar end, grouped/stacked bars, heatmap for two
    category sets.
  - Distributions: histogram and density plot ("most intuitive" but with arbitrary parameters); ECDF and
    q-q plots (faithful, harder to read); boxplot, violin, strip chart, sina plot for many distributions;
    ridgeline plot for very many distributions or change over time; stacked histograms "best avoided".
  - Proportions: pie, side-by-side bars, stacked bars; for several sets of proportions grouped bars
    (moderate number of conditions) or stacked bars (many conditions); stacked densities along a continuous
    variable; mosaic plot, treemap, parallel sets for several grouping variables (treemap when subdivisions
    are not shared between groups; parallel sets for more than two grouping variables).
  - x-y relationships: scatterplot; bubble chart for a third quantity; x = y line or slope graph for paired
    data; contour, 2D bins, hex bins against overplotting; correlogram for many variables; line graph when
    x is time or strictly increasing; connected scatterplot for two responses over time; smooth line for
    trend.
  - Geospatial: map, choropleth, cartogram.
  - Uncertainty: error bars, graded error bars, confidence strips, eyes/half-eyes, quantile dot plots,
    confidence bands, fitted draws.
- **Pie vs stacked bars vs side-by-side bars** (table "pros and cons"): pie and stacked bar show the data
  as parts of a whole, side-by-side bars do not; only side-by-side bars allow easy comparison of the
  relative proportions; only the pie emphasises simple fractions (1/2, 1/3, 1/4); pie and side-by-side bars
  look fine for very small datasets, a single stacked bar does not. Pies "work well when the goal is to
  emphasize simple fractions".
- **Principle of proportional ink** (credited to Bergstrom and West 2016): bars must start at zero because
  a bar encodes its value both in its end point and in its length; a dot encodes only position, so its
  axis need not include zero.
- **Balance data and context.** Wilke quotes Tufte's definition of the data-ink ratio and stresses the
  qualifier "within reason"; he argues Tufte's own minimal redesigns go too far and that both too much and
  too little non-data ink produce bad figures. He is "of two minds" on Tufte's white-gridlines-over-bars
  style.
- **Multi-panel figures.** Two kinds: small multiples (regular grid, same chart type, different data
  subset per panel) and compound figures (different panels making one overarching point, labelled a, b,
  c). Small multiples need identical axis ranges in every panel; if that is impossible, say so in the
  caption. Order panels by a logical principle.
- **Redundant coding and legends.** Colour alone fails with many items or with colour-vision deficiency.
  Order legend entries to match the visual order of the data; better, remove the legend and label
  directly, because a legend forces the reader to carry information from one part of the figure to
  another.
- **Telling a story.** A single static figure rarely tells a whole story; assign figures to stages of an
  arc (he uses Opening-Challenge-Action-Resolution). Make "a figure for the generals": busy readers get
  one clear point; a multi-encoding scatterplot is replaced by a plain bar chart when the story is the
  ranking. Build up to complex figures by showing a simplified version first. Avoid sets of repetitive
  figures; start close to the raw data and move to derived quantities. He cites Bateman et al. 2010 and
  Borgo et al. 2012 for more complex, unique figures being more memorable, with the caveat that this can
  cost quick overview and precise reading.

## Short quotes (optional, each < 40 words)
- "The sizes of shaded areas in a visualization need to be proportional to the data values they
  represent." (principle of proportional ink, as stated in the chapter)
- "Always arrange the panels in a small multiples plot in a meaningful and logical order."
- "Never jump straight to a highly complex figure; first show an easily digestible subset."

## Why it matters for this wiki
It is the most complete freely readable source in this strand and it is organised the way a generator
needs: first "what kind of thing are you showing", then the candidate forms, then the conditions that
separate them. Its moderate position on data-ink is a documented counterweight to Tufte.
