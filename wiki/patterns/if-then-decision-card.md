---
title: If-then decision card
type: pattern
tags: [action-knowledge, conditional-knowledge, decision, heuristics, fast-and-frugal-tree, job-aid, validity, all-formats]
sources: [raw/decision-and-tacit-knowledge/marewski-gigerenzer-2012-heuristic-decision-making-in-medicine.md, raw/decision-and-tacit-knowledge/kahneman-klein-2009-conditions-for-intuitive-expertise.md, raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md, raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md, raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md, raw/decision-and-tacit-knowledge/gollwitzer-sheeran-2006-implementation-intentions-meta-analysis.md]
updated: 2026-12-03
---
# If-then decision card

Merges "Fast-and-frugal tree / if-then card" (decision strand) with "decision typography" from the quick reference
handbook study (how-to exemplars strand). Background in
[fast-and-frugal heuristics](../concepts/fast-and-frugal-heuristics.md). The learner's *own* if-then plan for doing
something is a different pattern: [hand-over close](hand-over-close.md).

## Intent
Write a piece of conditional knowledge - "when to do what" - as a **few ordered yes/no questions about observable
cues, with an exit and an action after each question**, plus a line saying **where the rule is valid and on what it
rests**. The learner practises by tracing cases through the card, then uses it as a job aid.

## When to use / when not
- Use when the source states, or an expert can state, a rule with a small number of cues that decide the action:
  escalate or not; which retrospective format; whether a goal is an outcome or an output; refer to HR or handle in the
  team; which of three meeting types to call.
- Use where the environment is regular enough for a rule to work and the rule has some warrant (a study, a guideline,
  a validated tree, or an explicit consensus).
- Not when the source only offers lists of considerations; turning them into a tree invents an order and a weighting.
  Use [commit, then compare with the expert](commit-then-compare-with-expert.md) or
  [situation-recognition drill](situation-recognition-drill.md) instead.
- Not for open diagnostic problems where no tree can be exhaustive (Evans' argument below); use a strategy catalogue
  ([lesson plus job aid](lesson-plus-job-aid.md)) or an evidence-reading mystery
  ([branching scenario](branching-scenario.md)).
- Not as a substitute for the learner's judgement in an irregular environment; say so on the card.

## How it works
1. **Pick the cues**: two to four observable cues, each a yes/no question; order them by how decisive they are (the
   most decisive first) and, under time pressure, by how quickly they can be checked.
2. **An exit after each question** with an action; n questions give n + 1 exits. Never a full tree of all combinations.
3. **Decision typography**: conditional items written "If ..." with indented subordinate actions; mutually exclusive
   conditions shown together as a set; avoid compound conditions ("If X and Y"); an opt-out line where something
   more urgent may override the card; every branch stays visible so a wrong turn can be undone.
4. **Validity line** under the title: where the rule holds, on what it rests (study, guideline, panel, one expert's
   experience), and when to leave the card ("If none of this fits: ...").
5. **Teach by tracing**: three to five short cases, including one where the card's answer is uncomfortable and one
   outside its validity; the learner traces each and names the exit.
6. **Reverse**: the learner writes the cue question that would have separated two cases (connects to the
   [situation-recognition drill](situation-recognition-drill.md)).

## Exemplars
- The Green & Mehr coronary-care tree as presented by Marewski & Gigerenzer 2012: at most three questions (ST-segment
  change; chest pain as chief complaint; any of five other predictors), each with an exit
  (https://doi.org/10.31887/DCNS.2012.14.1/jmarewski;
  [note](../../raw/decision-and-tacit-knowledge/marewski-gigerenzer-2012-heuristic-decision-making-in-medicine.md)).
- Conditional items, exclusive condition sets and opt-out gates in airline quick reference handbooks
  (https://ntrs.nasa.gov/api/citations/20190002686/downloads/20190002686.pdf;
  [note](../../raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md)).
- Diataxis' conditional imperatives in how-to guides ("If you want x, do y") as the prose form
  (https://diataxis.fr/how-to-guides/; [note](../../raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md)).
- No if-then card for a leadership or agile decision was found that states its validity (gap).

## Evidence
- **Fast-and-frugal trees**: ordered binary cues with an exit after each; in the reported comparison the coronary-care
  tree had higher sensitivity and a lower false-positive rate than the logistic instrument and the physicians (figure
  caption; values not in the text). Simple rules can predict better than complex models on noisy data, but ignoring too
  much underfits; heuristics are "transparent and generally easy to teach"; a rule should be tested by prediction on new
  data, not by fit; whether it is good depends on the environment
  ([Marewski & Gigerenzer 2012](../../raw/decision-and-tacit-knowledge/marewski-gigerenzer-2012-heuristic-decision-making-in-medicine.md)).
- **Validity conditions**: intuitive judgement can be trusted only in predictable environments with an opportunity to
  learn their regularities; "Subjective experience is not a reliable indicator of judgment accuracy"
  ([Kahneman & Klein 2009](../../raw/decision-and-tacit-knowledge/kahneman-klein-2009-conditions-for-intuitive-expertise.md),
  abstract). The same conditions apply to an expert's rule of thumb written on a card (assumption).
- **Decision typography**: documented practice and problems (missed conditionals at page breaks, nested flow lines),
  with "further research needed" on nearly every recommendation
  ([Burian 2014](../../raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md)).
- **Contradiction (trees vs recognition)**: in the recognition-primed decision model experienced commanders do not
  compare options; they recognise the situation and test one option by mental simulation
  ([Klein 1995](../../raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md)).
  A fast-and-frugal tree sits between recognition and weighted comparison; no source compares tree-shaped and
  case-shaped teaching of the same judgement.
- **Contradiction (flowcharts for diagnosis)**: Julia Evans started from a DNS debugging flowchart and rejected it -
  she has never found one helpful, exhaustiveness is impossible, and a chart that fails disappoints
  ([note](../../raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md)). The QRH relies on branching
  for abnormal situations. Reading (assumption): cards for decisions with few decisive cues, catalogues and practice for
  open diagnosis.
- **If-then as a form**: the if-then format has measured effects when learners form their own plans (Gollwitzer &
  Sheeran 2006, d = .65; see [hand-over close](hand-over-close.md) for the 2024 update); no study read tests if-then
  cards given *to* learners as decision aids.

## Generating it from text
Extract `{title, cues[{question, yes_exit?: action, no_next}], final_exit, validity: {holds_when, rests_on, leave_when},
override_line?}`. Accept only cues the source names; if the source gives no order, ask the author or mark the order as
an assumption; if the source gives no warrant, write "rests on: author's experience". Lint: two to four cues; every cue
observable; every question yes/no; n + 1 exits; no compound conditions. Generate tracing cases with
`{case_text, expected_exit, inside_validity: bool}` and check each case reaches exactly one exit.

## Fits
- Interactive HTML: a stepper that asks one question at a time and highlights the path; tracing exercises with cases.
- Static: a card with the questions down the left and exits to the right; validity line in small type under the title.
- Slides: build the tree one question per slide; a case slide where the group traces aloud.

## Related patterns
[Situation-recognition drill](situation-recognition-drill.md) · [Pause-point checklist and trigger card](pause-point-checklist-and-trigger-card.md) ·
[Lesson plus job aid](lesson-plus-job-aid.md) · [Swimlane and step list](swimlane-and-step-list.md) ·
[Commit, then compare with the expert](commit-then-compare-with-expert.md) · [Hand-over close](hand-over-close.md)
