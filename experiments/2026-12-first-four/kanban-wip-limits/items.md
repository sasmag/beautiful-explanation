Status: frozen 2026-12-03 (item freeze, README step 2). Changes after this date only after the pilot, logged at the
end of this file. **Not given to the renderer or to the rubric reviewer** (README steps 3 and 5).

# Comprehension items: Kanban and work-in-progress limits

Page: [plan.md](plan.md) (approved by owner with changes, 2026-12-03). Format: the
[recommended minimal protocol](../../../wiki/syntheses/strand-measuring-explanations.md#recommended-minimal-protocol-for-this-project)
of the measuring-explanations strand, as applied in the [experiment README](../README.md#5-measuring-comprehension):
4 transfer items (three options; one predict, one troubleshoot, one apply to a new case, one two-tier misconception
item), 2 retention items, 1 open "why" answer (diagnostic), reserves. Misconception IDs (M1-M7) and their evidence
status are those of [plan section 1.5](plan.md#15-likely-misconceptions-of-this-reader), from research block RB1
([Kanban and flow misconceptions](../../../wiki/concepts/kanban-and-flow-misconceptions.md),
[stock-flow failure](../../../wiki/concepts/stock-flow-failure.md)). The only measured answer shares are from
students on stock-flow tasks (Cronin, Gonzalez and Sterman 2009; Booth Sweeney and Sterman 2000); the Kanban-specific
beliefs are practitioner claims without prevalence data. That Mara-like readers hold any of them is (A).

**(A)** marks an assumption of this item set.

## 0. Administration

- **When:** right after reading and after the liking ratings (README section 6), with the page removed.
- **Order:** T1, T3, T2, T4 (one per screen, no going back), then R1, R2, then W. T2 comes after T1 because T2's key
  states two averages computed from a pile and a rate, which could hint at T1's calculation (leave-one-out, by hand);
  T4 is last among the transfer items because its reason tier states the "a full column shows where work is stuck"
  rule that T3 needs. Retention comes after transfer because R1 and R2 describe page content.
- **T4 on two screens:** part 1 alone; then part 2 with the part-1 answer shown but not changeable (same handling as
  the opportunity-cost items, so the reasons cannot cue part 1).
- **Options:** shuffled per reader, within each tier of T4 (A: shuffling is enough to remove position cues).
- **Scoring:** transfer 0-4 (primary; T4 scores 1 only for B + a); retention 0-2 (secondary, reported separately);
  W not scored, coded. T4 part 1 is also recorded alone.
- **Pilot only (RB3):** T4 part 1 is followed by a free-text "because ..." box before the reason options are shown.
  Reasons that two or more of the five pilot readers give, and that are not among a-c, are added as reason options
  (replacing the least chosen distractor) before any crowd round, and logged below.
- **Crowd round only (RB3; the round itself is decided after the pilot, owner answer G4/G7):** after T4, one
  confidence rating, "How sure are you of your two answers?" (5-point, "not at all sure" to "completely sure").
- **Prompt proximity (RB2; [prompt-item overlap](../../../wiki/concepts/prompt-item-overlap.md)).** This page keeps
  its prompts (owner answer G11: one of the two pages with a prediction prompt): the scene-1 prediction (two boards,
  8 and 24 in progress, 4 finished per week), the scene-4 own-board prompt, the scene-7 why-prompt (an empty column
  points at the step before it) and the two scene-10 recall prompts (which items count as WIP; starting 2 more a week
  than you finish). Tags:

| Item | Near which prompt | Tag for the RB2 analysis |
|---|---|---|
| T1 | scene-1 prediction (time from a pile and a rate) and the scene-10 recall prompt "which items count as WIP" | **prediction-near**, recall-near |
| T2 | scene-1 prediction (same Little's-law question, now with a shrinking pile) | **prediction-near** |
| T3 | scene-7 why-prompt (empty column, step before) | prediction-far, why-prompt-near |
| T4 | scenes 6-8 (stop signal, the "won't we deliver less?" objection); no prompt asks it | prediction-far |
| R1, R2 | scene 6 (R1), scene 8 slider (R2) | retention |
| W | scene 8 objection (M2 voiced on the page) | diagnostic |

  Report page-minus-baseline for prediction-near (T1, T2) and prediction-far (T3, T4) items separately. With the
  logged prediction choice (README section 8), check whether a wrong guess predicts the matching distractor:
  "about the same on both" -> T2 A; "B, because more is moving" -> T4 A or b; "A, a little sooner" -> no matching
  distractor (records a weak form of the right model). Correlational, (A).

## 1. Transfer items (scored, 0-4)

### T1 (apply to a new case)

> A support team's board shows 12 tickets being worked on and 24 more in a "waiting for review" column. All of them
> have been started and none finished. The team closes about 9 tickets a week, and the board has looked like this
> for months. On average, about how long does a ticket take from start to finish?

- A) About 1.3 weeks.
- B) About 4 weeks.
- C) It cannot be estimated without timing each ticket.

**Key:** B (36 / 9). Waiting tickets are work in progress (input K3, page scene 2); average time = items in progress
/ items finished per week (input L1, L4; page scene 4). "Has looked like this for months" meets the conditions under
which the law holds approximately: WIP about the same at the start and end of the window, its age not drifting
(Little and Graves 2008, [note](../../../raw/experiment-research/little-graves-2008-littles-law-chapter.md)).

| Option | Stands for | Evidence status (RB1) |
|---|---|---|
| A | M3: only items being worked on count (12 / 9) | **plausible only**: no source states this belief; this item is its check |
| C | "cannot be determined" from counts and rates | measured analogue: 17 % (most) and 25 % (fewest) of MIT graduate students said the stock "cannot be determined" on the department-store task (Cronin, Gonzalez and Sterman 2009, [note](../../../raw/experiment-research/cronin-gonzalez-sterman-2009-stock-flow-failure.md)) |

- *Transfer step:* new domain (support tickets), new numbers, and the waiting items sit in their own column, not in a
  "ready" sub-column as on the page.
- *Numbers:* 12, 24, 9; result 4 weeks. 24 is a page number (board B's pile) but appears here as the waiting part
  only; the keyed result is not the prediction's revealed 2 or 6 weeks.
- *No-text risk:* medium (A): anyone who knows Little's law answers it.

### T2 (predict)

> A team has 42 items in progress and finishes about 6 a week; the pile has been that size for months. It then stops
> starting new items until only 15 are in progress, and from then on starts one only when one is finished. Over the
> following months it still finishes about 6 a week. Over those months, how long does an item take from start to
> finish on average, compared with before?

- A) About the same, because the team's pace has not changed.
- B) Less than half as long: about 2½ weeks instead of 7.
- C) It cannot be said in advance; it depends on each item's work.

**Key:** B (42 / 6 = 7 weeks before; 15 / 6 = 2.5 weeks after). The stem states the later averages (pile 15, output
6 a week, over months), so the key applies Little's law to a measured period, not as a forecast (Vacanti 2018,
[note](../../../raw/experiment-research/vacanti-2018-littles-law-for-professional-scrum-with-kanban.md); Little and
Graves 2008: "observing and measuring not forecasting"). Page scenes 1, 4 and 8.

| Option | Stands for | Evidence status (RB1) |
|---|---|---|
| A | M1, time form: time is set by the team's pace, not by the pile in front of a new item | practitioner claim (Vacanti 2018: managers start more work when cycle times are long; DORA, [note](../../../raw/experiment-research/dora-wip-limits-capability-page.md)); not measured |
| C | "cannot be determined" plus M6 (the law needs equally sized items) | "cannot be determined" measured as above (17-27 %, Cronin et al. 2009); M6 a practitioner claim ("Most people assume", Vacanti 2018) |

- *Changed at freeze:* the stem's contradiction is fixed ("starts a new item only when one is finished" kept the pile
  at 30, so it could not shrink to 10; RB1). Option C was "Somewhat longer, because the team now has less work in hand"
  (M2, no source for this form; RB1). The numbers were 30 -> 10 at 5 a week (key "roughly 2 weeks instead of 6"),
  which equalled the scene-1 reveal (RB2); now 42 -> 15 at 6 a week, key 7 -> 2½ weeks.
- *Overlap with T1 C:* both offer "cannot be determined" on different numbers; accepted, because it is the best
  documented wrong answer pattern and the two items test it in two forms (A).
- *No-text risk:* medium (A).

### T3 (troubleshoot)

> A board has three steps with WIP limits. Build (limit 4) holds 4 items, all finished and waiting to move on. Test
> (limit 3) holds 3 items, all being tested. Release (limit 3) is empty. Where is the bottleneck right now?

- A) Build: its column is full.
- B) Test: work stops both before and after it.
- C) Release: nothing is happening there.

**Key:** B. A full column with blocked finished work before it and an empty column after it marks the step that holds
the work up (input K6-K7; page scenes 6-7). Wikipedia's article on production bottlenecks names both signs (queues
before the bottleneck, idle steps after it), while warning that the longest queue is "usually" but not always the
bottleneck ([note](../../../raw/experiment-research/wikipedia-en-bottleneck-production.md)).

| Option | Stands for | Evidence status (RB1) |
|---|---|---|
| A | M3-type: a column full of waiting items read as the busy step | **plausible only** |
| C | an empty column read as the problem rather than as the sign of a problem upstream | **not documented**; kept as a plausible distractor |

- *Transfer step:* new step names, three columns instead of the page's example, and the reader must combine both
  signs (blocked before, starved after) that the page shows in two separate panels.
- *No-text risk:* low to medium (A).

### T4 (two-tier misconception item)

> A design team has a limit of 2 on its review column, and the column is full; both drafts in review are being worked
> on. A designer finishes a draft but cannot move it into review.

*Part 1 (own screen). What should she do first?*
- A) Start her next draft, so that she stays productive.
- B) Help get one of the reviews finished.
- C) Ask for the review limit to be raised, so the draft can move.

*Part 2 (next screen). Which reason best supports your answer?*
- a) A full column shows where work is stuck; finishing work there lets items flow again.
- b) Starting more drafts makes the team deliver more each week.
- c) A limit that stops someone is set too low and costs the team output.

**Key:** B + a, scored 1 only as a pair. The review step is working at its limit, so output is set there; a designer
who helps it does not lower output, and one who starts another draft only adds to the pile in front of it (input
K6-K7; page scenes 6-8; DORA: do not relax limits when people are idle, help where the work is waiting).

| Option | Stands for | Evidence status (RB1) |
|---|---|---|
| A, b | M1: starting more means delivering more | practitioner claim (Vacanti 2018; DORA "rookie managers"); the accumulation half measured in students (Booth Sweeney and Sterman 2000, [note](../../../raw/experiment-research/booth-sweeney-sterman-2000-bathtub-dynamics.md)) |
| C, c | M2: a limit that stops someone costs output | practitioner concern (DORA; Ahmad et al. 2014, [note](../../../raw/experiment-research/ahmad-2014-kanban-usage-survey-finnish-companies.md)); **partly true** in field data (Sjøberg 2018, abstract, [note](../../../raw/experiment-research/sjoberg-2012-kanban-vs-scrum-and-2018-wip-study.md)). It is wrong here only because the stem says the review step is busy; c is keyed wrong for this case, not in general |

- *Changed at freeze:* reason b was "Every new draft adds to what the team will deliver in the end", which is arguably
  true (the draft is delivered eventually) and broke the one-best-answer rule (RB1). The stem now says that both
  reviews are being worked on, so the bottleneck keeps working and M2 is wrong in this case only.
- *Note:* the stem gives no reason why she could not help; the first version accepted "wait" if she cannot.
- *No-text risk:* medium (A): "stop starting, start finishing" is a common slogan.

## 2. Retention items (scored separately, 0-2)

### R1

> In the page's example, what happened while the deployment column held five epics, its limit?

- A) An urgent sixth epic was let in anyway.
- B) No epic could move into deployment until one was delivered.
- C) Finished epics skipped deployment and went straight to delivered.

**Key:** B (page scene 6; input K6). A and C are invented distractors (rule-breaking readings), not misconceptions.

### R2

> On the page's toy team, what happened when the WIP limit was set below the knee of the curve?

- A) Items were finished faster and output rose.
- B) Output stayed the same and waiting time grew.
- C) Fewer items were finished, because the slowest step ran out of work.

**Key:** C (page scene 8). A = "lower is always better" (**plausible only**; not documented as a belief; DORA advises
lowering limits while they are easy); B = what happens above the knee.

## 3. Open diagnostic answer (not scored)

**W.** A colleague says: "A WIP limit just makes people sit idle, so we'd deliver less." In one or two sentences, what
would you answer? Paste disabled.

**Codes** (one answer can carry several):

| Code | What the answer says |
|---|---|
| OK-BOTTLENECK | output is set by the slowest step; people idle elsewhere cost no output as long as that step keeps working |
| OK-HELP | people who are stopped can help where the work is stuck |
| OK-WAIT | a smaller pile means each item waits less (Little's law, in any words) |
| OK-TOO-LOW | concedes that a limit set too low starves the slowest step and does cost output (the true half of M2) |
| M1 | more started means more delivered; busy people produce more |
| M2 | agrees that the limit costs output, without the condition that the slowest step keeps working |
| M3 | waiting work does not count, or is not a cost |
| M4 | the limit makes every item faster by a fixed ratio (Little's law as a promise) |
| M5 | a board is enough; limits are optional |
| M6 | the argument does not work because items differ in size |
| M7 | the pile is worst when starts exceed finishes by the most |
| CANNOT | it cannot be said without more data or timing each item |
| NEW | a wrong idea not on the list (quote it) |
| NONE | no reason given |

Coding by one human on all pilot answers; an LLM coder only after agreement is checked on at least 30 answers
(strand section 5; the count is (A)). M2 is coded only when the answer ignores whether the bottleneck keeps working
(RB1: M2 is partly true).

## 4. Reserve items (swap in if an item fails the pilot)

**Q4 (first reserve; M4; swap in for T2 if T2 hits the ceiling, or for any item read differently from its key).** A
manager says: "Little's law proves that if we halve our WIP limit, every item will be finished in half the time."
Which is right?
- Right: the law ties each item's time directly to the WIP. *(M4: documented as a practitioner-reported misuse,
  Vacanti 2018; Little and Graves 2008)*
- Wrong: the law is about customer queues, not about work items. *(misses L3; invented, plausible only)*
- Wrong: it is about averages, and holds only if output stays the same. *(key; input L1; page scenes 8-9)*

**Q7 (second reserve; M7, "cannot be determined"; the best-documented distractors in this plan).** A team starts 7, 9,
7, 4, 3 and 2 items in six successive weeks and finishes 5 items each week. At the end of which week were the most
items in progress?
- At the end of week 2. *(M7: the peak placed at the largest gap between starts and finishes; 29-30 % on the
  department-store task, Cronin et al. 2009)*
- At the end of week 3. *(key: net +2, +4, +2, then -1, -2, -3; the pile grows as long as starts exceed finishes)*
- It cannot be told without the number at the start. *("cannot be determined", 17-27 %, Cronin et al. 2009; the
  starting number only shifts every week by the same amount)*

Paraphrases the department-store task on a board. Swap in for T3 or T1 if either fails; it adds the stock-flow error
that the scored set covers only through the page's scene 3.

**Q2 (third reserve; M1; single part).** A team starts 10 items a week while finishing 6. What happens over the next
two months to the time a newly started item takes? Three options: it stays the same, because output is unchanged
(M1); it keeps growing, because the pile in front of new items grows by 4 a week (key); it falls, because more items
are moving (M1, strong form). Use only if the scene-10 recall prompt is changed, because the prompt asks the same
question with other numbers.

**Q6 (fourth reserve; systems within systems).** On average 21 items sit in a team's "review" column, and 7 leave it
per week. About how long does an item spend in review? About 3 weeks (key; input L3); about a third of a week (count
and rate inverted; invented); it cannot be said for a single column (misses L3; relative of "cannot be determined").
Numbers changed at freeze from 5 and 5, which were the page's scene-5 example.

## 5. Specification grid (RB3)

| Item | Proposition tested | Page scene(s) | Type | Options -> misconception |
|---|---|---|---|---|
| T1 | waiting items are WIP; average time = WIP / output | 2, 4 | transfer: apply | A M3, C "cannot be determined" |
| T2 | a smaller pile at the same output means a shorter average time, by the ratio of the piles | 1, 4, 8 | transfer: predict | A M1 (time form), C "cannot be determined" / M6 |
| T3 | the bottleneck is where work stops before and runs dry after | 6, 7 | transfer: troubleshoot | A M3-type, C not documented |
| T4 | when a limit stops you and the bottleneck is busy, help there; starting more only grows the pile | 6, 7, 8 | transfer: two-tier | A/b M1, C/c M2 |
| R1 | a full column admits nothing until one item leaves | 6 | retention | invented |
| R2 | below the knee, output falls because the slowest step starves | 8 | retention | A plausible only, B above-knee case |
| W | a limit costs output only if it starves the slowest step | 8 | diagnostic | codes above |

Misconceptions covered by a scored item: M1 (T2 A, T4 A/b), M2 (T4 C/c), M3 (T1 A, T3 A), "cannot be determined"
(T1 C, T2 C), M6 (T2 C, in part). M4 is covered only by reserve Q4 and by R2 A, M7 only by reserve Q7, M5 only in W;
all three are coded in W.

## 6. Constraints the freeze puts on the page

The renderer gets these at the top of plan section 4, not the items:
- No support, ticket or design-team example, and no columns named review, build, test or release (T1, T3, T4); the
  running board keeps the input's steps (development, feature acceptance, deployment).
- No worked example of a pile shrinking over weeks with numbers; scene 8's slider is the only place where the pile gets
  smaller (T2).
- No week-by-week series of different start counts; scene 3 keeps a constant 6 started per week (Q7).
- No per-column calculation other than scene 5's (5 in deployment, 5 leaving per week) (Q6).
- No worked numbers beyond the storyboard's, so that the item numbers (9, 12, 15, 21, 36, 42; 2½ and 7 weeks; limits 2,
  3, 4) stay off the page.

## 7. Screening status at freeze

| Check | Status |
|---|---|
| Haladyna lint (LLM critic) | not run; run before the pilot (README 5.2) |
| Option lengths, no word echo between stem and key | checked by hand at freeze; T2 C shortened; T4 C shortened by one word; Q4 options rebalanced so the key is not the longest |
| Numbers differ from the page's | yes for the keyed results (T1 4 weeks, T2 7 and 2½ weeks); T1 uses 24 as its waiting count; retention items ask what the page said |
| Leave-one-out | by hand: order T1, T3, T2, T4; T4's reasons only after part 1 and after T3; W's stem states M2, which T4 C/c also states, but W comes last |
| No-text screen, model (frontier and weaker novice role-play) | not run |
| Human no-text group | round 2, if run (owner answer G4/G7: decided after the pilot); until then the pilot ceiling rule applies |

## 8. Change log

- 2026-12-03, freeze. From plan section 3 (revised 2026-12-03) with the RB1 proposals of the former plan section 3.7
  and the RB2 and RB3 proposals applied:
  - **T1:** unchanged; option C relabelled from "does not know the law" to the measured "cannot be determined" pattern;
    option A labelled plausible only (RB1).
  - **T2:** stem contradiction fixed and later averages stated (RB1); option C replaced by "It cannot be said in
    advance; it depends on each item's work" (RB1); numbers changed from 30 -> 10 at 5 a week (key 6 -> 2 weeks, the
    scene-1 reveal) to 42 -> 15 at 6 a week (key 7 -> 2½ weeks) (RB2).
  - **T3:** unchanged; C labelled not documented (RB1).
  - **T4:** reason b reworded (RB1); stem now says both reviews are being worked on, so that c is wrong for this case
    (RB1, M2 partly true); part 2 on its own screen; option C shortened.
  - **R2:** option A labelled plausible only (RB1).
  - **W:** codes M6, M7, CANNOT added (RB1); OK split into four codes, OK-TOO-LOW for the true half of M2.
  - **Reserves:** Q4 written as three-option multiple choice and made the first swap-in (RB1); Q7 added (RB1, numbers
    changed from the proposal's 8, 10, 7, 5, 4, 3 against 6 to 7, 9, 7, 4, 3, 2 against 5, so no week uses the page's
    6 starts); Q2 written out; Q6 numbers changed off the page's scene-5 example.
  - **Administration:** prompt-proximity tags and the prediction-to-distractor mapping (RB2); pilot free-text tier and
    crowd confidence rating for T4, specification grid (RB3).
