---
title: "Heat pump: machine round (simulated readers)"
date: 2026-12-03
page: ../page.html
items: ../items.md (frozen 2026-12-03)
protocol: ../../README.md sections 5.2 (no-text screen) and 7 (S1, S2)
status: SIMULATED. Not evidence of human learning.
---

# Heat pump: machine round (simulated readers)

**Everything in this file is simulated.** One model (the frontier model running this round, not a weaker
novice-role model) answered the items without the page and then in the role of three invented readers. These are
predictions to be compared later with the pilot readers and, if run, the human no-text group (README section 7, S1
and S2). They say nothing about whether the page teaches a human reader. The weaker-model novice run that README 5.2
asks for is **not** part of this round and is still open.

## 0. Method

- Items: `items.md` sections 1-2 (T1-T4, R1-R2). Answers were fixed before the key lines were read. The open answer
  W is given per reader as a sketch and coded, not scored.
- **Contamination note.** `items.md` interleaves each item with a table that names the misconception behind every
  distractor; the answering model could not read the stems without seeing these tables, so the key of every item is
  inferable by elimination. Option labels were not shuffled. For any later machine or human screen, use a stripped
  item sheet (stems and options only, shuffled).
- No-text screen: answered "as a well-educated adult from general knowledge", without the page.
- Page text: visible text of `page.html` extracted with scripts and styles removed, including figure captions, the
  "Figure n in words" long descriptions, data tables, details boxes and the sources list.
- Readers (all invented):
  - **(a) Careful persona:** Jonas, 45, plan section 1.3; reads everything including the details boxes.
  - **(b) Hurried reader:** reads headings, figures (captions and on-figure labels) and only the first sentence of
    each paragraph; skips the long descriptions and collapsed details boxes.
  - **(c) Misconception holder:** holds **M1** ("a heat pump makes heat from electricity, just more cleverly"),
    chosen as the plan's main misconception because the core-insight question (plan 1.2) is built against it
    ("without breaking the rule that energy is not created") and scenes 1 and 4 target it. Reads the page at normal
    pace but interprets it through M1. Not an M2 holder.
- Scoring: transfer 0-4 (T4 = 1 only for B + a), retention 0-2, as in `items.md` section 0.

## 1. No-text screen (S1, frontier model, simulated educated adult)

| Item | Answer | Key | Correct | Basis claimed |
|---|---|---|---|---|
| T1 | B | B | yes | common heat-pump advice: lower flow temperature is more efficient |
| T2 | A | A | yes | heat flows warm to cold; a refrigerant warmer than the air cannot take heat from it (lower confidence: an adult without the loop model could pick C) |
| T3 | C | C | yes | well-known open-fridge puzzle; motor work ends up as heat |
| T4 | B + a | B + a | yes (pair) | heat-pump-in-cold myth is widely fact-checked; absolute zero is general knowledge |
| R1 | B | B | yes | general knowledge that the compressor is the powered part |
| R2 | A | A | yes | condenser gives off heat (lower confidence for a lay adult: B or C need some knowledge to rule out) |

No-text score: transfer 4/4, retention 2/2.

## 2. Simulated readers after the page (S2)

| Item | Key | (a) careful Jonas | (b) hurried | (c) M1 holder |
|---|---|---|---|---|
| T1 predict | B | B (1) | B (1) | B (1) |
| T2 troubleshoot | A | A (1) | A (1) | **B (0)** |
| T3 apply | C | C (1) | **B (0)** | C (1) |
| T4 two-tier | B + a | B + a (1) | B + a (1) | B + a (1) |
| **Transfer (0-4)** | | **4** | **3** | **3** |
| R1 | B | B (1) | B (1) | B (1) |
| R2 | A | A (1) | A (1) | A (1) |
| **Retention (0-2)** | | **2** | **2** | **2** |
| T4 part 1 alone | B | B | B | B |

Reasoning in character (written before the key was read):

- **(a) T1** scene 11 (bigger step, less heat per joule) mapped to the water temperature; **T2** scenes 6 and 9:
  refrigerant must arrive colder than the air, and the valve is what makes it cold; **T3** scene 4 ("the joule of
  work itself, which also ends up as heat indoors") plus the fridge details box; **T4** scene 3 ruler (even -30 °C is
  243 K) plus scene 11; **R1** scene 7 ("the only place work goes into the refrigerant"); **R2** scene 8 ("the vapour
  turns back into liquid").
- **(b) T1** heading "A steeper step costs more work" and Figure 11 caption; **T2** headings "Outdoors: colder than the
  cold air" and "The expansion valve makes it cold again"; **T3** the dominant slogan "The extra heat is moved, not
  made" (Figure 4 annotation and claim line) read as "the fridge only moves heat", so B; **T4** heading "Cold air still
  holds energy" and Figure 3 caption; **R1** Figure 7 caption ("squeezes the vapour ... with work put in"); **R2**
  Figure 8 caption (heat flows out into the house) plus the "vapour -> liquid" label.
- **(c) T1** scene 11 is explicit enough to override any fixed-efficiency idea; **T2** reads the compressor as the
  part that "makes" the heat, so a weak result means the compressor has lost strength (B, the M3 option); **T3** the
  electricity becomes heat in the kitchen, so it warms (right answer, partly for the M1 reason; the item cannot tell
  this apart); **T4** scene 3 convinces him the air holds heat (M2 was never his belief); reason b is tempting ("the
  compressor has to make the heat") but contradicts "he is wrong", so a.

Open answer W (sketch per reader, coded with `items.md` section 3):

| Reader | W sketch | Code |
|---|---|---|
| (a) | It takes heat from the outdoor air, which still has energy even in frost, and the electricity's work adds to it; nothing is created. | OK |
| (b) | The heat is moved from outside, not made. | OK (partial: work not mentioned) |
| (c) | The compressor turns the electricity into heat very efficiently, and it also gets some extra heat from outside. | M1 (+ partial OK) |

## 3. Items the no-text screen answered correctly (possibly non-discriminating)

All six scored items: **T1, T2, T3, T4, R1, R2**. Per README 5.2 this is expected for a frontier model and is not a
rewrite rule; the human no-text group decides. Ranked by how strongly the simulation suggests guessability from
world knowledge:

1. **T3** (high): a known puzzle; also the item the hurried reader got wrong after reading, so the page may teach it
   less than the no-text screen suggests. Reserve Q1 is the planned swap.
2. **T1** (high): matches common installer advice; plan already marks it high risk.
3. **T4 part 1** (high), part 2 lower: the pair is harder than part 1.
4. **R1** (medium), **T2** (medium), **R2** (medium-low).

Cue leaks seen while answering (README 5.2 rewrite trigger): none in the stems and options themselves beyond the
known word echo "coldest possible temperature" between T4 a and the page (intended); the leak is the item file's
layout (section 0 above).

## 4. Observations

- **What the hurried reader missed.** Scene 4 (energy books): the fact that the work also ends up as heat indoors is in
  the second sentence and in the Figure 4 bars, while the first sentence and the bold annotation say "moved, not
  made"; the skim keeps the slogan and loses "+ work", which is exactly what T3 tests. Option B of T3 echoes the slogan,
  so it works as a page-induced lure (useful diagnostically, but the pilot should check whether readers miss T3 this
  way). Also not reached by the skim: scene 2's heat-vs-temperature sentence (second sentence), scene 9's
  boiling-point mechanism and mountain-town instance, scene 11's "COP is not a number printed on the box" (end
  sentence; the Figure 11 claim line covers it only in the long description), scene 12's "the limit comes from heat
  flowing only downhill, not from today's technology" (M5b; untested by scored items), and all details boxes
  (technical names, cooling mode and fridge, formula). Headings and captions alone carried scenes 3, 6, 7, 8, 9 and 11
  well enough for T1, T2, T4, R1, R2.
- **M1 holder.** The page did not dislodge M1 at the compressor: the reader can accept "heat comes from outside" for
  T4 and still treat the compressor as the heat source when troubleshooting (T2 B). T3 is answered right for the M1
  reason, so T3 does not separate M1 holders from the correct model; W is where M1 shows.
- **Ceiling.** All three readers scored 4/4 or 3/4 on transfer and 2/2 on retention, with a no-text score of 6/6.
  For a frontier model the simulation cannot show a page effect; the weaker-model novice run (README 5.2, S2 with
  several proficiency levels) is needed before anything is read into these numbers.
- **Comparison pending.** Baseline text not simulated in this round; no page-vs-baseline difference is estimated.
