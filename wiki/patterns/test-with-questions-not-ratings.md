---
title: Test with questions, not ratings
type: pattern
tags: [system, evaluation, fluency, learner-testing, process]
sources: [raw/other-traditions-and-critiques/carpenter-2013-fluency-illusion.md, raw/visual-math-craft/muller-2008-misconceptions-in-multimedia.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/learn-your-way-google.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/production-processes/nngroup-thinking-aloud.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/other-traditions-and-critiques/bastani-2025-guardrails.md, raw/non-stem-and-professional-explanation/passera-2017-flowcharts-swimlanes-timelines.md]
updated: 2026-12-02
---
# Test with questions, not ratings

Merges "Quiz-after-viewing as explanation metric", "No-help delayed post-test", "Learner-feedback categories"
and Case's playtesting rules.

## Intent
Judge an explanation by whether readers can answer discriminating questions afterwards, ideally after a delay
and without help, not by whether it felt clear; collect reader feedback as specific confusions at specific
places.

## When to use / when not
- Use whenever a pattern or a generator is evaluated, and for any explanation that will be reused.
- Preference ratings are still useful for reach and trust, but are not summed with comprehension.

## How it works
1. Write questions that separate the target model from the common wrong one (from the plan's misconceptions
   and check questions).
2. Test after reading, without the page, and where possible after a delay.
3. Reader feedback with fixed categories: learned / confused / question / love / suggestion, tied to a location;
   look for the same confusion at the same spot across readers.
4. Test from the outline stage; have testers interrupt at the first unclear moment, then summarise and apply
   (Case).
5. Automated proxy: a model quizzed after "reading" (TeachQuiz-style); treat as a proxy only.

## Exemplars
- [Julia Evans](../entities/julia-evans.md)'s beta readers and zine feedback site (https://jvns.ca/blog/2020/11/07/a-new-way-i-m-getting-feedback-on-my-zines--beta-readers-/).
- Learn Your Way's retention check 3-5 days later ([Learn Your Way](../entities/learn-your-way.md)).
- Code2Video's TeachQuiz ([Code2Video](../entities/code2video.md)).

## Evidence
- Carpenter et al. 2013: a fluent lecture raised predicted scores but not actual scores (digest only)
  ([critiques of the explainer canon](../concepts/critiques-of-the-explainer-canon.md)).
- Muller: clear exposition raised confidence, not scores ([misconceptions first](../concepts/misconceptions-first.md)).
- Retrieval strength vs storage strength ([retrieval practice and desirable difficulties](../concepts/retrieval-practice-and-desirable-difficulties.md)).
- Passera: visual guides felt slower though they were faster ([process and procedure diagrams](../concepts/process-and-procedure-diagrams.md)).
- Bastani et al. 2025 (write-up): unguarded AI help improved practice scores and lowered later exam scores
  ([distributional convergence](../concepts/distributional-convergence-and-the-ai-look.md)).
- Evaluation methods ladder ([evaluating generated explanations](../concepts/evaluating-generated-explanations.md));
  reader-testing practice ([learner feedback loops](../concepts/learner-feedback-loops.md)).
- Simulated-learner critics finding the same confusions as real readers is untested (assumption).

## Generating it from text
Generate the question set from the plan before writing the explanation (backward design); keep it out of the
generator's context when grading (assumption: to avoid teaching to the test). Store results per pattern so the
catalogue can be updated with evidence.

## Fits
Format-independent.

## Related patterns
[Self-explanation and recall prompts](self-explanation-and-recall-prompts.md) · [Editorial lint pass](editorial-lint-pass.md) ·
[Wrong model made to fail](wrong-model-made-to-fail.md) · [Backward-designed lesson](backward-designed-lesson.md)
