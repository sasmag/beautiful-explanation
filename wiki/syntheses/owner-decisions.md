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

## Action knowledge, first decisions (2026-12-04)

Answers to [open questions, section 6](open-questions.md#6-questions-opened-by-action-knowledge-2026-12-03).

**6.1 First action-knowledge experiment.** One difficult leadership conversation: **criticising performance** (a team
member repeatedly delivers below expectation; the first clear conversation about it). Output: a **full kit** as a
worked example, kept small, plus a **contrast**: which part of the kit a plain "learning unit plus check" would be, and
what the other parts add. The owner is interviewed as the expert source (cognitive-task-analysis style probes) instead
of starting from a published text.

**6.2 Who supplies what the text leaves out.** The **trainer** supplies the missing decisions, cues and errors. The
system uses an **active trigger**: it asks the trainer (knowledge-audit / simulation-interview style probes) rather
than silently flagging. Wherever a gap stays open, the system must produce something visible that makes someone
notice it (owner: "jemand muss aufmerksam werden"), not a footnote. Consequence for the generator: a gap is an output
artefact with an addressee, not only an internal flag. Rests on [cognitive task analysis and expert
omission](../concepts/cognitive-task-analysis-and-expert-omission.md).

**6.4 Persuasion in material about attitudes and values.** Three kinds of element are distinguished:
(1) *explaining* (reasons, evidence, consequences, sourced or marked as assumption), (2) *enabling* (models,
practice, "you can do this" self-efficacy cues), (3) *persuading* (emotional stories aimed at attitude, social
pressure, identity appeals, fear, framing). Kinds 1 and 2 are always allowed. Kind 3 is allowed only when visibly
**labelled, by a platform rule** (not left to each trainer or buyer). Consequence for the generator: it produces no
kind-3 elements by default; if a trainer adds one, the generator detects it and asks for the label (the same active
trigger as 6.2). Rests on [intention-behaviour gap and persuasion](../concepts/intention-behaviour-gap-and-persuasion.md)
and the action-knowledge finding that a "why" works only next to a "how" and a "you can"
([action knowledge](action-knowledge.md)). The works-council relevance is an assumption, not checked law.

**6.3 Whose key is the expert key.** Each **trainer keys their own** judgement items (situational judgement,
commit-then-compare) and must give a **rationale** that the learner sees after answering. A **platform-wide floor**
applies to all keys: answers the evidence shows to be harmful are never credited (for example generic praise instead
of specific feedback, criticising the person instead of the behaviour). Consequence: a credential states the school it
was keyed to and is comparable only within that trainer's items; the floor is a platform rule to be written and
sourced. Rests on [situational judgement tests](../concepts/situational-judgement-tests.md) (ShadowBox excluded five
of eight experts whose answers did not fit its frame).

All four action-knowledge owner decisions of open-questions section 6 are now taken.
