---
title: Rubric critique and revision log, german-federal-legislation
page: page.html
date: 2026-12-03
reviewer: independent reviewer agent (quality rubric, groups A-G), on screenshots at 1280x900 and 390x844, the HTML, the plan and the claims ledger; items.md not seen
revision: one revision (README step 6), by the generator, from the generator's build sources
---

# Critique and revision: Who can stop a German federal law?

## 1. The review

Console errors at both widths before the revision: none.

| Criterion | Verdict | Note (reviewer) |
|---|---|---|
| A1 (G) Finding worth showing | pass | The H1, which comes back as the closing line, states the counting-rule consequence ("For some bills, silence in the Bundesrat means no. For the rest, silence means yes."). It matches plan 1.2 and is more than a restatement of the topic. |
| A2 Named reader | pass | The lede box names the reader ("readers who did not grow up with its institutions"), and scene 3 addresses US and UK expectations. The reason this reader cares is not stated on the page; the plan marks it as an assumption. |
| A3 Form matches need | pass | Deadlines, the consent list, the Brandenburg case and who may call the committee all sit in collapsed details boxes. The main line stays explanation. |
| B1 Motivating opening | pass | Section 1 opens on "31 to 0, and the bill failed" with figure 1 and the 38 grey votes. Weakness: the hook says "The act fails" as if final, but in section 7 and figure 9 the same version A becomes law through the committee. A reader can feel the puzzle was overstated. |
| B2/B3 Micro-motivation, but/therefore spine | pass | Every section ends on a But/So/And-if line that opens the next. Section 2 still reads partly as a list (three starts, then the detour), as the plan predicted. |
| B4 Concrete before abstract | pass | The vote comes before the counting rule (s5), the two bill versions before the bill-type rule (s4). |
| B5 One new thing per step | doubt | Scene 5 carries three linked facts (blocks, split means abstain, 35 of all 69), accepted by the owner (F5). Figure 8 holds two ideas (threshold ladder, seat strip); its title names only the second. |
| B6 Misconception confronted | pass | M1 dashed expectation panel (fig 3); M2 crossed-out ghost bar plus the Bundestag-rule sentence (s5); M4 seat strip (s8); M5 Brandenburg details box; M6 "nobody is elected to it". The M2 ghost bar is visually weak. |
| B7 Focused / B8 Rediscoverable | doubt | Structure focused. The bill-type criterion is stated, not derived, as the plan accepts. Some messages repeat three or four times (see D6). |
| C1 Core ideas have figures | pass | Each of the 9 scenes has a figure. |
| C2 Each figure carries its scene's one new thing | doubt | Figs 1-7 do. Fig 8 carries two. Fig 9 does not show its scene's new thing ("propose then reject") except as a small inset note. Fig 6 repeats fig 5's full 16-tile grid (about 400 px desktop, 760 px phone), so the new element sits below a block the reader has just seen. |
| C3 Form fits relation | pass | Swimlanes for hand-offs, unit chart for 35-of-69, aligned panels for the contrasts, seat strip for members versus present. |
| C4 Emphasis on the point | pass | Old swimlane steps grey, one vermillion accent. In fig 9 the thick vermillion trace runs beside the blue and green arrows as a doubled line, which makes the route busy. |
| C5/C7 Words at the parts, diagram stands alone | doubt | Fig 9 draws no "Law" or "Fails" end nodes (the plan asked for both plus a grey "not covered" stub). Fig 2 runs the Bundesrat-start route right to left. Fig 2's government start dot has no "can start a bill" label. |
| C6 (G) Graphical integrity | pass | Equal vote dots; 69 and 100 cells to scale; seat strip flagged schematic; swimlane caption says no time scale. |
| C8 Consistent colour vocabulary | doubt | (1) Fig 4 marks the differing bill line in Bundesrat purple, though it is a property of the bill. (2) Fig 9's vermillion trace starts inside the orange government lane, where c2 and c5 nearly merge for deuteranopes, and is labelled only at its end. (3) The verdict "No consent: fails (unless the mediation committee ...)" sets a green actor word inside a vermillion verdict. |
| D1 No seductive details | pass | No ornament; icons are identity markers. |
| D2 Jargon handled | pass | Consistent terms. "Chancellor majority" introduced in s8 and never used again. |
| D6 Concise | doubt | 1,591 words of prose, top of the 1,300-1,600 target. "Meets every bill a second time" three times; "the source text skips the committee" four times; fig 1 title repeats the s1 heading; 39 flag chips in 1,591 words (27 "added"), up to three in one sentence. |
| E1 Interaction buys thinking | doubt | All states operated and correct. (1) The click cycle supports, split, opposes makes the goal-1 move (split to supports) pass through "opposes". (2) On a 390 px phone the tile grid is about 760 px tall, so the verdicts are off screen after tapping a top tile. (3) The static fig 5 tiles look like the clickable fig 6 tiles but do nothing. |
| E2 Explanation, not just output | pass | Each panel names the motion, the count against 35 and a verdict sentence. |
| E3 Motion only for change | pass | One 150 ms opacity change, off under reduced motion. |
| E4 Generative activity | pass | Not applicable by design (owner G11). |
| F1 (G) Claims traceable | pass | Every sentence checked against ledger rows 1-44 and the input; every ADD row linked from a flag; sandbox answers correct. |
| F2 Simplifications flagged | doubt | Figs 7 and 9 always loop through a Bundestag re-vote (GG requires it only if the committee proposes changes) and omit that the Bundesrat may call the committee before an approval vote. The "simplified" chip renders without a border and with a stray space before the colon. |
| F3 Limits stated | pass | Visible "Not covered" line at the end of s9. |
| G1 (G) It works | doubt | No console errors, no overflow, no-JS fallback works. Fig 9 clips its "Overrules it?" box at the right edge. On phone, fig 5's ghost bar is an empty dashed box. |
| G2 (G) Accessibility floor | doubt | (1) The s1 heading's accessible name is "131 to 0, and the bill failed". (2) The live region says "Consent: 37 of 35 needed" and never announces the verdict. (3) With JS off, the tiles stay buttons that do nothing. |
| G3 Figure description | pass | Every figure has an SVG title, caption and a collapsed "Figure N in words"; fig 5 adds a data table. |
| G4 Reading system | pass | Literata, 19 px/1.6, about 70 cpl, #F8F8F8; wide figures 878 px with phone step-list twins. |
| G5 Not the default look | pass | One register; the boxed small-caps flag chips tip toward clutter. |
| Text-figure orientation on phone | **fail** | Desktop layout directions in the prose are wrong on a phone: "the Bundestag on the left and the Bundesrat on the right" (s1), "On the left, the expectation; on the right" (s3), "each lane is one body; ... the other two starts in grey" (s2), "the lanes have no time scale" (fig 2 caption). |

Reviewer's beauty note, in short: close to the Reuters/Ciechanowski end of the exemplars; what kept it tidy rather than
beautiful were the two near-identical 16-tile grids, a cramped and clipped fig 9 without drawn end states, about 39
boxed flag chips, and a ghost bar that was only an empty dashed box.

### Fixes requested (priority order)

1. P1 fig 9: "Overrules it?" box clipped at the right edge; move it or widen the viewBox.
2. P1 fig 9: draw the end states, one "Law" node (with a grey "certification and promulgation: not covered" stub) and one "Fails" node, replacing the "yes: law / no: fails" text notes.
3. P1 scene 6 sandbox, phone: verdicts about 760 px below the top tiles; sticky verdict panels or a compact verdict strip.
4. P1 scene 6 sandbox: change the cycle to split, supports, opposes, split (or two targets per tile); update the instruction line.
5. P1 phone prose: reword the left/right and lane/grey directions so they work in both layouts.
6. P2 fig 5 ghost bar: draw it as a real bar (31 filled cells, threshold at 16 "majority of votes cast: passes"), dashed and crossed out.
7. P2 fig 6 duplicates fig 5's tile grid: compact fig 5's tiles, or drop the grid from fig 5; at minimum make the static tiles look non-clickable.
8. P2 fig 4: highlight the differing line in the accent or neutral ink, not Bundesrat purple; change the sentence.
9. P2 fig 9: the vermillion trace starts in the orange government lane; start it at the Bundestag vote, label its start, or use a dashed or halo stroke.
10. P2 accessibility: s1 heading name "131 to 0 ..."; hide the number from assistive tech and add a separator.
11. P2 live region: announce "<n> votes for consent, 35 needed: <verdict>. <m> votes for an objection: <verdict>."
12. P2 hook: say "fails, for now" (or "refuses consent") in s1 and fig 1, so the later rescue is a development.
13. P3 D6 cuts (about 10 %): repeated "meets every bill a second time" and "the source text skips the committee"; fig 1 title; "Chancellor majority".
14. P3 fig 8: retitle to cover both parts.
15. P3 flag density: merge adjacent "added" flags; fix the "simplified" chip.
16. P3 figs 7 and 9: label the re-vote "if changed" or flag it; flag the omitted pre-vote committee call.
17. P3 fig 2: label the government's start dot; re-route the Bundesrat start so it does not run right to left.
18. P3 no-JS: tiles should not invite clicks that do nothing.

## 2. The revision

The page was regenerated from its build sources (one revision). Re-checked in headless Chromium at 1280x900 and
390x844 (full page plus viewport slices, each changed figure, every sandbox state, keyboard, no-JS, reduced motion):
no console errors or warnings, no network requests, no horizontal overflow (scrollWidth 1280 and 390), no clipped or
overlapping SVG labels, smallest figure text 12.5 px.

### Fail

- **Text-figure orientation (fixed).** s1: "Here is the score, first in the Bundestag, then in the Bundesrat". s3: "The
  dashed panel is the expectation; the other shows what the Bundesrat can actually do". s2: "The figure follows our
  act, the government's bill; the other two starts are shown in grey" (true on the phone twin too, whose aside lists
  the other starts). Fig 2 caption: "Order only, with no time scale." s9: "version A's route is marked in vermillion"
  (a band on desktop, an underline on the phone steps). The figure descriptions of figs 1, 3 and 6 now say
  "first/second" instead of "left/right".

### Doubts

- **B1 hook (fixed, fix 12).** s1: "The act fails, at least for now." Fig 1 verdict: "Result: failed, for now."
- **B5 / fig 8 (fixed, fix 14).** Title: "A bigger objection raises the bar, and absent members count against it."
  Scene 5 stays one scene (owner F5).
- **B7, D6 (partly fixed, fix 13).** Removed from the fig 2 caption the second copy of "meets every bill a second
  time" (kept in the figure annotation and the section's closing connective). "The source text skips the committee"
  now appears once, in the s7 paragraph (shortened), and is gone from the fig 7 caption, the fig 9 caption and the
  fig 9 flag. Fig 1 retitled "Not one vote against, and still no law." "Chancellor majority" dropped. Further cuts:
  a redundant "Under no circumstances can it amend a bill", "They never edit the adopted text", "Version B becomes
  law with exactly the vote that killed version A" (also at odds with "for now"), the fig 8 lead-in, the fig 9
  lead-in list. Measured with the same script on v1 and v2: main prose 1,520 to 1,424 words (-6 %), captions 271
  to 232 (-14 %), together -7.5 %; details boxes +19 words (the new simplification note). Short of the reviewer's
  10 %: the remaining sentences each carry a claim, a connective or a figure pointer.
- **C2 (fixed).** Fig 9 now shows the scene's consequence as a drawn sequence in the Bundesrat lane: "start a bill",
  a tick for "state election", "and later reject it", under "Who sits here changes with every state election, so
  the Bundesrat can:" (phone twin: the same sentence as an aside). The fig 5/6 duplication is fixed (fix 7).
- **C5/C7 (fixed, fixes 2 and 17).** End states drawn in fig 9; fig 2 re-routed and all three start dots labelled.
- **C8 (fixed, fixes 8 and 9).** (1) Fig 4's differing line is a neutral grey highlight with an ink bar and bold
  text; the prose says "one highlighted line". (2) Version A's trace now starts at the Bundestag vote (never in the
  orange lane), is labelled "Version A" at its start and at its end, and is drawn as a broad translucent band under
  the actor-coloured arrows, which also removes the doubled-line look (C4). (3) The verdict is split: "No consent:
  fails" in vermillion, then "unless the mediation committee finds a version that wins 35" in ink on its own line.
  The objection panel follows the same pattern ("Objection: fails unless overruled" + the override threshold in ink).
- **E1 (fixed, fixes 3, 4, 7, 18).** See below.
- **F2 (fixed, fixes 15 and 16).** "if changed" on the committee-to-Bundestag arrow in figs 7 and 9 and on the phone
  steps; the details box "Who may call the committee" now says the Bundesrat may call it instead of voting on consent
  for an approval bill, and that the figures show only the call after a refusal, with a "simplified" flag to ledger
  row 27 (whose source note says so). The source note on bundesrat.de ("may consent, refuse consent or convene the
  mediation committee") supports the wording. The "simplified" chip now has the same border as the other chips.
- **G1 (fixed, fixes 1 and 6).** **G2 (fixed, fixes 10, 11, 18).**

### Fixes list

| # | Status | What was done |
|---|---|---|
| 1 | done | Swimlane columns re-spaced (C6 674-774, override 786-874 inside the 880 frame); nothing clipped. |
| 2 | done, varied | Every path in fig 9 ends in a drawn end state: a solid ink "Law" pill or an outlined "Fails" pill, with yes/no labels on the branch arrows; the scattered text notes are gone. Under the lanes, one "Law" pill with the grey stub "then certification and promulgation: not covered". **Not done as one shared Law node and one shared Fails node**: the eight exits alternate law/fails from left to right across both rows and the override, so routing them into two nodes would add some six crossing lines in an 880-wide frame and undo fix 1's decluttering. Repeated end markers keep every end visible next to its decision. This is a layout choice, not a conflict with the plan (plan: end states "Law" and "Fails" labelled). |
| 3 | done | Phone: a compact two-line verdict strip ("A, consent: 31 of 35 / fails", "B, objection: 0 of 35 / becomes law") sits above the tiles and is sticky at the top of the viewport while the tiles scroll; checked by tapping Thuringia (bottom tile): the strip stays at the top and updates. Hidden for assistive tech (the live region speaks). |
| 4 | done | Cycle is now split, supports, opposes, split. Goal 1 is one tap (Brandenburg 35, Bremen 34, Lower Saxony 37 checked). Instruction line updated. |
| 5 | done | See "Fail" above. |
| 6 | done | Fig 5's wrong model is a real bar: 31 filled grey cells in a dashed, crossed-out frame, a dashed line at 16 ("16 of 31: a majority"), "31 to 0: passes", "not the rule". The ghost cells sit exactly above the 31 "for" cells of the real bar, so the same votes visibly pass in one model and fail in the other. Works at 390 px. |
| 7 | done | Fig 5 no longer has a tile grid. It is the ghost bar plus the real 69-cell bar drawn as 16 state blocks (supporters first), with brackets "6 states support: 31 votes" and "10 split coalitions abstain: 38 votes", the 35 line and "4 short". The tiles appear once, in fig 6. Deviation from the plan's fig 5 spec ("tiles ... labelled with the state name"): state names are in the fig 5 data table and in fig 6 directly below; the reviewer offered this option. Page is about 1,040 px shorter on the phone. |
| 8 | done | Neutral highlight; sentence changed. |
| 9 | done | Trace starts at the Bundestag vote, labelled at both ends, translucent band. |
| 10 | done | `.sec-num` is aria-hidden with a visually hidden ". " separator. Accessible name of s1: "31 to 0, and the bill failed"; in innerText the number is now separated from the title. |
| 11 | done | Live region: "37 votes for consent, 35 needed: Consent: becomes law. 0 votes for an objection, 35 needed: No objection: becomes law." (and the override threshold when an objection succeeds). |
| 12 | done | "fails, at least for now" / "failed, for now". |
| 13 | partly | See D6 above (-7.5 % of prose and captions). |
| 14 | done | Fig 8 retitled. |
| 15 | done | Visible chips on desktop 31 to 26, on phone 38 to 33. Removed the "invented" chips where the adjacent figure carries the same flag (s2 "says no", s4 "two versions", s7 "40 votes", s8 "40 votes"); merged rows 17 and 19 (one sentence) into one chip "added 17 19" whose numbers link to both rows. The three-chip sentence in s5 had chips in two sentences; the second sentence's two chips are now one. All ADD rows are still linked from the body (rows 32 and 43 are definitions without a mark, as planned). |
| 16 | done | "if changed" labels; simplification flagged in the details box and the ledger. |
| 17 | done | Government lane made taller in figs 2, 7 and 9 (frame kept constant) so its dot carries "can start a bill". The Bundesrat start now begins at the left of its lane, runs right along the lane's bottom, up to the government's grey "adds its view (Bundesrat bills)" box above the Bundestag box, and down into the vote; the Bundestag start is a short grey arrow from the left. No route runs right to left. |
| 18 | done | Tiles are plain divs in the HTML; the script turns them into buttons. Without JavaScript: no buttons, default cursor, the no-JS answer sentences show. |

### Not changed

- A2 (reason the reader cares) is not stated on the page; the reviewer passed it and listed no fix; the plan keeps it
  as an assumption.
- Scene 5 stays one scene (owner F5); the bill-type criterion stays stated, not derived (plan 1.6, B8).

### Re-check results (v2)

| Check | Result |
|---|---|
| Console errors and warnings, network requests | none (desktop, phone, no-JS, reduced motion) |
| Horizontal overflow | none (scrollWidth 1280 / 390) |
| SVG labels outside the figure or overlapping | none |
| Sandbox | default 31 / 0; Brandenburg one tap 35, consent; Bremen 34, no consent; seven states (four 6-vote, Hesse, Brandenburg, Bremen) 36, objection with majority-of-members override; ten states 48, two-thirds override; Enter and Space on tiles, Space and arrow keys in the radio table, reset all work |
| Phone sandbox | strip sticky at the top after tapping the bottom tile, values updated |
| No-JS | tiles static, answer sentences shown, no buttons |
| Reduced motion | verdict transition off |
| Heading accessible names | without the section number |
| Ledger links | every inline link resolves; every "added" row except the two definitions is linked |

## 3. Polish pass (2026-12-03)

Goal: the page's own key ideas survive a skim (headings, figure titles, captions, bold labels, first sentence of
each paragraph). Input: `results/machine-round.md` section 4 ("What the hurried reader missed") and this critique.
`items.md` and the blind files were not read; no change targets a test question. No fact, number or ledger row was
added, removed or changed; every inline flag still points to the same row (two flags moved to the sentence that now
carries their claim, see s3 and s7). JavaScript, figures and layout are unchanged except one on-figure label (fig 5).

### Changes per scene

| Scene | What a skim got before | Change |
|---|---|---|
| s2 | Heading "Three ways in, one place to decide" and caption "one place to adopt" can read as "the Bundestag alone decides". Second paragraph opened on the Bundesrat-start detour. | Heading: "Three ways in, and every bill is voted on in the Bundestag first". Paragraph 2 now opens "However a bill starts, it is adopted or rejected in the Bundestag first." Caption: "every bill reaches the Bundestag vote first, and the Bundesrat decides after it". |
| s3 | Heading was a slogan ("Yes or no, never 'yes, but'"); paragraph 1 opened on the US/UK expectation, i.e. the wrong model came first; fig 3 title "never edits the text it receives" is true only with the committee qualifier. Paragraph 2 opened "Notice where the states' influence went." | Heading: "The Bundesrat can say yes or no to the whole bill, but cannot amend it". Paragraph 1 now opens with the rule (whole text, never part of it; flag C38 moved with it); the expectation follows and is named "the dashed picture to drop" (the old closing orientation sentence merged into it). Fig 3 title: "accepts or rejects the whole text; it cannot edit a line". Caption carries the qualifier: "only the mediation committee can propose a changed text (section 7)". Paragraph 2 opens "The states shape the content at other points". |
| s4 | Heading "Two kinds of bill" named the topic, not the point. Paragraph 1 opened "Take two versions of our act."; paragraph 2 opened on "the source text sorts bills by a rule of thumb", with consent in the second sentence. | Heading: "Two kinds of bill: one needs consent, the other only risks an objection". Paragraph 1 opens "Two versions of our act differ only in who carries it out." Paragraph 2 opens with the rule and consent in one sentence; "rule of thumb" (flag C7) follows in the same sentence. Fig 4 title states the full rule ("If the states have to carry it out, the bill needs the Bundesrat's consent; if not, the Bundesrat can only object"); the qualifier moved to the caption ("the source's rule of thumb; the Basic Law lists the consent cases exactly"). |
| s5 | The machine round's main finding: the unqualified fig 5 title "Abstaining counts like voting no" plus the label "35: needed" let a skimmer carry "abstain = no to the bill" into objection votes. Block voting and split-coalition abstention were the third and fourth sentences. Heading "How the Bundesrat counts" was a topic. | Heading: "A Bundesrat decision needs 35 votes for it, out of all 69". Paragraph 1 opens "Each state casts its 3 to 6 votes, set by its population, as one block [17 19], and when the parties in its government disagree, the state abstains." Fig 5 title: "An abstention is not a vote for the motion: 31 for is short of the 35 needed." Caption leads with the qualifier: "The motion here is consent, so abstaining works like voting no to the bill; when the motion is an objection, it works for the bill (section 6)." On-figure label "35: needed for any decision" now "35 for: needed for any decision" (phone: "35 for: needed"); fits at both widths. Paragraph 3 opens "abstaining has the same effect as voting against the motion, whatever the motion is" (was "as voting no", last sentence). Details summary now states its point: "A state that splits its vote casts no valid yes (Brandenburg, 2002)". |
| s6 | The core asymmetry (an objection also needs 35 for it; the same abstentions let version B through) sat in the second and last sentences; heading "Same vote, other bill" and fig title "One vote, two verdicts" did not say what happens. Caption and the no-JS paragraph said "two rules", contradicting the section's own conclusion that the rule never changes. | Heading: "Same vote, other bill: the abstentions now let it through". Paragraph 1 opens "An objection, like every Bundesrat decision, needs 35 votes for it, so the abstentions that blocked version A let version B through." Fig 6 title: "One vote, two verdicts: abstentions sink consent and an objection alike." Caption opens with the 35-for sentence and ends "Same vote as Figure 5." "Two rules" became "the two kinds of bill" (no-JS paragraph) and was dropped from the caption. Closing paragraph opens "The counting rule never changed, only the bill" (was "Notice that ..."). |
| s7 | Heading and fig 7 title "the only place / only way to change the text" overstate: the committee only proposes, and the chambers decide. The objection-bill order sat behind "the order is stricter than the source text says". | Heading: "Only the mediation committee can propose a changed text". Fig 7 title: "After the Bundestag vote, only the mediation committee can propose a changed text." Paragraph 1 opens with "which can propose changes but cannot make them". Paragraph 2 opens with the outcome ("In our example the committee's proposal wins consent."). Paragraph 3 opens with the rule itself (call within three weeks or the bill becomes law; flag C41 moved onto that claim); "stricter" moved into the closing parenthesis. Caption: "the Bundestag votes again, then the Bundesrat" instead of "both must vote again". |
| s8 | Paragraph 1 opened on the example; the conclusion "an objection can delay a bill and raise the bar; it cannot stop it on its own" was the second sentence of the last paragraph. Caption ended on the slogan "staying away works like voting no". | Paragraph 1 opens with the override rule (majority of all members; the "usual majority of votes cast does not apply" clause merged into it); the 40-vote example follows. Last paragraph opens with the conclusion. Caption: "staying away works like voting against the override". |
| s9 | Heading "one odd consequence" did not name it; the consequence was the last clause of its paragraph. | Heading: "The whole route, and why the Bundesrat can reject a bill it proposed". The paragraph opens with the consequence; the reason follows. |
| s1 | Survives a skim (heading, fig 1 title and caption carry the puzzle). | No change. |

### Remaining items from section 2

- **Fix 13 (D6, was partly done): further cut.** Removed the duplicate orientation sentence in s3 ("The dashed panel
  is the expectation; the other shows ..."), "Every actor keeps its colour" (s9), "and why absent members matter"
  (s8), the repeated "consent" after "40 votes" (s7), and redundant caption clauses in figs 3, 4, 5 and 6. Measured
  with the same visible-text script: main prose 1,308 to 1,292 words, captions 232 to 261, figure titles 90 to 123,
  headings 77 to 122; together 1,707 to 1,798 (+5 %). The growth is in headings and figure titles, which now state
  the point instead of a topic or slogan; body prose is slightly shorter.
- **Fix 2 (one shared Law node and one shared Fails node in fig 9): not changed.** Not cheap; the layout reason in
  section 2 still holds.
- **A2 (why the reader cares): not changed.** It would need a claim the ledger does not hold; the plan keeps it as an
  assumption.
- Left as is: the fig 3 label "No pen. No return trip." (it describes the Bundesrat's own options, and the caption now
  names the committee route).

### Re-check (headless Chromium, 1280x900 and 390x844, deviceScaleFactor 1)

| Check | Result |
|---|---|
| Console errors and warnings, page errors, network requests | none (desktop, phone) |
| Horizontal overflow | none (scrollWidth 1280 / 390); no heading, figure title, caption or summary overflows its box |
| Section screenshots s1-s9 at both widths | new headings wrap to two or three lines, figure titles to two; fig 5 label "35 for: needed for any decision" clear of the bar and of "4 short" |
| Sandbox | default 31 / 0 (no consent: fails; no objection: becomes law); Brandenburg one tap 35, consent; two more taps back to 31; seven states to opposes 36, "Objection: fails unless overruled" with the majority-of-members override; reset restores 31 / 0; live region announces counts and verdicts |
| No-JS | tiles not buttons, Reset hidden, answer paragraph shown (now "for the two kinds of bill") |
| Heading accessible names | without the section number |

## 4. Second review (2026-12-03)

An independent second reviewer read the page in headless Chromium (1280x900 and 390x844, deviceScaleFactor 1) without
`items.md` or `results/`. No console errors. Verdicts and notes as given by the reviewer, shortened:

| Criterion | Verdict | Note |
|---|---|---|
| A1 (G) Finding worth showing | pass | h1 states the finding with verbs; scenes 1, 5, 6, 9 return to it |
| A2 Named reader | pass | header names the reader; s3 speaks to the US/UK model |
| A3 Form matches need | pass | understanding only; detail in collapsed boxes |
| A4 Novelty | doubt | "same vote, two bills" sandbox is strong; not checked against other explainers |
| B1 Motivating opening | pass | "31 to 0, and the bill failed"; the 38 "not counted as for" give part of the answer early |
| B2 Micro-motivation | pass | each section ends on the next section's question |
| B3 Causal spine | doubt | s6 opened with its conclusion before setting up the scenario |
| B4 Concrete before abstract | pass | bill versions before the rule; 31/38 before 35-of-69 |
| B5 One new thing per step | doubt | s5 paragraph 1 packed block voting, abstention, composition, election, coalitions in a muddled order, with three flags incl. "added 17 19" |
| B6 Misconception confronted | pass | M1, M2, M4, M5, M6 confronted; s3 stated the rule before the expectation, which weakens the refutation |
| B7 Focused structure | pass | nine sections, one point each; scope line |
| B8 Rediscoverable steps | doubt | bill-type criterion stated, not derived (limit of the source) |
| C1 Core ideas have figures | pass | every section has a figure |
| C2 One idea per figure | doubt | fig 6 bars drew only the "for" count, abstentions in the same grey as zero opposition; fig 9 timeline inset is a second idea |
| C3 Form fits relation | pass | swimlanes, unit bars, aligned panels, seat strip |
| C4 Emphasis on the point | doubt | fig 9 version-A trace at stroke-opacity 0.3 rendered peach/tan, close to the government orange |
| C5 Words at the parts | pass | small misses: fig 2 comment card floating; fig 8 "our example: 40" between rows; fig 8 description "lower step" |
| C6 (G) Graphical integrity | doubt | fig 9 claimed "every path" and "every end state" but had no branch for a Bundestag rejection or a committee without change proposal |
| C7 Diagram stands alone | doubt | fig 5 flagged "real vote weights" without state names; midline "16 of 31: a majority" invites reading 16 as the 16 states |
| C8 Colour vocabulary | pass | four actor hues bound; prose contrast >= 4.5:1; exception the fig 9 trace |
| D1 No seductive details | pass | no ornament |
| D2 Jargon handled | pass | terms defined at first use |
| D3 Bounded analogy | pass | no analogy by owner decision |
| D4 Realistic examples | pass | plausible invented bill; real 2002 case in Details |
| D5 Personal voice | pass | direct address |
| D6 Concise | doubt | about 1,485 words main prose; 23 boxed flags, several mid-sentence; s5 repeated the abstention point |
| E1 Interaction buys thinking | pass | two goals with definite answers; feedback works; phone sticky summary |
| E2 Explanation, not output | doubt | bars did not show the abstentions; "Objection: fails unless overruled" reads as "the objection fails" |
| E3 Motion only for change | pass | 150 ms fade; reduced-motion rule |
| E4 Generative activity | pass | n/a by owner G11; sandbox goals are the activity |
| F1 (G) Claims traceable | doubt | all ledger rows and numbers match; one unsourced word, s7 "which is stricter" |
| F2 Simplifications flagged | pass | invented / simplified / added flags present |
| F3 Limits stated | pass | scope line |
| G1 (G) It works | pass | no errors; no overflow at 390 and 640; tiles, reset, details, radio table work |
| G2 (G) Accessibility floor | pass | buttons, focus ring, radio twin, live region, SVG titles; fig 9 trace at 0.3 opacity under 3:1 |
| G3 Figure description | pass | fixed order; fig 8 "lower step" mismatch |
| G4 Reading system | pass | Literata, 627 px column, about 76 cpl |
| G5 Not the default look | pass | calm serif document register |
| H1-H3 Outcome | doubt | not testable; predicted confusion: fig 6 version-B verdict wording, dense s5 paragraph 1 |

No fails. Beauty note (shortened): calm and well made; three things keep it below the exemplars: the dense boxed
"ADDED" tags, the washed-out fig 9 trace, and fig 6 bars that do not draw the abstentions the page is about.

### Fixes requested

1. Fig 6: split each 69-cell bar into for / abstaining / against, labelled on the bar.
2. Version-B success verdict: "Objection carried: the bill fails unless the Bundestag overrules it"; phone strip
   "bill fails unless overruled".
3. Fig 9: solid vermillion 3-4 px trace beside the route; add "rejects → Fails" at "Debates and votes" and "Votes
   again", or narrow the title and caption.
4. s5 paragraph 1 in dependency order, no repetition, one flag per sentence end, no "added 17 19".
5. Fig 5: label the 16 blocks or drop the "real vote weights" flag; relabel the midline "more than half of the 31
   votes cast".
6. s6: setup first, consequence last.
7. s7: replace "which is stricter" with "which puts the committee before any objection".
8. Move mid-sentence flags to clause or sentence ends; consider a lighter marker for "added" in running prose.
9. s3: the reader's expectation first, then the correction (as the plan specifies).
10. Fig 2 comment card attached to its arrow; fig 8 example label inside or beside the 35-45 box; fig 8 description
    "lower step"; ledger intro "rows C32, C43".

### What was changed

| Fix | Change |
|---|---|
| 1 | Both verdict bars now draw the whole vote in three parts, ordered for / abstain / against the motion: votes for the motion in ink, abstentions in light grey, votes against in ink outline. Each part is bracketed under the bar and labelled ("31 for · 38 abstain · 0 against" for consent; "0 for · 38 abstain · 31 against" for an objection), so the same 38 abstentions sit on the non-counting side of both motions. The count line reads "Only the 31 votes for consent count; 35 needed" (and "Only the 0 votes for an objection count"). The script redraws brackets and labels on every change, places the middle label between the two end labels, and re-places them once the embedded font has loaded. Threshold lines shortened so they do not cross the brackets. Static no-JS version carries the same three parts. Fig 6 description updated. |
| 2 | Verdict, sticky strip and live region use the new wording. The override note under it now reads "overruling needs a majority of all Bundestag members" / "... two thirds of the votes cast, including a majority of all Bundestag members", so the verdict and note no longer repeat each other. |
| 3 | Trace: 3.5 px solid vermillion at full opacity, drawn beside the connectors (offset 6 px) and behind the boxes; the 12 px band at 0.3 opacity is gone. Added "rejects → Fails" at the first Bundestag vote (wide SVG and phone step list). Not added at "Votes again": what happens when the Bundestag rejects the committee's proposal is not in the ledger and I could not source it here, and drawing it as "Fails" may be wrong (unverified). Instead the title now reads "From draft to law: the paths a federal bill can take" and the caption says every path drawn ends in law or failure and names the two turns that are not drawn (the committee proposing no change; the Bundestag rejecting the committee's proposal). s9 prose "all the paths" became "the paths"; description and SVG title updated. |
| 4 | s5 paragraph 1 rewritten in dependency order: membership (C31), votes per state and 69 in all (C17), one block (C19), coalitions and abstention (C20, C21, input). One flag per sentence end; the "added 17 19" chip is gone. |
| 5 | The "real vote weights" flag (C18) moved from fig 5 to fig 6, whose tiles name each state and its votes. Fig 5 caption: "One block per state, sized by its votes; Figure 6 names the states." Midline relabelled "more than half of the 31 votes cast" at both widths; description and SVG title no longer say "16". |
| 6 | s6 paragraph 1 now runs setup (keep every state, make it version B, which motion is voted on), rule (an objection needs 35 for it), consequence (nobody votes to object, so the abstentions that blocked A let B through). The heading still states the point for skimmers. |
| 7 | "which is stricter" → "which puts the committee before any objection". |
| 8 | Flags moved off mid-sentence positions: s1 ("Act [invented] with" → end of sentence), s7 ("Bundesrat [added] bargain", "Bundesrat [added], in an abbreviated procedure" → sentence ends). New flags follow the page's existing "word[flag]." pattern. |
| 9 | s3 paragraph 1 opens with the reader's expectation (flag C35), then "That is the picture to drop, drawn dashed below: the Bundesrat cannot amend a bill", then the rule (flag C38). Heading unchanged, so the rule still survives a skim. |
| 10 | Fig 2: the comment card has a pink outline and a leader to a dot on the pink Bundesrat → Bundestag arrow. Fig 8: "our example: 40 invented" now sits inside the "35 to 45 votes" box (second line on the wide figure, right-aligned on the phone), clear of the arrow. Description: "the 35-to-45 step". Ledger intro: "rows C32, C43". |

### Not changed

- **Fix 8, second half (a lighter superscript marker for "added").** The flag style is part of the shared
  `page-system.css` used by all four experiment pages; changing it on one page would break that system. Main-prose
  flags went from 17 to 18 (the "17 19" chip became two single flags at sentence ends) while prose fell from 1,292 to
  1,286 words (same script as section 3). Worth deciding for the page system as a whole.
- **Fix 3, "Votes again → Fails" stub.** See fix 3: not sourced, possibly wrong; the title and caption were narrowed
  instead.
- **C2, fig 9 timeline inset** (not in the fixes list). Left as is: it carries the s9 heading's second half.
- **A4, B8, H1-H3.** Not fixable on the page (novelty check, source limit, needs readers).

### Re-check (headless Chromium, 1280x900, 390x844 and 640x900, deviceScaleFactor 1)

| Check | Result |
|---|---|
| Console errors and warnings, page errors, network requests | none at any width |
| Horizontal overflow | none (scrollWidth 1280 / 390 / 640); no element past the viewport |
| In-page links | every `#` link resolves; 15 details elements open |
| Fig 6 bars, default | A: 31 for / 38 abstain / 0 against; B: 0 for / 38 abstain / 31 against; labels do not overlap at either width |
| Sandbox | Lower Saxony one tap: 37, "Consent: becomes law", goal 1 message; seven states (four 6-vote, Hesse, Brandenburg, Bremen): 36, "Objection carried: the bill fails unless the Bundestag overrules it", note "overruling needs a majority of all Bundestag members", goal 2 message; ten states: 46, two-thirds note, "Can fewer do it?"; all supports: 69 / 0; reset restores 31 / 0; live region announces the new wording; phone sticky strip shows "bill fails unless overruled" |
| No-JS | no buttons; both bars drawn in three parts with labels; verdicts for the example |
| Fig 9 | trace visibly vermillion and distinct from the government orange; "rejects → Fails" clear of the lane label and the trace |
| Fig 5, fig 8, fig 2 | new labels fit at both widths; fig 8 phone example label clear of the arrow and the "invented" flag |
