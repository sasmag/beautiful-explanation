---
title: "Text2Vis: A Challenging and Diverse Benchmark for Generating Multimodal Visualizations from Text"
author: Mizanur Rahman, Md Tahmid Rahman Laskar, Shafiq Joty, Enamul Hoque
year: 2025
url: https://arxiv.org/abs/2507.19969
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Benchmark of 1,985 samples (table, query, short answer, Python visualization code, annotated chart), 20+ chart types. Read abstract, intro, dataset construction and parts of results.

## Key points
- Benchmarks 11 open and closed models; reports "significant performance gaps".
- Direct-inference results quoted for the top closed model: 87% code execution success, 42% correct answer match, visual clarity 3.45 and chart correctness 3.15 (scale not checked), final pass rate 26% (abstract ties 26% to GPT-4o). Best open model Qwen2.5-7B: pass rate 13%.
- Actor-critic agent refining answer and code jointly lifts GPT-4o pass rate from 26% to 42%.
- Matplotlib-style code generation chosen because rule-based/Vega-Lite approaches "restrict flexibility".
- LLM-based judge validated on 1,985 samples.

## Why it matters for this wiki
Gives sober numbers: code that runs is not code that is right (87% runs, 26% passes). Supports a render-inspect-revise loop. Python, not HTML; transfer to JS libs is an assumption.
