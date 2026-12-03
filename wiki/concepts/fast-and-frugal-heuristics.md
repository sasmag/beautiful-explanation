---
title: Fast-and-frugal heuristics and ecological rationality (rules of thumb that can be taught)
type: concept
tags: [action-knowledge, decision-making, heuristics, decision-trees, conditional-knowledge, gigerenzer, medicine]
sources: [raw/decision-and-tacit-knowledge/marewski-gigerenzer-2012-heuristic-decision-making-in-medicine.md, raw/decision-and-tacit-knowledge/kahneman-klein-2009-conditions-for-intuitive-expertise.md, raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md, raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md, raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md]
updated: 2026-12-03
---
# Fast-and-frugal heuristics and ecological rationality

Simple decision rules that use a few cues in a fixed order can be accurate, transparent and easy to teach - in the
right environment. They give the grammar and the warrant rule for **validated conditional rules** (row 3a of the
[knowledge-types hub](knowledge-types-for-explanation.md)). Source: Marewski & Gigerenzer 2012, read in full
([note](../../raw/decision-and-tacit-knowledge/marewski-gigerenzer-2012-heuristic-decision-making-in-medicine.md)).

## Structure

A **fast-and-frugal tree** asks ordered yes/no cue questions with an exit after each: n cues give n + 1 exits (Bayes'
rule as a tree would need 2^n). Heuristics are built from a **search rule**, a **stopping rule** and a **decision
rule**. Other forms named: take-the-best, tallying (alarm if at least one test is positive).

Example (Green & Mehr, coronary care): doctors in a rural hospital sent about 90% of patients with severe chest pain to
the coronary care unit, of whom only about 25% had an infarction. A tree with at most three questions (ST-segment change?
chief complaint chest pain? any of five other predictors?) had higher sensitivity and fewer false positives than a
logistic-regression instrument and the physicians in the reported comparison. Other examples: START triage; a
two-question tree (age, days of fever) for macrolide prescription in children, 72% vs 75% sensitivity of a scoring
system.

## Why less can be more, and when it cannot

With noisy data, complex models overfit past cases and predict new ones worse; simple models can predict better.
Ignoring too much underfits; predictive power is often an inverted U over complexity. A heuristic should be tested by
**prediction on new data**, not by fit. Whether a heuristic is good depends on the environment (**ecological
rationality**): "trust your doctor" or "if there is a default, do nothing" are rational only where the environment
supports them. "Because heuristics are simple, they are transparent and generally easy to teach and to use."

The same paper shows a teaching aid for probabilistic reasoning: natural-frequency trees. Of 160 gynaecologists, 60%
misjudged the chance of cancer after a positive mammogram; with natural frequencies 87% understood.

## Relation to other accounts of judgement

- Kahneman & Klein's conditions for valid intuition (regular environment, timely feedback) are the same kind of
  warrant question ([recognition-primed decisions](recognition-primed-decisions-and-intuitive-expertise.md)).
- A fast-and-frugal tree is a sequence of cue checks with an exit each, closer to how recognition works than a weighted
  comparison of options; no source compares tree-shaped and case-shaped teaching of the same judgement.
- Evans rejects debugging flowcharts as never exhaustive and never helpful
  ([note](../../raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md)); airline quick reference
  handbooks rely on flow lines but are hard to follow when nested or split across pages
  ([note](../../raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md)). Reading (assumption): trees
  suit validated rules with few cues; open diagnosis needs cases.

## What it means for generating

- Render a conditional rule as a tree or if-then card **only if the source gives a validated rule**; state its source,
  the conditions under which it holds, and what it was tested against.
- Order the cues as the source orders them; give an action at every exit; let the learner trace cases through it.
- Do not convert an expert's judgement into a tree on the generator's own initiative: that would invent a rule
  ([flagged simplification](flagged-simplification.md)).
- In domains with weak feedback (leadership), present rules of thumb as contested practice, not as tested heuristics.

Related: [process and procedure diagrams](process-and-procedure-diagrams.md) (flowcharts for procedures),
[checklists and job aids](checklists-and-job-aids.md), [implementation intentions](implementation-intentions.md) (the
if-then form as a plan).
