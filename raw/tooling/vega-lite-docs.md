---
title: Vega-Lite documentation overview
author: Vega project (Satyanarayan, Moritz, Wongsuphasawat, Heer et al.)
year: 2026
url: https://vega.github.io/vega-lite/docs/
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Landing/overview page of the Vega-Lite docs (table of contents plus intro). I read the overview text and property index, not individual pages.

## Key points
- "a high-level grammar for interactive graphics ... concise JSON syntax for ... rapid generation of interactive multi-view visualizations."
- Specs compile to lower-level Vega specs, rendered by Vega's runtime. Docs cover: data, transforms (aggregate, bin, calculate, filter, fold, window, regression, loess ...), marks (arc, area, bar, boxplot, errorbar, geoshape, line, point, rect, rule, text, tick ...), encoding channels, view composition (facet, layer, concat, repeat), parameters (bind, select) for interaction, config.
- Declarative JSON means a validator (JSON schema) can check LLM output before rendering (assumption: this is why it dominates NL2VIS research; see [vegachat](vegachat-2026.md)).

## Why it matters for this wiki
The reference declarative-grammar target for LLM chart generation; interactive linking and small multiples come free. Aesthetic default is analytic, needs config to look editorial (assumption).
