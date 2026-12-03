---
title: Branching scenario
type: pattern
tags: [interaction, judgement, scenario, non-stem, role-play, professional, action-knowledge, interpersonal, diagnosis]
sources: [raw/non-stem-and-professional-explanation/moore-scenario-blog-posts.md, raw/non-stem-and-professional-explanation/moore-action-mapping.md, raw/non-stem-and-professional-explanation/ncase-adventures-with-anxiety.md, raw/non-stem-and-professional-explanation/clark-scenario-based-elearning-snippets.md, raw/explorable-explanations/case-4-more-design-patterns.md, raw/interpersonal-skills/kron-2017-mpathic-vr-virtual-human-rct.md, raw/interpersonal-skills/pilnick-2018-conversation-analysis-role-play-simulation-review.md, raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md, raw/motor-tool-and-behaviour/bandura-1977-self-efficacy.md, raw/decision-and-tacit-knowledge/klein-borders-2016-shadowbox-training.md]
updated: 2026-12-03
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
  Qualified by the interpersonal strand: one blinded multisite RCT of a branching virtual-human simulation (MPathic-VR,
  N = 210 vs 211 medical students) found a small transfer advantage on an unannounced OSCE (global composite .806 vs
  .752, eta squared .0145; only the non-verbal scale significant alone), with a conflict of interest - the first
  author is president of the company and the second holds stock; the simulation arm also had an intercultural module the control arm lacked
  ([Kron et al. 2017](../../raw/interpersonal-skills/kron-2017-mpathic-vr-virtual-human-rct.md)). See the action-knowledge
  section below.
- Content without a model: [explaining without a simulatable model](../concepts/explaining-without-a-simulatable-model.md).

## Action knowledge: three variants
Added 2026-12-03 from the interpersonal, how-to exemplars and decision strands.

**Branching dialogue with near-miss options (interpersonal skills).** At each exchange the other person speaks; the
learner chooses one of three responses that "appeared similar on the surface, but differed in key pedagogical
constructs" and **speaks the chosen line aloud**; the other person reacts. After the first run an **after-action
review** explains the evidence behind the choices and their consequences and names the principles, deliberately
*without marking which choices were right or wrong*; then a second run. The protagonist can be a **coping model** who
first gets it wrong and recovers, which Bandura found more helpful than a facile expert
([note](../../raw/motor-tool-and-behaviour/bandura-1977-self-efficacy.md)). Options should come from transcripts of
real talk where possible: role-played conversations exaggerate assessable behaviour (Stokoe's finding, as summarised
in [Pilnick et al. 2018](../../raw/interpersonal-skills/pilnick-2018-conversation-analysis-role-play-simulation-review.md)).
Evidence: the MPathic-VR trial above (small transfer effect, interested authors).

**Evidence-reading mystery (diagnostic skills).** One specific, real case per mystery (about five minutes each); the
learner picks what to check, sees the **real evidence** (tool output, the employee's actual words), **interprets it in
a free-text box before the reveal**, then gets the interpretation with the relevant part highlighted; findings
collect in a "what you know" inventory; occasional red herrings teach ruling causes out; the learner **always
solves it** - a wrong choice costs only time; an epilogue says how common the case is. Players' most common critique
was a missing option they would have tried, so playtest and add it
([Evans 2021](../../raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md);
https://jvns.ca/blog/2021/04/16/notes-on-debugging-puzzles/). For a situation-type library built from the same
cases see [situation-recognition drill](situation-recognition-drill.md).

**Static decision points instead of a graph.** When consequences matter less than the reasoning, a scenario with two
to four decision points, ranking and expert comparison is cheaper and has measured effects on agreement with experts:
[commit, then compare with the expert](commit-then-compare-with-expert.md).

**Contradictions.**
- *Consequences or always win*: this page's step 4 shows consequences in the world and lets bad paths end early; Evans'
  mysteries are always solvable and a wrong choice only costs time. Plausibly consequences for practising recovery,
  always-win for learning to read evidence (assumption).
- *Mark or not mark*: Moore's reflection names the category of the choice; MPathic-VR's review withheld right/wrong
  marks and talked principles. No comparison found.
- *Branching or static*: ShadowBox is static and measured; branching simulates consequences; no head-to-head study
  ([Klein & Borders 2016](../../raw/decision-and-tacit-knowledge/klein-borders-2016-shadowbox-training.md)).

## Generating it from text
Extract the critical decision and the common mistakes with why each tempts; generate the branch graph as data
(markdown scenes with choice links are easy to generate and review); every consequence must be grounded in
the source or flagged as invented; check path lengths and that each ending names a principle.

## Fits
Interactive HTML: native. Static: a decision tree with commentary, or "what would you do?" boxes with turn-page
answers. Slides: facilitated discussion slides per decision.

## Related patterns
[Predict, then reveal](predict-then-reveal.md) · [Wrong model made to fail](wrong-model-made-to-fail.md) ·
[Contrasting cases](contrasting-cases.md) (cross-coded mini-cases) · [Cast and scene](cast-and-scene.md) ·
[Commit, then compare with the expert](commit-then-compare-with-expert.md) ·
[Situation-recognition drill](situation-recognition-drill.md) ·
[Mistake gallery and error-framed practice](mistake-gallery-and-error-framed-practice.md) ·
[Modelled performance with visible thinking](modelled-performance-with-visible-thinking.md)
