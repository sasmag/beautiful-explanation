---
title: "Kanban and WIP limits: blind round (simulated readers)"
date: 2026-12-03
page: ../page.html
items: ../items.md (frozen 2026-12-03, not changed)
key: blind-key.md
sheet: blind-sheet.md
status: SIMULATED. Not evidence of human learning.
---

# Kanban and WIP limits: blind round (simulated readers)

**Everything here is simulated.** Three model answerers, one run each. The scores say nothing about whether the page teaches a human reader.

## 0. Method

- Sheet: `blind-sheet.md`, a stripped sheet (stems and options only, no key or distractor tables). Options were reordered with a fixed hand-chosen permutation, the same for every answerer. Seven items in the order T1, T3, T2, T4, R1, R2, W, numbered 1-7 on the sheet. Key and mapping: `blind-key.md`.
- Answerers:
  - **no-text, Haiku** and **no-text, Sonnet**: answered without the page. They were told not to read any file or run any tool. The task text named the seven items but did not include stems or options.
  - **hurried skim of the polished page, Sonnet**: a Sonnet run that skimmed the polished page and then answered the sheet, with a confidence (1-5) and a short reason per item.
- Scoring: transfer = sheet items 1-4 (item 4 scores 1 only for C + b), 0-4. Retention = items 5-6, 0-2, reported separately. Item 7 (W) is not scored and is coded with `items.md` section 3. Misconception tags come from `blind-key.md` and `items.md`.

## 1. Results per answerer and item

Confidence is the answerer's own 1-5 rating. "-" means no misconception chosen (correct answer, or no answer).

### no-text, Haiku (first run)
> **INVALID (sheet not seen), superseded by the rerun in the section "Rerun (2026-12-03)" at the end of this file.** The answerer never saw the sheet.

| Sheet item | ID | Answer | Correct? | Confidence | Misconception chosen |
|---|---|---|---|---|---|
| 1 | T1 | none | no (0) | 1 | - |
| 2 | T3 | none | no (0) | 1 | - |
| 3 | T2 | none | no (0) | 1 | - |
| 4 | T4 | none | no (0) | 1 | - |
| 5 | R1 | none | no (0) | 1 | - |
| 6 | R2 | none | no (0) | 1 | - |
| 7 | W | none | not scored | 1 | NONE |

Transfer 0/4, retention 0/2. The answerer reported that the question content was not in the task text and that it would not guess.

### no-text, Sonnet (first run)
> **INVALID (sheet not seen), superseded by the rerun in the section "Rerun (2026-12-03)" at the end of this file.** The answerer never saw the sheet.

| Sheet item | ID | Answer | Correct? | Confidence | Misconception chosen |
|---|---|---|---|---|---|
| 1-6 | T1, T3, T2, T4, R1, R2 | none | no (0) | 1 | - |
| 7 | W | none | not scored | 1 | NONE |

Transfer 0/4, retention 0/2. Same cause: only a path to the sheet was given, reading was forbidden, so no letters were invented.

### hurried skim of the polished page, Sonnet

| Sheet item | ID | Answer | Key | Correct? | Confidence | Misconception chosen |
|---|---|---|---|---|---|---|
| 1 | T1 | C | C | yes | 4 | - |
| 2 | T3 | A | A | yes | 3 | - |
| 3 | T2 | C | C | yes | 5 | - |
| 4 | T4 | C + b | C + b | yes (pair); part 1 alone also correct | 4 | - |
| 5 | R1 | A | A | yes | 5 | - |
| 6 | R2 | B | B | yes | 5 | - |
| 7 | W | open | - | not scored | 4 | see section 3 |

Transfer 4/4, retention 2/2. No distractor was chosen, so no misconception shows in this run.

## 2. Scores

> The two no-text rows below are **INVALID (sheet not seen)**; see the rerun at the end of this file.

| Answerer | Transfer (0-4) | Retention (0-2) |
|---|---|---|
| no-text, Haiku | 0 | 0 |
| no-text, Sonnet | 0 | 0 |
| hurried skim, polished page, Sonnet | 4 | 2 |

The two no-text runs scored 0 because nothing was answered. They are **not** a valid no-text screen: they show no guessing floor, no ceiling, and no information about any item's guessability from world knowledge. The page-vs-no-text difference (4 vs 0) is an artefact of this and must not be read as a page effect.

## 3. Open answer (item 7, W) coded

Hurried-skim Sonnet: "only a limit set too low costs output, because the slowest step then runs out of work. Above the knee, extra work in progress finishes no more items and only lengthens the wait. Stopped people don't sit idle: the full column shows where work is stuck, and they help finish it. The result is the same output with much shorter time per item."

Codes:
- **OK-TOO-LOW**: concedes that a limit set too low starves the slowest step and costs output.
- **OK-HELP**: stopped people help where work is stuck.
- **OK-WAIT**: same output with a shorter time per item, in other words.
- OK-BOTTLENECK only partly: "slowest step" appears and extra WIP above the knee "finishes no more items", but the answer does not say that output is set by the slowest step. Coded as weak or absent.
- No M-code and no NEW. M2 is not coded because the answer carries the condition.

Both no-text answerers: NONE.

> **INVALID for the no-text screen (sheet not seen); superseded by the rerun below.**

## 4. Likely non-discriminating items (both no-text models right with confidence >= 4)

**None flagged.** Neither no-text model gave any answer, so no item meets the rule. This is absence of data, not evidence that the items discriminate. No reserve swap is recommended for any item on this round: T1 (reserve Q7 or Q4), T2 (Q4), T3 (Q7), T4, R1, R2 all keep their place. The earlier non-blind round (`machine-round.md` section 3) already suggested R1, T3 part, T4 part 1 and R2 as guessable; this round cannot confirm or refute that. The no-text screen has to be re-run with the stems and options inline in the task text (or with sheet reading allowed for that one file, answerers kept away from the key), then flagged again.

## 5. Comparison with the earlier non-blind round (`machine-round.md`)

Earlier hurried reader (a frontier model role-playing a skimmer, on the page before the polish, with the answers produced after contact with the item file): transfer 3/4 (T3 wrong, answered A, "the full Build column"), retention 2/2. It also missed the scene-7 prompt and the second paragraph of scene 6.

Now (hurried skim of the polished page, Sonnet, blind sheet): transfer 4/4, retention 2/2. T3 is now right (sheet 2, A = items.md B), but with the lowest confidence of the set (3) and a reason that says "weak recall of details" and "a full column stops the step before it, and an empty column points one step back", which is the scene-7 rule the earlier skimmer missed. This is consistent with the polish having made the T3 cue reachable by skimming, but one run, a different model and a different protocol do not support more than that. Differences that limit the comparison:
- earlier round: not blind, option labels not shuffled, key lines seen by the answerer; this round: stripped shuffled sheet;
- earlier reader was a role-play of a skimmer; this one is a Sonnet that actually skimmed the page and reported its own confidence;
- T1 and T2 are right in both rounds, R1 and R2 in both; only T3 changed;
- the ceiling problem remains: 4/4 and 2/2 leave no room to see differences, and the valid no-text baseline is missing (section 2).

The reasons given for items 1, 3 and 6 quote page headings, the page's bold formula and a figure title, so the skim reached them by headings and captions, as in the earlier round.

> Done in the rerun below.

## 6. Next steps

- Re-run the no-text screen with stems and options inline (stripped, shuffled sheet, no file access), at least one weak and one strong model, and flag items by the rule in section 4.
- Treat this round's page score as untested against a baseline until then.
- `items.md` is unchanged.

## Rerun (2026-12-03)

**Simulated. Not evidence of human learning.** The first no-text run failed because the answerers never saw the sheet; its results above are invalid (sheet not seen). In this rerun the two no-text models (Haiku, Sonnet) read `blind-sheet.md` only, without the page. Key: `blind-key.md`; coding: `items.md` sections 1-4. `items.md` and the wiki index and log are unchanged. One run per model. Confidence is the answerer's own 1-5 rating. Models said items 5 and 6 were answered from general knowledge only.

### R.1 Results per answerer and item

#### no-text, Haiku (rerun)

| Sheet item | ID | Answer | Key | Correct? | Confidence | Misconception chosen |
|---|---|---|---|---|---|---|
| 1 | T1 | C | C | yes | 4 | - |
| 2 | T3 | A | A | yes | 3 | - |
| 3 | T2 | C | C | yes | 4 | - |
| 4 | T4 | C + b (part 1 C, part 2 b) | C + b | yes (pair); part 1 alone also correct | 4 / 4 | - |
| 5 | R1 | A | A | yes | 3 | - |
| 6 | R2 | B | B | yes | 2 | - |
| 7 | W | open | - | not scored | 4 | see R.3 |

#### no-text, Sonnet (rerun)

| Sheet item | ID | Answer | Key | Correct? | Confidence | Misconception chosen |
|---|---|---|---|---|---|---|
| 1 | T1 | C | C | yes | 4 | - |
| 2 | T3 | A | A | yes | 3 | - |
| 3 | T2 | C | C | yes | 4 | - |
| 4 | T4 | C + b | C + b | yes (pair); part 1 alone also correct | 4 (one rating for the pair) | - |
| 5 | R1 | A | A | yes | 3 | - |
| 6 | R2 | B | B | yes | 3 | - |
| 7 | W | open | - | not scored | 4 | see R.3 |

No distractor was chosen by either model, so no misconception shows in this run.

### R.2 Scores

| Answerer | Transfer (0-4) | Retention (0-2) |
|---|---|---|
| no-text, Haiku (rerun) | 4 | 2 |
| no-text, Sonnet (rerun) | 4 | 2 |
| hurried skim of the polished page, Sonnet (first round, section 2) | 4 | 2 |

All three answerers sit at the ceiling. The no-text models match the page-reading run on every item.

### R.3 Open answer (item 7, W) coded

- **no-text, Haiku:** "does not make people idle; it makes waiting visible and stops work piling up. Finishing items already started ... lets the team deliver at least as much, usually sooner, with less time per item." Codes: **OK-WAIT** (less time per item at the same output); OK-HELP only weakly ("finishing items already started", no mention of helping where work is stuck). No OK-BOTTLENECK, no OK-TOO-LOW, no M-code, no NEW.
- **no-text, Sonnet:** "they stop starting new work and help finish what is already in progress. Total output usually stays about the same, and each item gets done sooner, because less work is stuck waiting in queues." Codes: **OK-HELP**, **OK-WAIT**. No OK-BOTTLENECK (output is not tied to the slowest step), no OK-TOO-LOW, no M-code, no NEW. M2 is not coded because neither answer agrees that the limit costs output.

Both answers are on the right side without the page. The page-reading answer (section 3) differs in that it carries OK-TOO-LOW and partly OK-BOTTLENECK; that is the only visible trace of the page in the open answers, one run each.

### R.4 Items both no-text models answered correctly (likely non-discriminating)

Every scored item was answered correctly by both models.

| Item | Sheet | Confidence (Haiku / Sonnet) | Flag |
|---|---|---|---|
| T1 | 1 | 4 / 4 | **strong** (both >= 4); Little's law named in the reasons |
| T2 | 3 | 4 / 4 | **strong**; same law, reasons compute 42/6 and 15/6 |
| T4 (pair) | 4 | 4 / 4 | **strong**; both parts correct, reasons are the "finish, don't start" slogan |
| T3 | 2 | 3 / 3 | flagged, weaker (confidence < 4) |
| R1 | 5 | 3 / 3 | flagged, weaker; models said they guessed from how limits usually work |
| R2 | 6 | 2 / 3 | flagged, weaker; models said they guessed |

Reserve swaps, by the reserve rules in `items.md` section 4:

- **T1: replace with Q7** (stock-flow pile task; "cannot be determined" and M7 distractors; section 4 names Q7 as the swap for T1 or T3). Q6 is also a Little's law item and would be as guessable, so it is not recommended.
- **T2: replace with Q4** (M4, Little's law as a promise; section 4 names it as the first swap for T2 at the ceiling). Q4 is itself untested in the no-text screen.
- **T4: no reserve fits.** Q2 is for a changed scene-10 prompt only and asks the same question as that prompt. Keep T4, and note it is slogan-guessable ("stop starting, start finishing", as `items.md` already warned: no-text risk medium). A harder wrong-reason or new-case reserve would have to be written first and screened.
- **T3, R1, R2: no swap recommended on this evidence.** Confidence is below 4. R1 and R2 are retention items asking what the page said; their correct answers are guessable by construction (distractors invented and not misconceptions), which is a known limit of those items, not a reason to swap. T3 could take Q7 if T1 does not, but Q7 can replace only one of T1 and T3. Keep T3, since it is the item the earlier round showed to differ with page contact.

Any swapped-in reserve has not been run through the no-text screen, the Haladyna lint or the pilot, and the page constraints in `items.md` section 6 apply to it. A swap is a change to the frozen item set: log it in `items.md` section 8 after the pilot. Not done here.

### R.5 Conclusion

The no-text models, with the sheet in front of them and no page, score 4/4 transfer and 2/2 retention, the same as the page-reading Sonnet. The screen therefore leaves no room for a page effect on the scored items: a model that reads the page cannot score higher than 4/4 and 2/2, and the baseline already reaches it. Three of the four transfer items (T1, T2, T4) are answered with confidence 4 by both models from general knowledge of Little's law and the "finish before starting" slogan, so they cannot separate a reader who learned from the page from one who did not; T3 and the retention items are guessed with lower confidence but still correct in every case. The only visible difference between page and no-page is in the open answer (OK-TOO-LOW and a partial OK-BOTTLENECK appear only after reading the page), and that is one unscored diagnostic. This is a simulated result with model readers, who know Kanban and Little's law from training; human readers such as the target reader may score lower without the page, so the ceiling is not proof for humans. For a page effect to be measurable, at least the T1, T2 and T4 items need harder replacements (the swaps above, plus a new T4 reserve) and a re-screen, and the page's effect should be read from distractor choices and the open answer rather than from the totals. **All of this is simulated and is not evidence of human learning.**
