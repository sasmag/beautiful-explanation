---
title: Case libraries and case-based reasoning (indexing experience by the situation it serves)
type: concept
tags: [action-knowledge, cases, case-based-reasoning, judgement, ill-structured-domains, indexing, kolodner]
sources: [raw/decision-and-tacit-knowledge/kolodner-guzdial-case-based-learning-aids.md, raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md, raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md, raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md]
updated: 2026-12-03
---
# Case libraries and case-based reasoning

People reason about ill-structured problems from interpreted experiences (cases) more than from general rules.
Kolodner & Guzdial's manuscript on case-based learning aids turns this into design rules for **libraries of cases**
that learners consult when stuck ([note](../../raw/decision-and-tacit-knowledge/kolodner-guzdial-case-based-learning-aids.md)).
Design rationale and project experience only; **no controlled learning outcomes**.

## The model

> "Case-based reasoning (CBR), as a cognitive model, values the concrete over the abstract"

Three components: **cases**, structured like stories (setting, actors and goals, sequence of events, results, and the
explanation linking results to goals and means, from which the lesson comes); **indexes**, labels that let a case be
found when it would be useful - the best anticipate the circumstances in which a lesson will apply; and a **case
processor** (retrieve, adapt, apply, explain, re-index). **Failure is essential**: lessons come from expectations that
fail and from explaining why.

## Design rules

- Libraries offer advice as stories (from experts, peers, unusual situations; failure stories show what to avoid), the
  lay of the domain (the index itself teaches), strategies, and examples of how experts reuse cases.
- **Index by the questions a user will bring**, not by topic.
- **Use depends on impasses**: learners consult a library only when a task creates an impasse its cases can answer.
- **Building the library teaches the builders**: in ARCHIE-2 (design of public libraries), the graduate students who
  built it seemed to learn as much as or more than its users (cited). Gathering enough cases was hard.
- ARCHIE-2 split cases into snippets indexed by building component and issue.

## Connections

- Klein recommends a bigger experience base of typical cases and anomalies for training judgement
  ([recognition-primed decisions](recognition-primed-decisions-and-intuitive-expertise.md)).
- Spiro's cognitive flexibility theory recommends many short cases cross-coded by theme
  ([cognitive flexibility](cognitive-flexibility-and-ill-structured-domains.md)).
- Julia Evans' debugging mysteries are single playable cases with an epilogue saying how common the case is
  ([note](../../raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md)); her strategy catalogue is
  indexed by "when stuck" ([note](../../raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md)).

## What it means for generating

For ill-structured professional judgement (leadership situations, facilitation incidents), render experience as short
cases with setting, goals, what was done, result, explanation and lesson, each indexed by "when you face ...". Index
phrasing is the generator's main design decision. Cases that a trainer supplies are evidence; cases the generator
invents are illustrations and must be marked ([flagged simplification](flagged-simplification.md)). For the owner's
marketplace, a library could grow from trainers' cases (assumption).

Related: [knowledge-types hub](knowledge-types-for-explanation.md), [contrasting cases](contrasting-cases.md),
[scenario-based learning](scenario-based-learning.md).
