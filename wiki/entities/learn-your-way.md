---
title: Learn Your Way (Google Research)
type: entity
tags: [education, personalization, multi-representation, learnlm]
sources: [raw/llm-generated-explanations/learn-your-way-google.md]
updated: 2026-12-02
---
# Learn Your Way

Google Research / LearnLM experiment (September 2025, Google Labs) that converts a textbook chapter into personalised, multi-format learning material; technical report "Towards an AI-Augmented Textbook" (arXiv 2509.13348). Primary pages were not fetchable; details below are from search summaries of the Google Research blog and arXiv records (re-checked 2026-12-02).

**Architecture.** Two steps: (1) personalise the source text to grade level and interests; (2) transform it into several representations (immersive text, section-level quizzes, slides with narration, audio lessons, mind maps) and assessments. Source text is the anchor; every format is derived from it, which limits drift.

**Reported outcome (authors' claim, per Google blog via search summaries).** Randomised trial, 60 students aged 15-18, up to 40 minutes on one passage (adolescent brain development), vs a standard digital PDF reader. Retention check 3-5 days later: 78% vs 67%, i.e. +11 percentage points (absolute). 93% vs 67% said they would want to use it for future learning. Small, single topic, single short session; not independently replicated.

**Why it matters.** It is one of the few generated-material systems with a retention measure, and it operationalises [dual coding](../concepts/dual-coding-theory.md) and [retrieval practice](../concepts/retrieval-practice-and-desirable-difficulties.md) by default (assumption: the mapping is mine, not the authors' wording). Its mind maps relate to [concept maps](../concepts/concept-map.md).

**Tension.** Personalisation changes the explanation per reader; whether interest-matching helps or acts as a [seductive detail](../concepts/coherence-and-seductive-details.md) is not settled by these sources.
