---
title: Editorial lint pass
type: pattern
tags: [system, review, checklist, coherence, quality, process]
sources: [raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/mayer-2023-research-based-principles-handout.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md, raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md, raw/learning-science/sundararajan-adesope-2020-seductive-details.md, raw/interactive-articles/distill-reviewer-worksheet.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/production-processes/distill-review-process-and-worksheet.md]
updated: 2026-12-03
---
# Editorial lint pass

Merges "Pedagogy checklist pass", "Confusing-patterns lint", "Deletion pass", "Removal / table test for
illustration", "Interactive-or-explanation gate" and "Rubric-as-critic".

## Intent
Run separate yes/no review passes over a draft, each looking for one kind of failure, because explanation
quality has no natural "done" state and authors (and models) stop at "correct".

## When to use / when not
- Use on every draft, after the plan and again after rendering.
- Each pass should be a separate critic prompt; a combined "is this good?" judge is less useful (assumption,
  following [Distill](../entities/distill-pub.md)'s separate scores for structure, prose and diagrams).

## How it works
Passes (yes/no per section or figure):
1. **Pedagogy checklist** (Sanderson): motivating question present; abstraction preceded by examples;
   definitions after a motivating example; core ideas have diagrams; derivations rediscoverable;
   simplifications flagged; no "obviously"; a named reader who would care.
2. **Confusing patterns** (Evans's list, 13 patterns): inconsistent audience assumptions, strained analogy,
   too many new concepts at once, starts abstract, no realistic example, what without why, missing key idea,
   and the rest of her list.
3. **Deletion pass**: for each sentence, mark and effect, name the later step it supports; delete what supports
   none; move kept-for-interest material after the core and away from the main figure. LLM-typical
   enthusiasm, fun facts and decorative imagery go first.
4. **Removal and table tests**: delete the drawing (or strip the graphic to a plain table); if nothing is lost it
   was decoration. Key-idea test; tone-match test.
5. **Interactive-or-explanation gate**: for every live figure, does it show only the output or show why?
6. **Element-count check**: how many new things per step for the stated reader ([one new thing per step](one-new-thing-per-step.md)).
7. **Spine check**: no "and then" links ([but/therefore spine](but-therefore-spine.md)).
8. Cut about 10% (Case's editorial rule).

## Exemplars
- Distill reviewer worksheet with separate 1-5 scores for article structure, writing style, diagram/interface style, impact of diagrams, readability, plus a correctness and integrity block
  (https://distill.pub/journal/).
- Julia Evans, "Patterns in confusing explanations" (https://jvns.ca/blog/confusing-explanations/).
- Patel's year-later redesign of a diagram whose accent sat on the output (https://www.redblobgames.com/making-of/circle-drawing/).

## Evidence
- Coherence / seductive details: Mayer's median d = 0.86 over 18 of 19 tests (2023 chapter, read); independent
  pooling g = 0.33 [0.18, 0.48] (Sundararajan and Adesope 2020, quoted in Noetel et al. 2022, read), larger when
  the detail stays on screen (0.43) than when transient (0.12, not significant); "small" in a 2026 pooling
  (snippet-level) ([coherence and seductive details](../concepts/coherence-and-seductive-details.md)).
- Sanderson says his own first drafts fail "examples before abstraction" every time, so the rule needs an
  enforced pass ([pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md)).
- Tests from practitioners: [explanatory versus decorative illustration](../concepts/explanatory-versus-decorative-illustration.md),
  [Julia Evans](../entities/julia-evans.md), [explanation quality rubrics](../concepts/explanation-quality-rubrics.md).
- Tension: charm and humour used on purpose by admired makers vs the coherence literature; compatible only when
  the amusing element carries the mechanism ([strand: static visual formats](../syntheses/strand-static-visual-formats.md)).

## Generating it from text
Encode each pass as a separate prompt with a fixed output schema {location, check, pass/fail, fix}. Feed failures
back into the plan, not just the prose. Do not let the same pass both write and judge.

## Fits
All; review is format-independent, with format-specific items (slide headline test, figure removal test).

## Related patterns
[Render, look, fix loop](render-look-fix-loop.md) · [Plan before render](plan-before-render.md) ·
[Test with questions, not ratings](test-with-questions-not-ratings.md)
