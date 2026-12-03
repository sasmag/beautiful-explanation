---
title: Process and procedure diagrams (swimlanes, journey maps, service blueprints, step lists)
type: concept
tags: [process, procedure, swimlane, service-blueprint, journey-map, flowchart, non-stem]
sources: [raw/non-stem-and-professional-explanation/passera-2017-flowcharts-swimlanes-timelines.md, raw/non-stem-and-professional-explanation/nng-service-blueprints-definition.md, raw/non-stem-and-professional-explanation/nng-journey-mapping-101.md, raw/non-stem-and-professional-explanation/nng-customer-journey-mapping-advice.md, raw/non-stem-and-professional-explanation/wikipedia-service-blueprint.md, raw/non-stem-and-professional-explanation/govuk-step-by-step-navigation.md, raw/non-stem-and-professional-explanation/haapio-passera-2017-contracts-as-interfaces.md]
updated: 2026-12-03
---
# Process and procedure diagrams

Most professional text is about *what happens in what order, and who does it*. A family of diagrams
answers that; they differ in **which question they answer** and so in their grammar. Choosing among them
is a classification of the source text, which an LLM can do.

## The formats, by question

| Format | Question it answers | Grammar (what each mark means) | Source |
|---|---|---|---|
| Step list with logic words | "What do **I** do, in what order?" (reader is the only actor) | numbered steps; "and" / "or" in place of a number; a precondition sentence per step; cost on links; collapsed by default | [GOV.UK](../../raw/non-stem-and-professional-explanation/govuk-step-by-step-navigation.md) |
| Swimlane table | "Whose responsibility is this?" | one lane per party; rows or steps aligned across lanes | [Passera](../../raw/non-stem-and-professional-explanation/passera-2017-flowcharts-swimlanes-timelines.md) |
| Flowchart | "If X happens, what then?" (courses of action and consequences) | boxes = actions, branches = conditions | same |
| Timeline | "How can this end / what sequence of states?" | one time axis, scenarios as tracks | same; see [timelines](timelines-and-chronographics.md) |
| Journey map | "What does one person experience across a scenario?" | one actor; phases as columns; actions, mindsets, emotions as rows; emotion drawn as one line; opportunities with an owner | [NN/g 101](../../raw/non-stem-and-professional-explanation/nng-journey-mapping-101.md) |
| Service blueprint | "What does the organisation do, seen and unseen, to produce that experience?" | bands along a shared time axis: customer actions, frontstage, backstage, processes, evidence; three lines: interaction, visibility, internal interaction | [NN/g](../../raw/non-stem-and-professional-explanation/nng-service-blueprints-definition.md) |
| User flow | "What are the branches of one task inside a product?" | screens/decisions with branches | NN/g 101 (comparison table) |

NN/g's comparison also gives a **scope ladder**: experience map (generic person, product-independent)
-> journey map (one actor, one scenario, across channels) -> service blueprint (same journey plus business
operations) -> user flow (one task in one product). A text that talks about a customer's whole experience
wants the journey map; one that talks about internal departments' hand-offs wants the blueprint.
See [service blueprinting](../entities/service-blueprinting.md) for the full grammar.

## Why layout alone helps: the one measured result

Passera's JYSE Visual Guide reworked a 20-page procurement contract into 28 one-topic diagram pages
(swimlane tables for roles, flowcharts for consequences, timelines for ways the contract ends), **keeping
the original wording**. In a within-subjects test with 72 valid professionals, answers were faster
(819 s vs 991 s per five tasks) and more accurate (4.17 vs 3.63), for novices and veterans alike, and
cognitive-style preference did not interact. Participants nevertheless *felt* slower with the unfamiliar
format. Lab tasks, convenience sample, buyer side only. This is the strongest measured outcome in this
strand ([note](../../raw/non-stem-and-professional-explanation/passera-2017-flowcharts-swimlanes-timelines.md)). Design rule it embodies:
build each diagram around a question users bring ("Is it our responsibility or theirs?"), one per page,
and carry clause references on every chunk so the diagram stays an "about" artefact, not a replacement
([Haapio and Passera](../../raw/non-stem-and-professional-explanation/haapio-passera-2017-contracts-as-interfaces.md)).

## Rules that carry over to generation

1. **One actor, one scenario per map** (journey map, blueprint). A text covering two scenarios yields two
   diagrams (NN/g: separate blueprints for takeout and dine-in).
2. **Tie it to a goal.** NN/g insists maps serve a business goal; for a generator, that is the
   reader's question, stated as the title.
3. **Use words where graphics are not self-explanatory.** GOV.UK dropped a dotted line for optional steps
   because it confused users and says "optional" in the step text; "and"/"or" are words in the number slot.
   Compare [self-explanatory diagram rules](self-explanatory-diagram-rules.md).
4. **Ship a key.** Blueprint notation is not standardised ("no universal agreement", per
   [Wikipedia](../../raw/non-stem-and-professional-explanation/wikipedia-service-blueprint.md)); the generated diagram must define its own marks.
5. **Overlays that explain**: blueprints become analytic with *fail points* and *bottlenecks* (waits above
   tolerance), per Zeithaml/Bitner as reported by Wikipedia (second-hand). Journey maps become analytic with
   the emotion line and owned opportunities.
6. **Label anticipated versus researched.** NN/g allows anticipated scenarios built on assumptions; from
   plain text alone every map is anticipated, so mark it (assumption).
7. **Progressive disclosure for long procedures**: collapse steps by default, expand on demand, keep a
   "you are here" marker ([progressive disclosure](progressive-disclosure.md)).
8. **Finish the analysis before the visuals** (NN/g: avoid "jumping to visualization"): extract actors,
   steps, handoffs and failure points as data first ([plan then render](plan-then-render.md),
   [steps as data](steps-as-data.md)).

## Not covered / caveats

- BPMN: only the OMG page was reachable and gave no element detail; no claim about its grammar is made here
  (the OMG site says it targets both business users and technical users).
- Value-stream maps and RACI matrices were not researched in this strand. A RACI matrix is, by construction, a
  roles-by-tasks table (assumption); treat it as the table form of the swimlane question.
- Shostack (1984) and Bitner et al. (2008) were not read; blueprint history is via Wikipedia.

## Related

- [C4 model](../entities/c4-model.md) for a layered diagram grammar in software.
- [Format selection by question](format-selection-by-question.md): "How" row.
- [Legal and policy design](legal-and-policy-design.md): the same formats applied to contracts.
- [Explaining without a simulatable model](explaining-without-a-simulatable-model.md).
