---
title: Comprehension test design (items that separate understanding from recall)
type: concept
tags: [evaluation, measurement, comprehension, transfer, misconceptions, item-writing, measuring-explanations]
sources: [raw/measuring-explanations/mayer-1997-retention-and-transfer-tests.md, raw/measuring-explanations/hestenes-1992-force-concept-inventory.md, raw/measuring-explanations/treagust-two-tier-diagnostic-items.md, raw/measuring-explanations/haladyna-2002-mc-item-writing-guidelines.md, raw/measuring-explanations/rodriguez-2003-2005-item-format-evidence.md, raw/measuring-explanations/adams-wieman-2011-instrument-development.md, raw/measuring-explanations/powers-1993-and-katz-1990-passage-independence.md, raw/measuring-explanations/kaushik-lipton-2018-how-much-reading.md, raw/measuring-explanations/veselovsky-2023-llm-use-in-crowd-work.md, raw/explanation-structure/rozenblit-keil-2002-illusion-of-explanatory-depth.md, raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md, raw/measuring-explanations/habiddin-2021-multi-tier-instruments-treagust-steps.md, raw/measuring-performance/shavelson-gao-baxter-1993-sampling-variability-performance-assessments.md]
updated: 2026-12-03
---
# Comprehension test design

How to write the 3-5 "discriminating questions" that [owner decision 1](../syntheses/owner-decisions.md) uses to
score each generated explanation, so that they measure understanding of the explanation rather than recall of its
wording, prior knowledge or test-taking skill. The pattern that uses these items is
[test with questions, not ratings](../patterns/test-with-questions-not-ratings.md).

## Two kinds of question, and why both

Mayer's multimedia studies, the source of most effect sizes on the
[cognitive theory of multimedia learning](cognitive-theory-of-multimedia-learning.md) page, give every lesson two
tests ([note](../../raw/measuring-explanations/mayer-1997-retention-and-transfer-tests.md)):

- **Retention**: reproduce what was presented ("Write down how a bicycle tire pump works").
- **Problem-solving transfer**: reason with it in a situation the lesson did not show. Four recurring item types:
  - *redesign for reliability*: "What can be done to make a pump more reliable, that is, to make sure it would not
    fail?";
  - *redesign for effectiveness*: make it move more air, more quickly;
  - *troubleshooting*: "Suppose you push down and pull up the handle ... but no air comes out. What could have gone
    wrong?";
  - *explanation*: "Why does air enter a tire pump? Why does air exit?".

  Scoring counts acceptable answers, meaning answers that name a specific mechanism ("a stuck valve" counts, "the
  pump is broken" does not).

Transfer is the measure of understanding. Retention is still worth one or two items. When transfer is low and
retention is high, the reader took in the content but did not build the model. When both are low, the reader did
not take in the content.

The same split appears as Keil's *diagnostic question* (for a lock: how could one pick it?), which exposed the
[illusion of explanatory depth](illusion-of-explanatory-depth.md)
([note](../../raw/explanation-structure/rozenblit-keil-2002-illusion-of-explanatory-depth.md)). A *predict* item
("what happens if X is doubled or removed?") belongs to the same family. It also matches the
[prediction before reveal](prediction-before-reveal.md) device, so an explanation that uses that device should not
reuse its own prediction as a test item.

## Items aimed at the wrong model

Concept inventories turn misconceptions into distractors. The Force Concept Inventory
([note](../../raw/measuring-explanations/hestenes-1992-force-concept-inventory.md)) was built in three steps:

1. Split the target concept into its dimensions (six for force).
2. For each dimension, list the commonsense alternatives found in earlier open-ended tests and interviews (28
   misconceptions in six categories).
3. Make each distractor one of those alternatives, worded so that a novice can read it.

What the instrument reports is the *pattern* of answers. "Errors on the Inventory are more informative than correct
choices", and single items are noisy. Adams and Wieman's later account of instrument development adds two points:
interview students from the population the test is for, and prefer a forced-choice final format
([note](../../raw/measuring-explanations/adams-wieman-2011-instrument-development.md); excerpt level).

**Two-tier items** (Treagust) ask for the answer and then for the reason, with the reasons written from known
student conceptions ([note](../../raw/measuring-explanations/treagust-two-tier-diagnostic-items.md)). On one
photosynthesis item, 38.7% of Year 8 students chose the right gas but only 8.8% chose it for the right reason. The
reason tier is what separates understanding from a lucky or memorised answer, and it is still machine-scorable.
Treagust's ten development steps, the four answer-reason categories and the three- and four-tier extensions with
confidence ratings are on [two-tier and multi-tier items](two-tier-and-multi-tier-items.md).

For this project the misconceptions come from the plan: the generator already lists them under
[misconceptions first](misconceptions-first.md) and [wrong model made to fail](../patterns/wrong-model-made-to-fail.md).
They have not been checked against real readers. They are the model's guesses at what readers get wrong
(assumption), so in pilot rounds the answers to open "why" questions should be read to find the misconceptions the
plan missed.

## Item-writing rules worth enforcing automatically

From the 31 guidelines of Haladyna, Downing and Rodriguez
([note](../../raw/measuring-explanations/haladyna-2002-mc-item-writing-guidelines.md); read through a faithful
secondary listing):

- One content point and one mental behaviour per item; important content, no trivia, no trick items.
- **Paraphrase, do not copy.** Use novel material and reword the instruction's language "to avoid testing for simply
  recall". An item that reuses the explanation's sentences tests recognition of those sentences.
- Items independent of each other (see the leakage check below).
- Central idea in the stem; positive wording; minimal reading.
- Three good options are enough. All distractors must be plausible and built from typical errors. No "all of the
  above", no cues (always/never, word echoes of the stem, grammatical mismatch, a conspicuously long right answer).
  Vary the position of the key.

An LLM that writes items should be linted against this list (assumption: the list is mechanical enough for an
automated check).

## Multiple choice or short answer

- When both formats share the same stem, multiple-choice and constructed-response scores correlate close to 1 in
  Rodriguez's 2003 synthesis. Three options do about as well as four or five (2005). Both papers were read at
  snippet level only ([note](../../raw/measuring-explanations/rodriguez-2003-2005-item-format-evidence.md)).
- Free text costs money to score, and crowd readers increasingly write it with an LLM: about a third of Prolific
  workers on a summarisation task in 2023
  ([note](../../raw/measuring-explanations/veselovsky-2023-llm-use-in-crowd-work.md)).
- Recommendation (assumption, from the two points above): score comprehension with closed items, mostly
  three-option multiple choice and two-tier items. Add at most one short "explain why" answer per explanation as a
  diagnostic, read for misconceptions and graded only if the grader has been checked against human scoring.

## Check that the items need the explanation

Undergraduates answered SAT reading items well above chance with the passages removed. They did it by checking
answers for consistency with other questions and by reconstructing the theme from the item set
([note](../../raw/measuring-explanations/powers-1993-and-katz-1990-passage-independence.md)). Machine
reading-comprehension benchmarks show the same thing: question-only and passage-only models do well on several of
them ([note](../../raw/measuring-explanations/kaushik-lipton-2018-how-much-reading.md)). Two cheap guards:

1. **No-text baseline.** Answer every item set without the explanation, by a few people or by a model. A model knows
   more than a novice, so its no-text score is an upper bound on guessability (assumption). Rewrite any item answered
   correctly from world knowledge.
2. **Leave-one-out.** Check that no item's stem or options give away another item's answer.

## How many items

Owner decision 1 asks for 3-5 discriminating questions. Reliability rises with the number of equivalent
observations per reader, and this raises power without adding readers
([note](../../raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md)). A workable set per
explanation (assumption) is 4 transfer items (at least one predict, one troubleshoot or why, one two-tier
misconception item), plus 2 retention items and 1 optional short explanation. That is 6-7 scored items, about 5-8
minutes.

## When the target is doing, not understanding (added 2026-12-03)

Comprehension items cover Miller's "knows" level only. For procedures, judgements, conversations, movements and habits,
add judgement items, constructed-response performance prompts and scored performance tasks, and expect task sampling
rather than item writing to limit reliability: see [measuring action knowledge](measuring-action-knowledge.md) and
[situational judgement tests](situational-judgement-tests.md) ([Shavelson et al. 1993](../../raw/measuring-performance/shavelson-gao-baxter-1993-sampling-variability-performance-assessments.md)).

## Related

[Learning gain and study design](learning-gain-and-study-design.md) ·
[Perceived versus actual learning](perceived-versus-actual-learning.md) ·
[Simulated readers and LLM judges](simulated-readers-and-llm-judges.md) ·
[Prompt-item overlap](prompt-item-overlap.md) ·
[Two-tier and multi-tier items](two-tier-and-multi-tier-items.md) ·
[Cheap reader studies](cheap-reader-studies.md) ·
[Backward-designed lesson](../patterns/backward-designed-lesson.md) (questions written before the explanation) ·
[Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
