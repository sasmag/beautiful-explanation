---
title: Argument maps and issue trees
type: concept
tags: [argument-mapping, critical-thinking, issue-tree, kialo, non-stem, evidence]
sources: [raw/non-stem-and-professional-explanation/cullen-2018-argument-visualization.md, raw/non-stem-and-professional-explanation/wikipedia-argument-map.md]
updated: 2026-12-03
---
# Argument maps and issue trees

**Intent.** Show the *logical structure* of a contested claim: what supports it, what must hold together,
what objects. Distinct from [Minto's pyramid](../entities/barbara-minto.md) (which orders a *recommendation*
the author already holds) and from the [causal loop diagram](causal-loop-diagram.md) (which shows
mechanism over time).

## Grammar

From the Wikipedia survey and Cullen et al.'s figure ([argument-map note](../../raw/non-stem-and-professional-explanation/wikipedia-argument-map.md),
[Cullen](../../raw/non-stem-and-professional-explanation/cullen-2018-argument-visualization.md)):

- A **contention** at the top; **reasons** beneath it; **objections** and **rebuttals** beneath those.
- **Linked (co-)premises**: premises that only work together are grouped; **independent** support is drawn
  separately. This single distinction is what prose hides most.
- Colour: green = supports, red = objects. Cullen's notation: "because" bracket (green), "however" bracket
  (red), dashed border for an **implicit premise** the reader must supply, line thickness for strength.
- Lineage: Wigmore evidence charts (law, 1905/1913), Toulmin's model (claim, data, warrant, backing,
  qualifier, rebuttal), IBIS (issue-based information systems), Reason!Able / Rationale, Kialo (pro/con tree
  with a vote bar; the Kialo help centre was not reachable, so its mechanics are via Wikipedia only).
- Procedure for building from prose (Harrell, via Wikipedia): list claims, rewrite as standalone
  statements, classify (premise / sub-conclusion / conclusion), add implicit premises, box, draw support.

## Evidence (read this before promising benefits)

| Claim | Strength | Notes |
|---|---|---|
| Argument-mapping *courses* raise critical-thinking test scores by about 0.7 SD, roughly twice standard courses | Meta-analysis reported by Wikipedia (Alvarez Ortiz 2007 thesis); Twardy 2004 abstract says more than tripling gains | Mostly from the method's proponents; primaries not read |
| 12-week seminar with weekly mapping and feedback beats a lecture control: LSAT logical reasoning d = 0.71 (CI 0.37-1.04); blind-scored essays d = 0.87 (CI 0.26-1.48, seminar N = 15) | Quasi-experiment, self-selected students, feedback confounded with mapping | Cullen et al. 2018 |
| A reader understands a contested issue better from a **finished map** than from good prose | **No evidence found** | All results concern *producing* maps with coaching, not reading them |

Limitations noted on the same sources: maps can look complex and add load; learning to map needs coaching
and feedback; simpler organisers may do for "consider the other side".

## Implications for generated explanations

1. A finished map is a *reference* artefact. To get the measured benefit one must make the reader produce
   or repair the map: e.g. a map with a missing implicit premise (dashed box) to fill, or objections to
   attach ([self-explanation](self-explanation.md), [ICAP](icap-framework.md)). That is an inference
   (assumption), not a tested design.
2. The generator's extraction task is the hard part: split text into claims, decide linked vs independent
   support, surface implicit premises. Flag every implicit premise it supplied as an inference.
3. Keep one contention per map; overflow becomes a second map linked from a node
   ([details on demand](details-on-demand.md)).
4. Use text in nodes, as complete sentences (claims), not keywords; this is the form the studies used.
5. For *policy or legal* text, a flowchart or decision table often fits better than an argument map: the
   reader is applying a rule, not weighing a claim ([legal and policy design](legal-and-policy-design.md)).

## Related

- [Concept map](concept-map.md) (propositions between concepts, no support/objection semantics).
- [Contrastive question-driven explanation](contrastive-question-driven-explanation.md).
- [Refutation text](refutation-text-and-conceptual-change.md): objection-then-rebuttal in prose.
- [Explaining without a simulatable model](explaining-without-a-simulatable-model.md).
