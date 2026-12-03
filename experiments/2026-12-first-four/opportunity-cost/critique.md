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
