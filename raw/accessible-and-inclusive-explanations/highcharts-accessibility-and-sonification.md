---
title: Highcharts documentation - Accessibility module; Sonification getting started (plus NASA Chandra "A Universe of Sound" landing page)
author: Highsoft (Highcharts); NASA Chandra X-ray Center
year: n.d. (docs current; page footer 2025)
url: https://www.highcharts.com/docs/accessibility/accessibility-module ; https://www.highcharts.com/docs/sonification/getting-started ; https://chandra.si.edu/sound/
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Read the Highcharts accessibility-module page in full and the introduction and first configuration sections of the
sonification getting-started page. Only the landing page of the Chandra sonification project was read (its FAQ URL
returned 404). No evaluation study of either sonification offering was read.

## Key points
Accessibility module:
- Included with every licence; Highcharts uses WCAG 2.2 as guideline and involves users with disabilities in testing.
- Load `modules/accessibility.js` (a console warning appears if missing); also `exporting.js` and `export-data.js`
  so users can download the chart (e.g. for tactile printers) and **view it as a data table**.
- Without the module the chart looks identical but lacks text description, keyboard navigation and ARIA.
- Biggest wins need no accessibility options at all: chart **title**, **axis titles**, **series names**, categories,
  and `tooltip.valueSuffix` - all are exposed to screen readers automatically.
- "The most important option we will always recommend to provide, is a text description of your chart", which
  "should concisely explain what can be learned from the chart".
- Three ways: a visible element with class `highcharts-description` next to the chart (linked automatically;
  avoid `<figcaption>` because it interferes); `caption` (rendered in the SVG and exported); or
  `accessibility.description` (hidden). Hidden is "not generally recommended, since making the description visible
  will also improve cognitive accessibility"; hidden descriptions are also more easily forgotten.
Sonification:
- Definition: "conveying information or perceptualizing data using non-speech audio".
- Claim (vendor, no study cited on the page): many blind or low-vision users find sonification helpful for an
  overview of large datasets and for trends, patterns, outliers and points of interest.
- API: `chart.toggleSonify()`, `sonification.duration` (total length, e.g. 3000 ms), `order: 'sequential'|
  'simultaneous'`, "tracks" (instrument and speech tracks), global tracks, play marker, tooltip and crosshair sync.
NASA Chandra "A Universe of Sound":
- Translates telescope image data into sound ("Sonification is the process that translates data into sound"); a
  long list of object sonifications, an interactive SN1987a sonification and a documentary. Landing page only;
  no mapping rules or evaluation read.

## Short quotes (optional, each < 40 words)
- Hidden description "is not generally recommended, since making the description visible will also improve cognitive accessibility".

## Why it matters for this wiki
Shows that the cheapest accessibility for a chart is good explanation practice anyway (titles, axis titles, named
series, units, a visible takeaway sentence). Sonification is offered as overview support, but this strand found no
evidence read that it helps *explanation* as opposed to *exploration*; treat as optional. Used in
[accessible interactive figures](../../wiki/concepts/accessible-interactive-figures.md).
