---
title: "Can LLMs reliably simulate real students' abilities in mathematics and reading comprehension?"
author: KV Aditya Srivatsa, Kaushal Kumar Maurya, Ekaterina Kochmar
year: 2025
url: https://arxiv.org/abs/2507.08232
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
arXiv July 2025. Abstract and the guidelines section read. 489 NAEP items (mathematics and reading comprehension,
grades 4, 8, 12); an item response theory model places 11 LLMs on the same ability scale as real student
populations.

## Key points
- Without guidance, strong general-purpose models outperform the average student at every grade; weaker or
  domain-mismatched models may align only incidentally.
- Prompts that tell the model to act as a student of a given grade change performance, but no model-prompt pair
  matched the average student across subjects and grades.
- Proposed minimum checks before using an LLM as a "proxy student": grade alignment (ability estimate within about
  +/-1 logit of the grade's norm), developmental ordering (ability rises with grade; several models violated it),
  and prompt stability. The authors call these necessary, not sufficient.

## Why it matters for this wiki
A model asked to read an explanation and answer comprehension questions starts far above a novice reader, so its
score is near ceiling regardless of the explanation (assumption extrapolated from these results and He-Yueya et al.
2024). See [simulated readers and LLM judges](../../wiki/concepts/simulated-readers-and-llm-judges.md).
