---
title: "Heat pump: blind round (simulated answerers, stripped sheet)"
date: 2026-12-03
page: ../page.html
items: ../items.md (frozen 2026-12-03)
sheet: blind-sheet.md
key: blind-key.md
status: SIMULATED. Not evidence of human learning.
---

# Heat pump: blind round (simulated answerers, stripped sheet)

**Everything in this file is simulated.** Model answerers, not people. Nothing here shows whether the page teaches a
human reader.

## 0. Method

- Sheet: [blind-sheet.md](blind-sheet.md), stems and options only, options shuffled by hand so that no correct option
  keeps its items.md letter (see [blind-key.md](blind-key.md)). The misconception tables of items.md were not on the
  sheet. This removes the contamination noted in [machine-round.md](machine-round.md) section 0.
- Answerers (three runs):
  - **No-text, Haiku** and **no-text, Sonnet:** no access to files or tools, no page. Instructed not to read the sheet
    or the page.
  - **Hurried skim, Sonnet:** skim of the polished page (headings, figures, captions), then the sheet.
- Scoring per key: transfer 0-4 (T4 = 1 only for C in part 1 together with b in part 2), retention 0-2, item 7 coded
  with items.md section 3, not scored. Sheet numbering throughout. "Misconception" is the wrong-option tag from the key.
- Caveat: the no-text answerers did not see the sheet, so their answers are blind guesses, not "general knowledge"
  answers. Their scores are a chance baseline, and they do not test whether items are guessable from world knowledge
  (the question of README 5.2). That question stays open.

## 1. Answers per answerer and item

Correct on sheet: 1 C, 2 B, 3 A, 4 part 1 C + part 2 b, 5 A, 6 C.

### No-text, Haiku

**INVALID (sheet not seen; superseded by the rerun, section 6).**

| Sheet no. | Answer | Correct | Confidence | Misconception |
|---|---|---|---|---|
| 1-7 | none given (declined; question text not visible) | no (unanswered) | 1 | none |

### No-text, Sonnet

**INVALID (sheet not seen; superseded by the rerun, section 6).**

| Sheet no. | Answer | Correct | Confidence | Misconception chosen |
|---|---|---|---|---|
| 1 | B | no | 1 | M6 (hotter output, more heat) |
| 2 | B | yes (chance) | 1 | none |
| 3 | B | no | 1 | M2b relative (cold spreads) |
| 4 part 1 | B | no | 1 | M2 public claim (no heat pump work below 0 °C) |
| 4 part 2 | b | yes (chance) | 1 | none |
| 4 pair | B + b | no | 1 | M2 public claim |
| 5 | B | no | 1 | station confusion (indoor coil heats) |
| 6 | B | no | 1 | station confusion (valve, "turns cold") |

### Hurried skim of the polished page, Sonnet

| Sheet no. | Answer | Correct | Confidence | Misconception chosen |
|---|---|---|---|---|
| 1 | C | yes | 5 | none |
| 2 | B | yes | 4 | none |
| 3 | A | yes | 3 | none |
| 4 part 1 | C | yes | 5 | none |
| 4 part 2 | b | yes | 5 | none |
| 4 pair | C + b | yes | 5 | none |
| 5 | A | yes | 5 | none |
| 6 | C | yes | 5 | none |

## 2. Scores

| Answerer | Transfer (0-4) | T4 part 1 alone | Retention (0-2) |
|---|---|---|---|
| No-text, Haiku (INVALID, sheet not seen) | 0 (unanswered) | no | 0 (unanswered) |
| No-text, Sonnet (INVALID, sheet not seen) | 1 (item 2 only; by chance) | no | 0 |
| Hurried skim, Sonnet | 4 | yes | 2 |

## 3. Open answer (item 7), coded

- **No-text, Sonnet (INVALID, sheet not seen):** "moves heat from outside to inside instead of creating it, so it delivers more heat energy than the
  electricity it uses." Code **OK (partial)**: heat is moved, not made; the work adding to the delivered heat is not
  mentioned. Rests on general knowledge, as the answerer says.
- **Hurried skim, Sonnet:** heat moved from the outdoor air, which still holds thermal energy; the compressor's work
  becomes heat too; energy is conserved; COP 3 to 5 from heat flowing downhill at both coils. Code **OK** (all three
  parts, including the work). No M1 to M6 content.
- **No-text, Haiku (INVALID, sheet not seen):** no answer, code **NONE**.

## 4. Items both no-text models got right with confidence >= 4

**INVALID (sheet not seen); superseded by section 6.4.**

**None.** Haiku gave no answers; Sonnet's confidence was 1 on every item. Sonnet's two correct answers (item 2, item 4
part 2) are chance hits at confidence 1. So no item is flagged as likely non-discriminating, and **no swap of a reserve
item from items.md is indicated** (Q1 for T3, Q2 for T2 stay in reserve). This is a weak result: the answerers never
saw the questions, so it cannot clear any item of guessability from world knowledge. A no-text run in which the
answerers do see the stripped sheet (stems and options, no page) is still needed for that.

## 5. Comparison with the earlier non-blind round

Earlier: [machine-round.md](machine-round.md), hurried reader (b), page before the polish, items.md with
misconception tables visible, options unshuffled, frontier model in role.

| | Before polish (machine-round) | After polish (this round) |
|---|---|---|
| Transfer | 3/4 (missed T3) | 4/4 |
| Retention | 2/2 | 2/2 |
| T3 (sheet 3) | B, the "only moves heat" slogan lure | A (correct), confidence 3, cites Figure 4 ("the work ends up as heat too") |
| T2 | A | B on sheet (= items.md A), confidence 4 |

- The one difference, T3, goes in the intended direction: the hurried reader now keeps "plus the work" and not only
  "moved, not made". T3 also has the lowest confidence of the six (3), so the fix is not robust.
- Not a demonstrated effect of the polish. One answerer per condition, both simulated, with different sheets
  (stripped and shuffled now; unstripped before), so a flip on one item is within noise. I did not check which page
  changes were made in the polish.
- The ceiling problem of machine-round section 4 remains: a skim reader scores 4/4 and 2/2, so the simulation cannot
  show differences between page versions. The weaker-model novice run and the human pilot are still needed.

## 6. Rerun (2026-12-03)

**Everything in this section is simulated.** Model answerers, not people. Nothing here is evidence of human learning.

The no-text results in sections 1-4 (Haiku, Sonnet) are **invalid**: those answerers never saw the sheet. In this rerun
the two no-text models (Haiku, Sonnet) read [blind-sheet.md](blind-sheet.md) only (stems and options, no page, no
items.md tables) and answered with a confidence (1-5) and a short reason. Key: [blind-key.md](blind-key.md). The
hurried-skim run (sections 1-3) is unchanged. Correct on sheet: 1 C, 2 B, 3 A, 4 part 1 C + part 2 b, 5 A, 6 C.

### 6.1 Answers per answerer and item

#### No-text, Haiku (rerun)

| Sheet no. | items.md ID | Answer | Correct | Confidence | Misconception chosen |
|---|---|---|---|---|---|
| 1 | T1 | C | yes | 5 | none |
| 2 | T2 | B | yes | 2 | none (answerer: "guessing between the options") |
| 3 | T3 | A | yes | 4 | none |
| 4 part 1 | T4 | C | yes | 4 | none |
| 4 part 2 | T4 | b | yes | 4 | none |
| 4 pair | T4 | C + b | yes | 4 | none |
| 5 | R1 | A | yes | 4 | none |
| 6 | R2 | C | yes | 5 | none |

#### No-text, Sonnet (rerun)

| Sheet no. | items.md ID | Answer | Correct | Confidence | Misconception chosen |
|---|---|---|---|---|---|
| 1 | T1 | C | yes | 4 | none |
| 2 | T2 | B | yes | 2 | none |
| 3 | T3 | A | yes | 4 | none |
| 4 part 1 | T4 | C | yes | 3 | none |
| 4 part 2 | T4 | b | yes | 3 | none |
| 4 pair | T4 | C + b | yes | 3 | none |
| 5 | R1 | A | yes | 4 | none |
| 6 | R2 | C | yes | 4 | none |

No wrong option was chosen by either model, so no misconception tag was triggered. Both answerers named the expansion
valve as the likely fault in item 2 at confidence 2; that is the correct reasoning (refrigerant must be colder than the
air), shown at low confidence.

### 6.2 Scores

| Answerer | Transfer (0-4) | T4 part 1 alone | Retention (0-2) |
|---|---|---|---|
| No-text, Haiku (rerun) | 4 | yes | 2 |
| No-text, Sonnet (rerun) | 4 | yes | 2 |
| Hurried skim, Sonnet (section 2, unchanged) | 4 | yes | 2 |

### 6.3 Open answer (item 7), coded

- **No-text, Haiku:** heat taken from the cold outdoor air, compressor work raises it, delivered heat = captured heat +
  electrical work, energy conserved. Code **OK** (all parts, including the work).
- **No-text, Sonnet:** "moves heat that already exists in the outside air ... the house gets that moved heat plus the
  electrical energy". Code **OK** (moved, not made; work adds). Both state it as general knowledge (COP above 1).
- No M1-M6 content in either answer.

### 6.4 Items both no-text models got right (likely non-discriminating)

Both models got **all six scored items** right, so all are flagged. Confidence in brackets (Haiku, Sonnet):

| Sheet | ID | Both correct | Confidence | Flag | Reserve in items.md |
|---|---|---|---|---|---|
| 1 | T1 | yes | (5, 4) | **strong** | none of the same type (predict). Q6 is the only fit, and the mix would lose its predict item (items.md section 4). Swap only if the human no-text group also clears it. |
| 2 | T2 | yes | (2, 2) | flagged, weak (low confidence, guessing) | Q2 replaces T2 only if readers see it as a repair question; not triggered. No swap. |
| 3 | T3 | yes | (4, 4) | **strong** | **Q1 replaces T3** (items.md: no-text group as right as readers). Caveat: Q1 ("where do the other 3 kWh come from") is itself likely guessable from general knowledge, and its distractor 3 has no evidence base. A swap trades one guessable item for another. |
| 4 | T4 pair | yes | (4, 3) | flagged; part 1 confidence 4 and 3, not strong for both | none of the same type. Keep; part 2 is the lower-risk tier by items.md, but both models still chose it. Q6 only as a fallback. |
| 5 | R1 | yes | (4, 4) | **strong** | no reserve exists. |
| 6 | R2 | yes | (5, 4) | **strong** | no reserve exists. |

**Swaps recommended:** T3 to Q1 (with the caveat above). T1, R1, R2 are strongly flagged but have no same-type reserve;
they need a rewrite or a human no-text check, not a swap. T2 and T4: keep.

### 6.5 Conclusion (room for a page effect)

On this simulated screen the items leave almost no room for a page effect. Two no-text models score 4/4 transfer and
2/2 retention from the sheet alone, with confidence 4 or 5 on four of the six items, and the earlier hurried skim of the
page scored the same 4/4 and 2/2. A ceiling at both ends means a score difference between "page" and "no page" cannot
appear in a model run, and a gain for human readers could only show on items that humans, unlike models, miss without
the page. The weakest spots are T2 (confidence 2, the only item where the page seems to add something) and T4 part 2;
confidence-weighted scoring and the human no-text group are therefore the better instruments than raw scores. Models
know the stock heat-pump facts, so this result cannot say how guessable the items are for lay readers; it shows only
that they are not model-proof. Retention items R1 and R2 test station names that are common knowledge here, so they
carry little page-specific signal. All of this is simulated and is not evidence of human learning.
