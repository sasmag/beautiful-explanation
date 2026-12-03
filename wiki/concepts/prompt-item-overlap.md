---
title: Prompt-item overlap (a prediction prompt that is also a prequestion)
type: concept
tags: [measurement, comprehension, prediction, experiment-design, measuring-explanations]
sources: [raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md, raw/experiment-research/kim-reinecke-hullman-2017-explaining-the-gap.md, raw/experiment-research/brod-2018-and-theobald-brod-2021-prediction-and-surprise.md, raw/measuring-explanations/haladyna-2002-mc-item-writing-guidelines.md]
updated: 2026-12-03
---
# Prompt-item overlap

A prediction prompt inside an explanation asks the reader a question before giving the answer. To the reader it is
a prequestion. When a test item asks the same kind of question, the prompt has prepared the reader for that item in
particular, and a score difference between a page with the prompt and one without it partly measures this overlap.
This page names the problem and says how the first experiment handles it.

## What the evidence says

- **Prequestions help the questioned material, not the rest.** In St. Hilaire et al.'s meta-analysis, guessing
  before study raised later performance on the prequestioned material by g = 0.54 (k = 97) and on other material by
  g = 0.04 (k = 91); the authors favour an attention account
  ([note](../../raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md)).
- **Within one figure the benefit can spread.** Kim, Reinecke and Hullman asked readers to predict one of three
  groups in a chart and found lower recall error across all points
  ([note](../../raw/experiment-research/kim-reinecke-hullman-2017-explaining-the-gap.md)). So "near" means the same
  structure or the same figure, not only the same number.
- **Wrong predictions leave traces.** In the same study, recalled values were biased in the direction of the
  reader's own prediction for 75.9% of predicted points. A prompt can therefore also push a reader toward the
  distractor that matches their first guess, unless the reveal corrects it explicitly.
- **The benefit runs through surprise.** Predicting raised surprise and learning for expectancy-violating outcomes
  (Brod et al. 2018; Theobald and Brod 2021, d = 0.56 for misconception revision in children;
  [note](../../raw/experiment-research/brod-2018-and-theobald-brod-2021-prediction-and-surprise.md)). Readers who
  guessed wrong should gain more on near items than readers who guessed right (assumption that this carries over to
  adults reading a page).

## Consequences for measuring an explanation

1. **Tag each item as prompt-near or prompt-far** before the item freeze: near if it asks the same question type
   about the same structure as a prompt on the page (same law, same puzzle with new numbers), far otherwise.
2. **Report near and far items separately**, alongside the total. If a page beats its baseline only on near items,
   the gain is the prompt acting as a prequestion; a gain on far items is evidence that the page built the model.
3. **Keep numbers and outcomes different from the prompt's.** The item-writing rule (paraphrase, new numbers and
   cases; [Haladyna](../../raw/measuring-explanations/haladyna-2002-mc-item-writing-guidelines.md)) applies to the
   prompt as much as to the prose; an item whose correct result equals the prompt's revealed result can be answered
   from memory of the reveal.
4. **Log the reader's prediction** and look at near items by prediction (right, wrong, which wrong option). This is
   correlational, because a right prediction also signals prior knowledge.
5. **Do not compare pages with and without a prompt across different texts** and call the difference a prompt
   effect: the text differs too. Only a same-page A/B separates the prompt.

## In the first experiment

Applied to the two pages that carry a prompt (owner answer G11 in the
[review sheet](../../experiments/2026-12-first-four/review-sheet.md)):

- **Kanban:** the scene-1 prompt (8 vs 24 items in progress, 4 finished per week; reveal "about 2 weeks" vs "about 6
  weeks") and transfer item T2 (30 items shrink to 10, 5 finished per week; key "roughly 2 weeks instead of 6") ask
  the same Little's-law question, and T2's keyed numbers equal the reveal's. T2 is prompt-near; its numbers should
  change so that the keyed result is not 2 and 6 weeks (A).
- **Opportunity cost:** the scene-1 prompt is the Ferraro-Taylor puzzle (free ticket, alternative ticket $40, worth
  $50 to you). Two-tier item T4 is the same puzzle plus a $30 resale value, with the same $40 and $50, and its keyed
  answer ($40) equals the price that the page treats as the M2 trap. T4 and T1 (price change of the alternative) are
  prompt-near. A reader who learned "not $40" from the reveal may avoid T4's right answer for the wrong reason;
  the reason tier catches this, which is a reason to keep T4 two-tier and to change its numbers (A).
- Heat pump and legislation carry no prediction prompt, so all their items are prompt-far by definition.

The tagging and the near/far report are proposed in the
[measuring-explanations strand, RB2 section](../syntheses/strand-measuring-explanations.md#research-block-rb2-2026-12-03-prompts-and-interaction).

Related: [prediction before reveal](prediction-before-reveal.md),
[comprehension test design](comprehension-test-design.md),
[learning gain and study design](learning-gain-and-study-design.md).
