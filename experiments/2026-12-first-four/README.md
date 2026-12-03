# Experiment 2026-12: the first four explanations

## Status (2026-12-03)

**Done.**

- Owner review of all four plans ([review sheet](review-sheet.md#entscheidungen-des-owners-2026-12-03); summary in
  [owner decisions](../../wiki/syntheses/owner-decisions.md#first-experiment-plan-review-2026-12-03)): English pages,
  Literata embedded, pilot first with the crowd round decided afterwards, prediction prompts only on opportunity cost
  and Kanban (G11). Each plan carries an owner-review change log.
- Later the same day (owner decision): heat pump **keeps** the two self-explanation prompts added in scenes 10 and 11
  (E4 fix, [critique](heat-pump/critique.md)); it still has no prediction prompt. The G11 variation is therefore: two
  pages with prediction prompts, heat pump with self-explanation prompts only, legislation without reader prompts.
  Heat-pump plan, items (T1, T2, T4 now prompt-near), pilot guide and owner decisions updated.
- Research blocks RB1-RB3 (section 4). Their item proposals are applied in the frozen item sets.
- Item freeze: each folder's `items.md` (frozen 2026-12-03), kept out of the plan so that renderer and reviewer do
  not see it.
- Render, rubric critique and one revision for all four pages: `page.html` holds the revised page (v2), revised in
  place; the first render was not kept as a file. Critique and revision log in each folder's `critique.md`. The
  shared page system is in [shared/](shared/README.md).
- Machine round (S1 no-text screen and S2 simulated readers, section 7) in each folder's `results/machine-round.md`.
- Pilot package: one `questionnaire.html` per folder and the owner's [pilot guide](pilot-guide.md) (German).
- No-text control group added to the pilot (owner decision, after the blind round in each folder's
  `results/blind-round.md`): 1-2 people outside the five readers answer `questionnaire-notext.html` (same items, no
  page, optional 1-5 confidence per answer, JSON `"mode": "notext"`); [pilot guide](pilot-guide.md), section 10.

**Machine round, one line per text** (all simulated by one frontier model, not blind because the item files show
keys; S1 scored 6/6 everywhere, so no page effect can be read; the weaker-model novice run is still open):

- **Heat pump:** simulated readers (careful / hurried / M1 holder) scored transfer 4/3/3, retention 2/2/2; the
  skimmer kept the slogan "moved, not made" and lost "+ work" (T3 B), the M1 holder still treated the compressor as
  the heat source (T2 B); T3 looks guessable (reserve Q1 is its swap).
- **Legislation:** 4/3/4 and 2/2/2; the only text where a role-played novice failed the no-text screen (transfer 1/4,
  retention 1/2); the skimmer applied "abstaining counts like voting no" to an objection vote (the predicted MOTION
  error, T3 C), and M2 cannot be seen on the objection side because there it gives the right answer.
- **Opportunity cost:** 4/3/2 and 2/2/1; savings as an implicit cost sit in one sentence and in no figure, which cost
  the skimmer and the M4 holder T3 (B); the M4 holder also chose M2 on T4 and R1.
- **Kanban:** 4/3/2 and 2/2/2; the skimmer read the full Build column as the bottleneck (T3 A), the M1 holder kept
  "pace sets time" (T2 A) and "stay productive" (T4 A + b).

These are watch points for the pilot, not page changes: the pages are fixed until pilot readers confirm a problem
(5.3).

**RB2 conclusion (prompts and interaction).** The evidence for prediction prompts is narrower than the wiki had
cited it: Kim, Reinecke and Hullman 2017 found a small recall benefit only when the guess was drawn against the data,
and the closest replication found none. Predicting before a mechanism is revealed does help understanding, through
surprise at a wrong guess, but no adult reading-page effect size exists. Interaction without a question did not raise
comprehension in any comparison found. For this experiment that means: a prompt effect, if any, is small and
concentrated on items near the prompt; the G11 variation (prediction prompts on two texts; self-explanation prompts but no prediction on heat pump; no reader
prompts on legislation) cannot measure it, because prompt and text are confounded and d = 0.2-0.3 between groups needs 176-394 readers per group; liking and
perceived clarity are more likely to move than transfer. Applied: items tagged prompt-near or prompt-far (5.1, 5.6),
two items moved off the pages' numbers, the Kanban reveal draws the reader's pick, reading time reported with scores,
add-on 5.7 kept out (5.7) ([strand, RB2](../../wiki/syntheses/strand-measuring-explanations.md#research-block-rb2-2026-12-03-prompts-and-interaction);
[prompt-item overlap](../../wiki/concepts/prompt-item-overlap.md)).

**Not done yet.** Baselines (step 7, `baseline.html`) are not written, so the pilot runs on the four pages only;
screenshots of v2 are not stored in the repository (step 4, `shots/`); `runs.jsonl` (section 8) has not been
started; Haladyna lint, the weaker-model novice screen (S1, S2) and S3-S5 have not run; no human has seen a page.

**Next:** run S3 (confusion hunt) before the pilot, so that it is a real prediction; then the pilot (5.3, [pilot
guide](pilot-guide.md)); then the owner decides on round 2.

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
| [heat-pump](heat-pump/plan.md) | **Mechanism** (a physical causal process) | The classic case for figures: a loop, a temperature ladder, a formula behind a slider; documented misconceptions exist only for students | simulatable (energy balance, ideal COP formula) | 12 | no prediction prompt; two self-explanation prompts (scenes 10, 11); two-slider input-output figure |
| [german-federal-legislation](german-federal-legislation/plan.md) | **Procedure in an institution** (rules, actors, thresholds) | Swimlanes and rule systems without physics; an input that differs from the primary source (Basic Law), which tests fact binding ([decision 3](../../wiki/syntheses/owner-decisions.md)) | a small rule system (votes, thresholds) | 9 | 16-state vote sandbox |
| [opportunity-cost](opportunity-cost/plan.md) | **Abstract concept** | Finding a representation for something with no mechanism (the fork); documented misconceptions (Ferraro and Taylor 2005) | arithmetic only; no simulation | 8 | prediction (the economists' question), waterfall with two sliders |
| [kanban-wip-limits](kanban-wip-limits/plan.md) | **Professional method** (a practice with a rationale) | Connecting two sources that the input places side by side but never links (Kanban and Little's law); judgement ("what do you do when the limit stops you?") | Little's law plus a toy flow model | 10 | prediction (two boards), WIP-limit slider |

The plans are summarised in German, with the owner's questions, in [review-sheet.md](review-sheet.md).

## 3. Protocol per text

| Step | What happens | Output (in the text's folder) | Done when |
|---|---|---|---|
| 0. Plan | Pipeline steps 1-4: analysis, strategy, storyboard, claims ledger, medium, comprehension items | `plan.md` | done 2026-12-03 |
| 1. Owner review | The owner answers [review-sheet.md](review-sheet.md); the agent applies the answers to the plan | `plan.md` updated; a section "Owner review" listing each change and its reason | every question answered or explicitly deferred |
| 2. Item freeze | Section 3 items linted and screened (5.2); updated with the research block's misconceptions (section 4) | `plan.md` section 3, frozen with a date | lint and no-text screen run; items not changed after this point except after the pilot |
| 3. Render | One self-contained HTML file, no network, built from the plan without the items (they live in `items.md`; A: keeps the page from teaching to the test) | `page-v1.html` (done as `page.html`, revised in place in step 6) | the file opens offline, without console errors |
| 4. Screenshots | Headless Chromium at 1280x900 and 390x844 (the widths of the [exemplar teardowns](../../wiki/syntheses/exemplar-teardowns.md)); full page plus each interactive state (default, after the prediction, at the slider goal); with and without JavaScript; with reduced motion | `shots/v1/` | all states captured |
| 5. Rubric critique | A reviewer agent applies the [quality rubric](../../wiki/processes/quality-rubric.md) (groups A-H) to screenshots, HTML, plan and claims ledger, plus the automatic checks of pipeline step 6 (overflow, contrast, keyboard, number match with the ledger). The reviewer does not see section 3 either. A model from a different family than the generator where available (A) | `critique-v1.md` (done as `critique.md`, which also holds the revision log): findings with location, criterion, fix and the pipeline level the error comes from | all rubric groups covered |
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

**Done 2026-12-03.** RB1 fed each plan's section 1.5 and the distractors in `items.md` (evidence status per option).
RB2: see the status section and the strand's
[RB2 section](../../wiki/syntheses/strand-measuring-explanations.md#research-block-rb2-2026-12-03-prompts-and-interaction).
RB3 ([strand, RB3](../../wiki/syntheses/strand-measuring-explanations.md#research-block-rb3-2026-12-03-measurement-gaps)):
no validated reader scale for the clarity of a written explanation exists, so the Leppink items stay (section 6);
UES-SF items recorded but not used; Treagust's step 7 added to the pilot (5.1); reading-time rule replaced (5.4). The
Prolific German pool was skipped, since the pages are English.

## 5. Measuring comprehension

### 5.1 Items

Each folder's `items.md` holds the items (frozen 2026-12-03; formerly plan section 3), written from the plan before
rendering and revised on 2026-12-03 to the strand's recommendations
([comprehension test design](../../wiki/concepts/comprehension-test-design.md)) and to RB1-RB3:

- **4 transfer items** (primary score, 0-4): one *predict*, one *troubleshoot* or *why*, one *apply to a new case*,
  and one **two-tier** item (answer plus reason, scored only as a pair). Three options each; distractors are the
  plan's misconceptions; wording paraphrased, never copied from the page; numbers and cases differ from the page's
  (Mayer; FCI; Treagust; Haladyna; Rodriguez). The item mix is (A).
- **2 retention items** (secondary score, 0-2): what the page said, reported separately. Low transfer with high
  retention means the content arrived but the model was not built.
- **1 open "why" answer** (diagnostic, not scored): one or two sentences, paste disabled, coded for misconceptions.
- **Reserves**: items from the first version, swapped in when an item fails the pilot.
- **Order** (A): transfer items one per screen with no going back, the two-tier item last among them (its reason tier
  states rules other items need), then retention, then the open answer. Options shuffled per reader. Where the reason
  options would cue the first tier, the second tier gets its own screen (opportunity cost, Kanban; all four in the
  pilot, see below).
- **Two-tier item, pilot only (RB3, Treagust's step 7):** the first tier is followed by a free-text "because ..."
  before the reason options appear. A reason given by two or more of the five pilot readers and missing from the list
  replaces the least chosen reason option before any crowd round
  ([two-tier and multi-tier items](../../wiki/concepts/two-tier-and-multi-tier-items.md)).
- **Two-tier item, crowd round only (RB3):** one 5-point confidence rating after T4, so that wrong pairs split into
  confident (a held misconception) and unconfident (a guess).
- **Prompt proximity (RB2):** every item is tagged prompt-near or prompt-far (and slider- or sandbox-near where an
  interactive figure computes what it asks). On legislation all items are prompt-far, since that page has no prompts (G11).
  On heat pump, T1, T2 and T4 are prompt-near and T3, R1, R2 prompt-far, since the page keeps two self-explanation
  prompts (scenes 10, 11; owner decision 2026-12-03, `heat-pump/items.md` section 0). ~~Was: all prompt-far on both pages.~~
- **Specification grid (RB3):** each `items.md` maps item -> proposition -> scene -> misconception per option.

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

- **How:** the owner's [pilot guide](pilot-guide.md) (German) and one `questionnaire.html` per folder. The
  questionnaire is self-contained (no network), records reading time with a start and a finish button, takes the
  ratings of section 6 with the page open, then the items with the page closed and no going back, then the open
  answer, the prediction pick (opportunity cost, Kanban), use of the interactive figures, and Evans marks per page
  section; it ends with the answers as JSON (copy or download), collected in `results/pilot/`. Text order is
  counterbalanced over the 5 readers (a Williams square for four readers plus one further order; table in the guide).
- 5 readers read all four generated pages (two sessions of about one hour each, or asynchronously), answer the items
  and comment, either thinking aloud or with the Evans categories (*I learned something*, *I love this*, *I have a
  question*, *I'm confused*) tied to a location ([Nielsen](../../raw/measuring-explanations/nielsen-2000-five-users.md);
  [learner feedback loops](../../wiki/concepts/learner-feedback-loops.md);
  [cheap reader studies](../../wiki/concepts/cheap-reader-studies.md)). Each reader also reads one baseline, to check
  that the baseline is a fair text; the baselines are not written yet, so this check follows as a short second pass
  with the same readers.
- **Behavioural clarity (RB3):** the count of *I'm confused* marks per page section is reported next to the clarity
  rating, because perceived clarity tracks liking more than learning (Titsworth et al. 2015, abstract;
  [perceived clarity scales](../../wiki/concepts/perceived-clarity-scales.md)). S3 marks the same categories, so the
  two can be compared per section.
- Readers: adults outside the four fields, as close to the plans' readers as the owner can recruit (owner question
  G9). At least 3 per audience if audiences differ.
- Fix the page where 2 or more readers are confused at the same place. Fix or swap items that all 5 get right or that
  readers read differently from the key (each item screen has an optional "unclear?" field); apply the distractor and
  swap rules in each `items.md`. The thresholds are (A).
- Reading times are described, not used to exclude anyone.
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
  (Peer et al.); no instructional-manipulation-check paragraph as an exclusion rule, since in Leiner's study 3 it
  flagged 41 % of careful respondents
  ([note](../../raw/measuring-explanations/leiner-2019-too-fast-too-straight-too-weird.md)); an explicit request not to
  use AI, and paste disabled in the open answer
  ([Veselovsky et al.](../../raw/measuring-explanations/veselovsky-2023-llm-use-in-crowd-work.md)).
- **Reading-time exclusion (changed after RB3; [reading-time exclusion](../../wiki/concepts/reading-time-exclusion.md)):**
  no validated cut-off for reading studies exists, and the former rule (40 % of the page's median) was more lenient
  than every threshold found. Now: exclude a reading under **50 % of the median for the same text and condition**
  (Leiner's speed index 2.0), medians computed on all recruited readers before exclusions; also exclude a reading
  faster than **650 words of prose per minute** (scanning rate, Brysbaert 2019). Report the main comparison also with
  the 40 % rule and with no time exclusion. No upper cut-off for slow readers, and no time rule on the answering
  phase. Prose word counts of the v2 pages, counted on paragraphs and list items outside figures, details boxes and
  the claims ledger: heat pump about 1,660, legislation about 1,420, opportunity cost about 1,710, Kanban about 1,740
  (650 wpm floor: about 2.2-2.7 minutes); recount the final pages and baselines before round 2 (A on the counting
  rule).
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
- Two-tier items: report the pair score and the share of right answers given for a wrong reason; in the crowd round
  split wrong pairs by the confidence rating.
- **Prompt proximity (RB2):** report the page-minus-baseline difference separately for prompt-near and prompt-far
  items. On the two prompted pages, analyse prompt-near items by whether the logged prediction was right or wrong, and
  whether a wrong guess predicts the matching distractor (mappings in `items.md`; correlational, A). Do not report
  differences between the prompted and unprompted texts as a prompt effect: prompt and text are confounded. The
  comparison is prediction (opportunity cost, Kanban) vs self-explanation (heat pump) vs none (legislation), each on a different text.
- Report reading time per text and condition next to every score, since longer time is a competing explanation for a
  page's advantage (Edgcomb and Vahid 2014).
- Per item: difficulty, item-rest correlation, no-text baseline. Per item set: reliability.

### 5.7 Optional add-on: the prediction gate, or interactive vs static

The legislation plan asks whether its page should also be the own test of
[exemplar teardowns, section 7 item 5](../../wiki/syntheses/exemplar-teardowns.md#7-research-to-plan-learning-success)
(the same page with and without a prediction prompt). Every page has a no-JavaScript fallback, so a static variant
exists at no extra rendering cost. Either comparison is between-subject on one text, and for d = 0.4 Brysbaert's
figure is about 2 x 100 readers. With 30 + 30 the result is descriptive only.

**Decision after RB2: left out of round 2** (G6 default, confirmed by RB2). The effect sizes the evidence suggests for
a prompt (d = 0.2-0.3) need about 176-394 readers per arm; interactive vs static fallback is predicted to show no
comprehension difference (Mosca et al. 2021; Hegarty et al. 2003; Méndez and Such 2026) and has the lower priority.
If either runs later: the Kanban page, prompt-near and prompt-far items scored separately, the control given the same
time with the question turned into a statement, and UES-SF focused-attention and reward subscales (6 items) as the
engagement measure (RB3).

### 5.8 What the report contains per round

N recruited and excluded per rule (with the sensitivity analyses of 5.4); median reading time per page and
condition, reported next to the scores; confusion marks per page section (pilot); transfer and retention per text and condition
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
| Perceived clarity | Extraneous-load items of Leppink et al., reverse-scored, reworded to "the explanations on this page" | 3, 0-10, order shuffled | used as a clarity scale (A); RB3 found no validated clarity scale for a written explanation, and the validated teaching-clarity items say what these say ([perceived clarity scales](../../wiki/concepts/perceived-clarity-scales.md)); Klepsch et al. for German readers ([Leppink](../../raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md), [Klepsch](../../raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md)) |
| Feeling of learning | "I feel like I learned a great deal from this explanation" | 1, 5-point | adapted from [Deslauriers et al.](../../raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md); gives the felt-vs-measured gap |
| Optional | Paas mental effort | 1, 9-point | helps read low scores |

BeauVis is kept for later comparisons of single figures. The same ratings are collected for the baseline texts.
The pilot questionnaires use the first three rows, not Paas. The end labels of the VisAWI-S and feeling-of-learning
scales ("strongly disagree", "strongly agree") are this experiment's wording (A): the sources state a 7-point and a
5-point agreement scale. Not added after RB3: the UES-SF (only for add-on 5.7) and the optional positively worded
ISQ clarity item. Next to the rating, clarity is also measured by behaviour: confusion marks per section (5.3).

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

Status 2026-12-03: S1 and S2 ran with a frontier model only, and not blind, because the model read `items.md`, which
prints keys and misconception tables next to the options (`results/machine-round.md` in each folder). Further machine
screens use a stripped item sheet: stems and options only, shuffled; the data inside each `questionnaire.html` is such
a sheet. S3-S5 have not run; S3 should run before the pilot.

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

Done: the owner answered [review-sheet.md](review-sheet.md) on 2026-12-03 (section "Entscheidungen des Owners").
Before the pilot: S3 confusion hunt (section 7) and, if time allows, the Haladyna lint and the weaker-model no-text
screen on the stripped item sheet (5.2). Then the pilot with the [pilot guide](pilot-guide.md); after it, the owner
decides whether and how round 2 runs (G4/G7).
