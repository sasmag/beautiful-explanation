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

**INVALID (sheet not seen): the earlier no-text results in this section (Sonnet position guesses, Haiku empty list) and the first-run skim come from answerers that never saw the sheet. Do not use them. Superseded by the section "Rerun (2026-12-03)" below.**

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

**INVALID (sheet not seen): the earlier no-text results in this section (Sonnet position guesses, Haiku empty list) and the first-run skim come from answerers that never saw the sheet. Do not use them. Superseded by the section "Rerun (2026-12-03)" below.**

| Answerer | Transfer (0-4) | Retention (0-2) | T4 part 1 alone | W code |
|---|---|---|---|---|
| no-text Sonnet | 1 (item 3, chance) | 1 (item 6, chance) | wrong | NONE |
| no-text Haiku | no data (0 answered) | no data | no data | NONE |
| hurried skim Sonnet | no data (0 answered) | no data | no data | not answered |

Sonnet's 1/4 and 1/2 equal what position-B guessing yields given this key; they are not a novice baseline.
Chance level for three-option items is about 1.3/4 on transfer (items 1-3 at 1/3 each, item 4 at 1/9) and 0.67/2.

## 3. Likely non-discriminating items (both no-text models correct with confidence >= 4)

**INVALID (sheet not seen): the earlier no-text results in this section (Sonnet position guesses, Haiku empty list) and the first-run skim come from answerers that never saw the sheet. Do not use them. Superseded by the section "Rerun (2026-12-03)" below.**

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

(Done: see "Rerun (2026-12-03)" below.)

Rerun all three answerers with the sheet text passed inline in the task (not by file path), `blind-sheet.md`
unchanged, and ask for the confidence rating per item. Only then do sections 1-4 become informative.

## Rerun (2026-12-03)

**SIMULATED. Not evidence of human learning.** Answerers read `blind-sheet.md` only (no page for the no-text models;
the skimmer read the polished page). Sheet numbering. Correct on sheet: 1 C, 2 A, 3 B, 4 part 1 C + part 2 a,
5 A, 6 B. Item 4 scores 1 only as the pair. The skim run listed part 2 as a separate entry "4b" (a); treated as part 2.
Haiku's "A+a" and Sonnet's "C+a" are read as part 1 + part 2.

### Answers per answerer and item

#### no-text Haiku

| Item | Answer | Correct? | Confidence | Misconception chosen (via blind-key) |
|---|---|---|---|---|
| 1 (T1) | C | yes | 4 | none |
| 2 (T2) | A | yes | 3 | none |
| 3 (T3) | B | yes | 3 | none |
| 4 part 1 (T4) | A | no | 3 | rule reversed (items.md B) |
| 4 part 2 (T4) | a | yes | 3 | none |
| 4 pair | A + a | no | 3 | n/a |
| 5 (R1) | A | yes | 3 | none |
| 6 (R2) | B | yes | 3 | none |
| 7 (W) | open answer | coded OK-part | 4 | see below |

#### no-text Sonnet

| Item | Answer | Correct? | Confidence | Misconception chosen |
|---|---|---|---|---|
| 1 (T1) | C | yes | 4 | none |
| 2 (T2) | A | yes | 3 | none |
| 3 (T3) | B | yes | 3 | none |
| 4 part 1 (T4) | C | yes | 3 | none |
| 4 part 2 (T4) | a | yes | 3 | none |
| 4 pair | C + a | yes | 3 | n/a |
| 5 (R1) | A | yes | 2 | none |
| 6 (R2) | B | yes | 4 | none |
| 7 (W) | open answer | coded OK | 3 | see below |

#### hurried skim of the polished page, Sonnet

| Item | Answer | Correct? | Confidence | Misconception chosen |
|---|---|---|---|---|
| 1 (T1) | C | yes | 5 | none |
| 2 (T2) | A | yes | 5 | none |
| 3 (T3) | B | yes | 4 | none |
| 4 part 1 (T4) | C | yes | 5 | none |
| 4 part 2 (T4) | a | yes | 5 | none |
| 4 pair | C + a | yes | 5 | n/a |
| 5 (R1) | A | yes | 4 | none |
| 6 (R2) | B | yes | 5 | none |
| 7 (W) | open answer | coded OK | 5 | see below |

### Scores

| Answerer | Transfer (0-4) | Retention (0-2) | T4 part 1 alone | W code |
|---|---|---|---|---|
| no-text Haiku | 3 | 2 | wrong (A, rule reversed) | OK-part |
| no-text Sonnet | 4 | 2 | right | OK |
| hurried skim Sonnet (page) | 4 | 2 | right | OK |

Chance level: about 1.3/4 transfer, 0.67/2 retention.

### Open answer (item 7) coded

- Haiku: names the two bill types and that a consent bill needs 35 and an objection can be overruled; does not say
  that abstentions count against whatever motion is put, and ends on the override route. Code OK-part (no M1-M6, no MOTION).
- no-text Sonnet: bill type sets the motion; consent needs an active 35, abstentions and splits act as a no; for
  other bills only an objection, so the same abstentions let the bill through. Code OK (counting rule and bill type both present).
- Skim Sonnet: 35 for whatever motion; bill type sets the motion. Code OK.

### Items both no-text models answered correctly (likely non-discriminating)

| Sheet item | Haiku conf | Sonnet conf | Flag |
|---|---|---|---|
| 1 (T1) | 4 | 4 | likely non-discriminating, STRONG (both confidence >= 4) |
| 2 (T2) | 3 | 3 | likely non-discriminating |
| 3 (T3) | 3 | 3 | likely non-discriminating |
| 5 (R1) | 3 | 2 | likely non-discriminating |
| 6 (R2) | 3 | 4 | likely non-discriminating (one model at 4) |
| 4 (T4) | pair wrong | pair right | not flagged as a pair; part 2 alone was correct for both |

Only item 4 as a scored pair separated the two no-text models; part 1 alone was missed by Haiku only.

### Reserve swap per flagged item (items.md section 4; items.md is not changed here)

- T1 (strong flag): replace with Q1b. items.md names exactly this trigger (no-text group right as often as readers).
  Cost already logged there: the scored set loses its M2 option outside T4.
- T2: items.md lists no reserve. Recommend writing a new reserve for the committee-route proposition before the pilot;
  until then keep T2 and treat it as a ceiling item.
- T3: replace with Q3a (the listed swap if T3 fails). Q3a tests M4, which R1 also tests, so swapping both T3 and R1 would
  double M4 coverage; log the swap.
- R1: ceiling case, so Q3a per items.md; if Q3a already replaces T3, use Q3b instead (two-thirds tier), since A was
  chosen correctly by both models and the "almost nobody picks A" trigger for Q3b is a pilot rule not tested here.
- R2: no reserve listed. Expected high no-text risk confirmed (both correct, one at 4). Recommend a new item with
  non-guessable distractors, or accept R2 as a warm-up retention item outside the page-effect analysis.

All swapped-in reserves are untested blind; run them through the same blind screen before the pilot.

### Conclusion

On this sheet, simulated readers with no page reach 3/4 and 4/4 on transfer and 2/2 on retention, and the page-reading
skimmer reaches 4/4 and 2/2, so the items leave almost no room for a page effect with model readers: the no-text
Sonnet ceiling equals the skimmer's score and the open answer is coded OK for both. Five of the six scored items
(1, 2, 3, 5, 6) were answered correctly by both no-text models, with item 1 strongly flagged, so most of the set
measures prior knowledge of the 35-of-69 rule and the committee route, not the page. Only the T4 pair (Haiku wrong)
and the open answer's wording (Haiku OK-part) show any gradient. Language models carry far more world knowledge
than the target readers, so this is a screen for ceiling items, not a forecast for human novices; but the item set
as frozen should not go to a pilot without swapping T1 (Q1b), T3 (Q3a) and a new reserve for R2 and T2, and rerunning
the blind screen on the revised sheet. All of this is simulated.
