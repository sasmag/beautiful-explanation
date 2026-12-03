---
title: Learn Your Way (Google Research)
type: entity
tags: [education, personalization, multi-representation, learnlm]
sources: [raw/llm-generated-explanations/learn-your-way-google.md]
updated: 2026-12-02
---
# Learn Your Way

Google Research / LearnLM experiment (September 2025, Google Labs) that converts a textbook chapter into personalised, multi-format learning material; technical report "Towards an AI-Augmented Textbook" (arXiv 2509.13348). Primary pages were not fetchable; details below are from search summaries.

**Architecture.** Two steps: (1) personalise the source text to grade level and interests; (2) transform it into several representations (mind maps, audio lessons, interactive quizzes) and assessments. Source text is the anchor; every format is derived from it, which limits drift.

**Reported outcome (authors' claim).** +11 percentage points on a long-term recall test vs a standard digital reader; 93% vs 67% would want to keep using it. Study size and design were not checked (unverified).

**Why it matters.** It is one of the few generated-material systems with a retention measure, and it operationalises [dual coding](../concepts/dual-coding-theory.md) and [retrieval practice](../concepts/retrieval-practice-and-desirable-difficulties.md) by default (assumption: the mapping is mine, not the authors' wording). Its mind maps relate to [concept maps](../concepts/concept-map.md).

**Tension.** Personalisation changes the explanation per reader; whether interest-matching helps or acts as a [seductive detail](../concepts/coherence-and-seductive-details.md) is not settled by these sources.
