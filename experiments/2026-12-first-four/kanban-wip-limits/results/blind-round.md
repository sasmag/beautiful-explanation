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

### no-text, Haiku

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

### no-text, Sonnet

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

## 6. Next steps

- Re-run the no-text screen with stems and options inline (stripped, shuffled sheet, no file access), at least one weak and one strong model, and flag items by the rule in section 4.
- Treat this round's page score as untested against a baseline until then.
- `items.md` is unchanged.
