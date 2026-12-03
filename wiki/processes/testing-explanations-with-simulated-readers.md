---
title: "Testing explanations with simulated readers (what they showed in the first experiment)"
type: process
tags: [process, evaluation, simulated-reader, no-text-screen, items, experiment, llm-judge, draft]
sources: [raw/measuring-explanations/acquaye-2026-llm-student-simulations-item-difficulty.md, raw/measuring-explanations/srivatsa-2025-llms-simulate-student-abilities.md, raw/measuring-explanations/he-yueya-2024-lm-judgments-educational-content.md, raw/measuring-explanations/powers-1993-and-katz-1990-passage-independence.md, raw/measuring-explanations/kaushik-lipton-2018-how-much-reading.md]
updated: 2026-12-03
---
# Testing explanations with simulated readers

> **Status: DRAFT, this project's own observations.** Everything below that is not linked to a `raw/` note comes from
> one experiment: four generated pages (heat pump, German federal legislation, opportunity cost, Kanban WIP limits),
> six scored items each, model answerers only
> ([experiment README](../../experiments/2026-12-first-four/README.md), sections 5.2 and 7). No human reader has seen a
> page, so no claim here is checked against human data. The general evidence on simulated learners is on
> [simulated readers and LLM judges](../concepts/simulated-readers-and-llm-judges.md).

A simulated reader is a language model that answers an explanation's comprehension items, with or without the page,
in a role (careful reader, hurried skimmer, holder of a named misconception, novice). A **no-text screen** asks the
items without the page, to find items answerable from world knowledge, the machine version of passage-independence
checks on reading tests ([note](../../raw/measuring-explanations/powers-1993-and-katz-1990-passage-independence.md);
[note](../../raw/measuring-explanations/kaushik-lipton-2018-how-much-reading.md)). This page records how that went in
practice and what it is good for.

## What was run

| Round | Answerers | Item sheet | Files |
|---|---|---|---|
| Machine round (S1, S2) | one frontier model: own world knowledge; a role-played educated adult (legislation only); then three invented readers after the page: careful, hurried (headings, figures, first sentences), misconception holder | the item file with keys and misconception tables | `results/machine-round.md` in each folder, e.g. [heat pump](../../experiments/2026-12-first-four/heat-pump/results/machine-round.md) |
| Blind round, first run | Haiku and Sonnet with no page; Sonnet as a skimmer of the polished page | stripped, shuffled sheet (stems and options only), named by file path | `results/blind-round.md`, e.g. [Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/results/blind-round.md) |
| Blind round, rerun | the same, with the sheet given to them; confidence 1-5 and a reason per item | the same sheet | the "Rerun" section of each `blind-round.md` |

## What went wrong, and the fixes

1. **Keys visible (4 of 4 machine rounds).** The item files printed a `Key:` line and a misconception table under
   every item. The answering model saw them while reading the stems (heat pump: the tables; legislation and
   opportunity cost: the key lines; Kanban: key lines printed by a search meant to filter them out). Every machine
   round answer is therefore role-played, not blind
   ([legislation machine round, section 0](../../experiments/2026-12-first-four/german-federal-legislation/results/machine-round.md)).
   **Fix:** a stripped sheet (stems and options only, options shuffled so no correct option keeps its letter), with
   the key in a separate file the answerer never opens.
2. **Questions never delivered (4 of 4 first blind runs).** The task text named the sheet file, but the answerers had
   no file access. Answerers left items blank, said the questions were missing, or guessed "B" on every item at
   confidence 1. On legislation even the page skimmer answered nothing. Some of these runs produced scores (0/4, or 1/4
   by chance) that look like a no-text baseline and are not; the Kanban file notes that its "4 vs 0" page-vs-no-text
   gap "is an artefact" ([Kanban blind round, section 2](../../experiments/2026-12-first-four/kanban-wip-limits/results/blind-round.md)).
   **Fix:** pass the sheet text inline; ask each answerer to restate item 1's stem; reject a run in which every answer
   is the same letter at minimum confidence.
3. **One answer, two answers.** In the opportunity-cost rerun Sonnet put the intuitive wrong option in the answer
   field and the right one as its "final answer" in the reasoning (4/4 by the stated answer, 2/4 by the field)
   ([opportunity-cost blind round, R.1](../../experiments/2026-12-first-four/opportunity-cost/results/blind-round.md)).
   **Fix:** one answer field, fixed before the reason is written, and a scoring rule decided before the run.

## What the screens showed

- **Ceiling on well-known topics, for frontier and weaker models alike.** The frontier model answered all six
  items of all four texts correctly from world knowledge. In the blind rerun, with the sheet and no page, Haiku and
  Sonnet scored transfer and retention of 4/4 and 2/2 on heat pump, opportunity cost and Kanban, and 3/4 (Haiku) and
  4/4 (Sonnet) with 2/2 on legislation. The Sonnet skimmer of the polished page scored 4/4 and 2/2 on all four. Against
  a model baseline the item sets leave no room for a page effect
  ([heat-pump blind round, 6.5](../../experiments/2026-12-first-four/heat-pump/results/blind-round.md)). The literature
  predicted that strong models answer like strong students
  ([Srivatsa et al.](../../raw/measuring-explanations/srivatsa-2025-llms-simulate-student-abilities.md)) and that weaker
  models simulate students better
  ([Acquaye et al.](../../raw/measuring-explanations/acquaye-2026-llm-student-simulations-item-difficulty.md)); here the
  weaker model was at the same ceiling, on topics that are common in training text (assumption on the cause).
- **Role-played ignorance is not ignorance.** On legislation a frontier model playing an educated adult without German
  civics scored 1/4 and 1/2 with reasoned wrong answers; Haiku with the sheet scored 3/4 and 2/2. Simulating a
  knowledge level fails in both directions: He-Yueya et al. saw simulated students answer too well
  ([note](../../raw/measuring-explanations/he-yueya-2024-lm-judgments-educational-content.md)); here the role-play
  answered worse than a real weaker model. A role-played novice's score is a guess at a novice, not data.
- **The hurried skimmer was the most useful role.** In the machine round it lost exactly one transfer item per page
  (T3 on all four), and each loss traced to a sentence: the deciding fact was second or later in its paragraph, or a
  heading or figure title carried a slogan that was true only with a qualifier stated elsewhere. These lists drove the
  polish pass ([text-to-explanation pipeline, skim rule](text-to-explanation-pipeline.md#the-skim-rule)). After the
  polish the skimmers kept T3 on all four pages, but the no-text models were also at ceiling, so the change cannot be
  attributed to the polish.
- **Misconception holders exposed item flaws.** For legislation the M2 holder (abstentions do not count) gives the
  right answer on every objection-side item, so the scored items cannot see M2 there; for heat pump the M1 holder
  answers T3 right for the wrong reason. Both are item-design findings for the pilot, not page findings.
- **Page-induced lures.** The skimmer's wrong option echoed the page's own slogan (heat pump T3 B, "only moves heat";
  Kanban T3 A, "the full column"). A distractor that the page itself cues is useful diagnostically, if it is known.
- **Cue leaks between items.** The legislation skimmer took the counting rule from T4's reason options, which confirms
  that T4 must come after the items that need the rule.
- **Open answers carried the only page trace.** On Kanban only the page reader's open answer named that a limit set
  too low costs output; on opportunity cost the no-text models named the owner's capital as a cost and the page
  skimmer did not. One answer per condition: a lead, not a result.

## What simulated readers can and cannot show here

| Can (as a defect finder, before humans) | Cannot |
|---|---|
| Which key points do not survive a skim, located to a sentence, a heading or a figure title | Whether a page teaches: page and no-page scores sit at the same ceiling |
| Items answerable without the page by a model (an item models fail without the page is likely hard for lay readers too, assumption) | How guessable an item is for the target human reader (models know far more) |
| Items where a misconception yields the keyed answer; distractors the page itself cues; cue leaks between items | Whether a revision helped: one run per condition, at ceiling |
| Ambiguous stems (an answerer disputes the key or changes its answer) | Which misconceptions real readers hold, or where they get confused (S3 and S4 have not been compared with readers) |

## Procedure (proposal for the next run, assumption)

1. **Generate the sheet by script** from the frozen items: stems and options, shuffled, numbered; key and
   misconception map in a separate file. The answerer's context contains the sheet and nothing else from the item file.
2. **Deliver inline and check delivery** (restated stem, a reason per item, a confidence per item, one answer field).
3. **No-text screen with two models** (one frontier, one weaker); flag an item when both are right, strongly when both
   are right at confidence 4 or more, as in the blind rounds. Treat flags as candidates for a rewrite or for the human
   no-text group, not as a verdict.
4. **Skim role on an extracted skim layer**: headings, figure titles, captions, bold annotations and first sentences,
   extracted by script so the skim is reproducible; ask it to list what it kept and what it lost per scene, then
   answer. Run it after each page revision.
5. **Misconception roles** for each documented misconception, to find items that cannot see it.
6. **Log everything before any human data is looked at**, with model IDs, so the comparison with the pilot is a real
   prediction (README section 7).
7. **Never report a simulated score as learning.** Report the defect lists; leave the learning measure to human
   readers and a human no-text group ([test with questions, not ratings](../patterns/test-with-questions-not-ratings.md);
   [cheap reader studies](../concepts/cheap-reader-studies.md)).

## Open

Whether the skimmer's lists match the places where human pilot readers mark "I'm confused"; whether any model can
serve as a no-text baseline for lay readers on well-known topics; whether harder reserve items lift the ceiling.
Collected in [open questions](../syntheses/open-questions.md), section 5.

## Related

[Simulated readers and LLM judges](../concepts/simulated-readers-and-llm-judges.md) ·
[Comprehension test design](../concepts/comprehension-test-design.md) ·
[Two-tier and multi-tier items](../concepts/two-tier-and-multi-tier-items.md) ·
[Prompt-item overlap](../concepts/prompt-item-overlap.md) ·
[Quality rubric](quality-rubric.md) · [Text-to-explanation pipeline](text-to-explanation-pipeline.md) ·
[Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
