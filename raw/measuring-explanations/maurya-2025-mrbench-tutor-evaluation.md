---
title: "Unifying AI tutor evaluation: an evaluation taxonomy for pedagogical ability assessment of LLM-powered AI tutors"
author: Kaushal Kumar Maurya, KV Aditya Srivatsa, Kseniia Petukhova, Ekaterina Kochmar
year: 2025
url: https://arxiv.org/abs/2412.09416
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
NAACL 2025. Abstract, taxonomy and the paragraph on LLM-based evaluation read. Eight pedagogical dimensions for
tutor responses to student mistakes in math (mistake identification, mistake location, revealing of the answer,
providing guidance, actionability, coherence, tutor tone, human-likeness); MRBench of 192 conversations and 1,596
responses from seven LLM and human tutors, annotated by four trained annotators.

## Key points
- Prometheus2 and Llama-3.1-8B were tried as critic LLMs on the same dimensions; most of their correlations with
  the human annotations were negative (except human-likeness), so the authors call these LLM annotations
  unreliable for the challenging pedagogical dimensions.
- Suggested reasons include that the judge models were not trained on the taxonomy's dimensions.
- Human evaluation found LLM tutors fluent but often lacking pedagogical depth (search summary).

## Why it matters for this wiki
Direct evidence that general LLM judges can fail on pedagogical quality, the very property this project wants to
score; tested on small open models, so stronger judges may do better (assumption). See
[simulated readers and LLM judges](../../wiki/concepts/simulated-readers-and-llm-judges.md).
