---
title: "LLMs instead of human judges? A large scale empirical study across 20 NLP evaluation tasks"
author: Anna Bavaresco et al.
year: 2025
url: https://arxiv.org/abs/2406.18403
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
ACL 2025 (Short Papers), first posted June 2024; arXiv v3 (June 2025) abstract and introduction read. JUDGE-BENCH:
20 NLP datasets with human annotations; 11 open-weight and proprietary LLMs compared with the human judgments.

## Key points
- Each model's correlation with human judgments varies widely across datasets.
- Agreement depends on the property judged, on whether the human judges were experts or not, and on whether the
  judged text was human- or model-written.
- Some proprietary models (GPT-4o in particular) align better; chain-of-thought prompting does not reliably help
  (search summary of results).
- Conclusion: validate LLM judges against human judgments, per task, before using them as evaluators.

## Short quotes (optional, each < 40 words)
- "We conclude that LLMs should be carefully validated against human judgments before being used as evaluators."

## Why it matters for this wiki
An LLM judge of explanation quality needs its own validation against human comprehension and liking data from this
project; agreement elsewhere does not transfer. See [simulated readers and LLM judges](../../wiki/concepts/simulated-readers-and-llm-judges.md).
