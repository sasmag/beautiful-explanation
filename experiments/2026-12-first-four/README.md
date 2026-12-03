# Experiment 2026-12: the first four explanations

Status (2026-12-03): four plans written and awaiting owner review; comprehension items revised to the measurement
protocol; nothing rendered; no reader has seen anything.

This is the build-and-test experiment of [owner decision 5c](../../wiki/syntheses/owner-decisions.md). It runs the
[text-to-explanation pipeline](../../wiki/processes/text-to-explanation-pipeline.md) (DRAFT) on four texts and measures
the results with the protocol recommended by the
[measuring-explanations strand](../../wiki/syntheses/strand-measuring-explanations.md#recommended-minimal-protocol-for-this-project).
**(A)** marks an assumption of this experiment design that the cited evidence makes plausible but does not
establish. The owner's questions are collected in German in [review-sheet.md](review-sheet.md).

## 1. Purpose

1. **Does a page made by the pipeline teach?** Measure comprehension (transfer, separately retention) of each
   generated page against a plain-text explanation written by the same model from the same input
   ([decision 1](../../wiki/syntheses/owner-decisions.md): learning and liking measured separately).
2. **Is it liked?** Measure perceived beauty, perceived clarity and feeling of learning, and see how far they track
   comprehension ([perceived versus actual learning](../../wiki/concepts/perceived-versus-actual-learning.md)).
3. **What must an automatic plan critic catch?** The owner reviews every plan before rendering
   ([decision 4](../../wiki/syntheses/owner-decisions.md)); every change the owner asks for is a training case for
   the critic.
4. **Can the cheap proxies be trusted?** Simulated readers and LLM judges run alongside the real readers, on the same
   pages and items, so that their validity can be checked
   ([simulated readers and LLM judges](../../wiki/concepts/simulated-readers-and-llm-judges.md)).
5. **What does a run cost?** Time, tokens and failures per pipeline step, logged for every run.

Not the purpose: comparing interactive with static pages (open question 2.1). The baseline is plain text, not a
static version of the same page. Section 5.7 describes an optional add-on that would address it.

## 2. The four texts and why each content type

All inputs are English Wikipedia excerpts (CC BY-SA 4.0), saved as `input.md` in each folder. The four content
types were chosen to spread over the [explanation types](../../wiki/concepts/explanation-types-and-strategy-selection.md)
and over the question of whether the text has a model that can be simulated
([explaining without a simulatable model](../../wiki/concepts/explaining-without-a-simulatable-model.md),
open question 2.10).

| Folder | Content type | What it tests in the pipeline | Model behind the text | Scenes | Interactions |
|---|---|---|---|---|---|
| [heat-pump](heat-pump/plan.md) | **Mechanism** (a physical causal process) | The classic case for figures: a loop, a temperature ladder, a formula behind a slider; documented misconceptions exist only for students | simulatable (energy balance, ideal COP formula) | 12 | prediction (COP), two-slider input-output figure |
| [german-federal-legislation](german-federal-legislation/plan.md) | **Procedure in an institution** (rules, actors, thresholds) | Swimlanes and rule systems without physics; an input that differs from the primary source (Basic Law), which tests fact binding ([decision 3](../../wiki/syntheses/owner-decisions.md)) | a small rule system (votes, thresholds) | 9 | prediction gate plus a 16-state vote sandbox |
| [opportunity-cost](opportunity-cost/plan.md) | **Abstract concept** | Finding a representation for something with no mechanism (the fork); documented misconceptions (Ferraro and Taylor 2005) | arithmetic only; no simulation | 8 | prediction (the economists' question), waterfall with two sliders |
| [kanban-wip-limits](kanban-wip-limits/plan.md) | **Professional method** (a practice with a rationale) | Connecting two sources that the input places side by side but never links (Kanban and Little's law); judgement ("what do you do when the limit stops you?") | Little's law plus a toy flow model | 10 | prediction (two boards), WIP-limit slider |

The plans are summarised in German, with the owner's questions, in [review-sheet.md](review-sheet.md).

## 3. Protocol per text

| Step | What happens | Output (in the text's folder) | Done when |
|---|---|---|---|
| 0. Plan | Pipeline steps 1-4: analysis, strategy, storyboard, claims ledger, medium, comprehension items | `plan.md` | done 2026-12-03 |
| 1. Owner review | The owner answers [review-sheet.md](review-sheet.md); the agent applies the answers to the plan | `plan.md` updated; a section "Owner review" listing each change and its reason | every question answered or explicitly deferred |
| 2. Item freeze | Section 3 items linted and screened (5.2); updated with the research block's misconceptions (section 4) | `plan.md` section 3, frozen with a date | lint and no-text screen run; items not changed after this point except after the pilot |
| 3. Render | One self-contained HTML file, no network, built from the plan **with section 3 removed** (A: keeps the page from teaching to the test) | `page-v1.html` | the file opens offline, without console errors |
| 4. Screenshots | Headless Chromium at 1280x900 and 390x844 (the widths of the [exemplar teardowns](../../wiki/syntheses/exemplar-teardowns.md)); full page plus each interactive state (default, after the prediction, at the slider goal); with and without JavaScript; with reduced motion | `shots/v1/` | all states captured |
| 5. Rubric critique | A reviewer agent applies the [quality rubric](../../wiki/processes/quality-rubric.md) (groups A-H) to screenshots, HTML, plan and claims ledger, plus the automatic checks of pipeline step 6 (overflow, contrast, keyboard, number match with the ledger). The reviewer does not see section 3 either. A model from a different family than the generator where available (A) | `critique-v1.md`: findings with location, criterion, fix and the pipeline level the error comes from | all rubric groups covered |
| 6. One revision | The generator fixes the findings, routing each to its level (pipeline step 7). Exactly one revision, so the four pages went through the same loop (A); render blockers may be fixed beyond that and are logged | `page-v2.html`, `shots/v2/`, revision log | v2 passes the render checks |
| 7. Baseline | The same model writes a plain-text explanation of the same input, for the same reader, at about the word count of the page's prose, with no plan, figures or interaction, set in the same page CSS (A: the comparison then isolates plan, figures and interaction, not typography) | `baseline.html` | word count within ±20 % of the page's prose (A) |
| 8. Measurement | Machine round, pilot, crowd round (section 5) | `results/` | report written (5.8) |

Steps 1-7 run for all four texts before any reader sees a page, so the pilot covers all four.

## 4. Research block on learning success (scheduled)

The owner asked for research on learning success to be planned in wherever it is needed ("falls wir über
Lernerfolg recherchieren müssen, dann plane da Recherche ein"). Every plan's first owner question (R1) proposes
such a block; they are merged here into one block that runs **in parallel with steps 1-7**. RB1 must be finished
**before the item freeze (step 2)**, because it decides which distractors stand for real misconceptions.

- **RB1 Misconceptions per topic** (feeds distractors and the plans' section 1.5):
  - Heat pump: ingest Smith et al. 2015 (arXiv 1508.04104), Cochran and Heron 2006 (via Bucher, arXiv
    physics/0611222), Yeo and Zadnik 2001 (snippet only so far) and the Carbon Brief factcheck; look for a
    thermodynamics concept inventory with lay-adult items; check whether Bucher's claim that pipeline diagrams hide
    the second law was ever tested.
  - Opportunity cost: ingest Ferraro and Taylor 2005, Frank 2005, O'Donnell 2009, Shanahan et al., Potter and
    Sanders 2012, Frederick et al. 2009 and Arkes and Blumer 1985; fetch the full texts still missing; look for
    opportunity-cost test items and for studies comparing ways of teaching it; write a concept page on documented
    misconceptions.
  - Kanban: ingest Booth Sweeney and Sterman 2000, Cronin, Gonzalez and Sterman 2009 and the 2017 follow-up; write the
    missing concept page "stock-flow failure"; look for evidence that practitioners hold M2 and M4 (Vacanti);
    check Sjøberg et al. 2012 against the published paper.
  - Legislation: no search was done yet. Search for documented misconceptions about second chambers and federal
    legislation among non-specialist adults; record it if nothing is found. Also write the missing `raw/` notes for
    the sources the plan used beyond the input (Basic Law translation, bundesrat.de vote distribution, English
    Wikipedia outside the input section, German Wikipedia "Vermittlungsausschuss").
- **RB2 Prompts and interaction** ([exemplar teardowns, section 7](../../wiki/syntheses/exemplar-teardowns.md#7-research-to-plan-learning-success),
  items 1-4): read Kim, Reinecke and Hullman 2017 in full; search predict-observe-explain studies with simulations;
  search tests of explorables or visual essays against static or text controls; search studies of teaching flow or
  queueing with simulations or games against text (kanban R1 d). RB2 informs whether to run the add-on in 5.7.
- **RB3 Measurement gaps** left by the strand: a validated reader scale for explanation clarity; the UES-SF item
  wordings; Treagust 1988 in full; minimum reading-time thresholds for exclusion; the size of Prolific's
  German-speaking pool (needed only if German pages are tested, open question 1.8).

Outputs follow the wiki schema: `raw/` notes, concept pages, updates to the plans' misconception tables (status
column) and to the items before the freeze.

## 5. Measuring comprehension

### 5.1 Items

Each plan's section 3 holds the items, written from the plan before rendering and revised on 2026-12-03 to the
strand's recommendations ([comprehension test design](../../wiki/concepts/comprehension-test-design.md)):

- **4 transfer items** (primary score, 0-4): one *predict*, one *troubleshoot* or *why*, one *apply to a new case*,
  and one **two-tier** item (answer plus reason, scored only as a pair). Three options each; distractors are the
  plan's misconceptions; wording paraphrased, never copied from the page; numbers and cases differ from the page's
  (Mayer; FCI; Treagust; Haladyna; Rodriguez). The item mix is (A).
- **2 retention items** (secondary score, 0-2): what the page said, reported separately. Low transfer with high
  retention means the content arrived but the model was not built.
- **1 open "why" answer** (diagnostic, not scored): one or two sentences, paste disabled, coded for misconceptions.
- **Reserves**: items from the first version, swapped in when an item fails the pilot.
- **Order** (A): transfer items one per screen with no going back, the two-tier item last among them (its reason tier
  states rules other items need), then retention, then the open answer. Options shuffled per reader.

What changed in each plan is listed in section 10 and in the revision note at the top of each section 3.

### 5.2 Round 0: machine preparation (before any reader)

1. **Lint** every item against the Haladyna rules with an LLM critic: one point per item, paraphrased, no cues,
   plausible distractors, balanced option lengths
   ([note](../../raw/measuring-explanations/haladyna-2002-mc-item-writing-guidelines.md)). Automating it is (A).
2. **No-text screen.** Answer every item without the page
   ([Powers and Katz](../../raw/measuring-explanations/powers-1993-and-katz-1990-passage-independence.md);
   [Kaushik and Lipton](../../raw/measuring-explanations/kaushik-lipton-2018-how-much-reading.md)). Adaptation for
   these four well-documented topics (A): a frontier model will answer nearly every item from world knowledge, so
   its no-text score cannot be the rewrite rule. Run it anyway and log it, and run a weaker model role-playing a
   novice at several proficiency levels, since weaker models simulated students better
   ([Acquaye et al.](../../raw/measuring-explanations/acquaye-2026-llm-student-simulations-item-difficulty.md)).
   Rewrite items for **cue leaks** (an option, a word echo or another item gives the answer away). Leave world
   knowledge to the human no-text group (5.4), which is the real baseline. Each plan marks its items' expected
   no-text risk.
3. **Leave-one-out check**: no stem or option gives away another item's answer (done by hand at writing; recheck
   after any change).

### 5.3 Round 1: pilot, 5 readers

- 5 readers read all four generated pages (two sessions of about one hour each, or asynchronously), answer the items
  and comment, either thinking aloud or with the Evans categories (*I learned something*, *I love this*, *I have a
  question*, *I'm confused*) tied to a location ([Nielsen](../../raw/measuring-explanations/nielsen-2000-five-users.md);
  [learner feedback loops](../../wiki/concepts/learner-feedback-loops.md);
  [cheap reader studies](../../wiki/concepts/cheap-reader-studies.md)). Each reader also reads one baseline, to check
  that the baseline is a fair text.
- Readers: adults outside the four fields, as close to the plans' readers as the owner can recruit (owner question
  G9). At least 3 per audience if audiences differ.
- Fix the page where 2 or more readers are confused at the same place. Fix or swap items that all 5 get right or that
  readers read differently from the key. The thresholds are (A).
- Measure the session length. If two texts with ratings and items take far more than an hour, use the fallback design
  in 5.4.
- Report a list of problems, not scores: pilot effect sizes are unreliable
  ([Brysbaert](../../raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md)).

### 5.4 Round 2: crowd test

- **Platform:** Prolific, filtered to fluent English speakers, because the pages are in English (languages are still
  open, question 1.8) ([Peer et al.](../../raw/measuring-explanations/peer-2022-online-platform-data-quality.md)).
  Desktop or laptop only in this round (A), so that layout does not vary by device; phones are covered by the
  screenshots and the rubric. A screener question on field of study or work excludes people trained in the text's
  field (A).
- **Design: within-subject.** Each reader reads **two** texts, one as the generated page (v2) and one as the
  baseline. 4 texts give 6 pairs; with 2 condition assignments and 2 orders that makes 24 sequences, a Latin-square
  style counterbalance of the kind used in
  [Deslauriers et al.'s crossover](../../raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md).
  5 readers per sequence gives 120 readers, so each text is read 30 times as page and 30 times as baseline.
- **Sequence per text:** read (time logged) -> liking ratings with the page still visible (section 6) -> page
  removed -> 4 transfer items -> 2 retention items -> open "why" answer.
- **No pretest on the same items.** A pretest would raise later scores on those very items (prequestion effect,
  g = 0.54 for the questions asked before; [St. Hilaire et al.](../../raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md)).
  Instead a separate **no-text group of about 20 readers** answers all four item sets without reading (A on the
  size). Its answers are the guessing and prior-knowledge baseline per item, and its distractor choices show which
  misconceptions untaught readers bring (section 9).
- **Timing (A).** The plans aim at 10-15 minutes of reading per page. With ratings (about 2 minutes), items (about
  5-8 minutes, [comprehension test design](../../wiki/concepts/comprehension-test-design.md)) and the open answer, one
  text takes about 20-25 minutes, so a two-text session takes about 45-55 minutes with instructions and checks. That
  is longer than the strand's assumed 25-30 minutes, which did not have the page lengths. **Fallback (owner question
  G4):** between-subject, one text per reader, about 25 minutes. It needs 240 readers for 30 per text and
  condition; the pooled comparison is then 120 against 120 readers, above the 2 x 100 that Brysbaert gives for
  d = 0.4 between groups. Both designs use about the same number of reader-minutes. The within-subject design has
  more power per reader; the between-subject design avoids fatigue and carry-over.
- **Quality checks, fixed in advance:** one instructed-response attention item and one instructions-understood check
  (Peer et al.); an explicit request not to use AI, and paste disabled in the open answer
  ([Veselovsky et al.](../../raw/measuring-explanations/veselovsky-2023-llm-use-in-crowd-work.md)); exclusion below a
  minimum reading time of 40 % of the page's median (A).
- **Sample size:** at least **30 valid readers per text per condition**: 120 readers (within-subject) plus 20
  no-text readers, recruited with about 25 % more for exclusions (A), so about 175 recruits. That gives roughly
  ±7-9 points precision on a page's percent correct, meets VisAWI's floor of 20 raters per page, and gives 120 paired
  observations for the pooled generated-vs-baseline comparison, above the 52 Brysbaert gives for d = 0.4 within
  subjects ([learning gain and study design](../../wiki/concepts/learning-gain-and-study-design.md)). Comparisons per
  text (30 against 30) are reported descriptively only. Prolific's current fees were not checked.

### 5.5 Round 3 (optional): delayed retest

Retest the transfer items after 3-5 days, the interval Learn Your Way reported for its retention check
([note](../../raw/llm-generated-explanations/learn-your-way-google.md)). Report attrition. Repeating the same items
is acceptable here because the first test is part of the treatment being measured (A).

### 5.6 Analysis

- Item level: correct/incorrect per reader and item. A mixed logistic model with condition (page vs baseline) and
  text as fixed effects and reader and item as random effects, because texts and items vary as much as readers
  ([Judd et al.](../../raw/measuring-explanations/judd-2012-stimuli-as-random-factor.md), snippet level). Report
  Cohen's d with the descriptives, not normalized gain alone
  ([Nissen et al.](../../raw/measuring-explanations/nissen-2018-normalized-gain-vs-cohens-d.md)).
- Two-tier items: report the pair score and the share of right answers given for a wrong reason.
- Per item: difficulty, item-rest correlation, no-text baseline. Per item set: reliability.

### 5.7 Optional add-on: the prediction gate, or interactive vs static

The legislation plan asks whether its page should also be the own test of
[exemplar teardowns, section 7 item 5](../../wiki/syntheses/exemplar-teardowns.md#7-research-to-plan-learning-success)
(the same page with and without a prediction prompt). Every page has a no-JavaScript fallback, so a static variant
exists at no extra rendering cost. Either comparison is between-subject on one text, and for d = 0.4 Brysbaert's
figure is about 2 x 100 readers. With 30 + 30 the result is descriptive only. Recommendation (A): leave it out of
round 2 and decide after RB2 (owner question G6).

### 5.8 What the report contains per round

N recruited and excluded per rule; median reading time per page; transfer and retention per text and condition
(mean, SD, 95 % CI); no-text baseline per item; item statistics and reliabilities; liking scores (section 6); the gap
between feeling of learning and transfer (both standardized); the pooled within-subject d from the mixed model;
misconceptions coded from the open answers and mapped to each plan's list; the simulated-reader and judge comparisons
(section 7). All items, pages, exclusion rules and analysis scripts are archived with the results.

## 6. Measuring liking

Kept short, collected **before** the items while the page is still visible (following Deslauriers and BeauVis), and
never added to the comprehension score
([measuring liking and aesthetics](../../wiki/concepts/measuring-liking-and-aesthetics.md),
[cognitive load ratings](../../wiki/concepts/cognitive-load-ratings.md)):

| Score | Instrument | Items | Note |
|---|---|---|---|
| Beauty | VisAWI-S, official English wording, "site" reworded to "page" | 4, 7-point | validated on web sites; that it fits explanation pages is (A) ([note](../../raw/measuring-explanations/moshagen-thielsch-visawi.md)) |
| Perceived clarity | Extraneous-load items of Leppink et al., reverse-scored, reworded to "this explanation" | 3, 0-10 | used as a clarity scale (A); Klepsch et al. for German readers ([Leppink](../../raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md), [Klepsch](../../raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md)) |
| Feeling of learning | "I feel like I learned a great deal from this explanation" | 1, 5-point | adapted from [Deslauriers et al.](../../raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md); gives the felt-vs-measured gap |
| Optional | Paas mental effort | 1, 9-point | helps read low scores |

BeauVis is kept for later comparisons of single figures. The same ratings are collected for the baseline texts.

## 7. Simulated readers and LLM judges alongside the real ones

Every machine run is done and logged **before** any human data is looked at, so it is a real prediction (A). None of
them is a score ([strand, section 5](../../wiki/syntheses/strand-measuring-explanations.md#5-llm-roles-in-the-protocol)).

| ID | What runs | Compared with | Tells us |
|---|---|---|---|
| S1 | No-text screen: a frontier model and a weaker novice-role model answer all items without any text | human no-text group, per item | whether a model's no-text answers predict human guessability |
| S2 | Simulated classrooms: a weaker model role-plays readers at several proficiency levels, reads the page (text plus figure descriptions, or screenshots for a vision model) or the baseline, and answers the items | human item difficulty per condition; the human page-vs-baseline difference | whether simulation can rank items and predict which version teaches more ([Acquaye et al.](../../raw/measuring-explanations/acquaye-2026-llm-student-simulations-item-difficulty.md); [Srivatsa et al.](../../raw/measuring-explanations/srivatsa-2025-llms-simulate-student-abilities.md)) |
| S3 | Confusion hunt: a model reads each page as a naive reader and marks where it got lost, with the Evans categories, before the pilot | pilot readers' confusions; misconceptions in the crowd's open answers | whether simulated readers find the confusions real readers find (open question 2.2) |
| S4 | Misconception prediction: the plan's misconception list (section 1.5 of each plan) | the no-text group's distractor choices; coded open answers of both groups | whether a model predicts real misconceptions (open question 2.3) |
| S5 | Judges: the rubric critique of step 5 scored per page; a pairwise judge (page vs baseline of the same text, both orders, different model family, length noted; [Zheng et al.](../../raw/measuring-explanations/zheng-2023-llm-as-a-judge.md)) on teaching quality and on beauty | human transfer, clarity and VisAWI-S per page | whether a judge can stand in for the human scores (open question 2.4) |

With four texts, page-level correlations rest on 4-8 points and are descriptive. Item-level comparisons (S1, S2) have
24 items per condition. The data are kept so that later experiments can pool them.

## 8. What we log per run

Each step of section 3 writes one entry to `runs.jsonl` in the text's folder (A: format). Fields:

- **Identity:** text slug, step, version (v1, v2, baseline), date and time, who ran it (agent or owner).
- **Inputs:** input revision ID and file hash; plan hash; owner answers applied (question IDs).
- **Model:** generator, reviewer and judge model IDs and versions; temperature and other settings; full prompts
  stored next to the log; token counts in and out; wall time; cost where known.
- **Outputs:** file paths and hashes (page, screenshots, critique, revision log, baseline); page size in KB;
  console errors; automatic check results (overflow, contrast, keyboard, reduced motion, no-JS); number of rubric
  findings by group and pipeline level; fixes made in the revision.
- **Owner review:** each change with its category (wrong finding, wrong reader, factual error, pattern choice, length,
  wording, other), as training data for the plan critic.
- **Items:** item set version and freeze date; lint findings; S1 answers; changes after the pilot.
- **Machine readers:** S1-S5 outputs with model IDs.
- **Human data** (in `results/`, anonymised): per reader the sequence, device, reading time per text, interaction
  events (prediction choice, slider goal reached; logged by a small hook added at test time, not part of the
  generated page, A), ratings, item answers, open answers, exclusion flags.

## 9. What each result tells us

Mapped to [open questions](../../wiki/syntheses/open-questions.md) (numbers refer to its sections).

| Result | What it tells us | Open question |
|---|---|---|
| Pooled transfer d, page vs baseline | Whether the pipeline teaches more than the same model's plain text, and by how much, in self-paced reading | 2.7; decision 1 |
| The same per text | Which content types the pipeline handles; whether texts without a simulatable model (opportunity cost, legislation) gain less | 2.10; 2.9 (did the representation work?) |
| Transfer vs retention | Whether readers built the model or only took in the content | (comprehension test design) |
| VisAWI-S and feeling of learning against transfer | Whether polish and felt learning track learning; the size of the felt-vs-measured gap per page | 2.8; contradiction "ease vs effort" (section 3) |
| No-text group's distractor choices, coded open answers | Which of the plan's predicted misconceptions are real, and which were missed | 2.3 |
| S3 against the pilot | Whether simulated readers find real confusions | 2.2 |
| S5 against human scores | Whether a rubric critic or pairwise judge can replace or pre-screen readers | 2.4; decision 4 (automatic critic) |
| S1 and S2 against human item data | Whether items can be screened and ranked by machine before piloting | strand gap "simulated readers" |
| Owner-review change log | What the automatic plan critic must catch | decision 4; 2.5 in part (planning without ablation) |
| Interaction logs (prediction answered, slider goal reached) against item scores | A first, correlational hint on whether the prompts are used and go with understanding | 2.15; 1.6 |
| Optional add-on (5.7) | Prediction gate vs none, or interactive vs its static fallback | 2.15; 2.1 |
| Phone screenshots and rubric findings at 390 px | How the bespoke figures degrade | 2.13 |
| Log of tokens, time, failures | What a run costs; where the first render fails | 2.11 in part; pipeline "latency and cost unmeasured" |
| Readers needed and used | A real-reader budget for later experiments | 1.5 |

What this experiment cannot separate: the baseline has no plan, no figures and no interaction, so a difference cannot
be attributed to any one of them (open question 2.5 needs an ablation).

## 10. Changes made to the plans on 2026-12-03

All four plans: section 3 rewritten to the item format of 5.1 (revision note at its top); a status line at the top of
each plan points here; the rubric self-check row for outcome (H1-H3) now names the new items; liking moved before the
items and replaced by the instruments of section 6; "ideally after a delay" replaced by immediate testing plus the
optional retest of 5.5.

| Plan | Item-level changes |
|---|---|
| heat-pump | Q2 dropped from the scored set because it repeated the scene-10 self-explanation prompt; new troubleshooting item T2 (expansion valve). Q3 -> T1 (predict), Q5 -> T3 (apply), Q4 -> T4 (two-tier, with the "half right" public claim as a distractor). Q1 and Q6 to the reserve. Ledger C20 marked as unused. |
| german-federal-legislation | Four two-part items split to one point each; the "outcome plus reason" scoring turned into the explicit two-tier item T4 (from Q5). Q1a -> T1, Q2 -> T2 (four options cut to three), Q4 -> T3. Q3a (majority of all members) -> retention R1. Q1b and Q3b to the reserve, with Q1b's note that it does not separate M2. References to "Q1-Q5" in section 7 updated. |
| opportunity-cost | Q1 (resale value) -> two-tier T4, whose reason tier catches the right number for the wrong reason (M2). New predict item T1 (a price change in the alternative). Q3 -> T2, Q4 -> T3 (worded "in money alone"). Q2 (ambiguous key), Q5 and Q6 to the reserve. Owner question R1 (d), the pre/post measure, answered: no pretest on the same items. References to Q5 in section 1 updated. |
| kanban-wip-limits | Q2 dropped from the scored set because it repeated the scene-10 recall prompt; new predict item T2 (a shrinking pile). Q3's partly right options removed -> two-tier T4. Q5 cut to one question -> T3. Q1 -> T1. Q4 (M4) to the reserve, so M4 is not scored unless swapped in. Reference in section 7 updated. |

## 11. Before anything runs

The owner answers [review-sheet.md](review-sheet.md). Questions that concern the whole experiment (reader,
language, fonts, design of round 2, the add-on, budget, pilot recruiting) are in its section 0.
