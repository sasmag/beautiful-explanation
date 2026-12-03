# Critique and revision: opportunity cost (2026-12-03)

Protocol steps 5 and 6 of the [experiment README](../README.md#3-protocol-per-text). An independent reviewer applied
the [quality rubric](../../../wiki/processes/quality-rubric.md) to the rendered `page.html`; it did not see `items.md`.
The generator then revised the page once, as below, without reading `items.md`. `page.html` now holds the revised
version (v2). The v1 build was not kept in the repository: the page is generated from scripts in the session
scratchpad, which are not in the repository.

## 1. Review (v1)

Console errors in v1: none.

| Criterion | Verdict | Note |
|---|---|---|
| A1 (G) Finding worth showing | pass | The title is the finding ("Every choice costs the best road you don't take"), and the page adds the plan's fork picture: the sunk cost sits before the fork, and the cost is the best other branch. |
| A2 Named reader | pass | Mira appears from scene 5 on, and the concerts are addressed to "you". Scene 6 mixes the two: the instruction says "what independence is worth to you" and the slider says "being your own boss is worth", but the verdict is about Mira. |
| A3 Form matches need | pass | Understanding content throughout. The own-numbers fields are kept in a details box. |
| A4 Novelty | doubt | The original parts are the documented wrong answers used as structure (scene 4) and the sunk block before the fork (Fig 7). The rest follows a standard textbook route. |
| B1 Motivating opening | pass | Opens with the verbatim Ferraro-Taylor question (checked word for word against the manuscript PDF, p. 3) and asks the reader to commit to an answer first. |
| B2 Micro-motivation | pass | Every section ends in a but/therefore connective that motivates the next one. |
| B3 Causal spine | pass | Connectives are present between all 8 scenes, as storyboarded. |
| B4 Concrete before abstract | doubt | Scene 2 says "That is all the definition means by limited resources ...", but the definition is first quoted in scene 3. |
| B5 One new thing per step | doubt | Fig 5's table brings in the printer, recaps Dylan and sets up Mira's salary: three extra things. Scene 6 pairs accounting vs economic profit with the non-money value of independence. |
| B6 Misconception confronted | pass | M1-M3 are stated fairly, with the authors' quoted readings (p. 4). M4 is the $25 hour and the unpaid salary; M5 is "walking away feels like wasting it". |
| B7 Focused | doubt | Three example worlds plus the printer. The fork holds scenes 2-4 and 7-8 together, but Figs 5 and 6 leave it. |
| B8 Rediscoverable | pass | "You can only take one road, so you lose the best other one" is a move the reader can make. |
| C1 Core ideas have figures | pass | Eight figures, one per scene. |
| C2 One idea per figure | doubt | Fig 5's sorting table fails the removal test, and its Dylan row re-invites M2. |
| C3 Form fits relation | pass | Shares as bars, options as a fork, part-whole as a stacked bar and a waterfall, invariance as an aligned pair. |
| C4 Emphasis on the point | doubt | The Fig 4 forks are tiny in an 878 px row. The "$10: both parts" panel leaves Dylan's road grey. |
| C5 Words at the parts | doubt | Fig 1 has collisions: the dashed 25 % line crosses "21.6 %" at both widths. At 390 px with $10 picked, "your answer" runs into "intended answer". |
| C6 (G) Graphical integrity | doubt | The Clapton "?" bar is drawn as a length (closed at about $63). Fig 7 has no axis. Fig 7 calls last year's profit "this year" while the $6,000 is also dated last year, so it could be counted twice. |
| C7 Diagram stands alone | doubt | Fig 8 labels only the blue part "what it gives you", which contradicts Fig 2's rule that the full length is what a road gives. |
| C8 Consistent colour vocabulary | **fail** | Blue means "gives you" in the prose but marks only the net in Figs 2/3. The job is vermillion in Fig 6 and blue in Fig 7. Vermillion is also used for the negative profit, the gap and the prompt borders. Fig 4 drops the bound hues. |
| D1 No seductive details | pass | No ornament. The student statistic is in a details box. |
| D2 Jargon handled | **fail** | "The input" appears in s3, s6, s7, s8 and the scope list and is explained only in the ledger. The flag words "illustrative" and "simplified" are not in the ledger key. |
| D3 Bounded analogy | pass | No analogy. The fork's limit is stated in s8. |
| D4 Realistic examples | doubt | The concert question is contrived (the source's own question). The $25/h designer with $70k revenue will look odd to readers and is not flagged. |
| D5 Personal voice | pass | Second person, plain and warm. |
| D6 Concise | doubt | Each figure states its claim 3-4 times (SVG headline, caption, Notice paragraph, Claim line). About 10 % could go. |
| E1 Interaction buys thinking | **fail** | The prediction is spoiled: "But to see why the answer is $10 ..." is visible under the buttons before any pick. |
| E2 Explanation, not just output | pass | The waterfall shows where the gap comes from. |
| E3 Motion only for change | pass | No motion. |
| E4 Generative activity | pass | Prediction, self-explanation, faded twin (correct) and two recall prompts. |
| F1 (G) Claims traceable | doubt | The numbers all match. Three paraphrases overreach: "asked respondents why", "the colleagues ... said they had not guessed", and "put to their colleagues in 2005". |
| F2 Simplifications flagged | pass | Scope line, flags, "it follows that", simplifications box, scope list. |
| F3 Limits stated | pass | Convention dispute, estimates and personal values, taxes and risk left out. |
| G1 (G) It works | doubt | No errors and no overflow. Problems: Fig 1 collisions. While dragging, the verdict wraps to new lines and the waterfall jumps about 28 px. Without JS, the sliders render but are inert. |
| G2 (G) Accessibility floor | doubt | Keyboard order, focus and aria-valuetext are fine. At 320 px, SVG labels fall to 9.8-10.4 px. |
| G3 Figure description | pass | Titles, layered "in words" descriptions, data tables. |
| G4 Reading system | pass | Literata 19 px, 1.6 leading, about 70 cpl, width ladder as planned. |
| G5 Not the default look | pass | No cards, gradients, shadows or emoji. |
| H1-H3 Outcome | doubt | Not measurable here. Predicted hotspots: the last-year vs this-year muddle in s6/s7, the blue "gives you" vs blue net, "the input", and the "ADDED" badges. |

Beauty note (summary): the system matches the exemplar teardowns (type, ground, grey context with a few hues, the
colon-figure-"Notice" unit). Figs 3 and 7 and the waterfall are quiet, good explanatory figures. The page falls short
on five points: the colour binding is not held, Fig 4 is weak, Fig 1 has collisions, there are thirteen badges, and
every claim is repeated. Most urgent: the visible "$10" under the prediction buttons.

### Fixes requested by the reviewer

1. (blocker) Remove "$10" from the s1 connective, or move it into `#answers`. Move "Hard for students too" into `#answers`.
2. (logic) Make s6 forward-looking, date the $6,000 to the start-up, and relabel Fig 7 "the year ahead".
3. Figs 2/3: keep blue visible along 0-50 (an overlay, or a blue bracket labelled "gives you $50").
4. Fig 8: use Fig 2's encoding, with a short label at the remaining blue part.
5. One colour per entity: the job is vermillion in Fig 7, the negative profit and the gap are ink, and the prompts lose their vermillion border.
6. Fig 1: clear "21.6 %" of the dashed line, and resolve the phone collision between "your answer" and "intended answer".
7. Replace "the input" with "the Wikipedia article" / "the textbook definition".
8. Add a tag key to the scope block, add "illustrative" and "simplified" to the ledger key, and drop the flags on "2005" and "net value".
9. Scene 2: "Economists call this limited resources ...".
10. Draw Clapton's unknown value as an open, fading dashed line with no right edge.
11. Fig 4: change the annotation to "Each wrong answer looks at only one piece", keep the bound hues for the piece in focus, use larger forks or a two-by-two layout at column width.
12. Fig 5 table: drop the Dylan and printer rows, or reword them.
13. Scene 6: "to Mira" / "being her own boss is worth to Mira".
14. Verdict min-height; `js-only` on the sliders and own-number fields; clamp the salary range to the own-numbers profit.
15. F1 wording: "From conversations with respondents ...", "none of the two dozen colleagues in their pre-test said they had guessed", "economists at a 2005 conference". Fig 1 headline "Four in five respondents missed it".
16. Fig 7: a $0 baseline or light axis; draw the sunk block to scale.
17. Reflow at 320 px: no figure text below 12 px.
18. D6: cut the SVG headline, or have the caption describe the encoding rather than repeat the claim.

## 2. Revision (v2): what changed

Order of work: the fails (E1, C8, D2), then the doubts, then the fixes list. Each fix is listed by its number.

| Fix | Status | What was done |
|---|---|---|
| 1 (E1) | done | The connective now reads "But to check any answer, draw what you are actually choosing between." "Hard for students too" now sits inside `#answers`. Before a pick, only the question and that neutral line stand between the buttons and section 2 (checked at 1280 and 390 px). |
| 2 | done | s6: "In a normal year Mira's studio takes in $70,000 and costs $22,000 to run ... a profit of $48,000 a year". s7: "When she started, Mira spent $6,000 on her website and branding; it is not part of the yearly running costs." Fig 7 left panel: "Counting only the year ahead". The description says "in the year ahead". |
| 3 (C8) | done | Figs 2/3: a blue bracket over the full 0-50 length, labelled "gives you $50". The purple bite is cut from the end, and the ink tick marks the net. The s2 prose names the bracket. |
| 4 (C7, C8) | done | Fig 8 uses the same encoding: a blue bracket "what it gives you" over the full bar, the purple bite "cash you pay: count", an ink tick, and "left over" at the remaining blue part. The branch curves no longer run backwards on the phone twin. |
| 5 (C8) | done | Fig 7: job bars vermillion as in Fig 6, studio bars ink (the accounting profit is ink in Fig 6), gap bracket and label in ink. Values moved above the bars, because ground-coloured text on vermillion fails 4.5:1. Fig 6: economic profit is always ink (bar and value, also in the script). The `.prompt` border is 2 px `--ink-soft`. |
| 6 (C5) | done | Fig 1: the dashed 25 % line is broken around the $10 row at both widths. On the phone, "intended answer: least chosen" sits above the $10 bar, and "your answer" sits above the ring for $0 and below it otherwise. Checked with picks $0, $10 and $50. |
| 7 (D2) | done | Every "input" in the prose and the scope list now says "the Wikipedia article" (s3 details, s3 definition sentence, s6, s7, s8, scope). The ledger keeps "input" as a status word, defined there. |
| 8 (D2) | done | Tag key added to the scope block under the title. The ledger key now defines "illustrative" and "simplified". The flags on "2005" (C19) and "net value" (C18) were dropped; the quote's source line now links to C19. Main-line flags: 14 down to 12. |
| 9 (B4) | done | Scene 2: "Economists call this limited resources and mutually exclusive alternatives". Scene 3 now introduces the quote as "The Wikipedia article on the idea defines it as ...". |
| 10 (C6) | done | Clapton's road: a solid start edge and two dashed lines that fade out in three steps, with no right edge. The in-bar "?" was removed; the label "worth to you: ?" sits near the start. Same treatment in the Fig 4 minis. |
| 11 (C4, C8) | done | Annotation: "Each wrong answer looks at only one piece." The piece in focus keeps its bound hue: purple price ($0), purple ticket ($40), blue enjoyment ($50), and in the $10 panel blue plus purple with an ink tick and the vermillion carry. Fig 4 is now column width, two by two, with forks redrawn at 300 units (1:1); one per row on a phone, capped at 300 px. Deviation: the reviewer asked for Dylan's net segment in ink in the $10 panel. I kept Fig 2's encoding (blue remainder, purple bite, ink tick) so that the same piece has one colour across Figs 2-4. The plan's "wide, four in a row" layout was changed on the reviewer's advice. |
| 12 (B5, C2) | done | The Dylan and printer rows were dropped from the Fig 5 table. Two rows remain: $200 / $25, and the salary hook to s6. The printer stays in the prose. Caption and description updated. |
| 13 (A2) | done | Instruction "worth to Mira"; slider label "being her own boss is worth to Mira". With own numbers, the script switches the label to "being your own boss is worth to you", matching the verdict's "you". |
| 14 (G1) | done / not needed | The verdict min-height now holds its longest message at each width (3 lines desktop, 4 at ≤36em, 5 at ≤22em). Measured over all 1,071 slider combinations: one height per width, so the waterfall no longer moves. The own-numbers salary range shifts (same $50,000 width) when the accounting profit falls outside $30k-$80k, so the goal stays reachable; checked with $150,000/$20,000, where a tie at $130,000 fired the goal event. Reset restores Mira's range. `js-only` was not needed: the slider block and the own-numbers box already had it. Tested with JavaScript disabled, both are `display: none`; the reviewer's observation was not reproduced. |
| 15 (F1) | done | "From conversations with respondents, the authors offer a reading of each answer"; "none of the two dozen colleagues in their pre-test said they had guessed"; "put to economists at a 2005 conference". All three were checked against `raw/experiment-research/ferraro-taylor-2005-and-frank-2005-clapton-dylan-survey.md` (p. 4, p. 6). Fig 1 headline: "Four in five respondents missed it." |
| 16 (C6) | done | Each Fig 7 fork has an ink $0 line and a light axis ($0 / $25,000 / $50,000; "$25k" on the phone). The hatched sunk block is drawn $6,000 wide on that scale, the same width as the dashed shift outlines. |
| 17 (G2) | done | At ≤22em, figure SVGs widen into the side gutters (6 px kept at each edge), small labels take `--label-px`, and narrow figures scale text by 1.05. Smallest figure text at 320 px is now 12.1 px (was 9.8); 12.5 px at 390 px and 12.9 px at 1280 px. No horizontal overflow at 320, 390 or 1280 px. |
| 18 (D6) | partly | Captions were rewritten to describe the encoding or the source rather than repeat the headline: Figs 1, 2, 3, 5, 7 and 8. Fig 7's description Claim no longer copies its headline. **Not done:** cutting the SVG headlines, or moving the claim out of the captions altogether. The plan's storyboard gives every figure a headline annotation, and plan section 6 and the shared page system (rule 4) put the claim in the caption, so a full cut would contradict the plan. |

Doubts not tied to a numbered fix:

- **A4 Novelty:** no change. It is a property of the plan's strategy.
- **D4 Realistic examples:** no change. The $25/h rate is the Wikipedia article's own number (P9), and Mira's figures are already tagged "illustrative". Recorded here as a plan-level point for the pilot.
- **B7 Focused:** improved by fix 12 (the printer and Dylan leave the table). Figs 5 and 6 still do not use the fork, as planned.
- **H1-H3 Outcome:** not measurable before the pilot.

## 3. Checks after the revision

Headless Chromium (Playwright), deviceScaleFactor 1. Full-page screenshots and viewport slices were taken at 1280x900, 390x844 and 320x700, plus element shots of all eight figures, and looked at.

- Console errors: none at any width.
- Horizontal overflow: 0 px at 1280, 390 and 320 px.
- Prediction: before a pick, nothing below the buttons gives away the answer. All four picks reveal the chart with the ring and the reveal text, and nothing collides at 390 px (picks $0, $10, $50 inspected).
- Waterfall: drag, keyboard (Home, arrows), aria-valuetext, the goal event at $48,000, own numbers, the loss case and reset all work. The verdict height is constant at each width.
- Without JavaScript: the sliders and own-numbers box are hidden, and `#answers` is a working details element.
- Smallest SVG text: 12.9 px (1280), 12.5 px (390), 12.1 px (320).
- Not re-run: contrast tokens are unchanged, except the new value labels on Fig 7 (vermillion and ink text on the ground, 4.5:1 or more by the token table).

## 4. Polish pass (2026-12-03)

Goal: the page's own key ideas should survive a skim (headings, figure headlines and captions, bold annotations,
the first sentence of each paragraph). Inputs: the hurried-reader findings and observations in
`results/machine-round.md` (sections 2 and 4) and this critique. `items.md` and the blind sheet and key were not read,
and no change was made to answer a particular item. Facts, numbers, flags and the claims ledger are unchanged; no
new example, number or source was added. The plan's freeze constraints still hold: Mira's figures have no savings,
there are no resale numbers, and savings are named in words only (scene 5, as the plan allows). Visible text grew by
about 3 % (5,895 to 6,058 words), mostly in headings and captions.

| Scene | Where | Before | After (why) |
|---|---|---|---|
| Title | standfirst, first sentence | "Economists call it opportunity cost." | "... opportunity cost: what the best other road would have left you." The first sentence now carries the net-value qualifier that the title leaves out. The title itself is unchanged (A1). |
| 1 | first paragraph | "Start with a puzzle." first | Who asked whom now comes first: "Start with a textbook puzzle that Paul Ferraro and Laura Taylor put to economists at a 2005 conference." |
| 1 | `#answers`, first paragraph | count of respondents first, finding second | Finding first: "The answer the authors intended, $10, was the least chosen by the 199 ... who answered this question." Flag C20 kept. |
| 1 | paragraph after Figure 1 | "Notice how flat the four bars are." | "The four bars are almost flat, about as even as random guessing would make them." (This was already the Figure 1 description's Pattern line; C35.) |
| 2 | heading | "A choice is a fork" | "A choice is a fork; each road is worth what it gives minus what it costs" (the net-value rule, not just the picture). |
| 3 | heading | "The cost of a road is the best road you don't take" | "A road's cost is what the best other road would have left you". The slogan was true only with the qualifier "net value of" and invited the $50 reading. |
| 3 | Figure 3 headline | "A free ticket still costs the best evening you give up." | "A free ticket still costs $10: what Dylan would have left you." (number and net reading on the figure). |
| 4 | heading | "Three ways to miscount" | "Three ways to miscount: each looks at only one piece" (the Figure 4 annotation's point). |
| 4 | $0 paragraph | what it leaves out was in the third sentence | "$0 looks only at Clapton's price and leaves out the evening you give up (section 3)." Quote follows. |
| 4 | $40 paragraph | the correction was in the third sentence | "$40 treats Dylan's ticket as the thing you lose, but by not going to Dylan you keep that $40." Quote follows. |
| 4 | Figure 4 caption | encoding first, point second | Point first: "Only $10 takes both parts of Dylan's road ... and counts each once. The same fork, read four ways." |
| 5 | heading | "On the receipt, and on no receipt" | "Cash leaves a receipt; your own time and savings do not" (names what implicit costs are). |
| 5 | first paragraph | opened with "Meet Mira" | Opens with the distinction: "A choice can cost cash, which leaves a receipt, and value given up, which leaves none." Mira's details are kept; the trailing "value given up" gloss was folded into the new first sentence. |
| 5 | Figure 5 caption | "The supply run on one dollar axis, sorted by whether a cost leaves a receipt." | "Only the cash leaves a receipt. Using what you already own, your time, your equipment, your savings, costs what it could earn in its best other use, and leaves none." The hurried reader lost savings as an implicit cost because it sat in a second sentence and in no figure text (machine round, section 4). Words only, no number. |
| 5 | implicit-cost paragraph | "Notice the right-hand column." first | The definition now comes first: "Implicit costs, the right-hand column, are what you give up by using something you already own, your time, your equipment, your savings, ..." |
| 6 | heading | "The books say profit; the comparison may not" | "A profit on the books can be a loss against the best other road". |
| 6 | second paragraph | "But Mira pays herself no salary ..." first | "Economic profit also subtracts the best road not taken, and for Mira that turns the $48,000 into a loss." Then the salary and the $55,000 job. The equation is kept on one line (no break after "= −"). |
| 6 | third paragraph | "Value is not only money." as a separate first sentence | Joined with its point: "Value is not only money: if being her own boss is worth more than $7,000 a year to her, the studio is still her best road." |
| 6 | Figure 6 caption | "The same books support either decision." | "The same $48,000 on the books supports either decision, depending on what the best other job pays and what independence is worth to Mira." The caption also says economic profit subtracts "the implicit cost, here the salary she gives up", which links back to scene 5's definition without adding a savings line to Mira's figures (freeze constraint). |
| 7 | heading | "Money already spent sits before the fork" | "Money spent and gone cannot change which road is best". The old title described the picture. "Already spent" was true only for money that cannot be recovered. |
| 7 | first paragraph | the date and the running costs first | "Mira's $6,000 is a sunk cost: she spent it on her website and branding when she started, and it cannot be recovered." The C34 flag now sits on "a standard example of a sunk cost". |
| 7 | Figure 7 headline | "Already spent is on every road, so it cannot tip the choice." | "Money spent and gone is on every road, so it cannot tip the choice." (desktop and phone, two lines on the phone; the description's Claim is changed to match). |
| 7 | Figure 7 caption | encoding only | The point and its qualifier come first: "The gap stays $7,000 with or without the $6,000. This holds only for money that cannot be recovered: what could still be sold is not sunk (see below)." The encoding notes follow, shortened. |
| 7 | "Notice that the gap does not move." | two sentences | "The gap does not move: something that is the same on every road cannot make one road better than another." Flag C12 kept. |
| 7 | resale paragraph | "Not everything Mira has paid for is sunk." alone, with the rule in sentence 2 | One first sentence carries the rule: "Not everything Mira has paid for is sunk: if her equipment would still fetch money, it follows that keeping it costs her that amount, because selling it is a road she does not take." The "it follows that" wording for C13 is kept. The callback to the puzzle stays one sentence, without numbers. |
| 8 | heading | "Price a choice by the road you don't take" | "What counts: the cash you pay and the best road you don't take, once". The old slogan dropped "best" and left out the explicit cost, which Figure 8 itself counts. |
| 8 | Figure 8 headline | "Price a choice by the best road you don't take." | "Count the cash you pay and the best road you don't take, once. Leave out money already spent." Two lines on desktop and three on the phone; the phone drawing moves down 19 units, with the viewBox at 360 x 319. The description's Claim is changed to match. |
| 8 | "One limit." paragraph | "One limit." as its own sentence | "One limit: the values on roads not taken are your own estimates, not market prices, and you never get to see them." |

Kept as is: Figure 2's caption. A version that led with "Dylan's road leaves you $10, not $50" was tried and reverted, because the paragraph right after the figure already opens with that sentence (D6). Also kept: the Figure 1, 2 and 5 headlines, which already state their scenes' points, and the collapsed details boxes. The machine round found that no key idea depends on the details boxes.

Skipped items from sections 2 and 3, reconsidered:
- Fix 18, the part not done (cutting the SVG headlines): still not done. It contradicts the plan, and the skim relies on those headlines.
- Fix 11 deviation (Dylan's net segment kept blue): kept, for the colour binding.
- D4 (the $25/h rate looks odd): not changed. It is the Wikipedia article's own number.
- A4: plan-level, not changed.
None of these is both cheap and right.

Checks after the polish: headless Chromium (Playwright), deviceScaleFactor 1, at 1280x900, 390x844 and 320x700.
I looked at the viewport slices and at element shots of Figures 1, 3, 6, 7 and 8 and the scene 1 and 5-8 openings.
- Console errors and warnings: none at any width.
- Horizontal overflow: 0 px.
- Text: no SVG text outside its drawing and no new label collisions. The automatic check found only the same benign
  line-pair box overlaps as before the polish. Smallest figure text is still 12.9 / 12.5 / 12.1 px.
- Interactions: tested at 1280 and 390 px. A prediction pick ($40, $10) opens the answers and rings the pick.
  Keyboard on the salary slider (Home, then arrows to $48,000) gives the tie and the goal message, with matching
  aria-valuetext. Dragging the independence slider works, and the verdict height stays constant. Own numbers
  ($150,000 / $20,000) shift the salary range to $105k-$155k and switch the label to "you"; reset restores Mira.
- Without JavaScript, the sliders, own-numbers box and prediction buttons are hidden.

## 5. Second review (2026-12-03)

A second, independent reviewer applied the rubric to the polished page (v3). It did not see `items.md` or
`results/`, and neither did the revision below. Console errors: none at 1280, 390 or 320 px.

| Criterion | Verdict | Note |
|---|---|---|
| A1 (G) Finding worth showing | pass | One finding with verbs: the cost of a road is the best other road, so free is not zero, books can hide a loss, and sunk money drops out. The fork adds something the Wikipedia input does not have. |
| A2 Named reader | pass | Sections 1-4 speak to "you"; Mira carries sections 5-7 as planned. |
| A3 Form matches need | pass | Understanding content throughout; the own-numbers tool is small, inside a details box. |
| A4 Novelty | doubt | The "road not taken" framing is common. New: the documented wrong answers as structure and the sunk block before the fork (Figure 7). |
| B1 Motivating opening | doubt | The title ("Every choice costs the best road you don't take") and the standfirst gave the rule before the prediction, so a careful reader could work out $10 from the header. |
| B2 Micro-motivation | pass | Every section ends in a but/therefore line; Mira's "$6,000" objection bridges into section 7. |
| B3 Causal spine | pass | Connectives at every transition; the s4→s5 one ("the mix-up gets easier ...") was unclear. |
| B4 Concrete before abstract | doubt | Right order inside sections, but the header stated the definition first. |
| B5 One new thing per step | doubt | Section 5 brings in Mira, explicit, implicit and full cost, a sorting table and the printer; section 6 economic profit, non-money value and two sliders. |
| B6 Misconception confronted | pass | M1-M3 stated fairly with the authors' readings; $50 gets a fair hearing; M4 fails on Mira's books; M5 in Mira's words fails in Figure 7. |
| B7 Focused structure | doubt | Three example worlds; Figures 5 and 6 are not forks, and section 5 never shows the $25 as the best road not taken. |
| B8 Rediscoverable steps | pass | "You could only take one road, so you lose the best other one" is a move a reader can make; the s3 prompt targets it. |
| C1 Core ideas have figures | pass | Eight figures, one per section, covering every core idea. |
| C2 One idea per figure | doubt | Figure 4: only the $10 panel carried a cost across to Clapton; the wrong panels never showed their claimed cost. The second row of the Figure 5 table does no work until section 6. |
| C3 Form fits the relation | pass | Bars for shares, a fork on one money axis, stacked bar and waterfall for part-whole, aligned pair for invariance. |
| C4 Emphasis on the point | pass | Vermillion reserved for value given up; small deviation: the negative economic-profit bar in Figure 6 was ink, not vermillion as planned. |
| C5 Words at the parts | pass | Direct labels, finding headlines, claims in captions. |
| C6 (G) Graphical integrity | doubt | Figure 1 headline "Four in five respondents missed it" overstated 78.4 %. Clapton's unknown value faded out between about $26 and $57, which still suggested a length. |
| C7 Diagram stands alone | pass | Typed titles, labelled segments, an "in words" box on every figure. |
| C8 Consistent colour vocabulary | doubt | Blue is "what a road gives you", but the visible blue in Figures 2, 3 and 8 is the net remainder, while the $50 panel of Figure 4 uses blue for the gross $50. |
| D1 No seductive details | doubt | No ornament, but a grey meta-box with the tag legend sat before the hook, 18 boxed flags break the prose, and the s3 flag sat after "opportunity cost of choosing Clapton". |
| D2 Jargon handled | pass | Each term defined at first use; "limited resources and mutually exclusive alternatives" (s2) was never used again. |
| D3 Bounded analogy | pass | No outside analogy; the fork's limit is stated in s8. |
| D4 Realistic examples | pass | Puzzle from the study, supply run from the input, Mira's books plausible and flagged. |
| D5 Personal voice | pass | Second person, conversational. |
| D6 Concise | doubt | About 2,670 words in the main line plus 8 figures and 4 prompts, more than the planned 10 minutes. |
| E1 Interaction buys thinking | pass | Genuine prediction; goal reachable by keyboard. Flaws: no way to see the data without picking; pick locked once made. |
| E2 Explanation, not just output | pass | The waterfall shows where the gap comes from. |
| E3 Motion only for change | pass | Only an opacity transition, cancelled under reduced motion. |
| E4 Generative activity | pass | Prediction, self-explanation, faded twin, two recall prompts. |
| F1 (G) Claims traceable | doubt | Numbers match the ledger. Open: "word for word" not checkable from the raw note; "Four in five" vs 78.4 %; O'Donnell paraphrased more broadly than his contrast; "some economists call it the gross opportunity cost" turned a colleagues' proposal into established usage. |
| F2 Simplifications flagged | pass | Scope box, tags, convention named, C13 worded "it follows that". |
| F3 Limits stated | pass | Convention dispute, estimates and personal values, taxes and risk, input inconsistencies. |
| G1 (G) It works | pass | No errors, no overflow. Bugs: reset did not reset the sliders; each keystroke re-clamped the salary slider; the Figure 6 caption still spoke of Mira with own numbers; on a 390 px phone the Figure 7 guide crossed "take the job: $49,000". |
| G2 (G) Accessibility floor | pass | Contrast passes (c2 4.54, c4 4.52 barely); native controls, live region, valuetext, reduced motion, reflow at 320. |
| G3 Figure description | pass | role=img titles, "in words" boxes, data tables. |
| G4 Reading system | pass | Literata 19/30.4 px, about 54 characters per line (narrower than the exemplars' 66-80), consistent width ladder. |
| G5 Not the default look | pass | Precise vector register; the fork is the one variation axis. |
| H1-H3 Outcome | doubt | Not checkable here; the header's give-away of the rule would bias the logged prediction. |

Beauty note (reviewer, condensed): calm and well set, close to the Ciechanowski end of the exemplar table; Figures 3
and 7 are the best moments. Dragging it down: the grey meta-box before the hook, 18 boxed flags, two-line headings,
a dead band under the Figure 6 verdict, and a Figure 4 grid of near-identical panels that read as repetition rather
than contrast.

### Fixes requested by the second reviewer

1. Header spoils the puzzle: use a neutral or question title and a standfirst without the rule; move the rule to the
   s3 or s8 headline; move the tag legend out of the header.
2. Section 5 bridge: show the $25 as the best road not taken (a tiny fork, or at least a label); rewrite the s4→s5
   connective.
3. Figure 4: draw each answer's claimed cost on Clapton's row with the true $10 faint; put the figure before or
   between the three answer paragraphs; branch labels left of the bars; drop or explain the two grey tones.
4. Figure 8: add the decision comparison from Figure 3 (dashed line from the best road not taken to the chosen road,
   "take it only if what is left over is longer").
5. Blue binding: draw the net remainder in a neutral tone, or say in s2 that the blue that remains is the net value.
6. Figure 1 headline: "Almost four in five"; wrong-pick reveals could name the share ("you are with the 25.6 %").
7. Let readers who will not commit see the data (skip link that logs "skipped"); optionally allow changing the pick.
8. Own-numbers tool: reset should restore the sliders; re-fit the salary range on change, not per keystroke; swap the
   Figure 6 caption when own numbers are in use.
9. Cut about 10-15 %: the s2 jargon sentence, the s4 prose once Figure 4 carries the contrast, the first s6
   paragraph.
10. Move the s3 "added" flag to the $10; consider merging adjacent flags.
11. Integrity: confirm the question against the PDF or drop "word for word"; narrow the O'Donnell paraphrase; phrase
    C33 as a colleagues' proposal.
12. Render: Figure 7 guide through the phone label; negative economic-profit bar vermillion; reduce the empty band
    under the Figure 6 verdict.

### What was changed

| Fix | Change |
|---|---|
| 1 | Title is now "What does a choice really cost?" (also the `<title>` and meta description). Standfirst: "A free concert ticket, an hour spent shopping, a small business whose books show a profit: what does each choice cost you? The first of these questions split trained economists four ways." The scope line no longer names net values ("counted the way the puzzle's authors count it") and ends with one line pointing to Sources and claims for the tags; the tag legend itself was already in the ledger intro. The rule now heads section 3: "Every choice costs the best road you don't take" (one line instead of two). |
| 2 | Section 5 now says the hour's best other road was billing it at $25, "so, as with Dylan, the trip also costs her what that road would have left her". The Figure 5 vermillion label reads "on no receipt: $25, the road not taken, billing that hour (implicit)" (both layouts and the description). s4→s5 connective: "But in daily life the mix-up is easier still, because only some of what a choice costs leaves a receipt." No mini fork was drawn (see skipped). |
| 3 | Figure 4 rebuilt: each panel has the branch labels left of the bars as in Figures 2-3, a $0/$10/$50 axis, and on Clapton's row the claimed cost as an ink bar ("claims: $0, his price", "claims: $40", "claims: $50"), with a faint vermillion mark at the true $10; the $10 panel keeps the vermillion transfer. Dylan's bar in the $0 panel is one grey tone; in the $40 panel the ignored part is plain grey. The figure now follows a one-paragraph key and comes before the $0/$40/$50 paragraphs, which were shortened. Caption and description updated. |
| 4 | Figure 8 (both layouts): a dashed vermillion line runs from the end of the best-road bar up to a threshold mark on the chosen road's bar, annotated "take your road only if what is left over is longer than this". To make room, the row title "the best road you don't take" was dropped (the bar keeps its label "best road not taken: count once"), the best-road bar was shortened to 30 % of the chosen road's value and the grey "rest" bars below it. Caption and description updated. |
| 5 | Prose fix in s2: "the blue that is left, up to the ink tick, is the road's net value". Blue stays bound to what a road gives; what remains of it is the net value. The figures were not recoloured (the earlier polish kept Dylan's net segment blue for the binding). |
| 6 | Figure 1 headline "Almost four in five respondents missed it." (both layouts). Wrong-pick reveals now say "You picked $40: you are with the 25.6 % below." |
| 7 | A quiet "Skip and show the answers" button under the four choices opens the answers and emits `prediction` with `{ pick: null, skipped: true }`; the choices are then disabled. Changing a pick after the reveal is still not allowed (see skipped). |
| 8 | Reset restores Mira's books and the sliders ($55,000 / $0, original range), so −$7,000 returns. The own-number fields are read on `change` (Enter, blur, spinner), not on each keystroke. The first sentence of the Figure 6 caption switches to "Your books support either decision, depending on what your best other job pays and what independence is worth to you." while own numbers are active; the rest of the caption was made reader-neutral. |
| 9 | Cut: the s2 jargon sentence; the s2 figure-key sentence; the s4 key and the three answer paragraphs; the s4 details opener; the first sentence of s5 (it repeated the heading); the s5 implicit-cost paragraph; the first s6 paragraph folded into one sentence and the "books are not wrong" sentence shortened; s7 paragraphs 1-2 and the Figure 7 caption; the "four bars" paragraph in s1. Ledger rows C1 and C14 reworded to match. Net: main-line text (prose, captions, details boxes; no ledger, SVG or descriptions) went from about 2,670 words (the reviewer's count) to about 2,560 (same exclusions), about 4 %, because fixes 2, 3 and 7 added text. |
| 10 | The s3 "added" flag (C21) now sits on "$10". The "illustrative" flag on "staying home" (C17) was removed: owner decision 3 requires flags for added facts, not for explanatory devices, and C17 stays in the ledger. 17 flags remain (one of the two `simplified` flags shows, depending on JavaScript). |
| 11 | The question was checked against the paper's text (bepress manuscript PDF, the mirror named in the raw note, p. 3) on 2026-12-03 and matches word for word, including "On any given day"; "word for word" stays, and ledger C19 records the check. The raw note's key-point fragments are unchanged (raw notes are immutable). O'Donnell now: "the same best choice follows from explicit costs alone or from explicit and implicit costs combined"; C25 quotes his section-6 sentence. C33 now reads "some of the authors' colleagues proposed calling it the 'gross' opportunity cost" (checked against p. 7), in the page and the ledger. Also: "The authors are least certain" became "less sure", as in the source ("less certain"). |
| 12 | Figure 7 phone layout: the dotted guide is broken around "take the job: $49,000". Figure 6: the economic-profit bar is vermillion when negative and ink otherwise (static default and script; noted in the description). The verdict's reserved height went from 4.4 to 2.9 em on desktop (4.35 / 5.8 em on phones) after shortening the tie reactions to one line ("The break-even salary is the accounting profit." / "Break-even salary: accounting profit + $X."), and the waterfall's top padding was trimmed; measured heights stay constant across all slider states. |
| doubts | C6: Clapton's unknown value in Figures 2 and 3 is now two faint dashed lines of even weight running along the whole axis and off its edge, so there is no fade that ends near a value; caption and description updated. In Figure 4 the unknown value is no longer drawn (Clapton's row holds the claimed costs). Figure 5 phone layout: `overflow="visible"` so the "$250" tick label is not clipped at 320 px. |

### What was skipped, and why

- Fix 2, the mini fork inside Figure 5: not drawn. The $25 segment sits at the end of a stacked bar ($200 to $225), so
  a fork on the same axis would need a floating bar or a second axis, and Figure 5 would carry two relations (C2).
  The label and the prose now name the $25 as the road not taken, the reviewer's minimum.
- Fix 5, recolouring the net remainder: not done. The polish pass kept Dylan's net segment blue for the colour
  binding; the s2 sentence now states what the remaining blue means.
- Fix 7, changing the pick after the reveal: not done. The logged prediction must be the first commitment; a skip
  also disables the choices, because the reader has seen the data.
- Fix 9, the full 10-15 %: about 4 % net. The cuts listed above came to roughly 170 words, but fixes 2, 3 and 7
  added text. Further cuts would hit the planned quotes (B6) or the plan's scene content (printer, sorting table).
- C2 / B5, the Figure 5 table's second row (Mira's salary): kept. The plan specifies it as the forward hook to scene 6,
  and the caption says so.
- Beauty note, two-line headings: only the section 3 heading got shorter (fix 1). The others carry each section's
  claim, which the polish pass chose for the skim.
- A4 and H1-H3: plan level or not checkable here.

### Checks after the revision

Headless Chromium (Playwright), deviceScaleFactor 1, at 1280x900, 390x844 and 320x700; element shots of every figure
and viewport slices of the header, prediction box and sections 4-6, all looked at.
- Console errors and page errors: none at any width, with and without interaction. Horizontal overflow: 0 px.
- Figure text: smallest 12.9 / 12.5 / 12.1 px. No label outside its drawing (after the Figure 5 fix) and no new
  label collisions; the automatic check reports only line-pair box overlaps and the tick marks that touch their
  labels' boxes, as before.
- Prediction: a pick rings the answer, opens the data and names the share; "Skip and show the answers" opens the
  data, disables the choices and emits `{ pick: null, skipped: true }`. Without JavaScript the skip button is hidden
  and the answers stay behind their summary.
- Waterfall: eight slider states (including ties with and without independence) keep the verdict height constant
  (55 / 74 / 99 px); Home plus 18 right-arrow presses reaches $48,000 with matching aria-valuetext and fires the goal
  event. Typing 150000 into revenue leaves the salary slider untouched until the field is left; then the range moves
  to $103,000-$153,000, the caption and slider label switch to "you", and reset restores $55,000 / $0 and −$7,000 with
  a vermillion economic-profit bar.
