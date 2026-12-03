---
title: "German federal legislation: blind round (simulated readers)"
date: 2026-12-03
page: ../page.html
items: ../items.md (frozen 2026-12-03), stripped sheet blind-sheet.md
key: blind-key.md
status: SIMULATED. Not evidence of human learning.
---

# German federal legislation: blind round (simulated readers)

**Everything here is simulated.** It says nothing about whether the page teaches a human reader.

## 0. Method

- Answerers got the stripped, shuffled item sheet (`blind-sheet.md`: stems and options, no keys, no misconception
  tables). Option order differs from `items.md` (fixed hand-chosen permutation, `blind-key.md`). Sheet numbering is
  used throughout: 1 = T1, 2 = T2, 3 = T3, 4 = T4 (two parts), 5 = R1, 6 = R2, 7 = W (open why-item).
- Answerers: no-text Haiku, no-text Sonnet (no page, no file access), and Sonnet as a hurried skimmer of the
  polished page.
- **Delivery failure.** The quiz text did not reach any answerer. The no-text Sonnet run says in every answer that
  the question text was not provided and that it guessed "B / b"; the hurried-skim Sonnet run says "NOT ANSWERED: no
  quiz was included"; no-text Haiku returned an empty answer list. So **no run contains a real answer to the
  items.** The Sonnet no-text letters are position guesses (confidence 1 on every item), not novice answers.
- Scoring: transfer items 1-4 (item 4 scores 1 only for part 1 C plus part 2 a; part 1 also recorded alone),
  0-4; retention items 5-6, 0-2; item 7 coded with `items.md` section 3, not scored. Distractors mapped with
  `blind-key.md`.

## 1. Answers per answerer and item

Correct on sheet: 1 C, 2 A, 3 B, 4 part 1 C + part 2 a, 5 A, 6 B.

### no-text, Sonnet (all letters a blind guess "B / b")

| Item | Answer | Correct? | Confidence | Misconception chosen (via blind-key) |
|---|---|---|---|---|
| 1 (T1) | B | no | 1 | M2 (abstaining is neutral; items.md A) |
| 2 (T2) | B | no | 1 | M1, partial-consent form (items.md C) |
| 3 (T3) | B | yes (by chance) | 1 | none |
| 4 part 1 (T4) | B | no | 1 | M5 or M2 (items.md C) |
| 4 part 2 (T4) | b | no | 1 | M2, abstentions lower the threshold (items.md c) |
| 4 pair | B + b | no | 1 | n/a |
| 5 (R1) | B | no | 1 | two-thirds tier misapplied (items.md C) |
| 6 (R2) | B | yes (by chance) | 1 | none |
| 7 (W) | no real answer; generic order of lawmaking (introduce, Bundestag, Bundesrat, signature) | not scored | 1 | code NONE (no reason given) |

### no-text, Haiku

| Item | Answer | Correct? | Confidence | Misconception chosen |
|---|---|---|---|---|
| 1-7 | none (empty answer list) | no data | n/a | n/a |

### hurried skim of the polished page, Sonnet

| Item | Answer | Correct? | Confidence | Misconception chosen |
|---|---|---|---|---|
| 1-7 | none ("NOT ANSWERED", quiz not received) | no data | 1 | n/a |

## 2. Scores

| Answerer | Transfer (0-4) | Retention (0-2) | T4 part 1 alone | W code |
|---|---|---|---|---|
| no-text Sonnet | 1 (item 3, chance) | 1 (item 6, chance) | wrong | NONE |
| no-text Haiku | no data (0 answered) | no data | no data | NONE |
| hurried skim Sonnet | no data (0 answered) | no data | no data | not answered |

Sonnet's 1/4 and 1/2 equal what position-B guessing yields given this key; they are not a novice baseline.
Chance level for three-option items is about 1.3/4 on transfer (items 1-3 at 1/3 each, item 4 at 1/9) and 0.67/2.

## 3. Likely non-discriminating items (both no-text models correct with confidence >= 4)

**None.** Haiku answered nothing; Sonnet's only correct items (3 and 6) carry confidence 1 and come from a position
guess. No item can be flagged and no reserve swap is indicated from this round. For reference, the earlier machine
round already flagged R2 (high risk), T2 (medium) and R1 (watch); those flags stand unchanged. Reserve guidance if
they are confirmed by a valid blind run (`items.md` section 4): R2 has no listed reserve (invented distractors; would
need a new item); T2 has none listed; R1 swaps to Q3b only if almost nobody picks R1 A in the pilot (the ceiling
case for R1 would use Q3a).

## 4. Comparison with the earlier machine round (`machine-round.md`)

- That round was not blind: the answering model had seen the keys, and readers were role-played. Hurried reader on
  the page before the polish: transfer 3/4 (lost T3 to C, the MOTION error), retention 2/2. The careful and M2
  readers scored 4/4 and 2/2; role-played no-text novice 1/4 and 1/2; model world knowledge 6/6.
- **After the polish: no comparison is possible.** The hurried skim after the polish answered no items. The only
  evidence is its skim notes (not verified against `page.html`): objection-bill silence means no because a bill
  needs 35 of 69 votes; the page's example bill with 31 for and 0 against fails for now; for the other bills silence
  means yes. The first point reads as the rule stated for the wrong bill type (the page's rule is that silence counts
  against consent bills, and against an objection on the others). That matches the MOTION confusion the earlier round
  found for the unpolished page, so a skim may still carry it. This is a hint from one summary, not a score.
- The no-text Sonnet 1/4 and 1/2 matches the earlier role-played novice (1/4, 1/2) only by coincidence of count; the
  earlier novice's wrong answers were reasoned, these are not.

## 5. Next step

Rerun all three answerers with the sheet text passed inline in the task (not by file path), `blind-sheet.md`
unchanged, and ask for the confidence rating per item. Only then do sections 1-4 become informative.
