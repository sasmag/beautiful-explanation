---
title: "Heat pump: rubric critique of the first render, and the revision"
date: 2026-12-03
page: page.html (revised in place; the first render is the previous state of the same file)
rubric: ../../../wiki/processes/quality-rubric.md
---
# Heat pump: rubric critique and revision

This covers protocol steps 5 and 6 of the [experiment README](../README.md) for [page.html](page.html): an independent
reviewer's rubric critique of the first render, then exactly one revision. The reviewer did not see `items.md`, and
neither did the reviser. Plan: [plan.md](plan.md). Owner decisions that apply: G11 (this page has no prediction
prompt and is in the exemplars' style), decision 3 (devices free, added facts sourced), and the plan review of
2026-12-03 ([review sheet](../review-sheet.md#entscheidungen-des-owners-2026-12-03)).

## 1. Review of the first render

Automatic checks by the reviewer: no console errors, no network requests, and no horizontal overflow at 1280 px or
390 px.

### 1.1 Rubric

| Criterion | Verdict | Reviewer's note |
|---|---|---|
| A1 (G) Finding worth showing | pass | The title "How a heat pump moves heat it did not make" and Figs 4 and 10 carry one point: heat moves downhill twice, and a bigger step costs more work. |
| A2 Named reader | pass | Written for a lay adult who thinks in °C. Kelvin is built from scratch and jargon goes into details boxes. Jonas's reason to care (judging the "300 %" and "no use in the cold" claims) is served by scenes 1, 3 and 12. |
| A3 Form matches need | pass | Understanding content only. No buying advice and no flow temperature, as the freeze constraint requires. |
| A4 Novelty | doubt | A failure-first temperature ladder for lay readers is a good combination, but the ladder itself is textbook. |
| B1 Motivating opening | pass | The puzzle is stated, not asked, as G11 requires. But the hook figure is weak: two tiny marks at the left end of an axis that is 85 % empty (Fig 1). The puzzle is stated four or five times: standfirst, paragraph 1, annotation, caption and description. |
| B2 Micro-motivation | pass | Each station opens with the failing lap (scenes 6, 7, 9), and every transition gives a reason. |
| B3 Causal spine | pass | Every transition is a but/therefore, sometimes mechanically so ("Therefore follow one lap"). |
| B4 Concrete before abstract | pass | Squares come before the name COP. Skin, hand pump and mountain town come before the station rules. The formula is only in a details box. |
| B5 One new thing per step | pass | Holds for each scene. Scene 4 adds the energy balance and the name COP together, but in that order, which is acceptable. |
| B6 Misconception confronted | doubt | M1, M2, M2b, M3, M4 and M5b are each voiced fairly and refuted. But scene 3 answers "cold is a substance" with "it is less heat", under the heading "Cold air still holds heat". That treats heat as stored content, which contradicts the page's own definition in scene 2 ("heat is the energy that flows"): it swaps one substance model for another (the M6 family). |
| B7 Focused structure | doubt | About 1,840 prose words and about 430 caption words fit in 10-15 minutes. But five near-identical ladders (about 2,700 px on desktop, about 3,700 px on phone) and the repeated hook make the middle feel long. |
| B8 Rediscoverable steps | pass | "To take heat from cold air without pushing, be colder than it" is a move the reader can make, and the ghost lines show why. |
| C1 Core ideas have figures | pass | 12 figures, one per scene. |
| C2 Each figure carries one idea | doubt | Figs 1-9, 11 and 12 each carry their scene's new thing. Fig 10 labels itself "What changed: nothing new" and fails the removal test: it is Fig 9 without the ghost, with every hue at equal weight. Fig 1 spends most of its width on empty axis that only pays off in Fig 12. |
| C3 Form fits the relation | pass | Each form fits its relation: magnitude as a ruler, counts as a unit chart, the process as key frames on one ladder, the trend as a curve, the comparison as a dot strip. |
| C4 Emphasis on the point | doubt | Fig 6's failure (dashed grey at −3 °C) sits on the pale blue air band and almost vanishes. It is worst in the phone "Without" panel, which looks empty. Fig 10 mutes nothing, so its two downward heat arrows, which are its point, do not stand out. |
| C5 Words at the parts | pass | Labels sit on the marks, findings are annotated on the static figures, and each "Notice" paragraph follows its figure. |
| C6 (G) Graphical integrity | pass | Checked in the SVG. The ruler is proportional from 0 K. The ladder is linear: −3 °C and 7 °C fall exactly where they should. The Fig 12 points sit at 1.0, 2.0 and 29.3, and the Fig 11 table matches the formula to 0.1. |
| C7 Diagram stands alone | doubt | Fig 2's arrows are never labelled as heat: "by itself" and "only with work" have no subject. Fig 11 says "ideal limit (reversed Carnot)", which the main text never explains. |
| C8 Consistent colour vocabulary | doubt | The prose is consistent (checked in the DOM): c1 marks the outdoors and outdoor coil, c2 the house and indoor coil, c3 the expansion valve, c4 work and the compressor. Three deviations: (1) vermillion, which is bound to the house and to heat going into it, also marks the machine "heat pump: 3 to 5" (Figs 1 and 12) and the −20 °C marker; (2) the refrigerant line takes the station's hue, so in Figs 6-10 the refrigerant and the air it must be colder or hotter than are drawn in the same hue, although the plan table binds the refrigerant to ink; (3) Fig 11's grey curve has a blue label. |
| D1 No seductive details | pass | No ornament. Each instance (skin, pump, mountain town) carries a mechanism. |
| D2 Jargon handled | doubt | Coil, valve and COP are handled well. Leaks: "reversed Carnot" in Fig 11; "the source text" in the formula details, which means nothing to a reader; and "holds heat" and "less heat" after heat was defined as a flow. |
| D3 Bounded analogy | pass | The water-pump table has a "?" row in scene 2 that is filled in scene 10. Exemplary. |
| D4 Realistic examples | pass | Shower, hand pump, mountain town and a frosty morning are all familiar. The house at 7 °C is the source's number. |
| D5 Personal voice | pass | Calm and direct, in the second person ("the coldest day you remember"). The close lands on a frosty morning. |
| D6 Concise | doubt | About 10 % could go: the duplicate hook (standfirst plus paragraph 1), Fig 10 as a separate figure, and the Frame text and data table repeated verbatim in five ladder descriptions. Twenty-eight inline flag chips also tax the reading flow. |
| E1 Interaction buys thinking | pass | Two sliders. Fig 3 asks for the reader's own coldest day, and its default already shows the point. Fig 11 sets a goal (9 J at 27 °C, with a sentence that reacts when it is reached). Without JS, a −20 °C mark and a static 27 °C pictogram take their place. Both sliders work from the keyboard, with aria-valuetext and polite live regions. |
| E2 Explanation, not just output | pass | Fig 3 shows the gap growing while the distance from 0 K barely changes. Fig 11 recomputes the energy split in squares, not only a number. |
| E3 Motion only for change | pass | No animation at all. |
| E4 Generative activity | fail | Fails by design: owner answer G11 makes this the no-prompt variant. The page is consistent with that: it has no prediction, recall or self-explanation element. |
| F1 (G) Claims traceable | doubt | The ledger renders C1-C33, and the flags link to rows. Problems: (1) "adverts that call it 300 % efficient", but the Carbon Brief note documents that framing in the factcheck itself, not in adverts; (2) "the only place the electricity goes in" (scene 7), right after scene 6 introduced an electric fan; (3) "in every figure on this page: the blue squares", but only Figs 4 and 11 have squares; (4) "Better engineering ... cannot pass the ideal" has no flag; (5) the scope-line chip "simplified" links to C9, which the ledger marks "input", and the legend does not define "simplified"; (6) Fig 2's description says the axis runs to 20 °C, but it ends near 14 °C (top tick 10 °C). |
| F2 Simplifications flagged | pass | Flagged by the scope line, the "ideal limit" tags and the "illustrative" tag on every ladder. |
| F3 Limits stated | pass | Heating mode only, ideal vs real, refrigerant values illustrative, and "real machines have no such simple formula". |
| G1 (G) It works | doubt | No console errors, no network requests, and no horizontal overflow at 1280 or 390. Three collisions: (1) Fig 11 on desktop with the house at 5-6 °C, where the dot label "step 8 K" prints over the axis title "ideal COP"; (2) Fig 10 on desktop, where the axis word "warmer" sits on the headline's baseline and reads "warmer Heat only ever flows downhill"; (3) Fig 11 on phone at 35 °C, where the dot covers the "−3 °C outside" label. |
| G2 (G) Accessibility floor | pass | All SVG text reaches at least 4.5:1 (computed). Native range inputs, a visible focus ring, role=img with title and aria-describedby. The smallest rendered SVG text is 12.4 px on phone. Two caveats: the slider hit area is 28 px high against the plan's 40 px, and about 11 flag links come before the first slider in tab order. |
| G3 Figure description | pass | Every figure has a layered description (type, frame, facts, pattern, claim) and data tables. Fig 2's frame text is wrong (see F1), and the five ladder descriptions are near duplicates. |
| G4 Reading system | pass | Literata at 19 px with leading 1.6, a 627 px column (median about 62 characters per line), #444 on #F8F8F8, and figure widths narrow, column and wide (0.64 / 1 / 1.4). Matches the teardown cluster. |
| G5 Not the default look | pass | No cards, gradients, shadows or emoji. One register throughout; the one variation axis is temperature drawn warmer-up. |
| H1-H3 Outcome | doubt | Not checkable before the pilot. The heat-as-content wording (B6) and the hidden Fig 6 failure are the likeliest confusion hotspots for the simulated-reader confusion hunt (S3). |

### 1.2 Fixes proposed by the reviewer (in priority order)

1. Standfirst: "A good heat pump turns the same unit into three to five" asserts M1 in the page's own voice, in its
   first two lines. Rewrite it, e.g. "delivers three to five units of heat for the same unit of electricity", and
   state the hook once before Fig 1 (cut paragraph 1's restatement or the standfirst).
2. Scene 3 ("Cold air still holds heat", "it is less heat", Notice "Cold air has less heat, not none") contradicts
   scene 2's "heat is the energy that flows". Use "energy" or "thermal energy" for content and keep "heat" for the
   flow. Mirror the change in the Fig 3 claim line and the Fig 6 Notice.
3. Scene 7, "the only place the electricity goes in", is false next to scene 6's electric fan. Say "the only place
   work goes into the refrigerant".
4. Scene 12 Notice, "in every figure on this page: the blue squares": only Figs 4 and 11 have squares.
5. Scene 1, "adverts that call it '300 % efficient'": C22 documents the framing in public debate, not in adverts.
   In scene 12, flag "Better engineering ... cannot pass the ideal" or link it to C16/C18.
6. Scope line: the "simplified" chip links to C9 (an input claim), and the legend does not define "simplified". Fix
   or drop the chip, and explain the chips where they first appear.
7. Fig 10 says "What changed: nothing new" and fails the removal test. Merge it into Fig 9, or recast it as accent
   on grey with only the two downward heat-arrow groups at full strength. Move "warmer" off the headline baseline.
8. Figs 6, 7 and 9, the failure ghosts: Fig 6's ghost is nearly invisible on the −3 °C band. Offset it or draw it
   above the band, and add the plan's crossed heat arrow. On phone, shrink the "Without" panels so each ladder fits
   one 844 px screen (it was 886-905 px).
9. Colour binding: (a) use ink, not vermillion, for the machine bar in Figs 1 and 12 and for the −20 °C marker;
   (b) draw the refrigerant in ink, as the plan table says; (c) in Fig 11, label the grey curve in grey, or draw
   the curve in blue.
10. Fig 11 label collisions: "step N K" over the axis title at 5-6 °C; on phone at 34-35 °C, the dot covers the
    "−3 °C outside" label.
11. Fig 1: two marks crowd the left 15 % of a 0-30 axis. Either draw Fig 1 on 0-6 and let Fig 12 extend the axis
    to 30, or tell the sighted reader why the axis is long.
12. Inline flags: the 28 boxed small-caps chips break the prose rhythm. Render them quieter, and flag each claim
    once (C21 appears twice).
13. Small text fixes:
    - Fig 2's description gives the wrong axis range, and its arrows are not labelled as heat.
    - "reversed Carnot" in Fig 11.
    - "the source text" in the formula details.
    - Fig 3's caption stays at −3 °C while the slider moves.
    - "without any work" in the Fig 9 description is not in the ledger.
14. Accessibility: raise the slider hit area to 40 px, and reduce or describe the flag tab stops that come before
    the first slider.

The reviewer's beauty note, in short: the page is well set but not yet beautiful. Its typography, its text-figure
unit, its colour words, its failure-driven sequence and Figs 3-5 match the exemplars. It falls short on three
counts:

- **Visual ambition:** thin-line diagrams only, and a weak hero.
- **Monotony:** five near-identical ladders.
- **Reading flow:** boxed flag chips.

The reviewer's suggested remedies: put the refrigerant in ink, recast Fig 10 as accent on grey, make the flags
quieter, and give the opening a memorable picture.

## 2. Revision (one pass, 2026-12-03)

Order: fails first, then doubts, then the fixes list. All edits are in `page.html`. The five ladder figures were
regenerated by a script kept outside the repository. Pipeline level of each fix, as in README step 6: **R** =
render, **W** = wording on the page, **P** = would also need a plan change (none was made).

### 2.1 Fail

- **E4, skipped.** It fails by design: owner answer G11 makes this the no-prompt variant. Adding a prompt would
  contradict the owner's decision and the experiment's deliberate variation.

### 2.2 Doubts and fixes, as applied

| Fix | Rubric | Level | What was done |
|---|---|---|---|
| 1 | B1, D6 | W | The standfirst now reads "An electric heater delivers one unit of heat for each unit of electricity. A good heat pump delivers three to five units of heat for the same unit of electricity." Paragraph 1 is cut to the lead-in, which keeps the source's conditions ("for a well-designed heat pump with 10 °C outside and 20 °C inside"). Fig 1's caption is now descriptive and no longer restates the claim. The finding annotation stays, as the plan requires. |
| 2 | B6, D2 | W | The heading is now "Cold air still holds energy". The text reads "Cold is not a substance; it is less thermal energy", and the Notice and the Fig 3 claim line say "less thermal energy, not none". The misconception is voiced as "feels as if there is nothing in it to take". The Fig 6 Notice now reads "energy leaves the air as heat, downhill". |
| 3 | F1 | W | "This is the only place work goes into the refrigerant." |
| 4 | F1 | W | The scene 12 Notice now says "in both square charts". |
| 5 | F1 | W | Scene 1: "claims that it is '300 % efficient'". Scene 12: "cannot pass the ideal, which is a theoretical maximum" now carries a mark to C16. The C16 ledger row now says "this is the theoretical maximum (Carnot) COP", from the Wikipedia section "Theoretical performance limits", which gives the formula as the maximum theoretical (Carnot) efficiency ([note](../../../raw/experiment-research/wikipedia-en-coefficient-of-performance.md)). |
| 6 | F1, G2 | W | Both scope-line chips (C9 "simplified", C28) are gone. The scope line now explains the marks: "Small raised marks such as C22 link to the list of sources and claims at the end, which says where each claim comes from." The ledger legend needs no "simplified" entry. |
| 7 | C2, C4, B7, D6, G1 | R | The merge option was not taken: plan scene 10 has its own figure. Fig 10 is now accent on grey: the refrigerant line, the lift, the drop, the work arrow and the valve are grey. Only the blue and vermillion heat-arrow groups are coloured, drawn heavier, with bold labels. "What changed" now reads "the failing versions are gone and only the heat is in colour: both heat flows point down"; the caption and description match. "warmer" now sits left of the axis tip in every ladder, away from the headline. |
| 8 | C4, B7 | R | Fig 6's ghost is drawn above the band with a ground-coloured halo at 2.5 px, plus a struck-out grey heat arrow. The label reads "without: refrigerant at −3 °C, the same as the air; no heat flows". The prose and caption name the crossed arrow. The phone "Without" panels are cropped to the temperatures they need, and the phone scale is 3.0 px/°C instead of 3.3. Phone figure heights: Fig 6 886 → 700 px, Fig 7 886 → 689, Fig 8 513 → 463, Fig 9 905 → 807, Fig 10 513 → 503. Each ladder now fits one 844 px screen. |
| 9 | C8 | R | (a) The machine bars in Figs 1 and 12 and the −20 °C marker in Fig 12 are now ink. (b) The refrigerant line is ink in Figs 6-9 and grey in Fig 10. The station is marked by the column highlight and the hue of its label. The valve symbol from Fig 5 now sits on the drop in c3, which gives the valve its hue on the ladder. Prose and description say "the dark line is the refrigerant". (c) Fig 11's curve labels are grey, because the plan's colour table puts ideal markers in grey. |
| 10 | G1 | R | In `updHouse`, the step label moves right of the dot when the dot is near the top (py < 80 on desktop, < 290 on phone). The label has a halo. On phone, the "−3 °C outside" label sits above the curve's end. Checked at 5, 6, 27, 34 and 35 °C on both widths. |
| 11 | B1, C2 | R | The first option was not taken: the plan fixes the 0-30 axis "so that scene 12 can reuse it unchanged", so an axis that changes would contradict the plan. The second option is applied: a visible line, "The scale runs on to 30 for a number at the end.", plus larger marks (bar 22 px high, dot r 8). |
| 12 | D6, G2 | R, W | The 27 boxed small-caps chips are now quiet raised ledger marks: the claim ID in soft ink at 0.62 em, with no box and no small caps. Each keeps its link and gains an aria-label ("claim C22 in the sources, added"). Repeat marks removed: C21 in the Fig 12 caption, C24 in scene 10, and C9 and C28 in the scope line. 24 marks remain. C22 stays twice because it backs two different statements (the "300 %" framing and "don't work in the cold"). C24 stays at scene 6 and scene 12, for its two halves. |
| 13 | C7, D2, F1, G3 | W, R | Fig 2's arrows now read "heat, by itself" and "heat, only with work", and the work arrow moved to make room. Fig 2's description now gives "about 14 °C at the top (top tick 10 °C)". Fig 11 says "ideal limit", without "reversed Carnot". The formula details say "the examples above". Fig 3's caption is now true at any slider position. "without any work" is gone from the Fig 9 description. |
| 14 | G2 | R | Both sliders are now 40 px high (measured). Removing the scope-line chips leaves 8 Tab presses to the first slider: 5 marks, 2 figure-description summaries, then the slider. The marks were left in the tab order, because removing them would make the ledger links unreachable by keyboard. |
| — | D6, G3 | R | The ladder descriptions are no longer duplicates. Fig 6 keeps the full frame, plus a sentence on the dark refrigerant line. Figs 7-9 say "The same ladder as Figure 6", and Fig 10 states its grey treatment. The station data table appears only in Fig 10, the whole lap. |

### 2.3 Not done, and why

- **E4** (fail): owner decision G11, as above.
- **A4 Novelty** (doubt): no rubric fix names a change, and a new figure form would go beyond one revision of this
  plan.
- **Fix 7, merge option**: the plan gives scene 10 its own figure, so it was recast instead.
- **Fix 11, the 0-6 axis growing to 30**: this contradicts the plan's fixed 0-30 axis, so the plan-compliant
  option was applied instead.
- **Fix 9c, a blue curve**: not taken, because the plan's colour table puts ideal markers in grey. One side
  effect: the plan's "outdoors printed as a blue label" in Fig 11 is no longer met inside the figure. The
  outdoor −3 °C is still blue in the lead-in sentence right above the figure.
- **Fix 14, taking marks out of the tab sequence**: not done, because it would leave the ledger links unreachable
  by keyboard. The count was reduced instead (see 2.2).
- **Beauty note, "visual ambition"** (drawn outdoor unit, coil, house; one memorable picture): not in the fixes
  list, and a new illustration register would be a plan-level change. Left for the pilot and the owner. Fig 1 is
  less empty, but it is still a number line.
- **H1-H3**: these can only be checked at the pilot. The two hotspots the reviewer named (heat as content, the
  hidden Fig 6 failure) were addressed by fixes 2 and 8.

### 2.4 Re-check after the revision

Headless Chromium at 1280x900 and 390x844 (deviceScaleFactor 1), full page plus viewport slices and per-figure
captures:

- **Console and network:** no console errors and no network requests.
- **Overflow:** none (scrollWidth 1280 and 390).
- **IDs and links:** no duplicate IDs, and every ledger link has its target.
- **Slider states checked:**
  - Fig 3 at −30, −20, −18 and 5 °C.
  - Fig 11 at 5, 6, 27, 34 and 35 °C. At 27 °C the reacting sentence appears ("Three times the step, about a
    third of the COP.").
- **Keyboard:** the arrow keys move the sliders and update aria-valuetext.
- **Without JavaScript:** Fig 3 shows the −20 °C mark and Fig 11 shows the static 27 °C pictogram.
- **Smallest SVG text:** 13.0 px on desktop and 12.4 px on phone (both unchanged).
- **Page height:** desktop 17,476 → 17,564 px; phone 21,875 → 21,336 px.

The first render is not kept as a separate file in the repository. The README's naming (`page-v1.html`,
`page-v2.html`, `critique-v1.md`) was not followed, because this task revised `page.html` in place. The previous
state is recoverable from version control.

## 3. Polish pass (2026-12-03)

Goal: the page's own key ideas should survive a skim (headings, figure titles and captions, bold annotations, the
first sentence of each paragraph). Input: the "what the hurried reader missed" observation in
[results/machine-round.md](results/machine-round.md) section 4 (simulated, not evidence of human learning) and this
critique. `items.md` and the blind sheets were not read, and no change targets a test item. No claim was added or
removed; the ledger (C1-C33) and every mark are unchanged, except that marks moved with the sentences they back.

| Scene | Skim problem | Change |
|---|---|---|
| 1 | The first sentence after Fig 1 voiced M1 ("makes heat from electricity"), so a skim kept the misconception. Fig 1's annotation "three to five times" was true only at the caption's mild conditions. | The "Notice that energy cannot come from nothing ..." sentence now opens the paragraph; M1 follows it. Annotation: "... for the same electricity, on a mild day."; caption: "on a mild day, 10 °C outside and 20 °C inside". Description claim line matches. |
| 2 | The heat-vs-temperature sentence was second, behind "Start with the rule ...". | First sentence: "Temperature says which way heat flows; heat is the energy that flows, and by itself it flows from warmer to colder ...". Heading: "Heat runs downhill on its own" (the qualifier Fig 10 relies on). |
| 3 | The Notice led with the number (243 K); "less thermal energy, not none" was second. | Notice now opens "Notice that cold air has less thermal energy, not none: even at −30 °C ..."; "What a frost changes is the size of the step." is its own sentence. |
| 4 | Heading, first sentence and bold annotation all said "moved, not made"; "+ the work, which also ends up as heat" sat in second sentences and the bars. | Heading: "The energy books: heat from outdoors, plus the work". First sentence: "... need not make heat: it takes most of it from outdoors and adds the work on top." Annotation (desktop three lines, phone two lines, phone figure 20 px taller): "The extra heat is moved, not made; the work becomes heat as well." Caption now leads with the sum ("28 J arrive in the house: 27 J moved from outdoors plus the 1 J of work, which ends up as heat too") and carries the ideal-limit qualifier after it. Closing paragraph leads with "Nothing is created in either machine ...". Description claim line matches. |
| 5 | First sentence was a bare "But heat only flows downhill."; the caption listed parts without saying what the loop does. | The question is now one sentence. Caption: "one closed loop of refrigerant picks heat up at the outdoor coil and drops it off at the indoor coil, every lap. A compressor and an expansion valve sit on the loop between them." |
| 6 | Intro: "Therefore follow one lap." carried nothing; "only above or below matters" was in a later sentence. Station: "Start outside, where the heat has to get in." | Intro opens "Therefore follow one lap, watching one thing: whether the refrigerant is warmer or colder than the air it meets." Station opens with the rule (refrigerant colder than the outdoor air, C24) and then the failing version. After the figure: "As a fan blows ..., the cold liquid refrigerant takes heat from the air and boils into vapour" in one first sentence. |
| 7 | "This is the only place work goes into the refrigerant" was the last sentence. | The paragraph after Fig 7 opens "The compressor is the only place work goes into the refrigerant: it squeezes the vapour ... and makes it hotter". |
| 8 | The sum "heat from outdoors + work = heat into the house" was the second sentence. | The Notice sentence now comes first (also matches the plan's text-figure unit: the paragraph after a figure starts "Notice"). |
| 9 | The boiling-point mechanism and the mountain town were third and fourth sentences. | The paragraph is split: the failure paragraph ends "... fixes this with a fact about boiling."; the next opens "Lower the pressure on a liquid and it boils at a lower temperature: in a mountain town ...". Caption: "drops the pressure, and at lower pressure the liquid boils at a lower temperature: part of it boils off ...". |
| 10 | Heading "The whole lap" was a label. Annotation "Heat only ever flows downhill" was true only with a qualifier and, skimmed beside Fig 2's "To make it flow up, work has to be put in", read as a contradiction; "carrier" was never defined. | Heading: "The whole lap: heat flows downhill twice". Annotation (both layouts): "Heat flows downhill at both coils; the compressor lifts the refrigerant." Caption: "The compressor lifts the refrigerant's temperature". The paragraph after the figure opens "What climbs is not the heat but the refrigerant's temperature ...". Description claim line matches. |
| 11 | First sentence "But the lift is not free ..." stopped before the point; "COP is not a number printed on the box" was the last sentence, and the caption opened with the "ideal limit" qualifier. | The first two sentences are joined: "... not always the same size: as the house warms, the step ... grows, and each joule of heat needs more work." Notice opens "Notice that COP is not a number printed on the box: ...". Caption opens "COP is not a fixed number of the machine: the bigger the step ..., the less heat one joule of work moves", then "The curves show the ideal limit, which depends only on the two temperatures." |
| 12 | Heading "Ideal and real" was a label; "Two reasons for the gap come straight from the loop." named no reason; M5b ("the limit comes from heat flowing only downhill, not from today's technology") was buried mid-paragraph. Annotation "still three to five times a heater" was true only at 10 °C / 20 °C, beside a point at about 2. | Heading: "Ideal and real: far below the limit, well above a heater". First sentence: "But these are ideal numbers, and real machines stay far below them." Gap paragraph opens with both causes in one sentence (C24, C25). M5b now opens its own paragraph: "Better engineering can narrow these losses but cannot pass the ideal, because the ideal is a theoretical maximum set by heat flowing only downhill, not by today's technology." Annotation: "Far below the ideal, still well above a heater."; caption opens "Real heat pumps sit far below the ideal limit and still well above a heater." and keeps the 3 to 5 at 10 °C / 20 °C. Description claim line matches. "−20 °C" no longer breaks across lines. |

Not changed: the title, the standfirst and scene 3's first paragraph (it voices M2 as a question that the heading
answers); the failure-first openings of scenes 7 and 9 (the headings and captions already carry their point); the
details boxes (collapsed by design).

**Skipped items in section 2.3.** None was both cheap and right. Fix 9c's side effect (the plan's blue "outdoors" label
in Fig 11) was tried, but a blue label on the grey ideal curve is exactly the C8 deviation the reviewer flagged, so it
was reverted. E4, A4, the Fig 10 merge, the 0-6 axis, keyboard tab stops and the illustration register stay as
section 2.3 explains.

**Length.** Visible prose 1,834 → 1,861 words, captions 455 → 513, headings 57 → 78 (about +4 % overall). Page
height desktop 17,564 → 17,810 px, phone 21,336 → 21,679 px (longer headings wrap to two lines, and one paragraph
was split).

**Re-check** (headless Chromium, 1280x900 and 390x844, deviceScaleFactor 1): no console errors, no network
requests, no horizontal overflow (scrollWidth 1280 / 390), no duplicate IDs, every ledger link has its target. The
Fig 3 slider was moved to −30 °C and the Fig 11 slider to 27 °C (the reacting sentence appears) and 35 °C, both from
the keyboard. Without JavaScript the static −20 °C mark and the 27 °C pictogram are shown. Fig 4 (both layouts),
Figs 1, 5, 10 and 12 and the changed headings were inspected for collisions; none found.

## 4. Second review (2026-12-03)

A second, independent reviewer scored the polished page against the rubric. The reviewer did not see `items.md` or
`results/`, and neither did the reviser. Reviewer's automatic checks: no console errors, no network requests, no
horizontal overflow at 1280, 390 or 320 px.

### 4.1 Rubric

| Criterion | Verdict | Reviewer's note |
|---|---|---|
| A1 (G) Finding worth showing | pass | Title and lede carry the finding: heat is moved, not made, and the advantage shrinks as the step grows. Scene 10's headline states the hidden link the plan wanted made explicit. |
| A2 Named reader | pass | Pitched at a lay adult who uses °C: kelvin is built from scratch, jargon sits in details boxes, and the instances suit that reader. Gap: joules arrive in scene 4 without a gloss after the lede spoke of "units". |
| A3 Form matches need | pass | Understanding content only; no buying advice and no flow temperature, as the freeze requires. |
| A4 Novelty | doubt | The failure-first temperature ladder is a good lay version of a textbook diagram. Well executed rather than new. |
| B1 Motivating opening | pass | The 1 vs 3-5 puzzle is stated with a figure, but the figure makes it weakly: both marks sit in the left sixth of a 0-30 axis. |
| B2 Micro-motivation | pass | Scenes 6, 7 and 9 open with the failing version; scene 8 with a "therefore". |
| B3 Causal spine | pass | But/Therefore connectives at every transition. |
| B4 Concrete before abstract | pass | Pictogram before the name COP, instances before stations, formula only in a details box. |
| B5 One new thing per step | doubt | Scene 9 carries three things (pressure lowers the boiling point, the mountain town, the flash), because pressure is never used earlier although condensing at 40 °C and boiling at −10 °C both depend on it. |
| B6 Misconception confronted | pass | M1, M2/M2b, M3, M4 and M5b are each refuted on the page. |
| B7 Focused structure | pass | Twelve scenes; ladder scenes tight. About 6,400 words including descriptions and ledger; the visible main line is about half. |
| B8 Rediscoverable steps | doubt | "Be colder than it" is a move the reader can make, but nothing explains why the refrigerant can boil at −10 °C and condense at 40 °C, so the stations feel stipulated. |
| C1 Core ideas have figures | pass | 12 figures, one per scene; the analogy is a table. |
| C2 One idea per figure | pass | Each figure passes the removal test. |
| C3 Form fits the relation | pass | Ruler, unit squares, key frames, curve, dot strip: each suits its relation. |
| C4 Emphasis on the point | doubt | Fig 10 greys out the purple work arrow and the green valve, so the synthesis loses the work term. In Fig 1 the visual weight falls on an empty axis. |
| C5 Words at the parts | pass | Labels sit on the marks. Fig 1's annotation sits top right, far from the marks; Fig 3's 10 K bracket is about 10 px tall. |
| C6 (G) Graphical integrity | pass | Measured in the DOM: ruler linear from 0 K, ladder linear, Fig 11 values match the formula, Fig 12's −20 °C marker at COP 2. |
| C7 Diagram stands alone | pass | Titles, labelled arrows, "illustrative" tags, locator loop, captions. The ladder's "What changed" lines name phases the figures do not draw. |
| C8 Consistent colour vocabulary | pass | Four hues used the same way in prose, marks and knobs; coloured text 4.50-4.88:1. The ink heat-pump mark in Figs 1 and 12 is defensible. |
| D1 No seductive details | pass | Each instance carries the mechanism; no ornament. |
| D2 Jargon handled | doubt | "Units" switch to joules with no gloss; "thermal energy" appears in scene 3 after scene 2 defined heat as "the energy that flows". |
| D3 Bounded analogy | doubt | "The pump lifts the water itself" vs "the compressor lifts the refrigerant, which carries the heat" reads like a bucket elevator, the same move; the break is not sharp. |
| D4 Realistic examples | pass | The 7 → 27 °C house is odd but lightly framed; the 10/20 °C case anchors scenes 1 and 12. |
| D5 Personal voice | pass | Direct and calm. |
| D6 Concise | doubt | The display formula W = Q / COP is never used again; the scope blockquote and the scene 6 meta paragraph could lose a third. |
| E1 Interaction buys thinking | doubt | Both sliders work by mouse and keyboard. But in the JS state Fig 11 hides the 27 °C reference that the no-JS state shows, so a reader who does not drag never sees the 28 → 10 comparison. Fig 3's slider is horizontal while its mark moves vertically, and the growing step is a few pixels. |
| E2 Explanation, not just output | doubt | Fig 11 shows that COP falls with the step but not why; nothing links back to the ladder. |
| E3 Motion only for change | pass | No animation; reduced-motion query present. |
| E4 Generative activity | fail | By design: owner decision G11 makes this the no-prompt variant. Not a fix item. |
| F1 (G) Claims traceable | pass | All 33 ledger claims rendered with anchored flags; every number recomputed and matching. |
| F2 Simplifications flagged | doubt | "The meter counts only the purple square" and "the only place work goes in" ignore the fan that the input mentions (P9). |
| F3 Limits stated | pass | Heating mode only, ideal vs real, illustrative refrigerant temperatures; scene 12 says the formula does not model real machines. |
| G1 (G) It works | pass | No console errors, no network requests, no overflow at 1280, 390 or 320 px; sliders, 15 details and 48 claim links work. |
| G2 (G) Accessibility floor | pass | Contrast ≥ 4.5:1, native labelled sliders with 40 px hit areas, 3 px focus outlines, role=img with titles. At 320 px SVG text drops to about 10 px, below the plan's 12 px floor. |
| G3 Figure description | pass | Layered "in words" descriptions in fixed order; no-JS twins present. |
| G4 Reading system | pass | Literata at 21.85 px, 627 px column, wide figures at 1.4x; phone body 19.55 px. |
| G5 Not the default look | pass | One calm technical register; no gradients, cards or shadows. |
| H1 Readers can answer | doubt | Not testable here. Likely weak spots: why the refrigerant condenses indoors and boils outdoors, and why a bigger step costs more work. |
| H2 Confusion hotspots | doubt | Predicted: scene 6 (a liquid boiling at −10 °C?), scene 8 (why does hot vapour turn to liquid?), the opening of scene 11 ("lift" vs "step"). |
| H3 Memorability | pass | The two downward heat arrows and "making a fluid colder than the frost" are strong. |

Beauty note, in short: one calm technical register close to the Ciechanowski end of the teardowns; the ladder
sequence (Figs 6-10) and Fig 4's unit squares are the strongest craft. Weak spots: Fig 1 (comparison lost in an
empty 0-30 axis), Fig 3 (the growing step invisible at full scale), Fig 11 (slider not aligned with the axis it
drives) and Fig 10 (the work colour drained from the synthesis).

### 4.2 Fixes proposed (reviewer's order)

1. Introduce pressure where it first does work: the C23 fact at scene 6 (low pressure, so the refrigerant boils
   below the −3 °C air); in scene 7, the compressor's higher pressure also raises the condensing temperature; scene 9
   then only reverses this.
2. Explain why a bigger step costs more work by tying it to the ladder; separate the refrigerant's lift from the gap
   between the two airs. Optionally a ghosted taller rise on a mini ladder.
3. Keep Fig 11's hollow 27 °C reference in the JS state.
4. Scene 12's "lifted further than the gap, as the ladder showed" clashes with scene 6's "only above or below each
   band counts": reprise a small ladder or word it qualitatively.
5. Fig 1 on a 0-6 axis or as unit squares; let Fig 12 zoom out to 0-30 with the 0-6 window shaded.
6. Fig 11: lay the slider track under the 5-35 °C axis so knob and dot share x; drop the duplicate label.
7. Fig 3: a magnified inset (230-290 K) or a growing "step to the house" bar; consider a vertical slider.
8. Fig 10: work arrow purple and valve green, as the plan says ("all four stations in their hues"); rewrite its
   "What changed" line about the physics.
9. Gloss the joule in scene 4; use "heat" and "thermal energy" consistently or gloss the second.
10. Ladder Figs 6-9: label the refrigerant segments liquid, vapour, liquid + vapour.
11. Flag that the fans also use electricity.
12. Phone: the stacked "without" panels crop the 40 °C tick; keep one y-range. At 320 px SVG labels fall to about
    10 px; switch to the narrow artboard sooner or enlarge the labels.
13. Cut or move the display formula W = Q / COP; rephrase the scene 1 and scene 12 "Notice" sentences that point at
    nothing on screen.
14. Sharpen the analogy's breaking point: heat cannot be grabbed and pushed, so the machine makes its carrier
    colder than the outdoors and then hotter than the house.

### 4.3 What was done

Order: the fail, then the doubts, then the fixes list. All edits are in `page.html`, made by a script and checked
in the browser; no claim was removed, and the only ledger change is C23 (below).

| Fix | Rubric | What was done |
|---|---|---|
| 1 | B5, B8, H1, H2 | Scene 6, after Fig 6: "It can boil while colder than freezing air because it is at low pressure here, and the lower the pressure on a liquid, the lower the temperature at which it boils" (C23), with the mountain town (C32) moved here from scene 9. Scene 7 gains a paragraph: the higher pressure "raises the temperature at which the refrigerant boils, or condenses back into liquid, to above the room's (C23). So indoors the vapour can condense." Scene 8: "Giving up its heat at high pressure ...". Scene 9 now only reverses the squeeze: "in the valve the pressure drops abruptly, and with it the boiling point", then "At the low pressure the liquid is suddenly above its own boiling point, so part of it boils off at once ...". Ledger C23 now states both directions and the condensing temperature, sourced to the OpenStax 10.3 definition (boiling point = temperature at which the vapour pressure equals the surrounding pressure; condensing is the reverse) and to the input for low and high pressure on the two sides (C12, C13). No new number. |
| 2 | E2, H1, H2 | Scene 11 now opens: "But the lift is not free, and its size depends on the step between the outdoor air and the house air. A warmer house means the refrigerant must be squeezed hotter still before heat will flow out of it, downhill, into the house (C24), so the compressor lifts it further and does more work for each joule of heat (C6)." "Lift" now names the refrigerant's climb and "step" the gap between the airs. The optional mini ladder was not added (see 4.4). |
| 3 | E1 | Fig 11's hollow "27 °C: 10.0" reference is now drawn in both states (wide and phone). In the JS state the dot hides it only at 27 °C, and its label yields to the dot's label from 21 °C up, so the two never collide (checked at 5, 20, 21, 27, 34 and 35 °C). Description updated. |
| 4 | — | Worded qualitatively: "the compressor has to lift it by more than the gap between the two airs (C24): on the ladder it had to swing from below −3 °C to above 7 °C, more than the 10 K between them." Scene 6's "only above or below each band counts" is gone with the intro cut (D6). |
| 5 | B1, C4, C5 | Partly. The axis change was not made (see 4.4). Fig 1's finding annotation now sits at the left, directly above the two marks, and the note "The scale runs on to 30 for a number at the end." sits above the empty right part it explains. |
| 6 | E1 | The house slider now sits directly under Fig 11's x-axis: its track spans 5-35 °C plus one knob width, so knob and dot share x (measured: equal to 0.1 px at 1280, 390 and 320 px). The visible "house temperature" label is dropped (it stays for screen readers); the vermillion axis title above the slider names it. On phones the separate value readout is hidden; the readout line below gives the value. |
| 7 | C5, E1 | Fig 3 gains "the same step, enlarged:": an ink bar on a 0-40 K scale (5.5 px per K) that grows with the slider, from 10 K to 37 K, with a dashed blue outline at 27 K for the very cold day (shown when the slider is away from −20 °C, like the ruler's dashed mark). Dragging left now visibly widens something. Caption and description updated. The "outdoor air is still ... above" label is held clear of the bar. The vertical slider was not built (see 4.4). |
| 8 | C4 | Fig 10 (wide and phone): the refrigerant line is ink again, the work arrow and "work in" purple, the valve green, and the compressor and valve station labels and locator dots in their hues, as the plan's scene 10 specifies. The heat arrows keep their heavier stroke and bold labels. "What changed" now reads "heat flows down twice; the only climb is the refrigerant's, paid for by the compressor"; caption, title and description match. |
| 9 | A2, D2 | Scene 4: "(A joule is a small amount of energy; the ratios are the same in kilowatt-hours, the unit on an electricity bill.)" Scene 3 glosses the term at its first use: "less *thermal energy*, the energy a body holds by being warm (heat is this energy on the move)". |
| 10 | C7 | Phase labels on the refrigerant line, wide and phone: Fig 6 "refrigerant: liquid → vapour"; Fig 7 "vapour" on the rise; Fig 8 "vapour" and "liquid" at the two ends of the indoor segment; Fig 9 "liquid" before the drop and "liquid + vapour" after it. Descriptions updated. |
| 11 | F2 | Scope line: "the electricity the fans use is left out". Scene 4: "in this ideal picture, which leaves out the fans, the meter counts only the purple square". "The only place work goes into the refrigerant" (scene 7) stays: the fans work on air, not on the refrigerant. |
| 12 | G2 | The phone "without" panels of Figs 6 and 7 now use the same y-range as their fix panels, with the 40 °C tick (Fig 6 phone 700 → 795 px, Fig 7 689 → 787 px; Fig 9 already matched). Fig 7's grey ghost arrows were shortened so they no longer cross the "7 °C room" label. Below about 376 px, figures now run nearly edge to edge (4 px margin, captions keep the gutter) and figure text is scaled up slightly (narrow artboards and narrow figures 1.08x, column figures 1.65x). Smallest rendered SVG text at 320 px: 12.2 px (was 9.9); at 390 px unchanged (12.4). The narrow ladders' "heat out, downhill" arrows and label moved 3-8 units left to stay clear of the valve. At that width the Fig 3 control row puts its label above the slider. |
| 13 | D6 | The display formula W = Q / COP moved into the scene 11 formula details box, with its ledger mark (C3). Scene 1: "Energy cannot come from nothing, so ..." (no "Notice"). Scene 12: "In both square charts, Figures 4 and 11, most of the heat came from the blue squares: the outdoors." |
| 14 | D3 | Scene 10: "A water pump grabs the water and pushes it uphill. Heat cannot be grabbed and pushed; it only ever flows downhill. So a heat pump changes the temperature of its carrier instead: it makes the refrigerant colder than the outdoors to take heat in, and hotter than the house to give it off." The filled analogy row matches. |
| — | D6 | Scope line cut from about 60 to about 40 words; the scene 6 frame paragraph from about 95 to about 65 words. |

### 4.4 Not done, and why

- **E4** (fail): owner decision G11, as in 2.1.
- **A4 Novelty** (doubt): no fix names a change; a new figure form would be a plan-level change.
- **Fix 5, the 0-6 axis growing to 30 in Fig 12, or unit squares in Fig 1**: contradicts the plan, which fixes
  one 0-30 axis "so that scene 12 can reuse it unchanged" (scene 1) and "the scene-1 axis (COP 0-30) unchanged"
  (scene 12). The annotation was moved to the marks instead. If the owner wants the zoom, the plan should change
  first.
- **Fix 2, the optional mini ladder with a ghosted taller rise**: not added. The new sentence makes the link in
  words; an extra mini ladder in scene 11 would put a second figure next to the interactive one (C2, B7).
- **Fix 7, a vertical slider beside the ruler**: not built. Vertical range inputs need writing-mode support that
  differs across browsers, and the new horizontal step bar already moves in the slider's direction.
- **H1-H3**: only checkable at the pilot. The hotspots the reviewer named (boiling at −10 °C, condensing indoors,
  lift vs step) were addressed by fixes 1 and 2.

### 4.5 Re-check

Headless Chromium at 1280x900, 390x844 and 320x800 (deviceScaleFactor 1), per-figure captures and viewport slices
(kept in the session scratchpad, not in the repository):

- **Console and network:** no console errors, no network requests.
- **Overflow:** none (scrollWidth 1280, 390, 320), also with all 15 details boxes open.
- **IDs and links:** no duplicate IDs; every in-page link has its target; each of the 27 ledger marks' aria-label
  matches its ledger status.
- **Sliders:** Fig 3 by keyboard (Home, ArrowRight ×10, End): −30 °C gives 243 K and a 37 K bar, −20 °C hides the
  dashed reference, 5 °C gives a 2 K bar. Fig 11 at 5, 20, 21, 27 and 35 °C: knob and dot share x at all three
  widths; at 27 °C the reacting sentence appears. Eight Tab presses reach the first slider, as before.
- **Without JavaScript:** Fig 3 shows the −20 °C mark and the dashed 27 K outline; Fig 11 shows the 27 °C reference
  and the static pictogram.
- **Smallest SVG text:** 13.0 px desktop, 12.4 px at 390, 12.2 px at 320.
- **Collisions:** checked by bounding boxes and by eye for every figure at all three widths; none beyond adjacent
  lines of the same label.
- **Page height:** desktop 17,810 → 18,416 px; phone 21,679 → 22,436 px (equal-height phone panels, the Fig 3 bar,
  the scene 6 and 7 pressure sentences).

## 5. E4 fix (2026-12-03)

The second review's one fail, E4 "Generative activity", is now addressed. Owner decision for this fix: the page keeps
**no prediction prompt** (exemplar style, G11), but may carry a generative activity that is not predict-then-reveal.
Pattern: [self-explanation and recall prompts](../../../wiki/patterns/self-explanation-and-recall-prompts.md), kept
light (two prompts, structured, answer collapsed). `items.md` and `results/` were not read; the prompts were chosen
from the plan's key points and the reviewer's H1/E2 notes, not from any test item. No new claim: every statement in
the answers is already on the page and in the ledger (C24, C6, C30, the scene 8 sum).

| Where | What was added |
|---|---|
| Scene 10, after the "Notice the blue arrows ... That is the whole trick." paragraph, before the cooling-mode details box | **Explain it to yourself** (visible, small-caps run-in label): "Without looking back at Figure 10, finish both sentences in your own words. Heat flows from the −3 °C air into the refrigerant because ... And heat flows from the refrigerant into the 7 °C house because ..." A closed box "Compare: One way to say it" holds the intended reasons: colder than the air outdoors; squeezed by the compressor hotter than the house; heat flows downhill both times, what climbs is the refrigerant's temperature, and the work ends up in the house as heat too. Fill-in-the-reason form, as the pattern prefers over an open "explain this". |
| Scene 11, after the "Notice that COP is not a number printed on the box ..." paragraph, before the formula details box | **Explain it to yourself**: "The slider changed the warm end of the step; a colder day changes the cold end. Thinking of the ladder, why does the dashed curve for a −15 °C day lie below the solid one at every house temperature?" Closed answer: the refrigerant must be colder than the outdoor air to take heat in; on a −15 °C day it must be made colder still, so the compressor must lift it further to get it hotter than the house (C24 mark); a bigger lift costs more work per joule of heat, so COP is lower. This asks the reader to apply the scene 11 mechanism (stated for the warm end) to the other end, which the page only states as "steepens the step from the other end"; it also answers the reviewer's E2 note (Fig 11 shows that COP falls, not why). It explains a curve already on screen, so it is not a prediction. |

Markup and style: `<div class="self-explain" role="group" aria-labelledby="se-1|se-2">` with the question paragraph
and the page's existing `details.more` box (kind label "Compare"); four lines of page-rule CSS (`.self-explain`,
`.se-kind`), tokens only, no new hue. Native `<details>`, so it works without JavaScript and from the keyboard.

**Conflict with the plan, for the owner.** [plan.md](plan.md) still says "No reader prompts ... including disclosures
that ask a question (owner answer G11)" (section 6 rules), lists E4 as "fail by design", and its section 8 row 2 notes
that restoring the scene-10 prompt would make item Q2 overlap a prompt again (that note is the plan's; `items.md` was
not read to check it). The plan was not edited here. If the owner keeps this fix, plan.md (G11 interpretation, section
8 row 2, the E4 rubric row) should be updated, and the experiment's "prompt-far" premise for this page re-checked.

**Re-check** (headless Chromium, 1280x900, 390x844 and 320x800, deviceScaleFactor 1; captures in the session
scratchpad, not in the repository): no console errors, no network requests; no horizontal overflow (scrollWidth 1280,
390, 320) with both answers closed and open; no duplicate IDs; every in-page link has its target (the new C24 mark
included, aria-label "added" matches the ledger). Keyboard: from the paragraph before the first prompt, one Tab reaches
its summary (focus ring visible) and Enter opens it; the Fig 11 slider still works (End gives 35 °C, COP 8.1).
Without JavaScript both prompts and their closed answers render and open. Inspected by eye at desktop and phone,
closed and open: the label, question and box align with the column; no collisions. Page height: desktop 18,416 →
18,820 px, phone 22,436 → 22,907 px (answers closed). Print: the answers stay closed, like the other details boxes.

Rubric effect (reviser's reading, not a new independent review): E4 fail → pass (a self-explanation prompt at the two
load-bearing points, answers hidden until asked). E2 doubt is helped by the scene 11 prompt. D6 cost: about 200 words,
a little over half of them inside the closed boxes.
