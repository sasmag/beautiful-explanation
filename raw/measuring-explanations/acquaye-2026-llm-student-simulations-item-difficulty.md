---
title: "Take out your calculators: estimating the real difficulty of question items with LLM student simulations"
author: Christabel Acquaye, Yi Ting Huang, Marine Carpuat, Rachel Rudinger
year: 2026
url: https://arxiv.org/abs/2601.09953
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
arXiv 2601.09953 v2 (April 2026); an ACL 2026 Findings version is indexed (search result). Abstract and method
overview read. Open-source LLMs role-play classrooms of students at four NAEP proficiency levels answering math
multiple-choice items; an IRT model is fitted to the simulated answers and its item difficulties compared with real
NAEP item statistics.

## Key points
- LLMs are poor direct judges of item difficulty, but simulation works better: correlations with real item
  correctness rates up to 0.75, 0.76 and 0.82 for grades 4, 8 and 12.
- Role-plays with diverse named students beat student IDs; stratifying names by gender and race helped further.
- Models with weaker math ability (Gemma) predicted real difficulty better than stronger ones (Llama, Qwen).
- Classroom size trades computation against accuracy.
- Related work cited there and in search results: LLM answer sets used to pretest items (Liu et al., 2025) (not read).

## Why it matters for this wiki
LLM simulation is useful for ranking items by difficulty before human testing (spotting items that are too easy or
too hard), not for measuring what a reader learned from an explanation. See
[simulated readers and LLM judges](../../wiki/concepts/simulated-readers-and-llm-judges.md).
