---
title: LLM output format spectrum
type: concept
tags: [tooling, llm-generation, declarative, evidence]
sources: [raw/tooling/text2vis-2025.md, raw/tooling/vegachat-2026.md, raw/tooling/automatikz-and-tikzilla.md, raw/tooling/wang-2024-visualization-generation-llm-evaluation.md, raw/tooling/bluefish-pollock-2024.md, raw/tooling/observable-plot-docs.md]
updated: 2026-12-02
---
# LLM output format spectrum

Choose the output format by how much the model must decide about geometry.

| Level | Examples | Model decides | Typical failure |
|---|---|---|---|
| Text-to-diagram DSL | [Mermaid](../entities/mermaid.md), [D2](../entities/d2.md), Graphviz | nodes, edges, labels | ugly or cramped layout, syntax errors |
| Declarative chart grammar | [Vega-Lite](../entities/vega-lite.md), [Plot](../entities/observable-plot.md) | data-to-channel mapping | valid but wrong or empty chart |
| Relational / constraint | [Bluefish](../entities/bluefish.md), [Penrose](../entities/penrose.md) | relations between parts | missing domain or style |
| Chart code | matplotlib, D3 | every step | runs but is wrong |
| Coordinate-level | raw SVG, TikZ, Canvas | positions, sizes, paths | looping, wrong spatial relations |

## Evidence
- Text2Vis (matplotlib-style code): GPT-4o executes 87% of the time but passes only 26% (automatic-evaluation table; EMNLP 2025) (abstract: GPT-4o 26%, up to 42% with an actor-critic loop). Running is not correctness.
- VegaChat: declarative Vega-Lite plus validation gives "near-zero" invalid/empty charts; declarative formats cannot express arbitrary transforms.
- Wang et al. 2024: large variance by model, prompt strategy and chart type.
- TikZ papers: SFT-only models loop, add irrelevant content and get "incorrect spatial relations"; GPT-4 and Claude 2 produced "more simplistic figures" than humans (2024 models; may be outdated).
- No head-to-head benchmark across Vega-Lite, SVG and D3 was found (a search summary said the same). Ranking above is therefore partly (assumption).

## Rule of thumb
Prefer the highest level that can express the explanation; drop a level only for the one figure that needs it, and then inline the result as SVG. Always [render, look, repair](render-validate-repair-loop.md). Context: [format selection by question](format-selection-by-question.md).
