---
title: Simulated readers and LLM judges (what they can and cannot measure)
type: concept
tags: [evaluation, llm-judge, simulated-learner, validity, measuring-explanations]
sources: [raw/measuring-explanations/zheng-2023-llm-as-a-judge.md, raw/measuring-explanations/bavaresco-2025-judge-bench.md, raw/measuring-explanations/maurya-2025-mrbench-tutor-evaluation.md, raw/measuring-explanations/srivatsa-2025-llms-simulate-student-abilities.md, raw/measuring-explanations/acquaye-2026-llm-student-simulations-item-difficulty.md, raw/measuring-explanations/he-yueya-2024-lm-judgments-educational-content.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/measuring-explanations/powers-1993-and-katz-1990-passage-independence.md, raw/measuring-explanations/kaushik-lipton-2018-how-much-reading.md]
updated: 2026-12-03
---
# Simulated readers and LLM judges

A generation loop would like a free, instant stand-in for readers. There are two kinds:

- an LLM that *answers the comprehension questions* as a reader (a simulated learner or proxy student);
- an LLM that *judges* an explanation's quality or predicts its effect (LLM-as-judge).

The 2023-2026 evidence read in this strand supports narrow uses of both and rules out using either as the score.

## LLM as reader answering questions

- **They know too much.** Strong general models outperform the average student at every grade on NAEP mathematics
  and reading items. Prompts that ask for a grade-level student shift performance, but no model-prompt pair matched
  real students across subjects and grades. Minimum checks before using a proxy: grade alignment, rising ability
  with grade, and stable prompts ([Srivatsa et al. 2025](../../raw/measuring-explanations/srivatsa-2025-llms-simulate-student-abilities.md)).
- **They forget to be ignorant.** Asked how a fifth grader would answer after some instruction, an LM often
  answered perfectly, forgetting the student's limited knowledge. It had "a poor model of the dynamics of student
  learning" ([He-Yueya et al. 2024](../../raw/measuring-explanations/he-yueya-2024-lm-judgments-educational-content.md)).
- **Simulation can rank items.** Classrooms of role-played students at four proficiency levels, analysed with item
  response theory, reproduced real item difficulty with correlations up to 0.82. Weaker models simulated better than
  stronger ones ([Acquaye et al. 2026](../../raw/measuring-explanations/acquaye-2026-llm-student-simulations-item-difficulty.md)).
- **TeachQuiz** has a VLM "unlearn" a concept and then quizzes it after it watches a generated video. It is a proxy
  whose relation to human learning was not reported in the sources read
  ([Code2Video](../entities/code2video.md); [note](../../raw/llm-generated-explanations/code2video-manim-lineage.md)).

**Consequence (assumption).** A model's score after reading an explanation will sit near ceiling for most topics
and will not discriminate between explanations. Three uses are supported:

1. **Item screening.** Run items with no explanation. Items the model answers from world knowledge are leaky, which
   is the machine version of the SAT passage-independence finding
   ([note](../../raw/measuring-explanations/powers-1993-and-katz-1990-passage-independence.md);
   [note](../../raw/measuring-explanations/kaushik-lipton-2018-how-much-reading.md)). Also flag items whose key the
   model disputes, as possibly ambiguous.
2. **Difficulty ranking** of a large item pool before human piloting, using a weaker model and role-played
   proficiency levels (Acquaye).
3. **Confusion hunting.** A model told to narrate "where I got lost" as a naive reader, with the Evans categories
   ([learner feedback loops](learner-feedback-loops.md)), as a pre-pilot lint. Whether it finds the confusions humans
   find is untested ([test with questions, not ratings](../patterns/test-with-questions-not-ratings.md)).

## LLM as judge

- **Known biases** (Zheng et al. 2023): position bias, verbosity bias, self-enhancement bias, and limited reasoning
  on graded items. With swapped order, GPT-4 was consistent in only 65% of pairs of similar answers. GPT-4 agreed
  with human chat preferences over 80% of the time, about as often as humans agree with each other
  ([note](../../raw/measuring-explanations/zheng-2023-llm-as-a-judge.md)).
- **Agreement does not transfer.** Across 20 annotated NLP datasets, each model's correlation with humans varied
  widely by property, by whether the human judges were experts, and by whether the text was human- or
  model-written. The authors' conclusion: validate against human judgments before use
  ([JUDGE-BENCH](../../raw/measuring-explanations/bavaresco-2025-judge-bench.md)).
- **Pedagogy is hard to judge.** On eight pedagogical dimensions of tutor responses, two open judge models
  (Prometheus2, Llama-3.1-8B) correlated *negatively* with trained annotators on most dimensions
  ([MRBench](../../raw/measuring-explanations/maurya-2025-mrbench-tutor-evaluation.md)).
- **Predicting effects can work coarsely.** GPT-3.5, prompted as an educational expert, replicated the expertise
  reversal and variability effects, and teachers' preferences aligned with its worksheet judgments. The authors
  limit it to a coarse evaluator that helps humans: "not to replace human evaluators or empirical studies"
  ([He-Yueya et al. 2024](../../raw/measuring-explanations/he-yueya-2024-lm-judgments-educational-content.md)).

**Consequence (assumption).** LLM judges are useful inside the generation loop as critics for rubric items that can
be checked against the page ([quality rubric](../processes/quality-rubric.md),
[render, look, fix](render-look-fix-loops.md)) and as a coarse prior on which variant to send to readers. Design
rules for them:

- compare pairwise and run each pair in both orders;
- use a judge from a different model family than the generator (against self-enhancement);
- control for length;
- calibrate against this project's own human comprehension and liking data before trusting any threshold.

Report the judge-human correlation alongside every judge score.

## In this project (2026-12)

The first experiment's machine screens matched the ceiling consequence above: frontier and weaker models answered
nearly all items of four well-known topics without the page, and the most useful role was a simulated skimmer that
located lost points to single sentences. This project's observations, no human data yet:
[testing explanations with simulated readers](../processes/testing-explanations-with-simulated-readers.md).

## Related

[Testing explanations with simulated readers](../processes/testing-explanations-with-simulated-readers.md) ·
[Evaluating generated explanations](evaluating-generated-explanations.md) ·
[Comprehension test design](comprehension-test-design.md) ·
[Failure modes of generated explanations](generated-explanation-failure-modes.md) ·
[Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
