---
title: "German federal legislation: machine round (simulated readers)"
date: 2026-12-03
page: ../page.html
items: ../items.md (frozen 2026-12-03)
protocol: ../../README.md sections 5.2 (no-text screen) and 7 (S1, S2)
status: SIMULATED. Not evidence of human learning.
---

# German federal legislation: machine round (simulated readers)

**Everything in this file is simulated.** One model (the frontier model running this round, not a weaker
novice-role model) answered the items without the page and then in the role of three invented readers. These are
predictions to be compared later with the pilot readers and, if run, the human no-text group (README section 7, S1
and S2). They say nothing about whether the page teaches a human reader. The weaker-model novice run that README 5.2
asks for is **not** part of this round and is still open.

## 0. Method

- Items: `items.md` sections 1-2 (T1-T4, R1-R2). The open answer W is given per reader as a sketch and coded with
  `items.md` section 3, not scored.
- **Contamination note (stronger than in the heat-pump round).** `items.md` prints a `**Key:**` line directly under
  the options of every item, followed by a table naming the misconception behind each distractor. The answering model
  read the file in one pass, so **the keys were seen before any answer was given**; the instruction to answer before
  seeing the key could not be followed. Every answer below is therefore a role-played answer, written to be honest to
  the character, not a blind one. For any later machine or human screen, use a stripped item sheet (stems and options
  only, shuffled, no keys or tables).
- No-text screen: two columns. (1) The model's own world knowledge, as the README asks to log. (2) A role-played
  well-educated adult outside Germany (no German civics, knows what a parliament, coalition and federal state are),
  answering from general knowledge. Column 2 is a frontier model playing a novice, not the weaker model README 5.2
  recommends.
- Page text: visible text of `page.html` with scripts and styles removed, including headings, on-figure labels,
  figure captions, the "Figure n in words" long descriptions, the vote tables, details boxes, the sandbox panels and
  the sources list. Note: the paragraph that states the sandbox's two answers in prose before Figure 6 is
  `no-js-only`; with scripts on, readers see the answers only in the collapsed "Answers" box.
- Readers (all invented):
  - **(a) Careful persona:** the plan's named reader (plan 1.3): an English-speaking adult who follows news about
    Germany but did not grow up with its institutions, carries a US/UK two-chamber model, start level 2/10. Reads
    everything, opens the details boxes, uses the sandbox goals.
  - **(b) Hurried reader:** reads the headline, section headings, figures (sentence titles, on-figure labels,
    captions) and only the first sentence of each paragraph; skips the long descriptions, collapsed details boxes and
    the sandbox.
  - **(c) Misconception holder:** holds **M2** ("abstaining is neutral; only votes cast count; 31 yes and 0 no should
    pass"). Chosen as the plan's main misconception because the headline, the scene-1 hook and the core insight
    (plan 1.2: "silence means no ... silence means yes") are built against it and scenes 1, 5 and 6 target it; M1
    (senate) is the other wrong model the plan makes fail (scene 3) and would be the alternative choice. Reads at
    normal pace, interprets through M2. Not an M1 or M5 holder.
- Scoring: transfer 0-4 (T4 = 1 only for A + b), retention 0-2, as in `items.md` section 0.

## 1. No-text screen (S1, simulated)

| Item | Key | (1) model world knowledge | (2) role-played educated adult, no German civics | Basis claimed in (2) |
|---|---|---|---|---|
| T1 predict | B | B (correct) | **A (wrong)** | 33 to 6 looks like a clear majority; nothing suggests abstentions count against |
| T2 troubleshoot | B | B (correct) | B (correct, low confidence) | "mediation committee" reads like a US conference committee whose version both chambers vote on; A (the senate model) is the close alternative |
| T3 apply | A | A (correct) | **C (wrong)** | 37 is more than half of 69, so the party seems to control a majority for anything |
| T4 two-tier | A + b | A + b (correct) | **C + a (wrong)** | a 2-2 split looks like it cancels out |
| R1 retention | B | B (correct) | **A (wrong, coin flip)** | "majority" read as the ordinary majority of those voting |
| R2 retention | A | A (correct) | A (correct) | the only option that sounds like a reason for the states to have a say |

No-text scores: (1) transfer 4/4, retention 2/2. (2) transfer 1/4, retention 1/2.

Column (1) reflects that the frontier model knows GG Art. 52(3) (35 of 69), the split-coalition abstention practice,
the Vermittlungsausschuss and the Kanzlermehrheit; per README 5.2 this is expected and is not a rewrite rule.

## 2. Simulated readers after the page (S2)

| Item | Key | (a) careful persona | (b) hurried | (c) M2 holder |
|---|---|---|---|---|
| T1 predict | B | B (1) | B (1) | B (1) |
| T2 troubleshoot | B | B (1) | B (1) | B (1) |
| T3 apply | A | A (1) | **C (0)** | A (1) |
| T4 two-tier | A + b | A + b (1) | A + b (1) | A + b (1) |
| **Transfer (0-4)** | | **4** | **3** | **4** |
| R1 | B | B (1) | B (1) | B (1) |
| R2 | A | A (1) | A (1) | A (1) |
| **Retention (0-2)** | | **2** | **2** | **2** |
| T4 part 1 alone | A | A | A | A |

Reasoning in character:

- **(a) Careful persona.** **T1** scene 5: "35 votes for it, counted against all 69"; 33 < 35, the 6 against change
  nothing. **T2** scene 3 ("accept or reject that text only as it stands, as a whole, never part of it") rules out A
  and C; scene 7 (committee proposes, Bundestag then Bundesrat vote again) gives B. **T3** scene 5 (a split coalition
  abstains) turns "refuses to agree" into abstention: 69 - 37 = 32 < 35, so consent fails; scene 6 ("an objection
  ... needs 35 votes for it"; "nobody votes to object") means abstentions cannot produce an objection; the sandbox goal
  "make an objection succeed" made this concrete. **T4** Figure 6 caption ("abstentions count against consent in
  version A and against an objection in version B"); the Brandenburg details box rules out a. **R1** scene 8 ("more
  than half of all its members, not just of those in the room"). **R2** scene 4 and Figure 4.
- **(b) Hurried reader.** **T1** headline ("silence ... means no"), Figure 5 title "Abstaining counts like voting
  no" and label "35: needed for any decision". **T2** heading "Yes or no, never 'yes, but'", Figure 3 labels "edits a
  line: not possible", "No pen. No return trip.", Figure 7 title "The mediation committee is the only way to change
  the text." **T3** (low confidence) the skim kept the slogan "Abstaining counts like voting no" and the number 35;
  the party's 37 votes are more than 35, and if its states abstain that counts like "no", so it seems able to stop
  anything: C. The sentence that the objection itself needs 35 votes *for* it is the second sentence of scene 6's
  first paragraph and was not read; Figure 6's caption carries it, but T3 asks it in a new shape (a party, not
  states) and the slogan won. **T4** comes after T3; its options lay out the two-sided rule, which matches the
  headline ("for some bills ... no; for the rest ... yes"), and reason b matches "35: needed for any decision": A + b.
  **R1** Figure 8 labels "with 35 to 45 votes: a majority of all its members" and title "absent members count
  against it". **R2** Figure 4 title "Whether the states have to carry it out decides what the Bundesrat may do."
- **(c) M2 holder.** The page meets him at his belief three times: the scene-1 puzzle (31 to 0, failed), the
  crossed-out "wrong model: count only the votes cast" bar of Figure 5, and the scene-5 "Notice" paragraph ("If you
  expected the abstentions not to count, you were using the Bundestag's rule"). He accepts the rule for consent bills.
  **T1** B, with medium confidence: option A is his old belief in almost the page's words, and the item differs from
  the page in having 6 votes against, but the page's 35-of-69 bar decides it. **T2** B (M1 was never his belief).
  **T3** A: for objection bills his old intuition ("abstentions do nothing") gives the right answer, so no conflict.
  **T4** part 1 A; part 2: c is his old belief, explicitly crossed out in Figure 5, so b. **R1** B: scene 8 says it
  directly; his "only votes cast" habit is pre-empted there ("not just of those in the room"). **R2** A.

Open answer W (sketch per reader, coded with `items.md` section 3):

| Reader | W sketch | Code |
|---|---|---|
| (a) | The bill type decides what the Bundesrat votes on, consent or an objection, and either needs 35 of all 69 votes for it; abstaining states therefore count against consent but also against an objection. | OK |
| (b) | It depends on whether the states have to carry out the law: for those bills silence means no, for the others it means yes. | OK-part (bill types, no counting rule) |
| (c) | For consent bills the abstentions count as no, so it fails; for other bills the abstentions just don't count, so no objection forms and the bill passes. | OK-part; M2 residue ("don't count") on the objection side |

## 3. Items the no-text screen answered correctly (possibly non-discriminating)

- **Model world knowledge (column 1): all six scored items, T1, T2, T3, T4, R1, R2.** Expected for a frontier model on
  a well-documented constitution (README 5.2); not a rewrite rule. The human no-text group decides.
- **Role-played educated adult (column 2): T2 and R2.** These are the flags that matter more for this item set:
  1. **R2** (high): A is the only option that gives the states a reason to be asked; the plan already marks it high
     risk. Its distractors are invented and stand for no misconception, so a guessable R2 measures little.
  2. **T2** (medium): "mediation committee ... both chambers vote again" matches a conference-committee model that
     an educated US reader may bring. A (the M1 senate option) is the main competitor; the pilot's choice rates for
     A and C decide whether T2 separates readers.
  3. **R1** (watch): the role-play chose A, but as a coin flip between two plausible "majority" readings; a
     news-reading reader who knows "Chancellor majority" answers B without the page (items.md: medium risk).

Cue leaks seen while answering (README 5.2 rewrite trigger): none in stems and options beyond the known, ordered one
(T4 part 2 b states the 35-of-69 rule that T1 and T3 need; T4 is last among transfer items). In the hurried
reader's simulation T4's options did cue the rule, which confirms that the order T3 before T4 matters. The leak
that invalidates blind machine answering is the item file's layout (section 0).

## 4. Observations

- **What the hurried reader missed.** The skim kept the headline, every section heading, every figure title and the
  key on-figure labels, which carried scenes 1, 3, 4, 5, 7 and 8 well enough for T1, T2, R1 and R2. Not reached:
  - Scene 5: "when the coalition partners disagree, the state abstains" and "casts them as one block" are the third
    and fourth sentences of the first paragraph; only the Figure 5 label "10 split coalitions abstain" carries the
    abstention practice. The President-counts-only-the-for-votes sentence and the Brandenburg details box (M5) were
    skipped.
  - **Scene 6 (the core asymmetry):** "an objection, like every Bundesrat decision, needs 35 votes for it" (second
    sentence) and "The abstentions that blocked the first bill let the second through" (last sentence) were not read;
    the sandbox and its goals were not used. Only the Figure 6 caption and the verdict panels carry the point. Combined
    with the unqualified Figure 5 title "Abstaining counts like voting no", this produced the MOTION error the items
    file predicted for scene 6 (abstention = "no" against the bill, applied to an objection vote) and cost T3. Worth
    watching in the pilot: Figure 5's title could say what the "no" is a no to.
  - Scene 3: the whole-bill rule ("as a whole, never part of it") is the fourth sentence; Figure 3 covers it.
  - Scene 7: the objection-bill order (committee within three weeks, objection only afterwards) sits in a paragraph
    whose first sentence ("the order is stricter than the source text says") does not state it; the details box on
    who may call the committee was skipped. Untested by scored items.
  - Scene 8: the override rule is the second sentence; the figure labels carry it fully.
  - Scene 9: the "odd consequence" (propose, then reject after a state election) is in the last paragraph and on a
    figure label; untested by scored items (M6 is coded in W only).
- **M2 holder.** The page dislodges M2 for consent bills in this simulation, but the items cannot see whether M2
  survives on the objection side, because there M2 and the correct model give the same answer (T3 A, Figure 6 version
  B). Only T1 A and T4 c/C detect M2, and both are consent-side. W is where a residue shows ("abstentions just don't
  count"). Reserve Q1b would not separate M2 either (items.md notes this).
- **Ceiling.** Readers scored 4/4, 3/4, 4/4 on transfer and 2/2 on retention against a model no-text score of 6/6.
  The role-played novice no-text score (1/4, 1/2) is the more informative baseline but is a frontier model's guess at
  a novice, not data. The simulation cannot show a page effect; the weaker-model novice run and the human no-text
  group are needed before anything is read into these numbers.
- **Comparison pending.** Baseline text not simulated in this round; no page-vs-baseline difference is estimated.
