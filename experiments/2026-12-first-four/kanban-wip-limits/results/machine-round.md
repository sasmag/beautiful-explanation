---
title: "Kanban and WIP limits: machine round (simulated readers)"
date: 2026-12-03
page: ../page.html
items: ../items.md (frozen 2026-12-03)
protocol: ../../README.md sections 5.2 (no-text screen) and 7 (S1, S2)
status: SIMULATED. Not evidence of human learning.
---

# Kanban and WIP limits: machine round (simulated readers)

**Everything in this file is simulated.** One model (the frontier model running this round, not a weaker
novice-role model) answered the items without the page and then in the role of three invented readers. These are
predictions to be compared later with the pilot readers and, if run, the human no-text group (README section 7, S1
and S2). They say nothing about whether the page teaches a human reader. The weaker-model novice run that README 5.2
asks for is **not** part of this round and is still open.

## 0. Method

- Items: `items.md` sections 1-2 (T1-T4, R1-R2). Stems and options were printed with the key lines filtered out.
  The open answer W is given per reader as a sketch and coded with `items.md` section 3, not scored.
- **Contamination note.** Before the no-text answers were fixed, a search over `items.md` for where the keys sit
  printed several key lines (T1 "Key: B (36 / 9)", T2 "Key: B", T3 "Key: B", T4 "B + a", R1 "Key: B", R2 "Key: C"),
  and section 0 of `items.md` (administration, read for the order) names the M-label of some distractors (for example
  "B, because more is moving" -> T4 A or b). The no-text screen below is therefore **not blind**; the answers are the
  ones the model reports it would have given from general knowledge, but that cannot be verified. Option labels were
  not shuffled. As noted for the heat-pump round, any later machine or human screen needs a stripped item sheet
  (stems and options only, shuffled, no key or distractor tables).
- No-text screen: answered "as a well-educated adult from general knowledge", without the page.
- Page text: visible text of `page.html` extracted with scripts and styles removed, including figure captions, on-figure
  labels, the "Figure n in words" long descriptions, data tables, details boxes, prompts with their answers and the
  sources list.
- Readers (all invented):
  - **(a) Careful persona:** Mara, 38, software team lead (plan section 1.3); comfortable with averages and rates,
    has heard "limit WIP" and sees it as a rule that makes people sit idle; reads everything including details boxes,
    answers the scene-1 prediction and the prompts.
  - **(b) Hurried reader:** reads headings, figures (on-figure claim lines, labels, captions) and only the first
    sentence of each paragraph; skips the "Figure n in words" descriptions, data tables, collapsed details boxes and
    prompt answers.
  - **(c) Misconception holder:** holds **M1** ("if we start more, we finish more; busy people produce"), chosen as
    the plan's main misconception because the core insight (plan 1.2) is built against it and the scene-1
    predict-then-reveal and scene 3 target it. Reads at normal pace but interprets through M1, and the belief is
    assumed to survive one reading (a worst case, (assumption)).
- Scoring: transfer 0-4 (T4 = 1 only for B + a), retention 0-2, as in `items.md` section 0.

## 1. No-text screen (S1, frontier model, simulated educated adult; not blind, see section 0)

| Item | Answer | Key | Correct | Basis claimed |
|---|---|---|---|---|
| T1 | B | B | yes | Little's law: (12 + 24) / 9 = 4 weeks; queueing is general knowledge for a frontier model (lower confidence for a lay adult: A, counting only the 12 being worked on, or C) |
| T2 | B | B | yes | 42 / 6 = 7, 15 / 6 = 2.5 weeks; a shorter queue at the same exit rate means a shorter wait (a lay adult could pick A, "pace unchanged") |
| T3 | B | B | yes | common-sense flow reading: upstream full of finished work, downstream empty, middle full and busy |
| T4 | B + a | B + a | yes (pair) | lean/Kanban folklore "stop starting, start finishing"; a lay adult with a productivity habit could pick A (+ b) |
| R1 | B | B | yes | follows from what any WIP limit means: no entry while the column is at its limit |
| R2 | C | C | yes | "below the knee" implies starving the constraint; general operations knowledge |

No-text score: transfer 4/4, retention 2/2.

## 2. Simulated readers after the page (S2)

| Item | Key | (a) careful Mara | (b) hurried | (c) M1 holder |
|---|---|---|---|---|
| T1 apply | B | B (1) | B (1) | B (1) |
| T2 predict | B | B (1) | B (1) | **A (0)** |
| T3 troubleshoot | B | B (1) | **A (0)** | B (1) |
| T4 two-tier | B + a | B + a (1) | B + a (1) | **A + b (0)** |
| **Transfer (0-4)** | | **4** | **3** | **2** |
| R1 | B | B (1) | B (1) | B (1) |
| R2 | C | C (1) | C (1) | C (1) |
| **Retention (0-2)** | | **2** | **2** | **2** |
| T4 part 1 alone | B | B | B | A |

Reasoning in character (written before the key lines were consulted for scoring; see the contamination note):

- **(a) T1** scene 2 (waiting items count; the 9 + 1 server example) plus scene 4's formula: 36 / 9 = 4 weeks.
  **T2** scene 4's formula applied twice; the stem says the new pile and the rate held for months, which meets
  scene 9's conditions (nothing lost, pile about the same size at start and end), so the averages may be computed;
  the "What Little's law does not promise" section made her briefly consider C, but the stem asks about averages,
  not one item. **T3** scenes 6-7: a column full of finished work that cannot move is the stuck step's victim (like
  feature acceptance's ready epics in Figure 6), and an empty column points at the step before it (scene-7 prompt);
  Test is full and working, so Test. **T4** scene 6 ("help with the deployments") and scene 8 ("people stopped at the
  other steps do not lower output"); the review step is busy, so her prior M2 worry (reason c) does not apply here.
  **R1** scene 6 text. **R2** Figure 8 and its "limit 3: 2 per week ... slowest step idle half the time" strip.
- **(b) T1** headline of Figure 2 "Waiting work is still work in progress" and Figure 4's "Average time = items in
  progress ÷ items finished per week": 36 / 9. **T2** the same formula on both numbers. **T3** the slogans "A full
  column is a signal, not a failure" (Figure 6) and "full: help here" (Figure 10) read as "the full column is where
  the problem is"; Build is full and comes first, and the skim never reached the second paragraph of scene 6 (finished
  epics stuck in front of a full step) or the scene-7 prompt answer, so A. **T4** Figure 6 caption ("the people who
  finished them can help where the work is") and the headline "The stop moves to wherever the work is stuck".
  **R1** heading "The limit says stop: deployment is full" and Figure 6 caption. **R2** Figure 8 claim line "Below the
  knee output falls" and caption "the slowest step runs out of work".
- **(c) T1** M1 has no bearing on counting; scene 2 is explicit, so B. **T2** reads the page's growth story (start
  more, pile grows, output flat) but keeps the idea that how long an item takes is set by how fast the team works;
  the team's pace did not change, so A. **T3** not an M1 question; the scene-7 prompt answer ("the work is held up
  one step earlier") carries it, so B (an M1-consistent alternative would be C, "nothing is happening there", idleness
  as the problem; lower confidence in B). **T4** "she should stay productive": start the next draft (A), because more
  drafts started means more delivered (b). Scene 8's objection paragraph is read as being about the team's limit, not
  about one designer's next task. **R1** and **R2** retained as stated on the page; R2's answer even fits his worry
  that limits cost output.

Open answer W ("A WIP limit just makes people sit idle, so we'd deliver less"; sketch per reader, coded):

| Reader | W sketch | Code |
|---|---|---|
| (a) | Output is set by the slowest step; as long as it always has work, people stopped elsewhere cost nothing and can help there. Only a limit so low that the slowest step runs dry costs output, and a smaller pile means shorter waits. | OK-BOTTLENECK, OK-HELP, OK-TOO-LOW, OK-WAIT |
| (b) | A full column is a signal, not a failure: stopped people help where the work is stuck, and we only lose output if the limit is below the knee. | OK-HELP, OK-TOO-LOW |
| (c) | He has a point: if people can't start, less gets done; set the limit high enough that nobody waits. | M1, M2 |

## 3. Items the no-text screen answered correctly (possibly non-discriminating)

All six scored items: **T1, T2, T3, T4, R1, R2**. Per README 5.2 this is expected for a frontier model and is not a
rewrite rule; the human no-text group decides. The screen was also not blind (section 0). Ranked by how strongly the
simulation suggests guessability from world knowledge:

1. **R1** (high): the answer follows from the meaning of a limit; the two distractors are rule-breaking readings
   (`items.md` itself calls them invented). Any reader who knows what a limit is gets it without the page. Candidate
   for rewording or replacing in the pilot.
2. **T3** (high for a frontier model, medium for a lay adult): the flow reading is common sense, yet it is the item the
   hurried reader got wrong after reading, so the page may cue the wrong answer (section 4) more than it teaches the
   right one.
3. **T4 part 1** (high, "stop starting, start finishing" is widespread folklore), the pair lower.
4. **R2** (medium): "below the knee output falls" is guessable from the word "knee" and operations knowledge.
5. **T1, T2** (medium; plan marks T1 medium): need Little's law or the queue picture; a lay adult without it is
   likely to pick A (T1: only the 12 being worked on) or A (T2: pace unchanged).

Cue leaks seen while answering (README 5.2 rewrite trigger): none in the stems and options themselves. The leaks are
the item file's layout (keys and distractor tables interleaved with stems, section 0).

## 4. Observations

- **What the hurried reader missed.**
  - Scene 6: the second paragraph ("the people in feature acceptance may get stuck, because their finished epics
    cannot move on") is the sentence that tells a column full of *finished, waiting* work apart from a column full of
    *working* work. The skim keeps only the headline "A full column is a signal, not a failure" and Figure 10's "full:
    help here", which together act as a lure for T3 A (the full Build column). Figure 6's caption ("the two ready
    epics wait") does not say that a full column of waiting work is a symptom, not the bottleneck.
  - Scene 7: the explain-it-to-yourself prompt and its answer ("the work is held up one step earlier"), the step T3
    needs, sit in a prompt box the skim passes over; the Figure 7 caption mentions the empty "ready" pointing at
    feature acceptance but not the general rule.
  - Scene 3: the first sentence voices M1 ("Starting more feels productive ... busy people produce"); the refutation
    (slowest step caps finishing) is in the second sentence. The Figure 3 claim line "Starting more does not finish
    more" recovers it, so no item was lost, but a skim of prose alone would carry the misconception.
  - Scene 8: the decisive sentence for M2 ("People stopped at the other steps do not lower output") is the third
    sentence; the hurried reader got T4 from the Figure 6 caption instead, and W from the Figure 8 claim line.
  - Not reached by the skim and not tested by scored items: the arrival-rate-versus-throughput details box (scene 4),
    the Kanban Guide flow measures, the stock-flow studies box (scene 3), the SLE's probability form (scene 9 second
    paragraph; Figure 9 caption covers it in part), the two-traditions box (scene 10).
  - Headings and figure claim lines alone carried scenes 1, 2, 4, 5, 8 and 10 well enough for T1, T2, T4, R1 and R2.
- **M1 holder.** The page's growth story (scene 3) can be accepted without changing the belief about time: the
  reader can agree that "starting more does not finish more" and still treat cycle time as a matter of pace (T2 A).
  At the individual level ("what should *she* do first?") the productivity habit returns (T4 A + b). T1, T3, R1 and R2
  do not separate an M1 holder from the correct model; T2 and T4 are where M1 shows.
- **Prompt proximity.** The two prediction-near items (T1, T2) were answered right by readers (a) and (b); the
  prediction-far item T3 is where the skim failed, and its nearest prompt (scene 7) is exactly what the skim skipped.
  This is one simulated reader and says nothing about the RB2 question.
- **Ceiling.** Transfer 4, 3 and 2 of 4, retention 2/2 for all three readers, with a no-text score of 6/6. For a
  frontier model the simulation cannot show a page effect; the weaker-model novice run (README 5.2, S2 with several
  proficiency levels) is needed before anything is read into these numbers.
- **Comparison pending.** Baseline text not simulated in this round; no page-vs-baseline difference is estimated.
