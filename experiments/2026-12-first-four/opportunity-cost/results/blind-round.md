---
title: "Opportunity cost: blind round (simulated readers)"
date: 2026-12-03
page: ../page.html
items: ../items.md (frozen 2026-12-03, not changed)
sheet: blind-sheet.md
key: blind-key.md
status: SIMULATED. Not evidence of human learning.
---

# Opportunity cost: blind round (simulated readers)

**Everything in this file is simulated.** Model answers say nothing about whether the page teaches a human reader.

## 0. Method

- Stripped sheet `blind-sheet.md`: stems and options only, no keys, no misconception tags, fixed shuffled option order
  (same for all answerers; per-reader shuffling not applied, see `blind-key.md`). Answers below use the sheet's numbering
  and letters. Scoring and the distractor map come from `blind-key.md`; the open item is coded with the W table in
  `items.md` section 3.
- Three answerers:
  - **no-text, Haiku** and **no-text, Sonnet:** no page, and no file access and no tools. The task text they were given
    did not contain the stems or options (it only named the sheet file), so neither could see a question.
  - **Hurried skim of the polished page, Sonnet:** skim of the polished `page.html`, then the sheet.
- Contamination: the hurried answerer was blind to the key. The no-text answerers saw nothing.
- The earlier `machine-round.md` is not comparable in design: one frontier model, key lines seen, unshuffled options,
  invented reader roles.

## 1. Answers per answerer and item

Codes in the misconception column come from the distractor map in `blind-key.md`. Confidence is the answerer's own
1-5 rating.

### 1.1 No-text, Haiku and Sonnet

| Item | Haiku answer | Haiku correct? | Haiku conf. | Sonnet answer | Sonnet correct? | Sonnet conf. | Misconception chosen |
|---|---|---|---|---|---|---|---|
| 1 | none | not answered | 1 | none | not answered | 1 | n/a |
| 2 | none | not answered | 1 | none | not answered | 1 | n/a |
| 3 | none | not answered | 1 | none | not answered | 1 | n/a |
| 4 p1 | none | not answered | 1 | none | not answered | 1 | n/a |
| 4 p2 | none | not answered | 1 | none | not answered | 1 | n/a |
| 5 | none | not answered | 1 | none | not answered | 1 | n/a |
| 6 | none | not answered | 1 | none | not answered | 1 | n/a |
| 7 | none | not coded | 1 | none | not coded | 1 | n/a |

Both returned a single "no answer" entry (Haiku also noting that it had not written a sheet), and both refused to
guess for lack of question text. **The no-text screen produced no data.** It is a procedure failure (stems not passed
in the task text), not a result: nothing can be said about what the items measure without the page.

### 1.2 Hurried skim of the polished page, Sonnet

| Item | Answer | Key | Correct? | Conf. | Misconception chosen |
|---|---|---|---|---|---|
| 1 | C | C | yes | 4 | none |
| 2 | A | A | yes | 5 | none |
| 3 | B | B | yes | 4 | none |
| 4 p1 | C ($55) | C | yes | 2 | none |
| 4 p2 | a | a | yes | 2 | none |
| 5 | A | A | yes | 5 | none |
| 6 | C | C | yes | 5 | none |
| 7 | open | not scored | n/a | 4 | see 3 |

No wrong option was chosen, so no distractor tags and no prediction-anchoring check apply (no $40 or $50 guess was logged
for this answerer).

## 2. Scores

| Answerer | Transfer (0-4) | T4 part 1 alone | Retention (0-2) |
|---|---|---|---|
| no-text, Haiku | not scored (0 answers) | n/a | not scored |
| no-text, Sonnet | not scored (0 answers) | n/a | not scored |
| hurried skim, polished page, Sonnet | **4** (sheet 1, 2, 3, 4 pair) | correct (C) | **2** (sheet 5, 6) |

Note on item 4: the answerer's own stated reasoning for part 1 reached $35 by the page's net rule (which is not an
option) and then picked $55 as "closest to the sale plus the net", confidence 2. Part 2 was chosen from the net-value
wording. So the pair is correct, but by elimination over the options and not from the scene-7 resale point, the same
route as in `machine-round.md` for the hurried reader.

## 3. Open answer (sheet 7), coded

Hurried skim, Sonnet: asks what she could earn in her best other job (books may not count a salary for her), says that
above $36,000 economic profit is negative, asks how much she values being her own boss, and says accounting profit only
shows how the year went.

Codes: **OK-ALT**, **OK-VALUE**. No M1-M5, no OWN-VALUE, no SUM. **OK-CAP is absent:** the answer names her salary and
not what her own money in the business would earn elsewhere (the "capital missing" pattern that `machine-round.md`
section 4 predicted for the hurried reader). Not scored. The two no-text answerers gave nothing to code (NONE).

## 4. Items both no-text models got right with confidence >= 4

**None.** Neither no-text model answered any item, so no item can be flagged as non-discriminating on this evidence, and
no swap to a reserve is indicated for any item. The possible-ceiling concern from `machine-round.md` (T1-T4, R1, R2 all
answered correctly without the page by a model that had seen the key) is therefore neither confirmed nor cleared here.
The screen has to be rerun with the sheet text in the task (then flagging rule: both models correct and confidence >= 4;
first reserve for T3 = Q2, second Q5, in `items.md` section 4).

## 5. Comparison with the earlier non-blind round

`machine-round.md`, hurried reader (before the polish; key lines seen; reader role-played by the frontier model):
transfer 3/4 (T3 wrong, B), retention 2/2, T4 right. Now (after the polish; blind sheet; real Sonnet skim): transfer
4/4, retention 2/2, T4 right.

| Item | Before (machine-round, hurried) | After (blind, polished page) |
|---|---|---|
| T1 (sheet 1) | B (key) | C (key) |
| T2 (sheet 2) | B (key) | A (key) |
| T3 (sheet 3) | B in the old labels, i.e. -$10,000, wrong | B in the sheet labels, i.e. -$13,000, **correct** |
| T4 (sheet 4) | correct pair | correct pair, conf. 2 |
| R1 (sheet 5) | correct | correct |
| R2 (sheet 6) | correct | correct |

Reading (all simulated, one run each, so no more than a lead):

- The only change is T3: the hurried reader now counts the savings' return ($3,000) next to the salary and names both as
  implicit costs "by the page's rule". The earlier round traced the miss to savings appearing only in the second sentence
  of a scene-5 paragraph and in no figure; the shift is consistent with the polish making that visible. I did not diff
  the two page versions, so what the polish changed is not confirmed here.
- The scene-7 resale point is still not carrying T4 for the hurried reader (answer by elimination, confidence 2 on both
  tiers). The earlier prediction ("with $35 offered the reader would choose it") cannot be tested because $35 is not an
  option. Candidate page fix for the pilot: put the resale rule in a figure label.
- Different answerer and different conditions (blind sheet, shuffled options, real skim against a role-played one), so
  the 3 to 4 difference is not an effect estimate.

## 6. Open points

- Rerun the no-text screen with the stems and options in the task text (both models, no tools), then apply the section 4
  rule.
- The hurried skim answered 4/4 and 2/2, so this screen cannot separate the page from the item set: the headroom
  question stays open until the no-text rerun and the pilot.
