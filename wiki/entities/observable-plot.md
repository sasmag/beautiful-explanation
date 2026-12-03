---
title: Observable Plot
type: entity
tags: [tooling, charts, javascript, grammar-of-graphics, single-file]
sources: [raw/tooling/observable-plot-docs.md]
updated: 2026-12-02
---
# Observable Plot

JS library for tabular data by Observable (the [Mike Bostock](mike-bostock.md) lineage; D3 is a dependency), free and ISC-licensed. It implements "a layered grammar of graphics": marks (dot, rect, line, text, density...) read columns through channels (x, y, fill, stroke, fy) and scales are inferred.

## What it is good at
- One-line charts with defaults that are already readable: `Plot.dot(data, {x, y, stroke}).plot()`.
- Fixing a problem by swapping one mark: overplotting becomes `rect(Plot.bin(...))` or `density`; small multiples come from a facet channel (see [small multiples](../concepts/small-multiples.md)).
- Annotation marks (rules, text) layered on the same scales support [signaling](../concepts/signaling-and-contiguity.md).

## For LLM generation
- Small API surface and channel names that mirror the data columns, so the model describes "what to encode", not coordinates (assumption: lower error rate than D3; no benchmark read).
- Single file: ESM import from a CDN, `div.append(plot)`. Observable Framework adds data loaders and a build step, so it is not single-file.
- Aesthetic ceiling: clean and analytic; editorial polish needs CSS and annotation work (assumption).

See [LLM output format spectrum](../concepts/llm-output-format-spectrum.md) and the [tooling strand overview](../syntheses/strand-tooling.md).
