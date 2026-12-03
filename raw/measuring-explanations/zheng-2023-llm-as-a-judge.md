---
title: "Judging LLM-as-a-judge with MT-Bench and Chatbot Arena"
author: Lianmin Zheng et al.
year: 2023
url: https://arxiv.org/abs/2306.05685
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
arXiv v4 (December 2023). Abstract
and the section on judge biases read. Uses strong LLMs to judge open-ended chat answers, measures their biases, and
compares their verdicts with expert and crowd human preferences.

## Key points
- Named biases: **position bias** (favouring an answer because of where it appears), **verbosity bias** (favouring
  longer answers even when not clearer), **self-enhancement bias** (favouring answers from the judge's own model),
  and limited reasoning ability (e.g. on math grading).
- Position bias (Table 2, pairs of similar answers judged twice with order swapped): consistency was 65% for GPT-4,
  46% for GPT-3.5 and 24% for Claude-v1 with the default prompt; most judges favoured the first position.
- Mitigations proposed: swap positions and count only consistent verdicts (or call a tie), few-shot examples,
  chain-of-thought or reference-guided grading for math.
- Agreement: GPT-4 judgments agreed with human preferences over 80% of the time, about the level at which humans
  agree with each other.

## Short quotes (optional, each < 40 words)
- "strong LLM judges like GPT-4 can match both controlled and crowdsourced human preferences well, achieving over 80%
  agreement, the same level of agreement between humans"

## Why it matters for this wiki
The bias list every LLM critic of explanations must be designed around (pairwise with swapped order, judge from a
different model family than the generator, length controlled). The 80% figure is for chat preference, not for
learning. See [simulated readers and LLM judges](../../wiki/concepts/simulated-readers-and-llm-judges.md).
