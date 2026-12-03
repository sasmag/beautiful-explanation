---
title: "How much reading does reading comprehension require? A critical investigation of popular benchmarks"
author: Divyansh Kaushik, Zachary C. Lipton
year: 2018
url: https://arxiv.org/abs/1808.04926
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
arXiv v2 (2018); abstract and introduction read. Establishes question-only and passage-only baselines for
machine reading-comprehension benchmarks (bAbI, SQuAD, CBT, CNN, Who-did-What).

## Key points
- Question-only and passage-only models often perform surprisingly well: on 14 of 20 bAbI tasks passage-only
  models exceed 50% accuracy, sometimes matching the full model; in CBT only the last of 20 sentences is needed.
- SQuAD and CNN appear better constructed.
- Recommendation implied by the design: report partial-input baselines when claiming that a task requires reading.

## Why it matters for this wiki
The machine-learning counterpart of the SAT passage-independence findings: an evaluation must show that answering
needs the input. For generated explanations, run the question set with no explanation as a baseline. See
[comprehension test design](../../wiki/concepts/comprehension-test-design.md).
