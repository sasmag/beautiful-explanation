---
title: Owner decisions
type: synthesis
tags: [decisions, owner, experiment]
sources: []
updated: 2026-12-03
---
# Owner decisions

Decisions taken by the owner on 2026-12-03, walking through section 1 of [open questions](open-questions.md).
Each records the option chosen and what it rests on. Revisit when the evidence named changes.

1. **Success measure: learning and liking, measured separately.** Each generated explanation is scored on
   comprehension (3-5 discriminating questions answered after reading,
   [test with questions, not ratings](../patterns/test-with-questions-not-ratings.md)) and, separately, on perceived
   clarity and beauty. Rests on: felt understanding is unreliable
   ([illusion of explanatory depth](../concepts/illusion-of-explanatory-depth.md)); the project also values beauty.
2. **First output format: a single-file HTML page, static first with targeted interaction.** Text with SVG figures;
   at most one or two interactive elements where they make the reader think (prediction, goal, own case). Rests on:
   [cost of interactivity](../concepts/cost-of-interactivity.md),
   [static-first visual storytelling](../concepts/static-first-visual-storytelling.md). Slides and static figure sets
   follow from the same step list later ([one step list, many renders](../patterns/one-step-list-many-renders.md)).
3. **Fact binding: explanatory devices free, new facts flagged.** The generator may invent examples, analogies,
   misconceptions to address and illustrative numbers. New factual claims need a source or a visible "added" flag; a
   claims ledger records where each claim comes from
   ([flagged simplifications and sources](../patterns/flagged-simplifications-and-sources.md)).
4. **Plan review: human in the experiment, automatic later.** In the first experiment the owner reviews every plan
   before rendering, so we learn what an automatic plan critic must catch. In the product the review is automatic with
   optional intervention ([plan before render](../patterns/plan-before-render.md)).
5. **Next step: both in parallel.** (a) Exemplar teardowns in a real browser (screenshots, measured typography,
   colour, figure treatment, interaction) and (c) a first build-and-test experiment with four texts of different
   content types, chosen by the agent. Research option (b), more primary-source reading, is deferred.

Not yet decided: defaults for the contested pattern pairs (open questions 1.6), aesthetic policy (1.7), output
languages (1.8), real-reader testing budget (1.5).

## First experiment, plan review (2026-12-03)

Answers to the review sheet (`experiments/2026-12-first-four/review-sheet.md`); unanswered items as pre-filled there.
Output language English; one freely licensed text font embedded; pilot with 5 readers from the owner's circle plus
simulated readers, crowd round decided afterwards; research blocks RB1-RB3 as planned; patterns deliberately varied
(predict-then-reveal on opportunity cost and Kanban only; heat pump and legislation in the exemplars' style, which
the [teardowns](exemplar-teardowns.md) show without prediction prompts); legislation drawn per Art. 77 Basic Law with
the deviation from the input flagged; added factual claims sourced before rendering.

**2026-12-03 (later), heat-pump self-explanation prompts kept.** Owner decision: on the heat-pump page the two
"Explain it to yourself" prompts added in scenes 10 and 11 (E4 fix, `experiments/2026-12-first-four/heat-pump/critique.md`
section 5) **stay**. The page still has no prediction prompt. G11 now reads: two pages with prediction prompts
(opportunity cost, Kanban); heat pump with self-explanation prompts but no prediction; legislation without reader
prompts. This replaces the reading of G11 as "heat pump in the exemplars' style, no prompts of any kind" (an
interpretation, not the owner's wording). Consequences:
- The prompt comparison is prediction vs self-explanation vs none, and each arm is a different text, so it stays
  confounded with text and is descriptive only (RB2: [prompt-item overlap](../concepts/prompt-item-overlap.md)).
- Heat-pump items re-tagged (`heat-pump/items.md`, section 0): T1, T2 and T4 prompt-near; T3, R1, R2 prompt-far; reserve
  Q2 near again. Stems, options and keys unchanged. Prompt-near and prompt-far scores are reported separately.
- Plan, README and pilot guide updated; rubric E4 is no longer "fail by design" (re-score pending).
