---
title: Worked example, then faded twin
type: pattern
tags: [structure, procedure, worked-examples, fading, lesson, all-formats, action-knowledge, modelling-examples, whole-task]
sources: [raw/learning-science/renkl-2023-worked-examples-for-ill-structured-content.md, raw/learning-science/fiorella-2023-making-sense-of-generative-learning.md, raw/learning-science/kalyuga-2007-expertise-reversal-effect-review.md, raw/learning-science/barbieri-2023-worked-examples.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/kalyuga-expertise-reversal-effect.md, raw/slides-course-material/merrill-first-principles.md, raw/slides-course-material/van-merrienboer-4cid.md, raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md, raw/decision-and-tacit-knowledge/van-gog-paas-van-merrienboer-process-oriented-worked-examples.md, raw/skill-learning-science/costa-miranda-melo-2022-4cid-meta-analysis.md, raw/skill-learning-science/neck-leuders-reinhold-2025-4cid-professional-development.md, raw/skill-learning-science/schmidt-bjork-1992-new-conceptualizations-of-practice.md, raw/procedural-instructions/eiriksdottir-catrambone-2011-procedural-instructions-principles-examples.md]
updated: 2026-12-03
---
# Worked example, then faded twin

Merges "Worked example with backward-faded twin" and "Faded support across lessons".

## Intent
Teach a procedure or a kind of reasoning by a fully worked case with a reason per step, then an
isomorphic case with the last step left to the reader, then more steps removed each round, with immediate
feedback; across a course, early lessons give full solutions and later ones withdraw them.

## When to use / when not
- Use for skills and procedures in well-structured domains (mathematics, physics, programming, applying a
  rule to a case).
- Not for readers who already master the procedure (it becomes slower than solving; expertise reversal).
- Productive-failure research argues for attempt-first on conceptual goals; the two are unresolved
  ([attempt before instruction](attempt-before-instruction.md)).

## How it works
1. Worked example: every step shown, each with its reason or principle named.
2. Twin: same structure, different surface; last step left blank, answer revealed on commit.
3. Fade backward: remove the last two steps, then three, until the reader solves a whole problem.
4. Feedback immediately after each attempt.
5. Across lessons: route the reasoning content (why) into the explanation and the routine step lists into a
   just-in-time job aid (4C/ID's supportive vs procedural information).

## Exemplars
- Momentum article's sections titled "Example: ..." alternate theory with worked cases
  (https://distill.pub/2017/momentum/).
- No interactive faded-example exemplar was torn down in the strands (gap).

## Evidence
- Worked-example effect, mathematics: g = 0.48 (Barbieri et al. 2023); backward fading reported to improve
  near transfer (Renkl, Atkinson) ([worked examples and fading](../concepts/worked-examples-and-fading.md);
  snippet-level).
- Disagreement: adding self-explanation prompts lowered the benefit in Barbieri et al., but helped combined
  with fading in Atkinson, Renkl and Merrill 2003 (same page). Renkl 2023 and Fiorella 2023 (read) both say
  learners rarely self-explain unprompted and that principle-based prompts help; the Barbieri conflict is
  therefore unresolved, not settled in either direction.
- Kalyuga 2007 (read): the worked-example advantage disappeared and then reversed after intensive training of the
  same learners - hence the fade.
- Reverses for experts ([expertise reversal effect](../concepts/expertise-reversal-effect.md)).
- Course sequencing: Merrill 2002 (read in full) recommends a worked demonstration of the whole task first and
  "diminishing coaching"; the 4C/ID group's paper (read) describes worked example, then completion task, then
  conventional task, with small adaptive-support studies (n of 8 to 11 per group; transfer .55 vs .39 vs .33 in one).
  Merrill states his principles are a synthesis without an empirical review
  ([instructional design models](../concepts/instructional-design-models-for-course-sequencing.md)).

## Action knowledge: beyond well-structured problems
Added 2026-12-03 from the skill-learning, decision and procedural strands.

- **Modelling examples.** For skills that are performed rather than calculated (writing, assertive communication,
  collaboration, motor and tool skills), the worked example is a person doing the task: see
  [modelled performance with visible thinking](modelled-performance-with-visible-thinking.md) and, for tools,
  [operator-view demonstration](operator-view-demonstration.md). The fade is the same: model, then the learner
  completes the second half, then performs alone.
- **Completion dialogue** (assumption, untested): the interpersonal analogue of a completion problem - a transcript
  with the model's lines for the first phase and blanks for the learner's lines in the last phase, then fewer lines
  given each round, scored with the [behaviour checklist](behaviour-checklist.md).
- **Whole-task ladder** (4C/ID): order *task classes* from simple to complex versions of the **whole** task (a short
  one-to-one before a conflict with a whole team), not part-skills first; within each class go worked example ->
  completion -> unsupported task; vary the cases within a class and interleave them; give the reasoning before the
  class and the routine step help just in time ([lesson plus job aid](lesson-plus-job-aid.md)).
- **Process information fades first.** Explaining the why and how of each step raised effort but not transfer when
  added to worked examples, and became redundant as training progressed; start process-oriented, switch to
  product-oriented ([van Gog et al.](../../raw/decision-and-tacit-knowledge/van-gog-paas-van-merrienboer-process-oriented-worked-examples.md)).
  Contrast: the same rationale may help after the learner has committed to an answer
  ([commit, then compare with the expert](commit-then-compare-with-expert.md)).
- **Evidence**: example-problem pairs and examples-only beat problem solving only, problem-example pairs did not
  (novices); subgoal labels help; random rather than blocked sequencing of example types raised load and improved
  transfer; for motor skills alternating observation and practice beat practice only for transfer
  ([van Gog & Rummel 2010](../../raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md);
  [Schmidt & Bjork 1992](../../raw/skill-learning-science/schmidt-bjork-1992-new-conceptualizations-of-practice.md)).
  Specific instructions help first performance, general ones learning and transfer; fading serves both
  ([Eiriksdottir & Catrambone](../../raw/procedural-instructions/eiriksdottir-catrambone-2011-procedural-instructions-principles-examples.md)).
  Evidence for 4C/ID as a whole is weak (d = 0.79, 12 non-randomised studies; g = 0.76 pre-post without control
  groups, near zero in medicine) ([Costa et al. 2022](../../raw/skill-learning-science/costa-miranda-melo-2022-4cid-meta-analysis.md),
  [Neck et al. 2025](../../raw/skill-learning-science/neck-leuders-reinhold-2025-4cid-professional-development.md)).

## Generating it from text
From a procedure in the input, generate a worked case with a reason per step (computed, not guessed), an
isomorphic twin with a different surface, and the fading schedule. Validate that the twin really has the
same step structure. Generate the expected answer and one feedback line per likely error.

## Fits
Interactive: fill-in steps with reveal. Static: worked example, then exercise with answers on the next page.
Slides: worked example slides, then a practice slide.

## Related patterns
[Self-explanation and recall prompts](self-explanation-and-recall-prompts.md) ·
[Backward-designed lesson](backward-designed-lesson.md) · [Main line plus details](main-line-plus-details.md) ·
[Modelled performance with visible thinking](modelled-performance-with-visible-thinking.md) ·
[Rules, model, rehearse](rules-model-rehearse.md) · [Lesson plus job aid](lesson-plus-job-aid.md)
