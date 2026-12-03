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
- Direct-inference results, GPT-4o (checked by search 2026-12-03, automatic-evaluation table): 87% code execution success, 42% answer match, final pass rate 26% (abstract ties 26% to GPT-4o). Visual clarity 3.45 / chart correctness 3.15 could not be re-confirmed (unverified); the human-evaluation table reportedly gives GPT-4o 3.32 readability, 3.30 correctness, 30% pass. Qwen2.5-7B pass rate 13% (unverified; the human-evaluation table reportedly says 17%; tables from a garbled extraction).
- Actor-critic agent refining answer and code jointly lifts GPT-4o pass rate from 26% to 42% (abstract, confirmed 2026-12-03). Published at EMNLP 2025 main (aclanthology 2025.emnlp-main.1622).
- Matplotlib-style code generation chosen because rule-based/Vega-Lite approaches restrict flexibility (paraphrase; exact wording unverified).
- LLM-based judge validated on 1,985 samples.

## Why it matters for this wiki
Gives sober numbers: code that runs is not code that is right (87% runs, 26% passes). Supports a render-inspect-revise loop. Python, not HTML; transfer to JS libs is an assumption.
