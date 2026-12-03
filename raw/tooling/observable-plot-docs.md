---
title: Observable Plot - "What is Plot?" and Getting started
author: Observable, Inc. (Mike Bostock and contributors)
year: 2026
url: https://observablehq.github.io/plot/what-is-plot
type: docs
accessed: 2026-12-02
fetched: full
---
## Summary
Docs for Observable Plot 0.6.x, a JS library for tabular data in "the grammar of graphics style popularized by Leland Wilkinson and Hadley Wickham and inspired by ... Jacques Bertin". Also read the Getting-started page and the GitHub README (observablehq/plot).

## Key points
- A plot spec assigns data columns to visual properties of marks: `Plot.dot(olympians, {x:"weight", y:"height", stroke:"sex"}).plot()`. "Plot does the rest."
- Layered marks + scales; transforms (bin, stack, group) are composable: fixing overplotting by swapping `dot` for `rect(Plot.bin(...))` or `density` is a one-line change. Faceting (`fy`) gives small multiples with consistent encoding.
- Stated goal: "accelerating exploratory data analysis", a meaningful chart quickly; extensible with custom marks.
- Vanilla HTML: load as ESM from a CDN (esm.sh / jsDelivr; pulls in D3 automatically) or UMD; `plot()` returns an SVG/HTML element you append to a div. So a single HTML file with one script tag works.
- Observable Framework (README, observablehq/framework): "static site generator for data apps, dashboards, reports"; data loaders precompute snapshots at build time. Needs a build step; not single file.
- ISC license.

## Short quotes (optional, each < 40 words)
- "A plot specification assigns columns of data ... to visual properties of marks."

## Why it matters for this wiki
Best-fit default for data charts in generated HTML: tiny declarative surface (a few mark/channel names), good defaults, CDN import. Not evidence about LLM reliability (none read; see [text2vis](text2vis-2025.md) and [vegachat](vegachat-2026.md) for related declarative-vs-code evidence).
