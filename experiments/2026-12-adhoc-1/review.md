# Independent review: base rate fallacy, ad-hoc test 1 (2026-12-03)

Reviewer: an independent model reviewer. It read `input.md` and `plan.md`, not `README.md`, and changed no page.
Rubric: [quality rubric](../../wiki/processes/quality-rubric.md). Standard of comparison:
[exemplar teardowns](../../wiki/syntheses/exemplar-teardowns.md) and the four pages of the
[first experiment](../2026-12-first-four/README.md) in their current state (v3/v4, after two reviews, a polish pass
and the second revision). No human has read any of these pages, so every verdict below is a model judgement.

## Method

- Headless Chromium (Playwright). `page.html` was opened at 1280 x 900, 640, 390 x 844 and 320 px with
  deviceScaleFactor 1. Full-page screenshots were taken and looked at, console errors and warnings and any
  non-file requests were collected, and computed font sizes of the SVG text were measured after viewBox scaling.
- Every control was operated. Each of the three answers and "Skip" was clicked in a fresh context at 1280 and at 390,
  and focus, the reveal position, the guess mark and the button state were checked. The slider was moved by keyboard
  (arrows, PageUp, Home, End) and set to 0.5, 1.5, 4.5, 5, 10, 40 and 50 %, and the reactive sentence and ring
  position were read at each value. The tab order before the first control was recorded. The page was also loaded
  with JavaScript off.
- Contrast was computed from computed colours on the page ground (#F8F8F8), with opacity blended in.
- Every number on the page was checked against `input.md` P1-P10 and the plan's claims ledger. The curve, the
  4.76 % crossing, the table in the Figure 4 description and the slider sentences were recomputed.
- The skim layer was read alone: headings, visible figure titles and annotations, captions, bold text and the first
  sentence of each paragraph.
- The four first-experiment pages were rendered the same way: screenshots at 1280 and 390, overview montages,
  native-resolution crops, console and font-size checks at 1280, 640, 390 and 320. Their second-review verdicts come
  from each folder's `critique.md`. One shared script counted main-line words: visible prose and captions, without
  `<details>`, SVG text, tables, the ledger or the footer.

**Result of the automatic checks**: no console errors or warnings and no network requests. There is no horizontal
overflow at 1280, 640, 390 or 320 px. Text contrast is at least 4.54:1 (vermillion text); the vermillion dots reach
3.64:1 and the blue dots 4.88:1. All controls work by keyboard, and no flag sits before the first control in the tab
order.

## 1. Rubric verdicts

pass / doubt / fail; n/c = not checkable without readers. (G) = gate.

| ID | Verdict | Location and note |
|---|---|---|
| A1 (G) Finding | pass | One sentence with a verb: how much a positive result means depends on how common the condition is in the tested group (29 % vs 93 %, same test). |
| A2 Named reader | pass | The scope line names readers without statistics training. The standfirst gives the reason to care: "says you are positive". |
| A3 Form matches need | pass | Understanding only. The names and the camera example sit in a closed details box. |
| A4 Novelty | doubt | It restages the input's own disease example as unit charts. That is a common treatment for this topic (assumption: no source checked here). Nothing on the page is new relative to the input except the curve and the exact crossing point. |
| B1 Motivating opening | pass | A concrete situation (you test positive) and a prediction before any explanation. |
| B2 Micro-motivation | pass | Each section opens with its reason: "Counting people instead of percentages makes the answer visible", "It feels as if a test carries one accuracy". The weakest is s5, "Every town lies on one curve". |
| B3 Causal spine | pass | "because a small share of a big group ...", "Experience can therefore mislead", "Below it, false alarms outnumber real cases". |
| B4 Concrete before abstract | pass | Counts first, curve next, names last (details box). |
| B5 One new thing per step | doubt | s5 brings in four things: the curve over all prevalences, the slider, the threshold rule, and that the rule is only approximate (flag plus details). s4 adds the experienced tester (P5) to town A. |
| B6 Misconception confronted | pass | The belief comes first and is marked as a belief ("It feels as if ... 5 % false alarms, so 95 % right"), then fails on town A. The s4 heading states the town-A fact; the rule itself ("the test did not change, the share did", the plan's heading) sits in the Fig 3 caption and the next paragraph. |
| B7 Focused | pass | One example world and one line of argument, about 850 main-line words. |
| B8 Rediscoverable | pass | Counting 1,000 people is a move the reader could make. The test's two properties are given before they are used. |
| B9 Skim test | doubt | The main line survives (section 2). Lost: the threshold is tied to the false-positive rate only in the second sentence of the last s5 paragraph. A skimmer keeps "below about 5 % infected" as a fixed number. |
| C1 Core ideas have figures | pass | The prediction reveal, the population, the positive pile, the two towns and the curve each have a figure. |
| C2 One idea per figure | pass | The removal test holds for all five. Fig 3's town B repeats Fig 1 on purpose, as the base of the contrast. |
| C3 Form fits relation | pass | Unit charts for counts and part-whole, stacked small multiples on one scale for the contrast, a line for "depends on". |
| C4 Emphasis | pass | Two hues on grey. The 931 negatives are muted. Ink for the curve and the 50 % line, as the plan specified. |
| C5 Words at the parts | pass | Coloured labels with counts, a bracket in Fig 2, finding annotations on Figs 2-4. Fig 1 uses a legend above the grid rather than labels at the corner; at that size this is acceptable. |
| C6 (G) Integrity | pass | Dot counts are exact (checked in the SVG: 20 / 49 / 931 and 400 / 30 / 570), the axis runs 0-100 % from zero, the curve is computed, and the caption says "expected counts". |
| C7 Stands alone | pass | Titles, axis titles and a labelled dashed line. The reveal scale (Fig 0) has no caption or description, only an SVG title. |
| C8 Colour vocabulary | pass | Blue = infected (= true positives here) and vermillion = healthy but positive, the same in prose, dots, tspans and legends. No third hue. The accent token is not used for the 50 % line. Colour is never the only cue (counts are in the labels). |
| C9 Titles true alone | doubt | The s5 heading "Where fewer than about 5 % are infected, most positive results are false" is true only for this test (5 % false alarms). The qualifier is in the caption's second sentence and the paragraph's last sentence, not in the heading. |
| D1 Seductive details | pass | None. |
| D2 Jargon / same word | doubt | One entity has five names: "healthy people who test positive", "false alarms", "healthy but positive", "flagged by mistake", "false positives" (Fig 3, ledger). True positives are "infected", "real" and "true positives". |
| D3 Bounded analogy | pass | No analogy ("town" is a framing device, listed as invented, C12). |
| D4 Realistic examples | pass | The input's example, clearly labelled as idealised. Each step says why it matters. |
| D5 Voice | pass | Second person, plain. |
| D6 Concise | doubt | About 853 main-line words, a third of the four. Still, scene 2 states "69 positives, most healthy" four times (heading, legend, caption, Notice paragraph). The default reactive sentence repeats Fig 4's "town B: 29 %" and the reveal. Cut: the Notice paragraph in s2, or the caption's first sentence. |
| E1 Interaction buys thinking | pass | Genuine prediction. The slider is a personal look-up ("a town of your own"). Its default state (2 %, ring on town B, sentence "29 % ... most positive results are false alarms") shows the point. |
| E2 Explanation, not output | doubt | The live figure shows only the result (the ratio on the curve). The reason, the two piles, appears only in the reactive sentence's counts. The wiki's own source on this exact problem type found no accuracy gain from interaction that adds no information to icon arrays ([Mosca, Ottley and Chang 2021](../../raw/experiment-research/mosca-ottley-chang-2021-interaction-bayesian-reasoning.md)). The plan did not consult it. |
| E3 Motion | pass | No animation. The reveal scroll is instant. |
| E4 Generative activity | pass | One prediction at the key point, drawn against the truth. There is no recall or self-explanation prompt; opportunity cost and Kanban have several. The plan's three check questions are not on the page. |
| E5 Prompt not given away | doubt | Title, standfirst and buttons are neutral. But the prompt does not gate the page: the s3 heading "Only 20 of the 69 positive results in town B are real: 29 %" is about one screen below the prompt (at 1280 the s2 heading starts just under the fold). The scope line's "base rate fallacy" also signals that the intuitive answer is wrong. The prompt says "this test" without restating its 5 %, which the reader has to fetch from the standfirst. The reveal lands in view and focus moves to it (checked at 1280 and 390). |
| F1 (G) Claims traceable | doubt | All numbers match P6-P9 and recompute. Overreach in the details box: "nearly all of them innocent" and "will produce a list ... with far more innocent people" against P3's "mostly innocent" and "will likely have". Ledger C10 marks computed values as status "input"; the plan says computed. The byline's "Literata (TypeTogether)" is not in the ledger (same on the four pages). A strength: the plan found that P4's rule is only approximate for the input's own numbers (4.76 %, not 5 %) and the page flags it. |
| F2 Simplifications flagged | pass | Idealised test and expected counts in the scope line; one "simplified" flag on C9; no "obviously" or "clearly". |
| F3 Limits stated | doubt | The only limits are the idealisation in the scope line. The last heading gives advice ("Before trusting a positive result, ask how common the condition is among those tested") to a reader the plan describes as "has just been told a screening test was positive". It says nothing about tests that miss infections, symptoms, or a second test. Adding that would need a source outside the input. |
| F4 Flags readable | pass | One flag, at the end of the clause, no tab stop before the first control. Minor: ledger rows have no back link to the flag (only Kanban among the four has back links). |
| G1 (G) It works | doubt | No errors and no overflow; all controls work; no reset needed. Two defects. (1) Figure text falls below 12 px from about 375 px down: 11.3 px at 360, 9.9-10.4 px at 320 in Figs 1-4. The plan's render spec only checked 1280 and 390. (2) In Fig 4 the slider's dashed drop line runs through the "crosses 50 % at about 5 % infected" label for shares from about 7 % to 28 %, and through "town B: 29 %" from about 3 % to 12 % (seen at 10 %). |
| G2 (G) Accessibility floor | pass | Text at least 4.54:1, coloured marks at least 3.64:1, native controls with label and output, live region, role=img with titles, reflow at 640 and 320. System-level: grey context dots (opacity 0.55) are 1.78:1, the same as on legislation, opportunity cost and Kanban. |
| G3 Figure description | pass | Type, frame, facts, pattern, data table and claim for Figs 1-4, all matching the rendered SVG (counts, rows of ten, 4.8 % crossing, table values recomputed). Fig 0 has none. |
| G4 Reading system | pass | Shared system: Literata 19/30.4 px, 627 px column, width ladder (Fig 2 narrow). |
| G5 Not the default look | pass | The same calm vector register as the four. |
| H1 Readers can answer | n/c | No items, no simulated reader, no no-text control. |
| H2 Confusion hotspots | n/c | Likely: the switch from "town B" in the prompt to town A only in s4, and the 5 % threshold read as universal. |
| H3 Memorability | n/c | Candidate aha: "5 % of a big group beats all of a small group" (s3). |

**Counts (45 criteria):** 31 pass, 11 doubt, 0 fail, 3 not checkable. Gates: A1, C6 and G2 pass; F1 and G1 are
doubts.

## 2. Skim test

Layer read alone (H1, standfirst, H2s, visible figure annotations and captions, bold text, first sentences):

- **Survives.** A positive result means infected only 29 % of the time in town B. Count people: 20 infected against
  49 healthy positives. Why: a small share of a big group beats all of a small group (s3, first sentence). The same
  test gives 93 % where 40 % are infected (s4 heading, Fig 3 annotations and caption). "5 % false alarms, so 95 %
  right" is shown as a belief, not as the page's claim. Before trusting a result, ask how common the condition is
  (s6 heading and first sentence).
- **Lost.** The general rule: positives are mostly false when the condition is rarer than the test's own false-alarm
  rate. The skim layer carries "about 5 %" as a number (s5 heading, Fig 4 caption, first sentence). The link to the
  false-alarm rate is in the last paragraph's first sentence after a figure and a reactive sentence ("Notice where
  the curve crosses ...") and in the caption's second sentence. A skimmer would answer the plan's check questions
  1-3 correctly, but would misapply "5 %" to a test with a different false-alarm rate.
- **No misconception stated as the page's claim** in the skim layer.

Result: **pass with one loss**, recorded as a doubt under B9 and C9. The fix is one heading:
"Where fewer are infected than the test wrongly flags, most positive results are false".

## 3. Comparison with the four first-experiment pages (current state)

The four were rendered and looked at the same way. Their verdicts are from their own second reviews, which ran on
v3 after a revision and a polish pass; this page is a v1 that nobody has revised. The comparison is confounded.
This topic is simpler (one formula; the input brings its own numbers and tables). The page is a third as long, so
it has fewer places for defects. And the lean plan visibly applied lessons that the full process produced: the
neutral title for E5, the belief marked in the first sentence, headings that state findings, and the page system.

| | Ad-hoc (v1, no review) | Four pages (current, second reviews) |
|---|---|---|
| Main-line words | 853 | 2,070-2,622 |
| Figures (fig per 1,000 main-line words) | 5 (5.9) | 8-12 (3.9-4.6) |
| Flags in prose | 1 | 16-34 |
| Ledger rows (added from outside the input) | 13 (1) | 28-44 (many) |
| Prompts | 1 prediction | heat pump 0 (G11); opportunity cost and Kanban: prediction plus recall and self-explanation prompts |
| Smallest figure text at 640 / 320 px | 12.3 / 9.9 px | 8.8 px on all four at 640 (system breakpoint) / 10-12.2 px at 320 |
| Doubts / fails | 11 / 0 | heat pump 10 / 1 (E4 by design), legislation 11 / 0, opportunity cost 11 / 0, Kanban 8 / 0 (H rows excluded) |

Per rubric block, ad-hoc against the four:

| Block | Verdict | Why |
|---|---|---|
| A Point and reader | about the same | A1-A3 pass everywhere and A4 is a doubt everywhere. The four's research blocks gave them outside material (the economists' puzzle with its answer distribution, the heat pump's measured COP), which this page lacks. |
| B Motivation and structure | about the same, better on focus | One example world, a causal spine, the belief marked. B5 is a doubt as on all four. B9 loses one point, as the four did before their polish pass. |
| C Visual form | about the same, better on colour | Five figures, each with one idea. C8 is clean, where three of the four had a C8 doubt. One C9 heading needs its qualifier. |
| D Coherence and language | better | A third of the length and one flag instead of 16-34, the defect class that hit 4 of 4. Term drift for "false positive" (D2) remains. |
| E Interaction and active processing | about the same, slightly thinner | A real prediction drawn against the truth, and a slider whose default state shows the point. But the slider shows output only (E2), the prompt does not gate the answer one screen below (E5), and there is no recall or self-explanation prompt. |
| F Integrity | slightly worse | A thinner ledger (input only), one overreach (camera), thin limits on a health topic, a status mislabel. It does catch and flag a real inaccuracy in the input (P4), which none of the four had to do. |
| G Craft and accessibility | about the same | The same system. Better at 640 (no phone-twin breakpoint bug), worse at 320-375. A slider label collision, a defect class seen on 4 of 4. |
| H Outcome | clearly worse (not measurable) | The four have frozen items, a machine round, a blind round and a pilot package. This page has three check questions in the plan and nothing run. |

**What the full process provided that is missing here.** A second pair of eyes, at least once: each of the four
pages' first reviews found 14-18 fixes. An evidence step outside the input: the research blocks, and the wiki's own
raw notes. An owner plan review, which matters more on a health topic. A named skim pass. And measurement: frozen
items, a simulated hurried reader, a no-text control.

## 4. The three biggest quality losses of the lean process, and the minimal step that recovers each

1. **No review-and-fix pass, so defects a single browser review finds stay on the page.** In this review: the camera
   overreach (F1), figure text under 12 px below about 375 px (G1), the slider's drop line through two labels (G1),
   five names for false positives (D2), and a heading true only for this test (C9). Each fix is a line or two.
   *Minimal step:* one scripted check plus one independent rubric pass, then one fix pass. The script covers 1280,
   640, 390 and 320 px; drives every control through its whole range at a few values; enforces the 12 px figure-text
   floor; checks label-box overlap; and matches numbers to the ledger. After the fix pass, re-run the script only.
   The second independent review and the polish pass of the full process are not needed for a page of this size.
2. **No evidence beyond the input text.** The misconception, the prompt's options, the slider design and the limits
   all rest on the Wikipedia excerpt. The page cannot say how many people actually answer "95 %". The plan did not
   use the wiki's own note on icon-array Bayesian problems, which bears directly on whether the slider buys anything
   ([Mosca, Ottley and Chang 2021](../../raw/experiment-research/mosca-ottley-chang-2021-interaction-bayesian-reasoning.md)).
   The last heading gives advice to someone with a positive result, with no sourced limit. *Minimal step:* a short
   lookup in step 1. Search `wiki/` and `raw/` for the topic and its misconception, cite what exists, and add at most
   one or two sourced facts: how common the wrong answer is, and a sourced limit for real tests. If nothing is found,
   say "input only" in the scope line and keep advice out of headings. On health, legal or money topics, have the
   owner sign off on the plan (one look, not a full review sheet).
3. **No outcome or skim check.** Nobody tested whether the skim layer or the page carries the plan's check
   questions. This review found the B9 loss by hand. H1-H3 cannot be judged. *Minimal step:* extract the skim
   layer automatically (headings, captions, annotations, first sentences). Have one separate model answer the plan's
   three check questions from the skim layer alone, with one variant question that changes the false-alarm rate.
   Fix whatever is lost. This is the cheapest part of the machine round, and it found the T3 loss on all four pages
   in the first experiment.

## 5. Recommended minimal process (proposal, assumption until tried on a second text)

1. Steps 1-5 as in this run (analysis with claims ledger, strategy, storyboard, shared page system, render), plus a
   **wiki and raw lookup** in step 1 (loss 2).
2. **Scripted browser check** at four widths, with all controls driven through their range, a font-size floor,
   overlap, console and a ledger number match (loss 1).
3. **One independent rubric review**, blind to the plan's rationale and given the input and ledger, with the
   **skim-layer reader** on the plan's check questions (losses 1 and 3).
4. **One fix pass**, routed by level. Then re-run step 2 only.
5. Owner plan sign-off only for health, legal or money topics. Leave out the research blocks, the second review,
   the polish pass, the items, the blind round and the pilot unless the page is going to be measured.

Rough cost compared with the full run: one review agent and one small simulated-reader call on top of this run
(assumption; the cost of this run is not recorded here).
