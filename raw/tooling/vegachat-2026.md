---
title: "VegaChat: A Robust Framework for LLM-Based Chart Generation and Assessment"
author: Marko Hostnik, Rauf Kurbanov, Yaroslav Sokolov, Artem Trofimov (JetBrains)
year: 2026
url: https://arxiv.org/abs/2601.15385
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Read abstract, introduction, metric definitions and limitations passages of the HTML version.

## Key points
- Generates, validates and scores declarative Vega-Lite from natural language. Evaluated on NLV Corpus and an annotated ChartLLM subset.
- Claims "near-zero rates of invalid or empty visualizations" - achieved via a validate-and-repair loop (spec validation, algorithmic fixes), not by the base model alone.
- Metrics: Spec Score (deterministic spec similarity) and Vision Score (multimodal-LLM image similarity); correlation with human judgments Pearson 0.65 and 0.71.
- Empty Chart Rate counts outputs that are empty or invalid due to syntax or schema errors; empty outputs detected through Vega's scene graph.
- Stated limitation of declarative formats: "the set of possible transformations is predefined", whereas code can do arbitrary transforms.
- Natural-language requests are underspecified, so many charts are valid for one query.

## Why it matters for this wiki
Strongest recent support for: declarative spec + schema validation + render check = robust LLM chart output. Also shows that "valid" is not "good": evaluation of beauty/clarity is unsolved.
