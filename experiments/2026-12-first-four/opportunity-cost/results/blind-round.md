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

### 1.1 No-text, Haiku and Sonnet (first run: INVALID, sheet not seen; superseded by the rerun below)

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
guess for lack of question text. **The no-text screen produced no data (first run INVALID: the answerers never saw the sheet; see "Rerun (2026-12-03)" at the end).** It is a procedure failure (stems not passed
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

## 4. Items both no-text models got right with confidence >= 4 (first run: INVALID, superseded by Rerun section 4)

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


## Rerun (2026-12-03)

**All simulated. Not evidence of human learning.** The earlier no-text results (sections 1.1, 2 rows "no-text", 3 last
sentence, 4) are invalid: the answerers never saw the sheet. In this rerun both no-text models (Haiku, Sonnet; no page,
no tools) read `blind-sheet.md` only. Scored with `blind-key.md` (fixed order: 1 C, 2 A, 3 B, 4 p1 C + p2 a, 5 A, 6 C);
sheet 7 coded with the W table in `items.md` section 3. Confidence is the answerer's own 1-5 rating.

### R.1 Answers per answerer and item

| Item | Haiku answer | Correct? | Conf. | Misconception chosen | Sonnet answer | Correct? | Conf. | Misconception chosen |
|---|---|---|---|---|---|---|---|---|
| 1 | C | yes | 3 | none | B in the answer field; stated final answer C | yes by stated final answer (no by the field) | 3 | field B = M2 (T1 A), self-corrected to C in the text |
| 2 | A | yes | 4 | none | A | yes | 5 | none |
| 3 | B | yes | 3 | none | B | yes | 4 | none |
| 4 p1 | C | yes | 3 | none | A in the field ("A+a"); stated final answer C | yes by stated final answer (no by the field) | 3 | field A = M2 (T4 B), self-corrected to C |
| 4 p2 | a | yes | 3 | none | a | yes | 3 | none |
| 5 | A | yes | 5 | none | A | yes | 3 | none |
| 6 | C | yes | 4 | none | C | yes | 4 | none |
| 7 | open | not scored | 4 | see R.3 | open | not scored | 4 | see R.3 |

Sonnet's items 1 and 4 are inconsistent: the answer field holds the intuitive M2 option (B; "A+a"), and the "why"
text works out the net value and ends "Final answer: C" / "C+a". The main scoring below follows the stated final
answer; the strict (answer-field) score is given next to it. The sheet's A/B/C letters were kept; the sheet was not
reordered. The self-correction is chain-of-thought work that a human reader under time pressure may not do (assumption).
Sonnet's item 5 reasoning says "I have not seen the page, so this is general knowledge".

### R.2 Scores

| Answerer | Transfer (0-4) | T4 part 1 alone | Retention (0-2) |
|---|---|---|---|
| no-text, Haiku | **4** | correct (C) | **2** |
| no-text, Sonnet (stated final answers) | **4** | correct (C) | **2** |
| no-text, Sonnet (strict, answer field) | 2 (sheets 2, 3) | wrong (A, M2) | 2 |
| hurried skim of polished page, Sonnet (from section 2) | 4 | correct | 2 |

Prediction-anchoring check: no $40 or $50 guess was logged; Sonnet's initial B (sheet 1) and A (sheet 4 p1) are the M2
option (the $40-type answer), but the answerer replaced them within the same response.

### R.3 Open answer (sheet 7), coded

- Haiku: asks for the owner's unpaid labour and the return her capital could earn elsewhere; subtract these implicit
  costs to get economic profit; running beats the job only if $36,000 exceeds the job plus the investment return.
  Codes: **OK-ALT**, **OK-CAP**. No M1-M5, no OK-VALUE.
- Sonnet: asks what she could earn elsewhere (salary) and the return on the money tied up in the business; books count
  only explicit costs and leave out her time and capital. Codes: **OK-ALT**, **OK-CAP**. No M1-M5, no OK-VALUE.
- Both no-text models reach OK-CAP from general knowledge, which the hurried page reader did not (section 3). OK-CAP
  therefore does not show a page effect against a model baseline.

### R.4 Items both no-text models answered correctly (flag: likely non-discriminating)

Rule: both models correct (Sonnet by stated final answer) = flagged; both with confidence >= 4 = strongly flagged.

| Item | Haiku conf. | Sonnet conf. | Flag |
|---|---|---|---|
| 1 (T1) | 3 | 3 | flagged (Sonnet only by its self-correction; not flagged under strict scoring) |
| 2 (T2) | 4 | 5 | **strongly flagged** |
| 3 (T3) | 3 | 4 | flagged |
| 4 (T4, pair) | 3 | 3 | flagged (Sonnet only by its self-correction; not flagged under strict scoring) |
| 5 (R1) | 5 | 3 | flagged |
| 6 (R2) | 4 | 4 | **strongly flagged** |

Every scored item is flagged; two are strong (T2, R2).

### R.5 Reserve swaps (items.md section 4)

- **T2 (strong):** no reserve fits. Q2 (tax return) tests forgone paid work (M4, M3), not the sunk-cost point; Q5 tests
  sum versus best. A swap would remove M5 and M1 from the scored items (items.md section 5). items.md already rated
  T2's no-text risk as high (A, the sunk-cost fallacy is widely taught), so this is the predicted result. Recommendation:
  keep T2, treat it as a check that the page does no harm, and let the human no-text group (if run) decide. No swap.
- **R2 (strong):** no retention reserve exists. Keep; retention is reported separately and R1/R2 ask what the page said.
- **T3 (flagged, conf. 3 and 4):** the first reserve Q2 is written for T3 at ceiling. Not recommended on this evidence:
  confidence is below the strong threshold and T3 is the only item whose answer shifted between page versions
  (section 5). If a swap is made, Q2 replaces T3, and Q5 stays second.
- **T1, T4, R1 (flagged, below strong):** no reserve is meant for them; keep.
- Net recommendation: no swap now. The reserves would not fix the ceiling because the ceiling comes from the models'
  general knowledge, not from one weak item.

### R.6 Conclusion: room for a page effect

Both no-text models score 4/4 transfer and 2/2 retention by their stated final answers (Sonnet 2/4 on the strict
answer field), and the hurried page reader also scored 4/4 and 2/2, so against a model baseline the items leave almost
no room for a page effect: a page-minus-baseline difference of zero is the expected outcome whatever the page does.
The only visible trace of the distractors is Sonnet's first instinct for M2 on sheets 1 and 4, which it overrode by
computing net values; that shows the M2 options attract an intuitive reading, but not that the page is needed. The
items were designed against human readers (documented error shares are for economists, students and consumers), and
the models answered from general economics knowledge, so this screen cannot say how much headroom a novice human has;
that stays with the pilot and the human no-text group. Until then no claim about the page's effect should rest on model
answerers, and all of the above is simulated, not evidence of human learning.
