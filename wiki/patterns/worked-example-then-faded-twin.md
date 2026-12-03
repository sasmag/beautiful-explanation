---
title: Worked example, then faded twin
type: pattern
tags: [structure, procedure, worked-examples, fading, lesson, all-formats]
sources: [raw/learning-science/renkl-2023-worked-examples-for-ill-structured-content.md, raw/learning-science/fiorella-2023-making-sense-of-generative-learning.md, raw/learning-science/kalyuga-2007-expertise-reversal-effect-review.md, raw/learning-science/barbieri-2023-worked-examples.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/kalyuga-expertise-reversal-effect.md, raw/slides-course-material/merrill-first-principles.md, raw/slides-course-material/van-merrienboer-4cid.md]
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

## Generating it from text
From a procedure in the input, generate a worked case with a reason per step (computed, not guessed), an
isomorphic twin with a different surface, and the fading schedule. Validate that the twin really has the
same step structure. Generate the expected answer and one feedback line per likely error.

## Fits
Interactive: fill-in steps with reveal. Static: worked example, then exercise with answers on the next page.
Slides: worked example slides, then a practice slide.

## Related patterns
[Self-explanation and recall prompts](self-explanation-and-recall-prompts.md) ·
[Backward-designed lesson](backward-designed-lesson.md) · [Main line plus details](main-line-plus-details.md)
