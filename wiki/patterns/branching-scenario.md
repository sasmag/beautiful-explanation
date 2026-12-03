---
title: Branching scenario
type: pattern
tags: [interaction, judgement, scenario, non-stem, role-play, professional]
sources: [raw/non-stem-and-professional-explanation/moore-scenario-blog-posts.md, raw/non-stem-and-professional-explanation/moore-action-mapping.md, raw/non-stem-and-professional-explanation/ncase-adventures-with-anxiety.md, raw/non-stem-and-professional-explanation/clark-scenario-based-elearning-snippets.md, raw/explorable-explanations/case-4-more-design-patterns.md]
updated: 2026-12-02
---
# Branching scenario

Merges "Choice-with-category-feedback scene", "Branching scenario with redemption paths" and Case's "role
play".

## Intent
Teach a judgement (what to say, what to do, whom to trust) by letting the reader decide in a realistic
situation and see the consequence; feedback names the category or principle the choice belonged to.

## When to use / when not
- Use for content with no simulatable model: interpersonal skills, professional judgement, ethics, safety
  calls, customer disputes; for readers with some background.
- Not for novices who lack the vocabulary, for rigid procedures ([swimlane and step list](swimlane-and-step-list.md)),
  or when a simple fact is wanted.
- Role play suits questions without a right answer; avoid preaching.

## How it works
1. Start from the decision people must make (action mapping): goal, what people must do, practice, only the
   information the practice needs.
2. Trigger scene with the case data a person would have; dialogue as spoken lines.
3. 3-4 options, each plausible to a less experienced person; no joke options; wrong options are real
   mistakes with the reason they tempt.
4. Show consequences in the world (what the other person says or does), not "Incorrect!"; then a short
   reflection that names the principle or category.
5. About seven decisions per main path for exploratory scenarios; short bad paths may end early; undo for
   exploration, redemption paths when practising recovery.
6. Test an early draft with typical learners.

## Exemplars
- Adventures with Anxiety: the player picks a typical anxious thought and the game names its category
  (https://ncase.me/anxiety/); scenes are plain markdown with choice links.
- Cathy Moore's scenario posts (https://blog.cathy-moore.com/3-ways-to-help-people-learn-from-mistakes-in-branching-scenarios/).

## Evidence
- Practitioner literature; Moore labels her numbers as experience, not research
  ([scenario-based learning](../concepts/scenario-based-learning.md), [Cathy Moore](../entities/cathy-moore.md)).
- Clark and Mayer reportedly found effectiveness evidence mixed (snippet, unverified).
- No measured outcome for branching scenarios was found ([strand: non-STEM](../syntheses/strand-non-stem-and-professional-explanation.md)).
- Content without a model: [explaining without a simulatable model](../concepts/explaining-without-a-simulatable-model.md).

## Generating it from text
Extract the critical decision and the common mistakes with why each tempts; generate the branch graph as data
(markdown scenes with choice links are easy to generate and review); every consequence must be grounded in
the source or flagged as invented; check path lengths and that each ending names a principle.

## Fits
Interactive HTML: native. Static: a decision tree with commentary, or "what would you do?" boxes with turn-page
answers. Slides: facilitated discussion slides per decision.

## Related patterns
[Predict, then reveal](predict-then-reveal.md) · [Wrong model made to fail](wrong-model-made-to-fail.md) ·
[Contrasting cases](contrasting-cases.md) (cross-coded mini-cases) · [Cast and scene](cast-and-scene.md)
