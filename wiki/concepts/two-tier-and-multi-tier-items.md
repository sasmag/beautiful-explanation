---
title: Two-tier and multi-tier items (answer, reason, confidence)
type: concept
tags: [evaluation, measurement, comprehension, misconceptions, item-writing, measuring-explanations]
sources: [raw/measuring-explanations/treagust-two-tier-diagnostic-items.md, raw/measuring-explanations/habiddin-2021-multi-tier-instruments-treagust-steps.md, raw/measuring-explanations/hestenes-1992-force-concept-inventory.md, raw/measuring-explanations/adams-wieman-2011-instrument-development.md]
updated: 2026-12-03
---
# Two-tier and multi-tier items

A two-tier item asks for an answer and then for the reason, with the wrong reasons written from conceptions that
learners actually hold. It separates a right answer from a right model, and it stays machine-scorable. Every plan of
the [first experiment](../../experiments/2026-12-first-four/README.md) has one two-tier item (T4) among its four
transfer items. [Comprehension test design](comprehension-test-design.md) places the format among the other item
types; this page covers how such items are built and scored.

Treagust's 1988 paper, which introduced the method, could not be fetched. Its ten steps are known from a 2021
review chapter ([note](../../raw/measuring-explanations/habiddin-2021-multi-tier-instruments-treagust-steps.md)),
and its example data from Treagust's 2008 keynote slides
([note](../../raw/measuring-explanations/treagust-two-tier-diagnostic-items.md)).

## Treagust's ten steps

| Group | Step | What the first experiment has |
|---|---|---|
| Defining the content | 1. Propositional knowledge statements | the plan's propositions (P-numbers) and claims ledger |
| | 2. Concept map | the storyboard's step list (not a concept map) |
| | 3. Relate statements to the map | partly: item keys cite propositions and scenes |
| | 4. Validate the content | owner review of each plan |
| Obtaining information about misconceptions | 5. Related literature | RB1 (misconception sources per topic) |
| | 6. Unstructured interviews with learners | pilot comments and open "why" answers, after the items are written |
| | 7. Multiple-choice questions with **free responses** | **missing** |
| Developing the test | 8. Two-tier items | T4 in each plan |
| | 9. Specification grid | partly: misconception IDs per distractor |
| | 10. Continuing refinement | pilot item fixes and reserves |

The step the experiment skips is 7. In Treagust's method, and in the six-step procedure of Habiddin and colleagues,
the reason options come from the free-text reasons that the target population gives to a first version of the item.
Here they come from the literature and from the model's list of likely misconceptions, which has not been checked
against readers (assumption in each plan).

## Scoring: four answer-reason combinations

| Combination | Reading |
|---|---|
| Correct answer, correct reason | understanding |
| Correct answer, wrong reason | "false positive": right for the wrong reason |
| Wrong answer, correct reason | "false negative": slip, or knows the principle but misapplies it |
| Wrong answer, wrong reason | the evidence for a misconception, especially when the wrong reason is the one that produces the wrong answer |

The experiment already scores the pair and reports the share of right answers given for a wrong reason (README
5.6). Treagust's slides show why: on one photosynthesis item, 38.7% of Year 8 students chose the right gas but only
8.8% with the right reason.

## Three and four tiers

A two-tier item cannot tell a held misconception from a guess: a reader who picks both tiers at random lands in a
wrong-wrong cell. Later formats add confidence:

- **Three-tier**: a confidence rating after the reason. A wrong combination held with confidence is a misconception;
  held without confidence, it is lack of knowledge.
- **Four-tier**: confidence rated separately for answer and reason. Caleon and Subramaniam treated a mean
  confidence of 3.5 or more on a 6-point scale as the boundary of a genuine misconception; Habiddin and colleagues
  propose a 5-point scale with 3 as the boundary (reported in the review chapter).

## Use in this project (assumption)

- **Harvest reasons in the pilot.** Give each pilot reader T4's first tier with a free-text "because ..." before
  showing the reason options (Treagust step 7, compressed). Add reasons given by two or more of the five readers to
  the reason tier before the crowd round. This costs one free-text box per text.
- **Add one confidence rating to T4 only** in the crowd round ("How sure are you about your answer and reason?",
  5-point), so that wrong-wrong pairs can be split into confident and unconfident. It also gives the no-text group a
  measure of guessing on the same item. One rating is a three-tier item; four tiers would add a second rating for
  little gain at this sample size.
- **Write a specification grid** per plan: one row per item, with the proposition it tests, the scene it depends on,
  and the misconception ID behind each distractor and reason. It doubles as the leave-one-out record of README 5.2.
- With three-option first tiers and three reason options, a random pair lands in each cell with known probabilities
  (one in nine for the correct pair). The no-text group gives the empirical baseline per cell.

## Related

[Comprehension test design](comprehension-test-design.md) · [Misconceptions first](misconceptions-first.md) ·
[Refutation text and conceptual change](refutation-text-and-conceptual-change.md) ·
[Prompt-item overlap](prompt-item-overlap.md) · [Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
