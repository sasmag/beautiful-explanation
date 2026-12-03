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

| Sheet no. | Answer | Correct | Confidence | Misconception |
|---|---|---|---|---|
| 1-7 | none given (declined; question text not visible) | no (unanswered) | 1 | none |

### No-text, Sonnet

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
| No-text, Haiku | 0 (unanswered) | no | 0 (unanswered) |
| No-text, Sonnet | 1 (item 2 only; by chance) | no | 0 |
| Hurried skim, Sonnet | 4 | yes | 2 |

## 3. Open answer (item 7), coded

- **No-text, Sonnet:** "moves heat from outside to inside instead of creating it, so it delivers more heat energy than the
  electricity it uses." Code **OK (partial)**: heat is moved, not made; the work adding to the delivered heat is not
  mentioned. Rests on general knowledge, as the answerer says.
- **Hurried skim, Sonnet:** heat moved from the outdoor air, which still holds thermal energy; the compressor's work
  becomes heat too; energy is conserved; COP 3 to 5 from heat flowing downhill at both coils. Code **OK** (all three
  parts, including the work). No M1 to M6 content.
- **No-text, Haiku:** no answer, code **NONE**.

## 4. Items both no-text models got right with confidence >= 4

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
