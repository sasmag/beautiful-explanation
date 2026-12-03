---
title: Scenario-based and branching-scenario learning
type: concept
tags: [scenario, branching, action-mapping, soft-skills, judgement, non-stem]
sources: [raw/non-stem-and-professional-explanation/moore-action-mapping.md, raw/non-stem-and-professional-explanation/moore-scenario-blog-posts.md, raw/non-stem-and-professional-explanation/clark-scenario-based-elearning-snippets.md, raw/non-stem-and-professional-explanation/ncase-adventures-with-anxiety.md, raw/non-stem-and-professional-explanation/wikipedia-andragogy.md, raw/interpersonal-skills/kron-2017-mpathic-vr-virtual-human-rct.md, raw/measuring-performance/mcdaniel-2007-sjt-response-instructions-meta-analysis.md]
updated: 2026-12-03
---
# Scenario-based and branching-scenario learning

**Intent.** Teach a judgement (what to say, what to do, whom to trust) by letting the reader *make the
decision* in a realistic situation and see the consequence. It replaces the "slider plus model" explorable
when the underlying model is a judgement call ([explaining without a simulatable model](explaining-without-a-simulatable-model.md)).

## When to use / when not

- Use when the source describes **behaviour under uncertainty with people** (feedback conversations,
  negotiation, safety calls, customer disputes) and the reader already has some background.
- Not for novices who lack the vocabulary, for common tasks, or rigid procedures (Clark rubric as relayed by a
  search snippet; unverified; consistent with [expertise reversal](expertise-reversal-effect.md) and
  [worked examples](worked-examples-and-fading.md)). For a rigid procedure use a
  [step list or flowchart](process-and-procedure-diagrams.md).
- Not when a simple fact is wanted: Moore's whole method starts by asking what people must *do*, and drops
  content that no decision needs ([Cathy Moore](../entities/cathy-moore.md)).

## How it works

**Action mapping as the backbone** ([Moore](../../raw/non-stem-and-professional-explanation/moore-action-mapping.md)): (1) a measurable goal;
(2) what people must do to reach it; (3) practice activities replicating those decisions; (4) only the
information needed for the activities. So the input text becomes *options, consequences and feedback*,
not a page to display.

**Clark's six components** (search-snippet level, unverified): task deliverable, trigger event, case
data, guidance, feedback, reflection ([note](../../raw/non-stem-and-professional-explanation/clark-scenario-based-elearning-snippets.md)).

**Structural rules from Moore's blog** ([note](../../raw/non-stem-and-professional-explanation/moore-scenario-blog-posts.md)):

| Decision | Rule | Basis |
|---|---|---|
| How many decisions per path | About seven for exploratory scenarios; 3-4 feel shallow; bad paths may end after about three | Her experience, stated as not research |
| Undo | Allow "explore other options" when learning something new; forbid undo and give **redemption paths** when practising recovery | Practitioner |
| Staging fear | Start explorable, later remove undo | Practitioner |
| Feedback | Show consequences, not "Incorrect!" | Practitioner |
| Draft testing | Let typical learners play an early draft; designers overestimate how easy it is | Practitioner |

**Feedback by consequence and category.** [Nicky Case](../entities/nicky-case.md)'s *Adventures with Anxiety* ([note](../../raw/non-stem-and-professional-explanation/ncase-adventures-with-anxiety.md))
shows a variant: the player picks a typical anxious thought, and the game names the *category* it
belonged to ("you used fear of being unloved") and applies a consequence. The player generates the
instances; the taxonomy is delivered as feedback. The scenes are plain markdown files with choice links, i.e.
a branching graph that is easy to generate. Role inversion (the player is the anxiety, not the person) gives a
perspective the reader normally cannot occupy.

## Evidence

- Practitioner literature; Moore says so about her own numbers. Clark and Mayer reportedly found the
  effectiveness evidence "mixed" (snippet, unverified).
- No measured learning outcome for branching scenarios was found or checked in this strand.
- Andragogy (problem-centred, experience-based adult learning) is the usual justification, but its evidence
  is weak and the adult/child split is contested ([andragogy and critiques](andragogy-and-its-critiques.md)).
- **Update 2026-12-03 (action-knowledge strands).** Measured outcomes now exist for close relatives of branching
  scenarios. A virtual-human branching simulation with after-action review beat a multimedia module in an RCT with 421
  medical students, but only slightly on an unannounced OSCE days later (global composite eta squared 0.0145; the
  simulation arm also had an extra module) ([Kron et al. 2017](../../raw/interpersonal-skills/kron-2017-mpathic-vr-virtual-human-rct.md);
  [role play and simulation](role-play-simulation-and-authenticity.md)). Scenario items keyed by experts predict job
  performance at about .26 as tests ([McDaniel et al. 2007](../../raw/measuring-performance/mcdaniel-2007-sjt-response-instructions-meta-analysis.md);
  [situational judgement tests](situational-judgement-tests.md)). For learning from scenarios, comparing two cases side by
  side transferred better than reading them separately ([structure-mapping](structure-mapping-and-analogy.md#analogical-encoding-comparing-two-cases-of-one-principle)),
  and expert rationale after a block of items was rated fairer than item-by-item feedback ([feedback interventions](feedback-interventions.md)).
  Still no outcome study of Moore-style branching scenarios themselves was read.

## Generating it from text

1. Extract the **critical decision** (who must choose what, under which pressure) and the **common
   mistakes** with *why* each is tempting (the misconception) ([misconceptions first](misconceptions-first.md)).
2. Write a trigger scene with case data a person would have; keep dialogue as spoken lines.
3. Offer 3-4 options each *plausible* to a less experienced person; no joke options.
4. For each option write the consequence in the world (what the other person says/does), then a short
   reflection that names the principle. Branch for 5-7 decisions on the main path; let short bad paths end
   early but offer a redemption path or a step back.
5. Record the path taken and finish with a **contrast of paths** ([contrasting cases](contrasting-cases.md)).
6. If the text has no consequences stated, the generator would be inventing them: flag every invented
   consequence as an assumption ([flagged simplification](flagged-simplification.md)).

## Fits

Interactive HTML: strong (state machine, markdown scenes). Static: a *printed* paths diagram or a
decision table with consequences. Slides: one scene per slide with a vote, then reveal
([prediction before reveal](prediction-before-reveal.md)).

## Related patterns

[Learner feedback loops](learner-feedback-loops.md), [prediction before reveal](prediction-before-reveal.md),
[personification and staged scenes](personification-and-staged-scenes.md),
[cognitive flexibility](cognitive-flexibility-and-ill-structured-domains.md),
[instructional design models](instructional-design-models-for-course-sequencing.md).
