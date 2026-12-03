---
title: Kanban and WIP limits, rubric critique and revision
page: page.html
plan: plan.md
rubric: ../../../wiki/processes/quality-rubric.md
date: 2026-12-03
---
# Kanban and WIP limits: critique and the one revision

Protocol steps 5 and 6 of the [experiment README](../README.md#3-protocol-per-text). An independent reviewer applied
the [quality rubric](../../../wiki/processes/quality-rubric.md) to `page.html` (first version). It saw screenshots, the
HTML, the plan and the claims ledger, but not the comprehension items (`items.md`). The generator then revised
the page once, following the review below. The reviewer's text is reproduced as given, without corrections. Section 3
records what was changed and what was skipped.

Console errors found by the reviewer: none.

## 1. Rubric

| Criterion | Verdict | Reviewer's note |
|---|---|---|
| A1 (G) Finding worth showing | pass | The page's point (starting more does not finish more, and by Little's law the extra pile turns into waiting; a full or empty column shows where to help) is carried from the title to scene 10. The page links the two halves of the input, which the input itself never does. |
| A2 Named reader | pass | Mara and her stakeholder's question open the page and come back in scene 10. The register (epics, stand-ups, 'your board') fits a software team lead. |
| A3 Form matches need | pass | The reference lists (Definition of Workflow, the two traditions' practices) sit in one closing details box. Setting limits is excluded in the scope line. |
| A4 Novelty | doubt | Little's law applied to a board is common practitioner material. What is new is the queue picture plus the starving side of the input's own example. Not checkable here. |
| B1 Motivating opening | doubt | The opening is a concrete puzzle with a prediction, but the H1 'Start less, finish sooner' and the dek ('A team that starts less work gets each item done sooner without finishing fewer items') answer the scene-1 question before it is asked. So does the scope line ('shortens the wait'). This spoils predict-then-reveal and biases the logged picks. |
| B2 Micro-motivation | pass | Every scene ends with a question that the next scene answers. |
| B3 Causal spine | pass | But/therefore links throughout. They are formulaic in places: almost every scene ends with 'Therefore X. But Y?'. |
| B4 Concrete before abstract | pass | Cards, then the server queue, then L = λW (Fig. 4). Key frames come before the trade-off chart. |
| B5 One new thing per step | doubt | Scene 3 introduces both accumulation and the bottleneck. Scene 6 introduces push vs pull and the limit as a signal. Scene 9 introduces the law's conditions and the SLE. In Fig. 3 the bottleneck appears only as a text label (see C6). |
| B6 Misconception confronted | pass | M1 is voiced fairly (scene 3, 'busy people produce'), M3 in scene 2 ('Surely waiting items don't count?'), M2 in scene 8 ('The objection is fair'), M4 in scene 9, M5 in scene 10. Each fails on the running board or on the input's numbers. |
| B7 Focused | pass | One running board, ten scenes, about 1,900 words of main-line prose. Side material goes into details boxes. |
| B8 Rediscoverable | pass | 'A new epic has the whole pile ahead of it, 24 at 4 a week' is a move the reader can make before the law is named. |
| C1 Core ideas have figures | pass | Ten figures, one per scene. |
| C2 One idea per figure | doubt | Figs 1, 2, 4, 6, 7, 8 and 9 each carry their scene's one new thing. Fig. 3 carries the growing pile but not the slowest step: feature acceptance looks half empty and is not drawn narrower. Fig. 5's bank-branch inset adds little to the prose and fails the removal test. Fig. 10 shows every column at its limit (3/3, 3/3, 2/2, all purple), so it does not show 'the board says where to help'. |
| C3 Form fits relation | pass | Comparison uses aligned boards; accumulation uses small multiples; the mechanism uses a queue row plus numbers plus formula; process uses key frames; the trade-off uses two charts on a shared axis; distribution uses a dot strip. |
| C4 Emphasis on the point | doubt | Good in Figs 2, 6, 7 and 9. In Fig. 3 nothing accents the growing pile, and the accent label sits on a column that looks empty. In Fig. 10 all three limit badges carry the same purple accent, so nothing stands out. |
| C5 Words at the parts | pass | Direct labels throughout. However, the figure headline is repeated word for word as the first sentence of the caption in every figure, and three times in Fig. 5 (in-figure annotation, headline, caption). Headlines sit above some figures and below others (Figs 5 and 9). |
| C6 (G) Graphical integrity | doubt | Card counts match the numbers exactly (checked: 8, 24, 8/16/24, 5/5, 2/5, 0/5, limit 8; the dot data averages 2 and has 17 of 20 at 3 weeks or less). Problems: (1) Time length is drawn at different scales in the same board frame: in Fig. 1 the board width is 6 weeks and 2 weeks spans a third of it; in Fig. 10 the same 2 weeks spans the whole board. (2) Figs 1-3 show two 'ready' epics waiting after feature acceptance while deployment holds 1 of 5. On the board, deployment looks like the slow step, which contradicts 'the slowest step is feature acceptance' and scene 6's rule that ready epics wait only when deployment is full. (3) The Fig. 3 long description says feature acceptance 'is the narrowest column'; in the rendered figure it is 168 px wide and deployment 148 px. (4) In Fig. 8 the slider (min 1) does not line up with the chart axis (from 0). The knob sits about 23 px left of the purple rule at limits 3 and 6 on desktop. |
| C7 Diagram stands alone | pass | Typed headlines, 'started'/'finished' rules labelled on every board, units on chart axes, the 'illustrative' tag on the figures. |
| C8 Consistent colour vocabulary | pass | Blue = in progress (cards, the term 'work in progress', L), vermillion = finished per week (arrows, 'throughput', λ, output curve), green = cycle time (brackets, W, cycle-time curve, dots), purple = limit (badges, stop bar, 'WIP limit', slider knob, current-setting dots). These hold across prose, figures, formula and control, and card status also uses filled vs outlined. Small lapses: Fig. 5 colours the system-boundary braces blue (the WIP colour), and Fig. 10 puts the accent on every column. |
| D1 No seductive details | pass | No ornament. 'Kanban is Japanese for signboard' opens scene 10 as a small aside that ties back to 'a board that can say stop'; this is acceptable. |
| D2 Jargon handled | pass | WIP, cycle time, throughput, push and pull, and SLE are all defined at first use. L, λ and W appear only after the numbers. |
| D3 Bounded analogy | pass | No analogy; the input's real instances (server queue, bank branch) are used instead. |
| D4 Realistic examples | doubt | Four epics a week is fast for epics. Scene 5 says '5 leave [deployment] per week', but deployment is the last step before 'finished' and the team finishes 4 a week. That contradicts the running example. |
| D5 Personal voice | pass | Calm, second person, 'Notice that ...' paragraphs, in the style of a colleague at a whiteboard. |
| D6 Concise | doubt | About 10% could be cut. Repeated headline/caption pairs; the bank inset; a formulaic closing connective in every scene; 22 inline flag chips. Some flags mark arithmetic ('the pile grows by 2 [ADDED]'). |
| E1 Interaction buys thinking | doubt | The prediction has a real choice, marks the pick on the figure, and gives one 'why' line per pick (all four tested), and the no-JS fallback reveals the brackets through the disclosure. But the title spoils the prediction (B1). The slider's goal ('find the smallest limit that still finishes 4') is already answered by the always-visible annotation 'the knee: limit 6' and by the headline above it. |
| E2 Explanation, not just output | pass | The board strip in Fig. 8 redraws with the limit, and below 6 it shows the slowest step's empty slot plus the line 'slowest step idle x % of the time'. |
| E3 Motion only for change | pass | No animation. Smooth scroll on reveal honours prefers-reduced-motion. |
| E4 Generative activity | pass | A prediction, an own-board prompt, a why-prompt and two recall prompts, each with a disclosure. |
| F1 (G) Claims traceable | doubt | Every factual claim links to a row of the 32-row claims table, and the numbers match the ledger. However: (1) The 'added' flag in scene 6 sits after 'people start an item only on a clear signal that there is capacity', which is input K2 (C2). The added claim (C30, push vs pull) is in the previous sentence. (2) Scene 8's 'People stopped elsewhere cost nothing if they help there' overstates the sourced claim, which is only that it does not lower output. (3) Scene 4's 'nothing in the division depends on how hard anyone works' conflicts with the next connective ('the only two levers ... are the pile and the finishing rate'). (4) The scene-5 rate contradicts the running example (D4). (5) Clicking a flag jumps about 17,000 px to the closed table, and there is no link back. |
| F2 Simplifications flagged | pass | The scope line, the 'illustrative', 'toy', 'assumption' and 'our reading' tags, and a 'What this page simplified' box. No 'obviously' or 'clearly'. |
| F3 Limits stated | pass | Scene 9 gives Little and Graves' conditions and says the law measures but does not forecast. The toy flag says real teams need slack. |
| G1 (G) It works | pass | No console errors or network requests at 1280 or 390. No horizontal overflow at 1280, 390 or 320. All four prediction picks, the slider (arrow keys, Page Up/Down, Home/End, mouse drag) and every details box work. The interaction log hook fires. |
| G2 (G) Accessibility floor | doubt | Contrast passes: bound hues 4.5-4.9:1 on #F8F8F8, labels #666 at 5.4:1. Every SVG has role=img, aria-labelledby and aria-describedby. Native controls, an aria-live sentence and aria-valuetext. But the slider is 28 px tall (plan: hit area at least 40 px). At 320 px, SVG labels shrink to 9.9 px (116 of 183 below 11 px), where the plan required 12 px or more. |
| G3 Figure description | pass | Excellent: each figure has a layered 'in words' description (type, frame, facts, pattern, claim) and data tables. One factual error: the Fig. 3 description says feature acceptance is the narrowest column. |
| G4 Reading system | pass | Literata 19 px / 1.6, #444 on #F8F8F8, a 627 px measure (about 70 characters per line), wide figures at 1.4x and narrow ones at 0.64x. This matches the Ciechanowski-derived tokens. |
| G5 Not the default look | pass | No gradients, shadows, emoji or sticky-note boards. One calm register, and the constant board frame is a deliberate variation axis. |
| H1-H3 Outcome | doubt | Not checkable before readers. Watch the title spoiling the prediction and the scene-5 rate as likely confusion points. |

No criterion failed. Gating criteria (G): A1, C6, F1, G1 and G2. A1 and G1 passed; C6, F1 and G2 were doubts.

## 2. Fixes proposed by the reviewer (in its priority order)

1. (render; prediction is spoiled) H1, dek and scope line at the top state the answer to the scene-1 question.
   Retitle neutrally (e.g. "Two boards, one team: what a work-in-progress limit does"). Move "A team that starts less
   work gets each item done sooner..." into the scene-1 reveal or after it. Reword the scope line to name the topic,
   not the result.
2. (plan/ledger C27; internal contradiction) Scene 5 says "If deployment holds 5 epics on average and 5 leave it per
   week". Deployment is the last step and the team finishes 4 a week. Use 4 a week (5 / 4 = about 1.25 weeks), or
   switch the example to development, or say "can deploy 5 a week" and explain why. Update the ledger to match.
3. (render; Figs 1-3) Move the two outlined epics out of feature acceptance's "ready" sub-column. Put the waiting
   epics in feature acceptance "doing" or in development, and draw feature acceptance as visibly saturated (narrower,
   as the plan and the Fig. 3 description say), so the "slowest step" label has something to point at.
4. (render; Fig. 3 long description) Either draw feature acceptance as the narrowest column or delete "is the
   narrowest column".
5. (render; Figs 1, 4, 10, time scale) Use one horizontal time scale for the green brackets in every board figure, or
   detach the brackets from the board width.
6. (render; Fig. 8 and E1) Hide "the knee: limit 6" and the headline "Below the knee output falls..." in the JS state
   until the reader reaches 6; keep both in the no-JS fallback.
7. (render; Fig. 8 slider) Align the slider with the chart axis so the knob sits under the purple rule. Raise the
   control height to 40 px or more and lighten the full-width black focus box.
8. (render; Fig. 10) Show one column full (badge accented) and the others below their limits (grey badges). Consider
   keeping deployment's limit of 5 from the input, or say why the final board uses 2.
9. (render; claims) Scene 6: move the "added" flag from the K2 clause to the push/pull sentence (C30). Scene 3: drop
   the "added" flag after "the pile grows by 2", or move it to a sentence that states the conservation rule.
10. (render; wording) Scene 8: "do not lower output" instead of "cost nothing if they help there". Scene 4: a
    sentence consistent with "two levers".
11. (render; recall answer 2) Do not apply "average time = pile ÷ output" to a growing board; say that the pile ahead
    of each new item grows, so each new item waits longer.
12. (render; conciseness) Remove the headline repeated as the first sentence of each caption; remove the third
    repetition in Fig. 5; put all headlines above; consider cutting the Fig. 5 bank inset.
13. (render; flags UX) Add a back link in each claims row, or a popover. Consider smaller superscript flags.
14. (render; 320 px reflow) Keep SVG labels at 12 px or more at 320 px.
15. (render; Fig. 3 minor) The Delivered column shows the same 3 grey tokens at weeks 0, 4 and 8. Show "n delivered"
    or drop the tokens.

Reviewer's note on beauty (summary): the reading system and the colour binding match the exemplar teardowns, and
nothing looks like the default AI look. Where the page falls short of Ciechanowski or Distill is the figures: mostly
empty board rectangles with small cards, so the pile has little visual weight; no accent on what changes in Fig. 3,
an accent on every badge in Fig. 10; headlines repeated in captions and placed inconsistently; the slider slightly off
its axis under a heavy focus box. "Making the pile visually heavy, the bottleneck visibly narrow and saturated, and
the time scale one consistent measure would lift it from correct to beautiful."

## 3. The revision (2026-12-03)

Order of work: no criterion failed, so the doubts were worked through first, mostly via the fixes that address them,
then the remaining fixes in the reviewer's order. The page was rebuilt from its generator scripts (`board.js`,
`figs.js`, `build.js`, `page.js`, outside the repository), not patched by hand, and inlined with
`shared/inline.py`. The rebuilt first version was checked to be byte-identical with the committed `page.html` before
any change.

### 3.1 Fixes applied

| Fix | Level | What changed |
|---|---|---|
| 1 | render | Title "Two boards, one team: what a work-in-progress limit does" (also `<title>`). The dek now names the topic ("How much work a team has in progress, what that does to the time each item takes, and what the board is telling you on the day its limit stops someone"). Scope line: "What a limit on work in progress does to the wait, ...". The meta description was neutralised as well. "A team that starts less work gets each item done sooner, without finishing fewer items" now sits in the scene-1 reveal, after "Same output. Three times the wait.", both in the JS reveal and in the no-JS answer. |
| 2 | plan + render | Scene 5: "Every epic the team finishes passes through deployment, so 4 a week leave it. If deployment holds 5 epics on average, each spends 5 ÷ 4, about a week and a quarter, there." Page ledger C27 and the plan (change log, scene-5 gist, item-freeze constraint line, ledger C27) updated to match. |
| 3 | render | Figs 1-3 (and 2, which shows board A in detail): feature acceptance's "ready" part is now empty; the waiting epics sit in development, in front of feature acceptance. Feature acceptance has both of its places busy (two filled cards) and is drawn as the narrowest column on every board layout. Wide boards: 114 px, against 224 px for development and 186 px for deployment; the column header wraps to two lines. Scene 2's example of a waiting item changed with it, from "an epic in the ready part of feature acceptance" to "an epic that development has finished, and that waits for feature acceptance to take it". Fig. 2's leader labels, description and data table follow (development 1 worked on / 4 waiting; feature acceptance 2 / 0; deployment 1 / 0). Scene 6's rule (ready epics wait only when deployment is full) is no longer contradicted. |
| 4 | render | Resolved by drawing: the Fig. 3 description "Feature acceptance, the slowest step, is the narrowest column" is now true (see fix 3). The Fig. 1 description says so too. |
| 5 | render | One time scale for every green bracket: 92 px per week in the desktop figures (Figs 1, 4 and 10 are drawn at 1 unit = 1 px) and 50 units per week in the phone twins, with a small tick per week on each bracket. Fig. 10's 2 weeks now spans 184 px, not the whole board. In Fig. 4, the card row is spaced so that 4 cards (one week of output) span one tick. Fig. 1's caption names the scale. |
| 6 | render | In the JS state, Fig. 8 starts with a neutral headline ("Output and wait for every limit, one toy team.") and a neutral caption that only states the encoding. The knee's rule, its "the knee: limit 6" label, the bold axis tick "6", the finding headline and the finding caption appear once the reader reaches 6 (class `goal`, set together with the existing `slider-goal` log event). The x axis is labelled 0, 5, 10 ... 30 (0, 10, 20, 30 on phones), so 6 is not marked in advance. The no-JS fallback shows everything at once. The curves stay drawn by default, as the plan requires. |
| 7 | render | The slider track now runs from x(1) to x(30) of the chart axis (the slider keeps min 1, since a limit of 0 has no cycle time). Measured knob centre against the purple rule at limits 1, 3, 6, 24 and 30: offset 0.0-0.1 px at 1280, 390 and 320 px. The control is 44 px tall. The focus ring is a 2 px ink ring around the knob instead of a box around the whole track. |
| 8 | render | Fig. 10: limits 4, 2 and 5, with deployment keeping the source's five. The board holds 8 epics: development 3 / 4 and deployment 3 / 5 in grey badges, feature acceptance 2 / 2 in the purple badge with a stop bar and the label "full: help here". The prose says that one column is at its limit and that this is where the board asks for help. The caption explains the grey badges and the source's five. |
| 9 | render | Scene 6: the C30 flag now follows "With pull, it moves into a step only when that step has room". The K2 clause follows as "The source puts the pull rule this way: ...". Scene 3: the C16 flag moved to a new clause that states the conservation rule ("an epic that has started and not finished is still there next week"). "The pile grows by 2" is unflagged. |
| 10 | render | Scene 8: "People stopped at the other steps do not lower output. But a limit so low that the slowest step runs dry, the way deployment ran dry in panel 3, does cost output." (This also fixes a small slip: panel 3 shows deployment running dry, and deployment is not the slowest step.) Scene 4: "Notice what the division leaves out. Once the slowest step sets the rate, working harder at the other steps does not change the wait; only the pile does." |
| 11 | render | Recall answer 2: "Output stays where the slowest step holds it. The pile grows every week, so the pile ahead of each new item grows, and each new item waits longer than the one before." |
| 12 | render | No caption repeats its figure's headline any more. Each caption now gives the encoding or what to look at (for example, Fig. 3: "Tinted: the epics added since week 0"). Every headline sits above its figure: Figs 5 and 9 moved theirs to the top, and Fig. 4 gained one, set in HTML above the figure because that figure mixes SVG and HTML rows. Fig. 5's third repetition (the bottom annotation) is gone. |
| 13 | render | Every flag has an id. Each claims row ends with "↑ back" (one flag) or "↑ back to 1 2 3" (several flags), linking to the flags in reading order. This works without JS. Flags and rows scroll to 30 % of the viewport height and are tinted while targeted. Flags are now small raised words with no box. The kind stays readable in the word and in the underline style (solid added, dashed assumption, dotted invented, illustrative or toy). |
| 14 | render | Under 360 px viewport width, figures use the full width (4 px margin) and the phone label sizes rise slightly. Measured at 320 px: smallest SVG text 12.1 px, none below 12 px, no horizontal overflow, no text outside its SVG. At 390 px the smallest is 12.4 px; at 1280 px, 12.9 px. |
| 15 | render | Fig. 3: the identical Delivered tokens are gone. Weeks 4 and 8 show "16 delivered" and "32 delivered", and the description states them. |

Doubts addressed beyond the numbered fixes:

- **C4 / beauty note, the pile's weight**: cards are larger (20 x 14 px, from 18 x 12). In Fig. 3 the epics added
  since week 0 sit on a blue tint, and the row titles read "16 in progress (+8 since week 0)" and "24 in progress
  (+16 since week 0)".
- **C8 lapse**: Fig. 5's system braces are now ink and grey, not the WIP blue. The caption binds L, λ and W in their
  colours.
- **B3 / D6, formulaic connectives**: scene 5's closing "Therefore ... But ...?" now reads "So each column can have
  its own cap. What happens on the day a cap is reached?". The other connectives are as planned.
- **Other small changes**: Fig. 2's server-queue inset uses the page's card size. Fig. 7 panel 3's "help here"
  moved next to the helpers' arrow, because the narrower feature-acceptance column no longer had room for it. Fig.
  6's phone label is shortened to "can't move: it's full" so that it fits at 320 px.

Main-line prose: 1,573 words (was 1,513), counted as paragraphs directly in the sections. The increase comes from the
scene-5 and scene-10 sentences. Flags in the text: 21 (unchanged; one moved to a new clause, one moved within its
scene).

### 3.2 Skipped or only partly applied, and why

- **Fix 12, cutting Fig. 5's bank-branch inset: skipped.** The plan's scene-5 figure calls for it ("Beside it a tiny
  grey schematic of L3's bank branch with the same two braces"), and it is the input's own instance of "systems
  within systems" (L3). Only its repeated finding line was removed.
- **Fix 6, scope of hiding**: the knee is hidden as asked. The two curves stay visible by default, because the plan
  wants "the full curves drawn, so the knee and board B's position on it are visible without dragging". A reader can
  still read the bend off the curve, so the slider's goal is now to find the exact value, not to discover that a
  bend exists.
- **Fix 8, plan detail overridden**: the plan's scene-10 figure said "purple limit badges on every column
  (illustrative values summing to 8)". With 8 epics on the board, limits summing to 8 force every column to be full,
  which is the problem the review names. The plan's own accent rule (scene 7: "The accent (purple) sits on the
  stopping column") and its headline ("the board says where to help") take precedence. The plan was updated (change
  log, scene-10 figure, C27).
- **Fix 3, plan detail overridden**: the plan's scene-2 figure put "two of the outlined ones in the ready
  sub-column". They now sit in development (see fix 3). The plan text for scene 2 was not rewritten; this note and
  the change log record the deviation.
- **D4, "four epics a week is fast for epics": not changed.** The rate is the plan's illustrative number (C27),
  approved at the owner review. All other numbers and several comprehension-item constraints rest on it.
- **B5, two new things in scenes 3, 6 and 9: not restructured.** The plan defines these scenes' "new thing" this way
  (scene 3: stock and flow plus the cap by the slowest step). Fig. 3 now shows the bottleneck in the drawing (fix 3),
  not only as a label.
- **A4 and H1-H3**: not actionable before readers.

### 3.3 Checks after the revision

Headless Chromium (Playwright), deviceScaleFactor 1, on the inlined `page.html`:

- Console and page errors: none at 1280 x 900, 390 x 844 and 320 x 700 with JS, none at 1280 and 390 without JS,
  and none with reduced motion. No network requests.
- Horizontal overflow: none at 1280, 390 and 320 px.
- Smallest rendered SVG text: 12.9 px (1280), 12.4 px (390, with and without JS), 12.1 px (320). No text leaves its
  SVG. Pairs of overlapping text boxes are only the lines of multi-line labels.
- Prediction: all four picks reveal the brackets and the dashed guess. The neutral title no longer states the
  answer. The no-JS disclosure reveals the brackets.
- Slider: arrow keys, Page Up/Down and value changes update the board, the dots, the rule and the aria-live
  sentence. The knob is under the rule (see fix 7). The knee annotation, headline and finding caption are hidden
  before the reader reaches 6 and shown from then on. The interaction log records `prediction`, `slider-goal` and
  `slider`.
- Flags: clicking a flag opens the claims table at its row; the row's back link returns to the flag.
- Screenshots (full page, viewport slices, every figure, every prediction state, slider at 3, 6 and 30, no-JS) are in
  the scratchpad build folder, not in the repository.

Not re-checked here: colour contrast. No colours changed; the new grey badges use the existing `--context` and
`--ink-soft` tokens.

## 4. Polish pass (2026-12-03)

Purpose: make each scene's key idea survive a skim (headings, figure headlines and captions, bold annotations, the
first sentence of each paragraph). Inputs: section 4 of [results/machine-round.md](results/machine-round.md) ("What
the hurried reader missed" and the observations) and this critique. The comprehension items, the blind sheet and the
blind key were not read, and no wording was aimed at a test question. The generator scripts are not in the
repository, so `page.html` was edited directly with a scripted, asserted list of string replacements (each old string
had to occur exactly once). No fact, number, flag or claims-ledger row changed; all 22 flags and their back links
resolve. Main-line prose: 1,591 words against 1,536 before, counted the same way (paragraphs directly in the scene
sections, flags excluded; this count differs from section 3.1's method).

### 4.1 Key sentence moved to the front of its paragraph

| Scene | Before (first sentence) | After (first sentence) |
|---|---|---|
| 2, para 1 | "A board has a point where work counts as started ..." | "Every item between the point where a board counts work as started and the point where it counts it as finished is work in progress, ... including items nobody is touching." |
| 2, para 2 | "Surely waiting items don't count?" (the misconception led) | "The source counts waiting items too." The misconception is still voiced, in the next sentence. |
| 3, para 1 | "Starting more feels productive, ... busy people produce." (M1 led; machine round) | "Finishing is capped by the slowest step, so starting more does not finish more: ..." M1 is still voiced fairly in the second sentence; C15 stays on the bottleneck clause. |
| 4, para 1 | "Picture the 24 epics in a line ..." | "A new epic started today has the whole pile ahead of it." |
| 4, para 2 | "The same reasoning measures a server." | Little's statement first (long-run averages, any order, any timing; number = rate x time), then the server; C17 unchanged. |
| 4, after Fig. 4 | "Notice what the division leaves out." | "Once the slowest step sets the rate, only the pile changes the wait: working harder at the other steps does not." |
| 5, para 2 | "Every epic the team finishes passes through deployment ..." | "Capping the count in a column caps the average time spent in it, at a given rate." The 5 ÷ 4 example follows. |
| 6, para 1 | "There are two ways to decide when work starts." | "A WIP limit is a stop signal, and the board gives it at once: a column at its limit takes no more work." Push vs pull follows; C30 stays on the pull sentence, K2 follows it. |
| 6, para 2 | "In the source's example, deployment has a limit of five ..." | "When a column is full, the step before it stops." Then the source's example (K6) unchanged. |
| 6, after Fig. 6 | "Notice that nothing on the board is broken." | "The full column is a signal, not a failure: ..." plus one new sentence that separates where the stop is felt from where it is: "The stop is felt in feature acceptance, where finished epics wait, but it sits in deployment, the full column." (machine round: scene 6's second paragraph was the only place for this distinction, and a skim lost it). |
| 7, para 1 | "Once the five are delivered, ..." | New lead: "The stop signal moves with the work: when deployment runs dry, it points at the step before it." The K7/K8 narrative follows unchanged. |
| 8, para 1 | "The objection is fair, ..." (the decisive sentence was third; machine round) | "People stopped at the other steps do not lower output; what sets output is whether the slowest step always has work." |
| 8, after Fig. 8 | "Notice the bend at 6." | "In the toy team, output falls only below the bend at 6; above it, every extra epic only lengthens the wait." |
| 10, para 1 | "Kanban is Japanese for signboard." | "A board without limits shows the pile; a board with limits stops it from forming and points at the step that needs help." The signboard aside and C24 follow. |
| 10, para 2 | "Back to Mara's stakeholder." | "With limits, Mara's honest answer to her stakeholder drops from "about six weeks" to "about two"." One redundant clause cut. |

### 4.2 Headings and figure headlines that now state the full point

| Where | Before | After |
|---|---|---|
| Scene 3 heading | Starting faster than you finish only grows the pile | Starting faster than you finish grows the pile, not the output |
| Scene 6 heading | The limit says stop: deployment is full | The limit says stop: a full column halts the step before it |
| Scene 7 heading | Then the signal moves: deployment runs dry | Then the signal moves: an empty deployment points one step back |
| Scene 8 heading | Too high waits, too low starves | A limit too high only adds waiting; one too low starves the slowest step |
| Scene 9 heading | What Little's law does not promise | Little's law gives averages on a stable board, not a promise for one epic (the scene-4 caution link text follows) |
| Scene 10 heading | A board that can say stop | A board that can say stop keeps the pile small and shows where to help |
| Fig. 5 headline | Same rule, any box with a door in and a door out. | The same law holds for each column: any box with a door in and a door out. |
| Fig. 6 headline | A full column is a signal, not a failure. (read by the hurried reader as "the full column is where the problem is", together with Fig. 10's "full: help here") | A full column stops the step before it; that step's people can help at the full column. "Signal, not a failure" moved to the first sentence after the figure. |
| Fig. 7 headline | The stop moves to wherever the work is stuck. | The stop moves with the work: an empty column points at the step before it. (The scene-7 prompt still asks why.) |
| Fig. 9 headline | Little tells you the average; the SLE is your promise for one item. ("promise" overstated a probabilistic forecast) | Little gives the average; the SLE forecasts one item, with a probability. |

Scene 1 keeps its question heading (the prediction must not be spoiled, fix 1), and Fig. 8 keeps its neutral headline
until the reader reaches 6 (fix 6); for a skimmer who does not drag, the scene-8 heading and the first sentence after
the figure now carry the trade-off. The descriptions' "Claim" lines of Figs 5, 6, 7 and 9 follow the new headlines.
Phone layouts of Figs 6 and 7 gained a third headline line; the rest of each SVG moved down 20 units and the viewBox
grew by 20, nothing else moved.

### 4.3 Qualifiers moved into captions

- **Fig. 4** (headline "Average time = items in progress ÷ items finished per week" is true only under the law's
  conditions): caption adds "The law is exact for long-run averages on a stable board (see its limits); on board B,
  still growing, 24 ÷ 4 is the pile ahead of a new epic." (consistent with C18's "simplified" flag and the
  simplifications list).
- **Fig. 8** (finding headline "Below the knee output falls; above it only the wait grows" holds for the toy team):
  the finding caption now starts "For this toy team without variability: ...".
- **Fig. 6** caption: says that feature acceptance's two finished epics are "where the stop is felt, not where it
  is", and that the people who finished them can help "in deployment" (was "where the work is").
- **Fig. 7** caption: the empty "ready" points at feature acceptance "one step earlier, and the deployment people help
  there".
- **Fig. 10** caption: "so help goes there" (could be read as development) is now "so help goes to feature
  acceptance".

### 4.4 Items left from sections 2-3

- **Plan scene 2 not rewritten (3.2): fixed.** The storyboard's scene-2 gist and figure now put the waiting epics in
  development, as the page does; a change-log entry in `plan.md` records this pass. The storyboard keeps its
  original scene titles and headlines; this section lists the page wording.
- **Colour contrast not re-checked (3.3): checked, one fix.** Bound hues on the ground pass (4.5-4.9:1), labels 5.4:1,
  headlines 11.9:1. The purple limit badge's numerals were `--c4-text` on `--c4-tint`, 3.8:1, below 4.5:1 and against
  the page system's own note that a bound hue on its own tint falls short. They are now ink on the tint (9.9:1), as
  chips do; the purple tint, stroke and stop bar still carry the colour.
- Still skipped, for the reasons in 3.2: the bank-branch inset, the knee's curve staying visible, D4's rate, and B5's
  scene structure.

### 4.5 Checks after the polish pass

Headless Chromium (Playwright), deviceScaleFactor 1:

- Console and page errors: none at 1280 x 900, 390 x 844 and 320 x 700 with JS, none at 1280 and 390 without JS, none
  with reduced motion. No network requests.
- Horizontal overflow: none at 1280, 390 or 320 px. Smallest SVG text unchanged: 12.9 / 12.4 / 12.1 px. Every new
  headline fits its SVG with at least 74 px to spare at 320 px; the set of text boxes touching an SVG edge (by up to
  about 1 px, glyph ascent of first lines) is the same as before the pass.
- Prediction: all four picks reveal the result and the "You picked ..." line. Slider: stepping to 6 sets the goal
  state, shows the finding headline and the new qualified caption; before 6 the finding stays hidden. Flags: a flag
  opens the claims table at its row, and the row's back link returns to the flag. No broken in-page anchors, no
  duplicate ids.
- Screenshots (every figure at desktop and phone, viewport slices at every scene, slider at 6, a prediction state) are
  in the scratchpad, not in the repository.

## 5. Second review (2026-12-03)

A second independent reviewer applied the [quality rubric](../../../wiki/processes/quality-rubric.md) to the page
after the polish pass (section 4). Like the first reviewer, it did not see `items.md` or `results/`. Its text is
reproduced below as given, without corrections. Sections 5.3 and 5.4 record what was changed and what was skipped.

Console errors found by the reviewer: none.

### 5.1 Rubric

| Criterion | Verdict | Reviewer's note |
|---|---|---|
| A1 (G) Finding worth showing | pass | The point is stated and then earned: same output, three times the wait, and a full column tells people where to help. The bridge from WIP limits to L = λW, which the input never draws, carries scenes 4-5. |
| A2 Named reader | pass | Mara and the stakeholder question open the page. Software terms (epic, feature acceptance, deployment) match her prior knowledge. The own-board prompt in scene 4 speaks to her situation. |
| A3 Form matches need | pass | Reference lists (the six Definition of Workflow elements, the 2+4 and 3 practices) are confined to one closing details box. How-to is excluded in the scope line. |
| A4 Novelty | doubt | Little's law on a board is common in practitioner talks. What is fresh here is the queue picture, the starving side of the input's own deployment example, and the toy knee. |
| B1 Motivating opening | pass | A stakeholder question, two boards and a committed guess. No promise of importance. The title, standfirst, scope line and first H2 restate the same idea four times before the question arrives (see fixes). |
| B2 Micro-motivation | pass | Every scene ends with a question that motivates the next one. |
| B3 Causal spine | pass | But/therefore connectives hold throughout. One local break: scene 4 says 'only the pile changes the wait' and the next paragraph says 'the only two levers ... are the pile and the finishing rate'. |
| B4 Concrete before abstract | pass | A card line and the server queue come before L = λW. Key-frame panels come before the trade-off chart. The toy is introduced before its curves. |
| B5 One new thing per step | doubt | Scene 6 adds push/pull, the pull signal and the limit together. Scene 9 adds stability conditions, 'after the fact' and the SLE together. 'Knee' is used in the toy note before the figure labels it. |
| B6 Misconception confronted | pass | M1 (scenes 1, 3), M2 (8), M3 (2), M4 (9) and M5 (10) are each voiced and made to fail. Scene 3 states the rule before voicing the belief ('Starting more still feels productive...'), which weakens the refutation order the polish pass introduced. |
| B7 Focused structure | pass | Ten scenes on one running board, about 3,000 words of main line. Scene 5 is the thinnest and could fold into 4. |
| B8 Rediscoverable steps | pass | 'A new epic waits behind 24 at 4 a week' is a move the reader can make before the law is named. |
| C1 Core ideas have figures | pass | Ten figures, one per scene. |
| C2 One idea per figure | pass | Each figure passes the removal test. The bank-branch schematic in Figure 5 is grey and carries no numbers; it is the weakest and nearly decorative. |
| C3 Form fits relation | doubt | The forms fit (aligned boards, small multiples, queue row, key frames, two curves, dot strip). But on desktop the time brackets in Figures 1 and 10 are drawn along the board's column axis. B's 6-week bracket runs exactly from the start line to the finish line, and A's 2-week bracket ends in the middle of Development, so duration reads as position in the workflow. On phone the boards are vertical and the bracket is a separate axis, which works. |
| C4 Emphasis on the point | pass | Accent on grey works. Purple sits on the stopping column in Figures 6 and 10, and the reveal bracket and guess bracket carry Figure 1. |
| C5 Words at the parts | pass | Direct labels throughout, no legends. Figure headlines state the finding, and Figure 8's headline changes once the reader reaches the goal. |
| C6 (G) Graphical integrity | doubt | Card counts match the numbers exactly (8, 24, 16, 2+1+5, 3+2+3). The Figure 9 data average 2.0 with 17 of 20 at or under 3 weeks (checked). But in scene 10 the per-column limits 4, 2 and 5 allow 11 epics, not 8, so 'with limits ... the honest answer drops to about two' depends on today's count, not on the limits. It also compares a per-column setup with the whole-board toy knee. |
| C7 Diagram stands alone | pass | Typed titles, labelled start and finish lines, captions, and a 'Figure n in words' block on every figure. Figure 6 is cluttered: the 'help here' arrow crosses the outlined ready cards and the 'can't move' leader line. |
| C8 Consistent colour vocabulary | doubt | Blue, vermillion, green and purple are bound across prose, figures, formula and slider. Exception: in Figure 7, panels 2 and 3 draw deployment's '2 / 5' and '0 / 5' badges in the purple 'at limit / stop' style. That contradicts purple's meaning and Figure 10's own rule that grey badges mark columns below their limits. |
| D1 No seductive details | pass | No ornament. The people icons appear only where help moves. |
| D2 Jargon handled | doubt | WIP, throughput, cycle time, pull and SLE are glossed at first use. The same thing is called 'knee' (toy note, Figure 8 goal headline and caption, scene 10) and 'bend' (scene 8 prose, scene 9). 'Slowest step' and 'full column' are left ambiguous (see C-level conflict in fixes). |
| D3 Bounded analogy | pass | No analogy is used. Real instances from the input (the server, the bank branch) stand in for one. |
| D4 Realistic examples | pass | Uses the input's own deployment example and epics. Four epics a week is fast for epics but is tagged illustrative. |
| D5 Personal voice | pass | A calm colleague register in the second person ('your board'). |
| D6 Concise | doubt | The opening says the point four times (title, standfirst, scope line, H2). Scene 7's prose repeats its caption almost word for word. About 10% could go. |
| E1 Interaction buys thinking | pass | The prediction commits the reader before the reveal and marks the pick on the figure. The slider has a goal, the headline is gated on reaching 6, and at the default of 24 the curves are already drawn. Weak spot: after a pick the page scrolls Figure 1 to the top, so the 'You picked ... / why' text lands below the fold (desktop top 921 px of a 900 px viewport; phone 1322 px of 844). |
| E2 Explanation, not just output | pass | Below 6 the board strip shows feature acceptance with an empty dashed slot and 'slowest step idle half the time', not only numbers. |
| E3 Motion only for change | pass | No animation. The reveal scroll respects prefers-reduced-motion. |
| E4 Generative activity | pass | Prediction (scene 1), own-board prompt (4), why-prompt (7) and two recall prompts (10), each with a disclosure. |
| F1 (G) Claims traceable | doubt | Every flag links to an open claims-table row (tested with C26). Numbers match the ledger, and the 44% / 29% stock-flow figures match the Cronin raw note. One overreach: scene 8 says the Kanban Guide 'puts the aim the same way' as choosing a limit at the knee. The Guide's sentence (raw note: 'operate neither above nor below the agreed upon control') is about keeping actual WIP at an agreed limit, not about where to set it. |
| F2 Simplifications flagged | pass | Toy, illustrative, assumption and 'our reading' flags are in place. Figure 4's caption and a details box flag the growing-board use of 24 ÷ 4. 'John Little proved that this reasoning holds' slightly conflates a FIFO wait with a long-run average, though the caption corrects it. |
| F3 Limits stated | pass | Scene 9 is about the law's limits. Variability and slack are flagged on Figure 8. A 'what this page simplified' box closes the page. |
| G1 (G) It works | pass | No console errors, page errors or failed requests. No horizontal overflow at 1280, 640, 390 or 320 px. All four picks, slider drag, arrows, Home/End and PageUp/PageDown work. The no-JS fallback shows three marked states and three strips. |
| G2 (G) Accessibility floor | pass | Text contrast is at least 4.50:1; the bound hues are close to the floor (green 4.50, purple 4.52, vermillion 4.54). Native buttons are in a fieldset. The slider has aria-label, aria-valuetext and an aria-live sentence. The SVGs use role=img with aria-labelledby and aria-describedby. Smallest SVG text is about 12.4-13 px effective. Keyboard order is sensible, with about 30 flag links as tab stops before the slider. |
| G3 Figure description | pass | Every figure has the fixed order Type, Frame, Facts, Pattern, Claim, plus data tables for Figures 1-3 and 7-9. |
| G4 Reading system | pass | Literata body about 19 px at 1.6 leading, a 33rem column, and narrow / column / wide width classes applied as planned. The phone layout restacks the boards vertically (like the Reuters approach) instead of shrinking them. |
| G5 Not the default look | pass | Near-white ground, serif body, hairline details boxes, no gradients, shadows or emoji. The constant left-to-right board is the one variation axis. |
| H1-H3 Outcome | doubt | Not checkable here; items are frozen elsewhere. Likely confusion hotspot: which column is the bottleneck (feature acceptance per Figures 3 and 8, deployment as the scenes 6-8 prose implies). |

No criterion failed. Gating criteria: A1, G1 and G2 passed; C6 and F1 were doubts.

Beauty note (reviewer): the page sits in the calm, practical register of the better teardown exemplars (Literata on
near-white, one centred column, hairline details boxes, no gradients, shadows or emoji), with one constant
left-to-right board and four bound hues used consistently, the Ciechanowski / Red Blob rhythm (colon, figure, "Notice"
line) and the best phone handling in the teardowns. What keeps it from feeling finished is figure craft rather than
style: many 13 px grey labels on desktop figures, crossing leader lines in Figure 6, the stop colour misused in
Figure 7, the desktop time brackets on the column axis, and an opening that repeats itself before the first figure.

### 5.2 Fixes proposed by the reviewer (in its priority order)

1. (highest: concept conflict) The page calls feature acceptance the slowest step (scene 3, Figure 3 label, Figure 8
   strip and idle label), yet scene 8 says "a limit so low that the slowest step runs dry, the way deployment ran dry
   in panel 3, does cost output", which makes deployment sound like the bottleneck; scenes 6-7 also put the full and
   then empty column in deployment. Rewrite the scene-8 sentence to point at the slowest step itself; in scene 6 add
   one sentence saying the column that is full today shows where work is stuck right now, which need not be the step
   that is slowest on average.
2. Scene 10 and Figure 10 arithmetic: limits 4 + 2 + 5 allow 11 epics, not 8, so "the board holds 8, a little above
   the toy team's knee" and "the honest answer drops ... to about two" are a snapshot, not a consequence of the limits
   (11 at 4 a week is about 2.75 weeks). Choose limits that sum to 8, or say the limits allow at most 11 and today it
   holds 8. Drop the comparison with the whole-board toy knee, or state that the toy used one board-wide limit.
3. Figures 1 and 10, desktop: take the green time brackets off the column geometry; draw them against a separate
   weeks ruler (0-6 with ticks) below both boards, as the phone layout effectively does; the same for the dashed
   "your guess" bracket.
4. Prediction reveal: after a pick the script scrolls Figure 1 to the top, pushing the "You picked ... / why" text
   below the fold. Scroll so board B's brackets and the first reveal line are both visible, or put the one-line why
   next to the dashed bracket.
5. Figure 7: draw deployment's "2 / 5" and "0 / 5" badges grey, not in the purple at-limit style; in panel 3 the
   purple belongs only on the dashed empty "ready".
6. Scene 8: replace "The Kanban Guide puts the aim the same way" with a framing the source supports (keeping actual
   WIP at the agreed control from both sides, not setting the limit at the knee).
7. Scene 4: remove the back-to-back contradiction between "only the pile changes the wait" and "the only two levers
   ... are the pile and the finishing rate".
8. Use one word for the bend: either "bend" everywhere, or define "knee" in the instruction sentence.
9. Scene 3: restore the refutation order (belief first, then "But finishing is capped by the slowest step ...").
10. Figure 6: untangle the labels. Route the "help here" arrow below the cards and move "can't move: deployment is
    full" to the side opposite the arrow.
11. Opening: cut one of the standfirst or the scope line; keep the scope line's "Not covered" part.
12. Experiment logging: PageUp and PageDown call update() but fire no "change" event, so keyboard paging is not logged.
    Call log('slider', value) in the keydown handler.
13. No-JS Figure 8 (minor): the strip label "slowest step idle half the time" crowds the TOY note; add space below the
    three strips.

### 5.3 What was changed

No criterion failed, so the doubts were taken first (most are addressed by the numbered fixes), then the fixes in
order. `page.html` was edited in place with a script, as in the polish pass; the generator scripts outside the
repository were not updated and no longer reproduce the page.

| Item | What changed |
|---|---|
| Fix 1 (D2, H1-H3) | Scene 8 now reads "a limit so low that feature acceptance, the slowest step, runs out of work does cost output". Scene 6, after Figure 6, adds: "A full column shows where work is stuck today; that need not be the step that is slowest on average, which on this board is still feature acceptance." |
| Fix 2 (C6) | Scene 10: "With a limit on every column, 4, 2 and 5, the board can hold at most 11 epics. While the team still finishes 4 a week, the average wait can grow to about 2.75 weeks (11 ÷ 4), but not to six. Today the board holds 8 ..." Mara's answer is now "about two weeks on average, and under three while the limits hold". The comparison with the toy knee is gone. Figure 10 shows both numbers (today 8, about 2 weeks; every column full, 11, 2.75 weeks, dashed grey); caption, description (Frame, Facts, Pattern) and ledger row C27 (now "at most 11", "11 ÷ 4 = 2.75") follow. The limits themselves were kept, because deployment's five is the source's limit. |
| Fix 3 (C3) | Figure 1, desktop: the brackets under each board are gone. Below both boards a "Weeks from start to finish" ruler with numbered ticks 0-6 carries rows A (2 weeks), B (6 weeks) and the dashed guess for B; it starts at x = 40, not at the start line, as Figure 4's bracket does, and keeps the 92 units per week of Figures 4 and 10. Figure 10, desktop: the same kind of ruler (0-3). The phone layouts were left as they were (the reviewer found them right). Figure 1's caption now says the brackets are "a length in time, not a place on the board"; its description names the ruler. |
| Fix 4 (E1) | The reveal no longer scrolls Figure 1 to the top. It scrolls the least distance that shows board B's bracket (desktop: the ruler) and the reveal text below it; if both do not fit, the bracket goes to the top and the reveal follows. Measured after a pick: desktop 1280 x 900, ruler top 16 px, "You picked" bottom 640 px, "why" bottom 722-782 px; phone 390 x 844, B bracket at 16 px, "You picked" bottom 670-697 px, "why" bottom 798-879 px (the longest "why", for pick B, is cut by 35 px). At 320 x 700 the "You picked" line is still below the fold (755 px), because the four stacked buttons sit between figure and reveal. Still respects reduced motion. |
| Fix 5 (C8) | Figure 7: the "2 / 5" and "0 / 5" badges are grey (ground fill, context stroke, soft text) in both layouts; purple stays on the dashed empty "ready" only. In panel 3 (desktop) the "help here" label moved from among the deployment people to the arrow's target in feature acceptance ("help / here" under the doing card). |
| Fix 6 (F1) | Scene 8: "Once a limit is agreed, the Kanban Guide asks the team to keep to it from both sides: 'Ideally, the system would operate neither above nor below the agreed upon control.'" (quote checked against `raw/experiment-research/kanban-guide-2025.md`). |
| Fix 7 (B3) | Scene 4: "For a given finishing rate, only the pile changes the wait. Working harder at the steps that are not the slowest does not change that rate." and later "Therefore the average wait has two levers: the pile, and the finishing rate itself, which only the slowest step can raise." |
| Fix 8 (B5, D2) | "Knee" everywhere: the JS instruction now reads "find the knee: the smallest limit at which this toy team still finishes 4 a week"; the no-JS line says "The knee is at 6: the smallest limit ..."; scene 8 and scene 9 prose say "knee" instead of "bend". |
| Fix 9 (B6) | Scene 3 opens with the belief ("Starting more feels productive, and the belief behind it is reasonable: busy people produce.") and then refutes it ("But finishing is capped by the slowest step ..."). This reverses one sentence move of the polish pass (4.1); the heading still states the point first. |
| Fix 10 (C7) | Figure 6, desktop: the two people icons now stand under the two ready epics they finished; a short arrow goes right from them into deployment, ending at "help here" in the middle of deployment, below its cards. The "can't move: deployment is full" leader runs down-left from the ready cards to a right-aligned label below the board, on the side opposite the arrow. Nothing crosses. Description updated. |
| Fix 11 (B1, D6) | The scope line's first sentence ("What a limit on work in progress does to the wait, and what the limit tells you.") is cut; it keeps "One team, one board, illustrative numbers unless marked. Not covered: ...". The standfirst stays. |
| Fix 12 | The PageUp/PageDown handler now calls `log("slider", value)`. Checked: 24 then PgDn x3 logs slider:19, 14, 9. |
| Fix 13 | No-JS Figure 8: the desktop strip SVG grew from 120 to 136 units high, and the TOY note gets 0.9em top margin when JS is off. |
| B5 scene 6 | Push and pull moved out of the opening paragraph to their own paragraph after Figure 6, so the scene introduces the limit as a stop first, then names the mechanism. The opening merges the former first two paragraphs ("... takes no more work, so the step before it stops. In the source's example ..."). |
| B5 scene 9 | "After the fact" moved from the end of the stability paragraph to the start of the SLE paragraph ("Even on a stable board, Little and Graves call the law exact 'after the fact': it measures, it does not forecast. And an average says nothing about any one epic ..."), so it bridges from the conditions to the forecast instead of adding a third idea to the first paragraph. |
| D6 scene 7 | The prose no longer retells the caption: "The stop signal moves with the work: when deployment runs dry, it points at the step before it, and now the deployment people are the ones stuck. The same holds for every step ..." |
| F2 note | "John Little proved that this reasoning holds" is now "John Little proved a general form of this reasoning, for long-run averages, ..." |

### 5.4 Skipped, and why

- **A4 Novelty:** no fix proposed; the novelty is in the input's own example and the toy knee, which the page keeps.
- **B7 (scene 5 could fold into 4), C2 (bank-branch schematic nearly decorative):** passes, no fix proposed. Kept, for
  the reasons in 3.2 (the bank branch is the source's own example and the polish pass already declined the inset).
- **G2 note (about 30 flag links as tab stops before the slider):** a pass; changing the flag pattern is a page-system
  question for all four pages, not this page's.
- **Fix 4 at 320 px:** the reveal line is still below the fold at 320 x 700, a size the reviewer did not test; moving
  the reveal text or collapsing the unpicked buttons would change the shared prediction component.
- **Pre-existing, found while checking, not fixed:** between 577 and about 900 px viewport width the desktop SVGs
  shrink, and their smallest text falls to 8.8 px at 640 px (unchanged from before this pass; 12.9 px at 1280,
  12.4 px at 390, 12.1 px at 320). The switch to the phone twins is the shared page system's 36em breakpoint; raising
  it is a decision for all four pages.

### 5.5 Checks after the second-review fixes

Headless Chromium (Playwright), deviceScaleFactor 1:

- Console and page errors, failed requests: none at 1280, 640, 390 and 320 px, with and without JS.
- Horizontal overflow: none at any of these widths. No SVG text crosses its SVG's edge. No duplicate ids, no broken
  in-page anchors. Smallest SVG text unchanged (12.9 / 12.4 / 12.1 px at 1280 / 390 / 320).
- Prediction: all four picks reveal the result, the dashed guess on the new ruler and the "You picked" line; the
  scroll positions are those in fix 4. Slider: PageDown x3 from 24 logs three values; stepping to 6 still sets the
  goal state.
- Screenshots of Figures 1, 6, 7, 8 (with and without JS) and 10 at 1280 x 900 and 390 x 844, the reveal viewport and
  viewport slices of the opening and scenes 6 and 10 were looked at; they are in the scratchpad, not in the repository.
