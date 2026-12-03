---
title: "Text2Vis and chart-generation benchmarks (VisEval, MatPlotBench, PlotGen-Bench, VegaChat)"
author: various
year: 2025-2026
url: https://arxiv.org/abs/2507.19969
type: paper
accessed: 2026-12-02
fetched: search-snippets-only
---
## Summary
Text-to-visualisation benchmarks and judges. Only search summaries read.

## Key points
- Text2Vis: >20 chart types, data-science queries; LLM judge scores answer correctness, code execution, visual readability, chart accuracy; an actor-critic agent lifted GPT-4o pass rate from 26% to 42% (confirmed 2026-12-02 against the EMNLP 2025 abstract as seen via search; v1 abstract snippet was truncated). 1,985 samples; authors Rahman, Laskar, Joty, Hoque; EMNLP 2025.
- Criticism of earlier VisEval: limited chart types, queries name the chart type explicitly.
- MatPlotBench-style VLM similarity (0-100) ignores prompt compliance (per VegaChat authors).
- Tiny LVLM judges paper (2510.07545) discusses deploying small VLM judges for chart models.

## Why it matters for this wiki
Evaluation vocabulary: executable, correct data, readable, faithful to intent. Charts only; explanation quality not measured.
