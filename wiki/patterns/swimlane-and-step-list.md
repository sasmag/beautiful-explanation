---
title: Swimlane and step list
type: pattern
tags: [visual-form, process, procedure, non-stem, professional, legal-design, action-knowledge]
sources: [raw/non-stem-and-professional-explanation/govuk-step-by-step-navigation.md, raw/non-stem-and-professional-explanation/passera-2017-flowcharts-swimlanes-timelines.md, raw/non-stem-and-professional-explanation/haapio-passera-2017-contracts-as-interfaces.md, raw/non-stem-and-professional-explanation/nng-service-blueprints-definition.md, raw/non-stem-and-professional-explanation/nng-journey-mapping-101.md, raw/non-stem-and-professional-explanation/wikipedia-service-blueprint.md, raw/slides-course-material/van-merrienboer-4cid.md, raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md, raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md]
updated: 2026-12-03
---
# Swimlane and step list

Merges "Swimlane hand-off diagram", "Step list with logic words", "Line of visibility blueprint",
"Journey map with emotion line" and "Supportive info in deck, procedures in job aid".

## Intent
Explain procedures by who does what in which order: a numbered step list when the reader is the only actor;
a lane per actor when several parties act, with the lane crossings (hand-offs) highlighted as where delays
and errors occur; a blueprint with a line of visibility when seen and unseen work both matter.

## When to use / when not
- Step list: "What do I do, in what order?" (applications, onboarding, how-tos). Flowchart only if real
  branches exist.
- Swimlane: "Whose responsibility is this?" (contracts, services, workflows).
- Service blueprint: what the organisation does frontstage and backstage to produce an experience.
- Journey map: one actor, one scenario, phases as columns, one emotion line.
- Not for explaining *why* a mechanism works; pair with a causal pattern.

## How it works
1. Classify the passage by question (above); one scenario per diagram.
2. **Step list**: numbered steps, each with a precondition sentence; "and"/"or" written as words in the
   number slot instead of graphic conventions; optional steps say "optional" in words; cost and time on
   links; collapsed by default with a "you are here" marker.
3. **Swimlane**: one lane per party, steps in the lane of whoever performs them, aligned in time; highlight
   each crossing; keep clause references on every chunk.
4. **Blueprint**: bands on a shared time axis (customer actions, frontstage, backstage, support processes,
   evidence) separated by lines of interaction, visibility and internal interaction; overlay fail points
   and waits.
5. Label anticipated versus researched; from text alone every map is anticipated.
6. Routine step lists go into a just-in-time job aid; the explanation carries the reasoning.

## Exemplars
- GOV.UK step-by-step navigation, e.g. learning to drive (https://www.gov.uk/learn-to-drive-a-car;
  component guide https://components.publishing.service.gov.uk/component-guide/step_by_step_nav).
- Passera's JYSE Visual Guide for a procurement contract ([raw note](../../raw/non-stem-and-professional-explanation/passera-2017-flowcharts-swimlanes-timelines.md)).
- NN/g service blueprint and journey mapping articles
  (https://www.nngroup.com/articles/service-blueprints-definition/, https://www.nngroup.com/articles/journey-mapping-101/).

## Evidence
- Passera: re-laying the same contract text into swimlanes, flowcharts and timelines made 72 professionals
  faster and more accurate; preference did not interact; they felt slower
  ([process and procedure diagrams](../concepts/process-and-procedure-diagrams.md)).
- GOV.UK reversed a dotted-line convention for optional steps because it confused users (same page).
- Blueprint notation is not standardised; ship a key ([service blueprinting](../entities/service-blueprinting.md)).
- Supportive vs procedural information (4C/ID) ([instructional design models](../concepts/instructional-design-models-for-course-sequencing.md)).
- See also [legal and policy design](../concepts/legal-and-policy-design.md).

## Action knowledge: where a procedure goes next
Added 2026-12-03. This page lays out a whole procedure; the action-knowledge patterns handle what a layout cannot:
- the wording of each step (one action, expected result, error note): [do-see-fix step](do-see-fix-step.md);
- the split between teaching and the aid used at work: [lesson plus job aid](lesson-plus-job-aid.md);
- a short verification at a named moment, or a card opened on a trigger: [pause-point checklist and trigger card](pause-point-checklist-and-trigger-card.md);
- a branch that turns on a few cues: [if-then decision card](if-then-decision-card.md);
- steps without a fixed order, chosen by judgement (conversations, facilitation): [phase map and move cards](phase-map-and-move-cards.md);
- a tool or hand skill: [operator-view demonstration](operator-view-demonstration.md).

**Contradiction (flowcharts)**: this page allows a flowchart "only if real branches exist"; Julia Evans rejected
flowcharts for debugging altogether because they are never exhaustive
([note](../../raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md)); Burian documents that flow
lines become hard to follow across pages and when nested
([note](../../raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md)). Working rule (assumption): a
flowchart for a few real branches that fit on one page; a catalogue or practice for open diagnosis.

## Generating it from text
Extract actors, steps, preconditions, hand-offs, durations and failure points as data before drawing
([plan before render](plan-before-render.md)). Every step must map to a source clause or sentence; exceptions
must not be dropped. Render tables or SVG lanes; for long procedures add collapse/expand.

## Fits
Static and HTML: native. Slides: one lane or phase per build. Interactive: expand steps; hover a step for its
clause; filter by role.

## Related patterns
[Form from the question](form-from-the-question.md) · [Uniform-scale timeline](uniform-scale-timeline.md) ·
[Main line plus details](main-line-plus-details.md) · [Branching scenario](branching-scenario.md) ·
[Do-see-fix step](do-see-fix-step.md) · [Lesson plus job aid](lesson-plus-job-aid.md) ·
[If-then decision card](if-then-decision-card.md)
