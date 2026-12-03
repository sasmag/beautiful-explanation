---
title: Worked examples and fading
type: concept
tags: [learning-science, worked-examples, fading, completion-problems, procedural, cognitive-load]
sources: [raw/learning-science/renkl-2023-worked-examples-for-ill-structured-content.md, raw/learning-science/fiorella-2023-making-sense-of-generative-learning.md, raw/learning-science/kalyuga-2007-expertise-reversal-effect-review.md, raw/learning-science/barbieri-2023-worked-examples.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/kalyuga-expertise-reversal-effect.md, raw/learning-science/bisra-2018-self-explanation-and-chi-1994.md, raw/decision-and-tacit-knowledge/van-gog-paas-van-merrienboer-process-oriented-worked-examples.md, raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md]
updated: 2026-12-03
---
# Worked examples and fading

**Finding (worked example effect).** Novices learn a procedure or a kind of reasoning better by
studying fully worked solutions than by solving the same problems unaided. It is the oldest and
most cited effect of [cognitive load theory](cognitive-load-theory.md): unguided problem solving
uses up working memory on search, leaving little for noticing the structure of the solution.

## Evidence

- Meta-analysis in mathematics (Barbieri et al. 2023): g = 0.48 (0.43 in a conference version),
  holding both for first acquisition and for practice.
- In the same analysis, **adding self-explanation prompts to the examples lowered the benefit**,
  and - per a secondary summary - mixing in incorrect examples did not add anything.
- This sits awkwardly beside the [self-explanation](self-explanation.md) meta-analysis
  (g = 0.55 overall) and beside Atkinson, Renkl & Merrill (2003), where prompting learners to name
  the principle behind each step, combined with fading, helped. Unresolved; plausible moderators
  are prompt format and time on task (assumption).

- Mechanism and sequence from Renkl (2023, read): novices solving problems overload working memory
  and fall back on superficial strategies (copying a solved problem and changing numbers);
  examples let them grasp the principles first. The classical order is principles first
  (about 10 minutes), then examples with prompts that relate example parts to principles, then
  problems. Many learners do not self-explain spontaneously, so prompts are advised.
- Fiorella (2023, partly read): benefit depends on learners producing principle-based
  explanations; Atkinson et al. 2003 found prompts to name the probability principle raised transfer;
  grouping steps by sub-goal (Catrambone 1996) improved explanations and transfer. Instructor
  explanations can interfere with learner self-explanations.
- Kalyuga (2007, partly read): the advantage over problem solving vanished and then reversed as
  the same learners gained experience.

Strength: strong for well-structured domains (mathematics, physics, programming). For ill-structured
content Renkl reports that worked examples have been tried for arguing, proofs, diagnosis and
writing, with the caution that the *example's own topic* must be easy or pre-taught, because low
prior knowledge there hurt learning of the target principle (Hilbert et al.); effect sizes for this
were not seen.

## Fading: from example to exercise

A worked example alone leaves the reader passive. **Fading** removes the worked steps
progressively (Renkl, Atkinson and colleagues):

1. Complete example - every step shown and justified.
2. Same structure, last step left to the reader.
3. Last two steps left out.
4. ... until the reader solves a whole problem.

Removing from the end first is **backward fading**; it is reported to reliably improve near
transfer (raw/learning-science/barbieri-2023-worked-examples.md). A partly worked problem is a
*completion problem*.

## Boundary conditions

- **Expertise reversal**: once the reader can solve the problems, examples are slower than
  practice ([expertise reversal effect](expertise-reversal-effect.md)).
- **Conflict with problem-first sequencing.** The productive-failure work summarised under
  [problem before instruction](problem-before-instruction.md) reports better conceptual
  understanding when learners attempt a problem *before* being shown the solution. The two
  literatures measure partly different outcomes (procedural fluency versus conceptual transfer)
  and neither has displaced the other (the explanation by outcome type is an assumption).
- An example teaches the *surface* unless something varies: use at least two examples that share
  the structure and differ in the cover story (standard recommendation; unverified here).

## What a good worked example looks like

- Each step is one line with (a) what was done and (b) *why this step* - the sub-goal - in a
  visually distinct annotation attached to the step
  ([signaling and contiguity](signaling-and-contiguity.md)).
- Steps are grouped under labelled sub-goals ("isolate the variable", "check the units"), so
  the reader learns the plan, not the keystrokes (sub-goal labelling is from the wider
  literature - unverified).
- The example is concrete and then generalised
  ([concreteness fading](concreteness-fading.md)).

## Design implication for an explanation generator

For any input text that describes a method, calculation, derivation or decision procedure:

1. Extract the procedure as ordered steps with a reason for each.
2. Instantiate it on a small concrete case with friendly numbers.
3. Render as a stepped figure or table: step, action, reason.
4. Generate a second, isomorphic case and present it **backward-faded**: on an interactive page
   as input fields or "reveal" buttons for the missing steps with immediate feedback; on slides
   as a pause slide before the last step; on a static page as "your turn" with the answer
   printed upside-down or at the end.
5. Keep any explanation prompt small and structured ("which rule justifies this step?" with
   options), given the mixed evidence on open prompts.

## Process-oriented worked examples

Added 2026-12-03 from the decision and skill-learning strands. For complex skills with several possible solution paths,
an example can show only the solution (**product-oriented**) or also the rationale - the principled "why" and strategic
"how" experts use (**process-oriented**) ([van Gog, Paas & van Merrienboer 2004-2008](../../raw/decision-and-tacit-knowledge/van-gog-paas-van-merrienboer-process-oriented-worked-examples.md),
partial):

- In circuit troubleshooting (2006), worked examples beat conventional problems on transfer with less time and effort,
  but **adding process information did not raise transfer** in combination with worked examples; it raised invested
  effort.
- In 2008 process information helped at first and became redundant later, hampering efficiency - an
  [expertise reversal](expertise-reversal-effect.md) within one training sequence. Recommendation: start
  process-oriented, switch to product-oriented.

Beyond well-structured tasks, worked and modelling examples have been used for argumentation, legal case reasoning,
assertive communication and collaboration; examples can carry topic, skill and strategy at once ("double-content"),
so the learner should be focused on one level ([van Gog & Rummel 2010](../../raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md)).
For judgement and conversation skills, the generated "why" annotation per step is the process information; fade it as
the learner progresses (assumption, from the 2008 result). Related: [modelling examples and demonstrations](modelling-examples-and-demonstrations.md),
[cognitive apprenticeship](cognitive-apprenticeship.md) (modelling with visible thinking),
[four-component instructional design](four-component-instructional-design.md) (worked examples as the first whole tasks),
[knowledge-types hub](knowledge-types-for-explanation.md).
