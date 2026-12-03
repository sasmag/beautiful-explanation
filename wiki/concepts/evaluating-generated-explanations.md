---
title: Evaluating generated explanations
type: concept
tags: [evaluation, rubric, vlm-judge, user-study, learning-outcome]
sources: [raw/llm-generated-explanations/google-generative-ui.md, raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md, raw/llm-generated-explanations/learn-your-way-google.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/ee-eval-explorable-explanations.md, raw/llm-generated-explanations/text2vis-chart-benchmarks.md, raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md, raw/measuring-explanations/bavaresco-2025-judge-bench.md, raw/measuring-explanations/maurya-2025-mrbench-tutor-evaluation.md]
updated: 2026-12-03
---
# Evaluating generated explanations

Methods found, from cheapest to most valid. All numbers are authors' claims via summaries.

1. **Executes / renders** - pass rate (Text2Vis, ReLook zero-reward rule).
2. **LLM/VLM judge with a rubric** - Text2Vis scores answer correctness, code execution, readability, chart accuracy. [GenUI](../entities/genui-salt-nlp.md) generates a *per-query* rubric with weights ("adaptive reward"). Caveat: small VLM judges and general multimodal models align only moderately with human design preference.
3. **Reference comparison** - Google's PAGEN: generated pages vs pages by contracted expert developers; "comparable in 50% of cases".
4. **Pairwise human preference** - Google (vs markdown), GenUI (76-participant study on own queries per README; >70% in v1 / "72% improvement" in v2 abstract). Measures liking, not learning.
5. **Structural analysis** - EE-Eval models an explorable as a finite state machine and compares with an ideal FSM encoding pedagogical intent.
6. **Learner outcomes** - Code2Video's TeachQuiz (a VLM that has "unlearned" a concept is quizzed after watching - a proxy, not human learners), [Learn Your Way](../entities/learn-your-way.md) (+11 points on a 3-5 day retention check, 78% vs 67%, n = 60), a human-in-the-loop [Manim](../entities/manim.md) study (LLM2Manim, 100 undergraduates; the 83% vs 78% figures could not be confirmed, unverified). Closest to the actual goal.

**Recommendation for this wiki's later generation stage (assumption).** Combine: automated render checks, a per-input rubric derived from the plan ([plan-then-render](plan-then-render.md)) including this wiki's [pedagogical clarity checklist](pedagogical-clarity-checklist.md), a VLM look at screenshots ([render-look-fix](render-look-fix-loops.md)), and occasional human or quiz-based validation. Do not treat VLM score as ground truth.

**Gap.** No source found compares generated and hand-crafted explanations on learning outcomes for the same topic.

**Update 2026-12-03 (measuring-explanations strand).** LLM and VLM judges must be validated per task: agreement with
humans varies by property and data ([JUDGE-BENCH](../../raw/measuring-explanations/bavaresco-2025-judge-bench.md)),
and on pedagogical dimensions of tutor responses two open judge models correlated negatively with trained annotators
([MRBench](../../raw/measuring-explanations/maurya-2025-mrbench-tutor-evaluation.md)). Judge design rules and the
narrow supported uses of simulated readers are on
[simulated readers and LLM judges](simulated-readers-and-llm-judges.md). How to build the learner-outcome rung
cheaply: [comprehension test design](comprehension-test-design.md), [cheap reader studies](cheap-reader-studies.md),
and the protocol at the end of the [strand overview](../syntheses/strand-measuring-explanations.md).
