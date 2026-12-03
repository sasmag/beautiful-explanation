---
title: "Strand overview: measuring explanations (comprehension and liking)"
type: synthesis
tags: [evaluation, measurement, experiment-design, strand-overview, measuring-explanations]
sources: [raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md, raw/measuring-explanations/hake-1998-normalized-gain.md, raw/measuring-explanations/nissen-2018-normalized-gain-vs-cohens-d.md, raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md, raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md, raw/measuring-explanations/mayer-1997-retention-and-transfer-tests.md, raw/measuring-explanations/hestenes-1992-force-concept-inventory.md, raw/measuring-explanations/treagust-two-tier-diagnostic-items.md, raw/measuring-explanations/haladyna-2002-mc-item-writing-guidelines.md, raw/measuring-explanations/rodriguez-2003-2005-item-format-evidence.md, raw/measuring-explanations/adams-wieman-2011-instrument-development.md, raw/measuring-explanations/powers-1993-and-katz-1990-passage-independence.md, raw/measuring-explanations/kaushik-lipton-2018-how-much-reading.md, raw/measuring-explanations/sitzmann-2010-self-assessment-meta-analysis.md, raw/measuring-explanations/rhodes-castel-2008-font-size-judgments-of-learning.md, raw/measuring-explanations/lavie-tractinsky-2004-perceived-visual-aesthetics.md, raw/measuring-explanations/moshagen-thielsch-visawi.md, raw/measuring-explanations/he-2022-beauvis-scale.md, raw/measuring-explanations/obrien-2018-user-engagement-scale-short-form.md, raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md, raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md, raw/measuring-explanations/nasa-tlx-and-raw-tlx.md, raw/measuring-explanations/lam-2012-seven-scenarios.md, raw/measuring-explanations/borkin-2013-2016-memorability.md, raw/measuring-explanations/saraiya-2005-insight-based-evaluation.md, raw/measuring-explanations/nielsen-2000-five-users.md, raw/measuring-explanations/peer-2022-online-platform-data-quality.md, raw/measuring-explanations/veselovsky-2023-llm-use-in-crowd-work.md, raw/measuring-explanations/zheng-2023-llm-as-a-judge.md, raw/measuring-explanations/bavaresco-2025-judge-bench.md, raw/measuring-explanations/maurya-2025-mrbench-tutor-evaluation.md, raw/measuring-explanations/srivatsa-2025-llms-simulate-student-abilities.md, raw/measuring-explanations/acquaye-2026-llm-student-simulations-item-difficulty.md, raw/measuring-explanations/he-yueya-2024-lm-judgments-educational-content.md, raw/measuring-explanations/judd-2012-stimuli-as-random-factor.md, raw/experiment-research/kim-reinecke-hullman-2017-explaining-the-gap.md, raw/experiment-research/rogha-2024-elicitation-recall-news-visualization.md, raw/experiment-research/belief-elicitation-follow-ups-2017-2025.md, raw/experiment-research/crouch-2004-and-hegarty-2003-predict-before-observing.md, raw/experiment-research/brod-2018-and-theobald-brod-2021-prediction-and-surprise.md, raw/experiment-research/poe-simulations-and-inquiry-guidance-search.md, raw/experiment-research/mosca-ottley-chang-2021-interaction-bayesian-reasoning.md, raw/experiment-research/edgcomb-vahid-2014-interactive-web-native-content.md, raw/experiment-research/mendez-such-2026-scrollytelling-privacy-policies.md, raw/experiment-research/interactive-vs-static-news-and-comics-abstracts.md, raw/experiment-research/heikkila-2016-kanban-board-game.md, raw/experiment-research/dutt-gonzalez-2012-and-kumar-dutt-2018-climate-microworld.md, raw/experiment-research/stock-flow-training-and-queueing-simulation-abstracts.md, raw/measuring-explanations/obrien-2018-ues-sf-items-and-scoring.md, raw/measuring-explanations/habiddin-2021-multi-tier-instruments-treagust-steps.md, raw/measuring-explanations/leiner-2019-too-fast-too-straight-too-weird.md, raw/measuring-explanations/greszki-2014-impact-of-speeding.md, raw/measuring-explanations/brysbaert-2019-reading-rate-meta-analysis.md, raw/measuring-explanations/knol-2016-instructional-skills-questionnaire.md, raw/measuring-explanations/froment-2025-teacher-clarity-short-inventory.md, raw/measuring-explanations/titsworth-2015-teacher-clarity-meta-analyses.md, raw/measuring-explanations/hoffman-2023-measures-for-explainable-ai.md]
updated: 2026-12-03
---
# Strand overview: measuring explanations

[Owner decision 1](owner-decisions.md) scores every generated explanation on comprehension and, separately, on
liking (perceived clarity and beauty). This strand asked how to measure both well and cheaply, so that the
experiment protocol of [decision 5](owner-decisions.md) rests on evidence. 35 raw notes in
`raw/measuring-explanations/`: 8 fetched in full, 23 partially (abstract, secondary source or key sections) and 4
from search snippets only (Rodriguez, Adams and Wieman, O'Brien UES-SF, Judd et al.). Each note's `fetched:` field
says which.

## What this strand teaches, in one paragraph

Comprehension and liking are different quantities and can move in opposite directions. In a randomized classroom
crossover, the better-teaching condition was liked less and felt less instructive. Self-assessed knowledge tracks
satisfaction (rho = .51) more than learning (.34). So the two scores are collected with different instruments and
never summed. Comprehension needs **transfer items** (predict, troubleshoot, redesign, explain why), not recall of
the page's wording. Distractors should be the plan's misconceptions, preferably in **two-tier** form (answer +
reason), and the items should be **checked to need the text**. Liking is measured with short **validated scales**
(VisAWI-S for the page, BeauVis for a figure) plus reversed **extraneous-load items** as perceived clarity, collected
**before** the test. Small pilot rounds of five readers find problems. Measuring an effect needs about 30 readers to
describe one explanation and 50 or more within-subject to compare two. LLM "readers" know too much to stand in for
novices, and LLM judges must be validated per task. Both are useful for screening items and as calibrated critics,
not as the score.

## The evidence at a glance

| Question | Best evidence read | Page |
|---|---|---|
| Which items show understanding? | Mayer's transfer tests; FCI; Treagust two-tier; Haladyna guidelines; passage-independence studies | [comprehension test design](../concepts/comprehension-test-design.md) |
| How to compute and report gains? | Hake 1998 vs Nissen et al. 2018; prequestion meta-analysis (g = 0.54 specific, 0.04 general) | [learning gain and study design](../concepts/learning-gain-and-study-design.md) |
| How many readers? | Brysbaert 2019 (d = 0.4: 2 x 100 between, 52 within); this wiki's power table | [learning gain and study design](../concepts/learning-gain-and-study-design.md) |
| Why not ask readers if they understood? | Deslauriers 2019; Sitzmann 2010; Rhodes & Castel 2008; Carpenter 2013; Rozenblit & Keil 2002 | [perceived versus actual learning](../concepts/perceived-versus-actual-learning.md) |
| How to measure beauty and clarity? | VisAWI(-S), BeauVis, Lavie & Tractinsky, UES-SF; Leppink and Klepsch load items | [measuring liking and aesthetics](../concepts/measuring-liking-and-aesthetics.md), [cognitive load ratings](../concepts/cognitive-load-ratings.md) |
| What do visualization researchers do? | Lam et al. seven scenarios; Borkin memorability and recall; Saraiya insight coding; think-aloud | [visualization evaluation methods](../concepts/visualization-evaluation-methods.md) |
| Can an LLM stand in for readers or judges? | Srivatsa 2025, He-Yueya 2024, Acquaye 2026; Zheng 2023, JUDGE-BENCH, MRBench | [simulated readers and LLM judges](../concepts/simulated-readers-and-llm-judges.md) |
| How to run it cheaply? | Nielsen five users; Peer et al. 2022 platform quality; LLM use by crowd workers | [cheap reader studies](../concepts/cheap-reader-studies.md) |

## Disagreements between sources

- **Normalized gain.** Hake: g is independent of pretest level across courses (r = +0.02). Nissen et al.: g favours
  high-pretest groups (pretest statistics plus d explain 92% of g). A 2020 rebuttal by Coletta and Steinert defends g (seen in search results only, not read). Recorded
  on [learning gain and study design](../concepts/learning-gain-and-study-design.md). This protocol reports d.
- **How good are LLM judges?** Zheng et al.: GPT-4 agrees with human chat preferences over 80% of the time.
  MRBench: two open judge models correlate negatively with trained annotators on most pedagogical dimensions.
  JUDGE-BENCH: it depends on the property and the data. The judges, properties and years differ. The common lesson
  is to validate per task.
- **Memorable vs effective.** Borkin 2016: charts memorable at a glance also conveyed their message. Borkin 2013:
  unusual chart types are more memorable than common ones, which could reward novelty over clarity (this wiki's
  reading; assumption).
- **Five readers vs fifty.** Not a contradiction but two purposes: Nielsen's five users find problems; Brysbaert's
  numbers measure effects. Pilot effect sizes should not be reported.
- **Where beauty scales apply.** VisAWI was validated on web sites, BeauVis on static visualizations seen at first
  impression. An explanation page is between the two. The choice below is an assumption.

## How this strand relates to the others

It supplies the measurement layer for [test with questions, not ratings](../patterns/test-with-questions-not-ratings.md),
[evaluating generated explanations](../concepts/evaluating-generated-explanations.md),
[learner feedback loops](../concepts/learner-feedback-loops.md) and the [quality rubric](../processes/quality-rubric.md).
Documented misconceptions for the first experiment's four topics are in [heat and heat-pump](../concepts/heat-and-heat-pump-misconceptions.md),
[Bundesrat](../concepts/bundesrat-and-second-chamber-misconceptions.md), [opportunity-cost](../concepts/opportunity-cost-misconceptions.md)
and [Kanban and flow](../concepts/kanban-and-flow-misconceptions.md) misconceptions (the last builds on
[stock-flow failure](../concepts/stock-flow-failure.md)).
The effect sizes it plans for come from the [learning-science strand](strand-learning-science.md). The beauty side
connects to the [aesthetics strand](strand-aesthetics.md), and the LLM side to the
[LLM-generated explanations strand](strand-llm-generated-explanations.md).

## Gaps and what was not read

Research block RB3 (section at the end) closed part of this list: UES-SF items, Treagust's steps (second hand),
reading-time thresholds, and a search for clarity scales.

- No validated reader scale for *instructional explanation quality* was found; perceived clarity is approximated by
  extraneous-load items (assumption).
- Not read in full: Treagust 1988, Haladyna et al. 2002 (read through a faithful secondary listing), Rodriguez 2003
  and 2005, Adams and Wieman 2011, the UES-SF paper (item wordings not seen), Hart 2006 on NASA-TLX, Paas 1992
  (item wording taken from Leppink et al.), the Borkin papers (abstracts only), Judd et al. 2012, Pan and Carpenter
  2023.
- No source read on thresholds for minimum reading time, on the optimal item difficulty, or on the size of
  Prolific's German-speaking pool.
- Untested here: whether simulated readers find the same confusions as real readers; whether the felt-vs-measured
  gap is stable per explanation; whether VisAWI-S, reworded for explanation pages, keeps its validity.

## Recommended minimal protocol for this project

For the first build-and-test experiment ([decision 5](owner-decisions.md): four texts of different content types,
single-file HTML pages per [decision 2](owner-decisions.md)). Each line names its evidence. **(A)** marks an
assumption of this wiki that the cited evidence makes plausible but does not establish.

### 1. Instruments per explanation

| Score | Instrument | Items | Evidence |
|---|---|---|---|
| **Comprehension (primary)** | 4 transfer items: one *predict* ("what happens if ..."), one *troubleshoot* or *why*, one *apply to a new case*, one **two-tier** misconception item (answer + reason, scored as a pair). Three-option multiple choice, distractors from the plan's misconceptions, paraphrased wording. | 4 | Mayer's transfer tests ([note](../../raw/measuring-explanations/mayer-1997-retention-and-transfer-tests.md)); FCI distractor method ([note](../../raw/measuring-explanations/hestenes-1992-force-concept-inventory.md)); two-tier ([note](../../raw/measuring-explanations/treagust-two-tier-diagnostic-items.md)); three options ([note](../../raw/measuring-explanations/rodriguez-2003-2005-item-format-evidence.md), snippet); paraphrase rule ([note](../../raw/measuring-explanations/haladyna-2002-mc-item-writing-guidelines.md)). The item mix is (A). |
| Comprehension (secondary) | 2 retention items (what the page said), reported separately | 2 | retention vs transfer split (Mayer). (A) that 2 suffice |
| Diagnostic, not scored | 1 open "explain why ..." in 1-2 sentences; read for misconceptions; paste disabled | 1 | LLM use in crowd text ([note](../../raw/measuring-explanations/veselovsky-2023-llm-use-in-crowd-work.md)); insight coding ([note](../../raw/measuring-explanations/saraiya-2005-insight-based-evaluation.md)) |
| **Beauty** | VisAWI-S (4 items, 7-point; German or English official wording, "site" reworded to "page") | 4 | [note](../../raw/measuring-explanations/moshagen-thielsch-visawi.md). Choosing it over BeauVis for whole pages is (A); BeauVis ([note](../../raw/measuring-explanations/he-2022-beauvis-scale.md)) when single figures are compared |
| **Perceived clarity** | 3 extraneous-load items, reverse-scored (Klepsch for German readers, Leppink otherwise), reworded to "this explanation" | 3 | [Klepsch](../../raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md), [Leppink](../../raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md). Use as a clarity scale is (A) |
| Feeling of learning | "I feel like I learned a great deal from this explanation" (5-point); recorded to compute the felt-vs-measured gap | 1 | [Deslauriers](../../raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md); [Sitzmann](../../raw/measuring-explanations/sitzmann-2010-self-assessment-meta-analysis.md) |
| Optional | Paas mental effort (1 item, 9-point) to interpret low scores; UES-SF only if an interactive element is the object of study | 1 | [Leppink](../../raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md); [UES-SF](../../raw/measuring-explanations/obrien-2018-user-engagement-scale-short-form.md) (snippet) |

Comprehension and liking are never combined into one number
([perceived versus actual learning](../concepts/perceived-versus-actual-learning.md)).

### 2. Item preparation (before any reader sees anything)

1. Write the items from the plan before generating the page; keep them out of the generator's context
   ([backward-designed lesson](../patterns/backward-designed-lesson.md)). (A)
2. Lint items against the Haladyna rules with an LLM critic: one point per item, paraphrased, no cues, plausible
   distractors ([note](../../raw/measuring-explanations/haladyna-2002-mc-item-writing-guidelines.md)). Automating
   the check is (A).
3. **No-text screen.** Run every item without the explanation through a model. Rewrite items it answers correctly,
   because world knowledge or the other items give them away
   ([Powers & Katz](../../raw/measuring-explanations/powers-1993-and-katz-1990-passage-independence.md);
   [Kaushik & Lipton](../../raw/measuring-explanations/kaushik-lipton-2018-how-much-reading.md)). Using a model as an
   upper bound on guessability is (A)
   ([Srivatsa](../../raw/measuring-explanations/srivatsa-2025-llms-simulate-student-abilities.md)).

### 3. Round 1: pilot, 5 readers

- 5 readers from the target audience read all four pages (one session each or asynchronously), answer the items,
  and comment with the Evans categories or think aloud. At least 3 per audience if audiences differ
  ([Nielsen](../../raw/measuring-explanations/nielsen-2000-five-users.md);
  [learner feedback loops](../concepts/learner-feedback-loops.md)).
- Fix the page where 2 or more readers are confused at the same place. Fix or replace items that all 5 get right
  (ceiling) or that readers read differently from the key. The thresholds are (A).
- Report findings as a list of problems, not as scores
  ([Brysbaert](../../raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md): pilot effect sizes are
  unreliable).

### 4. Round 2: crowd test

- **Platform:** Prolific, with the target-language filter
  ([Peer et al.](../../raw/measuring-explanations/peer-2022-online-platform-data-quality.md)).
- **Design:** within-subject. Each reader reads **two** texts, one as the generated page and one as a baseline (A:
  the baseline is the plain text explanation the same model writes without the visual pipeline, so the comparison
  isolates the pipeline). Text pairs, condition-text assignment and order are counterbalanced in a Latin square
  ([Deslauriers' crossover](../../raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md)).
  About 25-30 minutes per reader (A).
- **Sequence per text:** read (time logged) -> VisAWI-S, clarity items, feeling of learning -> page removed ->
  comprehension items -> open "why" item. Ratings come before the test, following
  [Deslauriers](../../raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md) and
  [BeauVis](../../raw/measuring-explanations/he-2022-beauvis-scale.md).
- **No pretest on the same items.** Use a separate **no-text group** of about 20 readers who answer all four item
  sets without reading, as baseline
  ([prequestion effect](../../raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md)).
  The group size is (A).
- **Quality checks, fixed in advance:** one instructed-response attention item and one instructions-understood check
  ([Peer et al.](../../raw/measuring-explanations/peer-2022-online-platform-data-quality.md)); an explicit request not
  to use AI, with paste disabled
  ([Veselovsky et al.](../../raw/measuring-explanations/veselovsky-2023-llm-use-in-crowd-work.md)); exclusion below
  a minimum reading time (A: 40% of the median).
- **Sample size per round:** at least **30 valid readers per explanation per condition**. That is 4 texts x 2
  conditions x 30 = 240 readings, so **120 valid readers** reading two texts each, plus 20 no-text readers. Recruit
  about 25% more for exclusions (A). This gives roughly ±7-9 points precision on a page's percent correct, meets
  VisAWI's floor of 20 raters per site, and gives 120 paired observations for the pooled generated-vs-baseline
  comparison, well above the 52 needed for d = 0.4
  ([power table](../concepts/learning-gain-and-study-design.md)). Per-text comparisons are only 30 vs 30 and are
  reported descriptively.
- **Optional delay:** retest the transfer items after 3-5 days, the interval Learn Your Way reported for its retention check
  ([note](../../raw/llm-generated-explanations/learn-your-way-google.md)). Report attrition.

### 5. LLM roles in the protocol

- Allowed: item lint, no-text screen, difficulty ranking of a large item pool with weaker role-played models
  ([Acquaye](../../raw/measuring-explanations/acquaye-2026-llm-student-simulations-item-difficulty.md)), pre-pilot
  confusion hunting, and grading open answers after checking against a human on at least 30 answers (A: the count).
- Not allowed as a score: model-as-reader comprehension, or a judge's quality rating
  ([He-Yueya](../../raw/measuring-explanations/he-yueya-2024-lm-judgments-educational-content.md);
  [JUDGE-BENCH](../../raw/measuring-explanations/bavaresco-2025-judge-bench.md);
  [MRBench](../../raw/measuring-explanations/maurya-2025-mrbench-tutor-evaluation.md)).
- **Record the judge anyway.** Score every page with the planned automatic critic (pairwise, both orders,
  different model family, length controlled; [Zheng](../../raw/measuring-explanations/zheng-2023-llm-as-a-judge.md))
  and correlate it with the human scores. This is the validation data the automatic plan and page critic of
  [decision 4](owner-decisions.md) needs (A).

### 6. What to report per round

1. N recruited, N excluded per rule, median reading time per page.
2. Per explanation and condition: transfer score and retention score (mean, SD, 95% CI), no-text baseline per item,
   item difficulty and item-rest correlation, reliability of the item set.
3. Per explanation: VisAWI-S, clarity and feeling of learning (mean, 95% CI, alpha), plus the gap between feeling
   of learning and transfer score (both standardized).
4. Pooled generated-vs-baseline difference: within-subject d, from a mixed model with reader and item random
   effects and text as a fixed effect ([Judd et al.](../../raw/measuring-explanations/judd-2012-stimuli-as-random-factor.md)
   for why texts matter, snippet). Report Cohen's d with the descriptives, not normalized gain
   ([Nissen et al.](../../raw/measuring-explanations/nissen-2018-normalized-gain-vs-cohens-d.md)).
5. The misconceptions seen in the open answers, mapped to the plan's misconception list.
6. LLM judge vs human correlations.
7. All items, pages and exclusion rules archived with the results.

**Cost and time (A).** One pilot round of 5 readers, plus one crowd round of about 175 recruits at roughly 30 minutes
each, can run within a few days. The fee depends on Prolific's current rates, which were not checked.

## Research block RB2 (2026-12-03): prompts and interaction

Research block RB2 of the [first experiment](../../experiments/2026-12-first-four/README.md) (section 4) asked what
the evidence predicts for the experiment's prediction prompts and interactive elements. 13 raw notes in
`raw/experiment-research/`: Kim, Reinecke and Hullman 2017, Rogha et al. 2024, Edgcomb and Vahid 2014 read in full,
Mosca et al. 2021 in part, the rest from abstracts.

**What it found.**

- **Kim et al. 2017, read in full, is narrower than its citations.** Predicting values and then seeing the guess drawn
  against the data lowered immediate recall error by 2-4 percentage points (378 crowd workers). There was no effect
  when the gap was shown as text, none with familiar data, and predicting alone failed with unfamiliar data. The
  outcome was recall of data, not transfer, and recalled values leaned toward readers' own guesses
  ([prediction before reveal](../concepts/prediction-before-reveal.md)).
- **The best-matched replication found no recall gain.** On Prolific, with news articles (N = 306 and 320), eliciting
  a trend raised surprise but did not lower recall error against no elicitation (Rogha et al. 2024).
- **Predicting before observing a mechanism helps understanding** (Crouch et al. 2004; Hegarty et al. 2003), through
  surprise at a wrong guess (Brod et al. 2018; misconception revision d = 0.56 in children, Theobald and Brod 2021).
  These are abstracts; effect sizes for adults reading a page were not found.
- **A prompt is a prequestion.** Its benefit should fall mostly on test items close to it (prequestion g = 0.54
  specific, 0.04 general) ([prompt-item overlap](../concepts/prompt-item-overlap.md)).
- **Interaction without a question does not raise comprehension.** The same chart, static vs interactive, made no
  difference or a negative one (Mosca et al. 2021, 530 and 2,149 crowd workers recruited). Scrollytelling vs text raised engagement and
  perceived clarity but not comprehension (Méndez and Such 2026, N = 454). Where interactive content won (Edgcomb and
  Vahid 2014), it also had question sets and almost twice the reading time. No test of an explorable explanation
  against a static or text control was found
  ([learner control and interactivity evidence](../concepts/learner-control-and-interactivity-evidence.md)).
- **Flow and queueing.** Simulator practice reduced stock-flow misconceptions compared with no practice (Dutt and
  Gonzalez 2012; Kumar and Dutt 2018); a Kanban board game was liked and felt instructive but only partly met its
  learning goals (Heikkilä et al. 2016). No study compares a queueing simulation with an equally good text
  ([teaching flow and accumulation with simulations](../concepts/teaching-flow-and-accumulation-with-simulations.md)).
- POE studies with simulations are school classroom comparisons that never isolate the predict step; guidance in
  simulation-based inquiry has d = 0.50 on learning outcomes (Lazonder and Harmsen 2016), an upper reference for any
  single prompt.

**What the evidence predicts for the with/without prompt variation** (owner answer G11 in the
[review sheet](../../experiments/2026-12-first-four/review-sheet.md), summarised in [owner decisions](owner-decisions.md):
prompts on opportunity cost and Kanban, none on heat pump and legislation):

1. The two prompts meet the favourable conditions (documented misconceptions, a surprising answer, a reveal tied to
   the reader's pick), so a positive effect is plausible, but a small one, concentrated on prompt-near items (A).
2. The variation cannot measure it. Prompt is confounded with text, and the differences between texts will be larger
   than a prompt effect of d = 0.2-0.3 (A). A between-subject prompt effect of that size needs 176-394 readers per
   group ([power table](../concepts/learning-gain-and-study-design.md)). Page-level differences between the two pairs
   must not be reported as a prompt effect.
3. Liking and perceived clarity are more likely to move than transfer, both for prompts (surprise) and for the pages
   overall (Méndez and Such). Expect the felt-vs-measured gap to be wider on the prompted pages (A).

**What it changes for the experiment** (proposals for the item freeze, step 2):

- **Tag items as prompt-near or prompt-far** and report the page-minus-baseline difference for both. If prompts work
  as prequestions, the prompted pages gain more on near items than on far ones. Near items now: Kanban T2;
  opportunity cost T4 and T1.
- **Change the numbers of Kanban T2 and opportunity-cost T4.** T2's keyed result (6 weeks becoming 2) equals the
  scene-1 reveal; T4 reuses the prompt's $40 and $50, and its key ($40) is the number the page treats as the M2 trap.
  Both break the item rule "numbers and cases differ from the page's".
- **Log the prediction choice** (already planned in section 8) and analyse near items by right or wrong prediction,
  and whether a wrong guess predicts the matching distractor (the anchoring effect).
- **Show the gap in the figure.** The opportunity-cost reveal marks "your answer" on the chart; the Kanban reveal names
  the pick only in text. Kim et al. found no benefit from a text-only gap, so mark the reader's pick on the board
  figure (A). One "why is it different?" line after each reveal matches the conditions that worked with unfamiliar
  data.
- **Log reading time** per page and baseline and report it with the scores: interactive versions held readers longer
  in Edgcomb and Vahid, and time is a competing explanation for a page's advantage.
- **Add-on 5.7: leave it out of round 2** (confirms the README's recommendation). The prompt A/B on one text would
  need about 200-400 readers per arm for the effect sizes the evidence suggests; 30 + 30 is uninformative. The
  interactive-vs-static-fallback variant is predicted to show no comprehension difference (Mosca; Hegarty; Méndez and
  Such) and is the lower priority. If either is run later, use the Kanban page, score prompt-near and prompt-far items
  separately, and give the control the same time with the question turned into a statement.
- **Kanban interaction 2 (WIP slider)** has no direct evidence behind it; keep it only with its goal, and let the
  static fallback carry the point with two or three states.

## Research block RB3 (2026-12-03): measurement gaps

Research block RB3 of the [first experiment](../../experiments/2026-12-first-four/README.md) (section 4) took the
gaps listed above: a reader scale for explanation clarity, the UES-SF items, Treagust 1988, and minimum reading
times. The Prolific German pool was skipped because the pages are in English
([owner decisions](owner-decisions.md): output language English). 9 raw notes in `raw/measuring-explanations/`:
O'Brien et al. 2018, Leiner 2019, Greszki et al. 2014, Brysbaert 2019 (reading rate), Knol et al. 2016, Froment et
al. 2025 and Hoffman et al. 2023 read in full; Treagust 1988 through a 2021 review chapter; Titsworth et al. 2015
from the abstract.

**What it found.**

- **No validated reader scale for the clarity of a written explanation.** Validated clarity scales exist for
  lectures (ISQ Explication, 4 items, teacher-level alpha .95-.97) and teachers (TCSI, 10 items, alpha .92, factor
  structure disputed), and a satisfaction scale for explanations of AI systems (Hoffman et al., 7 items, no
  reliability reported). All were validated against other perceptions, not tests. Their clarity items say what the
  Leppink extraneous-load items say ("unclear", "hard to follow", "unclear language")
  ([perceived clarity scales](../concepts/perceived-clarity-scales.md)).
- **Perceived clarity tracks liking more than learning.** In two meta-analyses, teacher clarity related more to
  affective than to cognitive learning; the authors recommend low-inference behavioural measures over perceptual
  ratings (Titsworth et al. 2015, abstract).
- **UES-SF items and scoring are now known**: 12 items, 5-point, three per subscale, subscale mean; rewording and
  single subscales allowed. Its usability and aesthetic subscales overlap the planned clarity and VisAWI-S scores
  ([measuring liking and aesthetics](../concepts/measuring-liking-and-aesthetics.md)).
- **Treagust's method has ten steps** in three groups (content, misconceptions, test). Step 7 collects free-text
  reasons from the target population and turns them into the reason tier; the experiment's plans skip it. Three-
  and four-tier items add confidence ratings to separate misconceptions from guesses
  ([two-tier and multi-tier items](../concepts/two-tier-and-multi-tier-items.md)).
- **No validated minimum reading time for reading studies.** Survey research flags answers under 50-70% of the
  median page time; Leiner's pragmatic cut-off is a speed index of 2.0 (50% of the median), and his data showed
  completion time to be the best non-reactive indicator of careless responding. The experiment's 40% rule is more
  lenient than every threshold found. Adults read non-fiction at 238 wpm on average (most 175-300); 650 wpm is
  scanning ([reading-time exclusion](../concepts/reading-time-exclusion.md)).

**What it changes for the experiment** (proposals for the item freeze, step 2, and for README 5.4 and 6):

- **Perceived clarity (README section 6):** keep the three Leppink items; the (A) stays, now backed by the overlap
  with the validated teaching scales. Optionally add ISQ Expl 1 reworded ("This page explains the subject matter
  clearly") as one positively worded item. Report pilot and S3 confusion marks per scene as the behavioural clarity
  measure next to the rating.
- **UES-SF:** leave it out of round 2. If add-on 5.7 is ever run, use the focused-attention and reward subscales
  (6 items, "this page"), collected before the items.
- **Two-tier items (T4):** in the pilot, ask T4's first tier with a free-text "because ..." before showing the
  reason options, and add reasons given by two or more of the five readers before the crowd round. Add one
  confidence rating (5-point) after T4 in the crowd round, so that wrong-wrong pairs can be split into confident
  and unconfident. Write a specification grid per plan (item, proposition, scene, misconception per option).
- **Reading time (README 5.4):** replace "40% of the page's median" with **under 50% of the median for the same text
  and condition**, plus a floor of **650 wpm** of prose; report the main result also with the 40% rule and with no
  time exclusion; no exclusion for slow reading; no time rule on the answering phase. Medians per condition matter
  because figure-rich pages take longer than the plain-text baseline.
- **Attention checks:** keep the instructed-response item and the instructions-understood check, but do not add an
  instructional-manipulation-check paragraph as an exclusion rule: in Leiner's study 3 it flagged 41% of careful
  respondents.
