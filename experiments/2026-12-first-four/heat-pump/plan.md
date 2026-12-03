Status: approved by owner with changes (2026-12-03) - ready to render

**Change log**
- 2026-12-03 (later), owner decision: **keep the two self-explanation prompts** added to scenes 10 and 11 (E4 fix, [critique.md](critique.md), section 5). The page still has **no prediction prompt**. So it is now the self-explanation variant, not the no-prompt variant: G11 reads "two pages with prediction prompts (opportunity cost, Kanban), heat pump with self-explanation prompts but no prediction, legislation without reader prompts". Updated below: section 2 intro, pattern table (rows 'Predict, then reveal' and 'Self-explanation'), section 6 rule 'Reader prompts', E4 rubric row, section 8 rows 1-2. Earlier text is kept as "was:" notes or strike-through. Items: prompt proximity re-tagged in [items.md](items.md) (T1, T2, T4 now prompt-near).
- 2026-12-03, owner review applied (details and reasons in section 8). Variant: **no prediction prompt**, in the
  exemplars' style (owner answer G11): the opening prediction, the self-explanation prompt, the faded prompt and the
  recall prompts are gone; scenes 6, 7 and 9 open with the failure that the next station fixes; two figures with one
  slider each (scene 3 outdoor temperature on the kelvin ruler, scene 11 house temperature); parts, prose words and
  slider knobs share one hue each, everything unrelated grey. Font: Literata from the shared page system (G3).
- 2026-12-03, every added claim sourced before rendering (owner answer "Zusatzbehauptungen"): C23-C27 now carry
  sources with `raw/` notes; the aerosol-can instance was dropped (mechanism disputed); "no thermal energy at all" was
  corrected to "the coldest possible temperature"; new claims C19b, C30-C33 (section 5).
- 2026-12-03, RB1 results applied (section 1.5): M2b voiced in scene 3, M5b answered in scene 12; the comprehension
  items were frozen with the RB1 distractor changes and moved to [items.md](items.md), which the renderer does not get.
- 2026-12-03, earlier the same day: section 3 revised to the measurement protocol; RB1 added rows M2b, M5b, M6.

# Plan: Heat pump (mechanism)

Input: [input.md](input.md) (English Wikipedia, "Heat pump", revision 1386235921, excerpt, CC BY-SA 4.0).
Pipeline: steps 1-4 of the [text-to-explanation pipeline](../../../wiki/processes/text-to-explanation-pipeline.md)
(DRAFT). Owner decisions applied: [owner decisions](../../../wiki/syntheses/owner-decisions.md) 1-4 (single-file
HTML, static first, at most two interactive elements; devices free, new facts sourced or flagged "added";
this plan reviewed before rendering; comprehension and liking measured separately) and the plan review of
2026-12-03 ([review sheet](../review-sheet.md#entscheidungen-des-owners-2026-12-03): G2 English, G3 one embedded
freely licensed font, G11 this page without prediction prompt and in the exemplars' style, added claims sourced before
rendering; unanswered questions as pre-filled). Output language: English. Date: 2026-12-03.

Input passages are cited below as **P1-P10**:

| ID | Input passage |
|---|---|
| P1 | "Principle of operation", para 1 (heat flows hot to cold; reverse needs work; work much less than heat gained) |
| P2 | para 2 + formula block: W = Q / COP and the three definitions |
| P3 | para 3: COP greater than one; COP decreases as the higher-temperature reservoir warms |
| P4 | para 4 + first bullet: reversed Carnot cycle; 270 K (-3 °C) / 280 K (7 °C), COP 28, 1 J work, 28 J delivered, 27 J moved |
| P5 | second bullet: interior rises to 300 K (27 °C), COP falls to 10, 9 J moved, 10 J added |
| P6 | "The refrigeration cycle", para 1: refrigerant absorbs, is compressed, releases; component list; evaporator/condenser roles per mode |
| P7 | para 2: saturated vapour compressed to higher pressure and temperature; superheated vapour condensed; heat used indoors in heating mode |
| P8 | para 3: saturated liquid through expansion valve; abrupt pressure drop; adiabatic flash evaporation; mixture colder than the space |
| P9 | paras 4-5: evaporator, fan, warm air evaporates the liquid part, air is cooled; vapour returns to compressor |
| P10 | "Coefficient of performance in practice": resistance heater COP 1.0; heat pump typically 3 to 5 at 10 °C outside, 20 °C inside |

---

## 1. Analysis record

### 1.1 Sections and types

| Input section | Explanation type | Reader need | Note |
|---|---|---|---|
| Principle of operation (P1-P3) | mechanistic + justificatory (why it can beat a heater) | understanding | carries the finding |
| Worked numbers, reversed Carnot (P4-P5) | quantitative, contrastive (two states of one house) | understanding | the only computable model in the text |
| Refrigeration cycle (P6-P9) | mechanistic / process (closed cycle of state changes) | understanding | dense jargon; written from the cooling-mode viewpoint (see 1.4) |
| COP in practice (P10) | quantitative comparison (heater vs heat pump; ideal vs real by implication) | understanding, some decision interest | one sentence; links the ideal numbers to reality |

No how-to or reference content: the whole page is understanding content (rubric A3).

### 1.2 Core insight

**Sentence.** A heat pump does not turn electricity into heat; it spends a little work to make its refrigerant
colder than the outdoors and then hotter than the house, so heat it did not create flows downhill twice and
arrives indoors with the work on top, and the larger the temperature step, the more work each unit of heat costs.

**Question it answers.** How can a heat pump put three to five times more heat into a house than the electricity
it uses, without breaking the rule that energy is not created, and why does that advantage shrink when the
step between outside and inside grows?

**Gate (A1).** Passes: the text has a finding beyond its topic (COP > 1 because heat is moved, not made; cost rises
with temperature step). The "colder than outside, hotter than inside" link is implicit in the text (P7, P8 state
each half) and is the piece this plan makes explicit. An introductory textbook states the link outright (OpenStax
College Physics 2e, 15.5; ledger C24), so it is standard physics, not an interpretation.

### 1.3 Named reader

**Reader: Jonas, 45, owns a 1970s house with an old gas boiler and is weighing a heat pump.** (assumption: invented
persona; kept per review question G1, default "one persona per text".)
- Prior knowledge: school physics long ago; knows that a fridge is cold inside and warm at the back, that a bike
  pump gets warm, that wet skin feels cold; uses °C, has never used kelvin; has heard "300 % efficient" and "heat
  pumps don't work in the cold" and half-distrusts both.
- Does not know: COP, reservoir, saturated/superheated vapour, flash evaporation, why compression heats.
- Start level: everyday intuition. Target level: can explain where the extra heat comes from, trace one loop of the
  refrigerant and say at each coil which way heat flows and why, and predict how COP changes with outside and
  delivery temperature.
- Purpose: understand, so he can judge claims he meets in adverts and arguments. Not a buying guide.
- Time: 10-15 minutes, desktop or phone, self-paced.

### 1.4 Unpacked implicit terms and skipped steps

| Term or gap | What the expert text leaves implicit | How the page handles it |
|---|---|---|
| heat vs temperature | P1 uses both; the reader conflates them (M6) | one sentence at scene 2: temperature says which way heat flows; heat is the energy that flows |
| work | P2: "work performed on the working fluid by the compressor"; for Jonas this is the electricity bill | gloss once: "work (here: the electricity that runs the compressor)" |
| reservoir | P2 | avoided in prose; "the outdoors", "the house" |
| COP | P2-P3 | named only after scene 4 has shown "1 in, 28 out" (instances before the rule) |
| "instantaneous" COP | P2: COP depends on the temperatures at one instant | made the point of scene 11 (COP is not a label number) |
| kelvin | P4 gives K with °C in brackets; never says why K matters | scene 3: a ruler from the coldest possible temperature; -3 °C = 270 K (P4; C19, C19b) |
| cold air still holds energy | not stated anywhere; the text assumes it | scene 3 (M2, M2b), with a slider for the reader's own coldest day |
| **the hidden link** | P7 says compression makes the refrigerant hot; P8 says the expansion makes it "colder than the space"; nowhere does it say that this is why heat can flow *in* outdoors and *out* indoors without ever flowing uphill | scenes 6-10, temperature ladder; each station introduced by what fails without it |
| evaporating absorbs heat, condensing releases it | P9 "warm air evaporates the liquid part ... the circulating air is cooled" | scene 6 with an everyday instance (water drying on skin; C26a) |
| boiling point depends on pressure | needed to see why a pressure drop makes the liquid flash and chill (P8) | scene 9, main line: lower pressure, lower boiling point (C23), with the mountain-town instance (C32) |
| saturated / superheated vapour, saturated liquid | P7-P9 | replaced by "vapour", "hot vapour", "liquid"; technical names in a details box |
| adiabatic flash evaporation, auto-refrigeration | P8 | "part of the liquid boils off at once and chills the rest"; term in details |
| reversing valve, cooling mode | P6 | details box at scene 10: same loop run the other way; the indoor coil becomes the cold one |
| **source inconsistency 1** | P6 says "eight main components" but lists seven (compressor, reservoir, reversing valve, two expansion valves, two heat exchangers) | page does not state a count; recorded in the ledger |
| **source inconsistency 2** | P8-P9 describe the evaporator as cooling "the enclosed space to be refrigerated" (cooling-mode wording) while P6-P7 frame heating mode | page describes heating mode only: the "space being cooled" is the outdoors; flagged in the ledger |
| "reversed Carnot cycle", "ideal" | P4: the 28 and 10 are theoretical maxima | every ideal number carries the tag "ideal limit" on the page |

### 1.5 Likely misconceptions of this reader

Status column updated on 2026-12-03 by research block RB1 (README section 4). Values: **documented** (with source and
population), **plausible only** (no study of the belief found; related evidence named), **not found** (searched,
nothing found). Evidence is summarised in [heat and heat-pump misconceptions](../../../wiki/concepts/heat-and-heat-pump-misconceptions.md);
the `raw/` notes are linked there. Rows M2b, M5b and M6 were added by RB1 because the search found them documented.
At the owner review M2b was given a sentence in scene 3 and M5b one in scene 12; no scene was added. Which item option
stands for which row is in [items.md](items.md), section 5 (not given to the renderer).

| ID | Wrong model (as Jonas would say it) | RB1 status | Evidence (RB1, 2026-12-03) | Where it fails | Scene |
|---|---|---|---|---|---|
| M1 | "A heat pump makes heat from electricity, just more cleverly; more than 100 % efficient sounds like a trick." | **plausible only** for lay adults | The "200%, 300% or even more efficient" framing is documented in public debate (Carbon Brief factcheck, https://interactive.carbonbrief.org/factcheck/heatpumps/index.html; the article itself also says a heat pump "uses one unit of electricity to make three of heat"). No study of what lay adults think the extra heat is. Adjacent student evidence: students do not use the second law to judge whether a cyclic device is possible (Cochran and Heron 2006, abstract, https://doi.org/10.1119/1.2198889; Smith et al. 2015, https://arxiv.org/abs/1508.04104: 11 of 64 upper-division students saw that a better-than-Carnot engine violates the laws). Bucher's "about two thirds failed" is his summary of Cochran and Heron, not checked (unverified) | to make 28 J from electricity you would need 28 J of electricity; the meter shows 1 J (P4) | 1, 4 |
| M2 | "When it is freezing outside there is no heat out there to take." | **documented** as a public outcome claim; mechanism form **plausible only** | The claim "heat pumps don't work when it's cold", and questions about performance below freezing, are documented in UK media (Carbon Brief, same URL); the factcheck states it as an outcome, never as "no heat in cold air". Student evidence on the mechanism (Thermal Concept Evaluation, Yeo and Zadnik 2001, https://doi.org/10.1119/1.1424603, items read via Kácovský 2015, https://doi.org/10.33225/jbse/15.14.194): the strong form "ice does not contain any heat" was chosen by 5.9 % of 492 Czech students before instruction; only 53.0 % chose the existence of a lowest temperature (item 19) | -3 °C is 270 K (P4), far above the coldest possible temperature; the input's own example extracts 27 J from air at -3 °C (P4); heat is taken from outdoor air below freezing (C31) | 3, 12 |
| M2b | "Freezing air is full of cold, not heat; cold comes in." (cold as a substance) | **documented** for school students | TCE options chosen before instruction (Czech, N = 492): "the cold has been transferred" 50.6 %, "contains more cold" 17.9 %, "ice contains more cold than wood" 12.2 % (Kácovský 2015); "metals hold cold" in interviews with students, with adults also holding intuitive ideas (Lewis and Linn 1994, abstract, https://doi.org/10.1002/tea.3660310607). Prevalence varies with language (Kácovský's interpretation); for German *Kälte* (assumption) | same as M2: cold is less heat, and heat flows in downhill at the outdoor coil | 3, 6 |
| M3 | "The machine pushes heat uphill directly from cold air into the warm room, like a water pump." | **plausible only** | No study of this belief found. Bucher (https://arxiv.org/abs/physics/0611222) argues that the textbook pipeline diagram shows energy bookkeeping and is silent on the second-law constraint; a search found no test of that argument (one citing work in OpenAlex) | at each coil heat flows downhill; the compressor lifts the refrigerant's temperature, not heat by force | 2 (analogy with stated breaking point), 6-10 |
| M4 | "COP is a fixed number of the machine, like horsepower." | **not found** | No study found. The factcheck confirms the refutation (COP "declines as outside temperature falls") but reports no one believing the opposite | P2 "instantaneous ... at the temperatures prevailing"; P3/P5 COP falls from 28 to 10 as the house warms | 11 |
| M5 | "The ideal number is what you get" (or its mirror: "if real machines only reach 3-5, the theory is wrong") | **not found** in either form | Neither form found. A related form is documented (M5b) | ideal at 10/20 °C is about 29 (computed, formula sourced in ledger); P10 reports 3 to 5 | 12 |
| M5b | "The ideal limit is a matter of technology; better machines will get there or beyond." | **documented** for introductory physics students | Brundage, Meltzer and Singh 2024 (https://arxiv.org/abs/2408.00944): 46-67 % correct on "no heat engine can be more efficient than a reversible engine"; answers such as "the tech does not exist yet", "It can always be more efficient". Kean et al. 2008 (https://peer.asee.org/4479.pdf) report engineering seniors believing 100 % engine efficiency is reachable if losses are removed; their cited source does not show it (unverified). Heat engines, not heat pumps | the ideal limit follows from heat flowing only downhill (P1, P4); no machine between the same temperatures beats it (ledger C16, C18) | 12 |
| M6 | "Hotter output means more heat for the same electricity." (heat and temperature conflated) | **documented** for students in the general form; lay-adult relative found | Heat-temperature equivalence ("a body at a higher temperature always contains more energy") is the first of five themes in the thermal-misconception literature (Kean et al. 2008; also TCE, HECI). Lay adults: the thermostat "valve theory", estimated for 25-50 % of Americans (Kempton 1986, abstract, https://doi.org/10.1207/s15516709cog1001_3); the link to flow temperature is (assumption) | a bigger temperature step costs more work per unit heat (P3, P5) | 2, 11 |

RB1 found no concept inventory with lay-adult items or with a heat-pump or COP item; the student instruments (TCE,
HECI, STPFaSL, TCI) were checked as far as their texts or abstracts were available. All "documented" entries above
are for students or for public claims, so their transfer to Jonas remains (assumption); the pilot readers' open
answers (and the human no-text group, if the crowd round runs) are the first test of it for this reader.

Page consequences taken from the [concept page](../../../wiki/concepts/heat-and-heat-pump-misconceptions.md):
refute the public claim in its own words and the inferred mechanism separately (scene 3); do not let the
energy-books figure stand alone (scene 4 is followed by the ladder); say what makes the ideal a limit, not only that
real machines fall short (scene 12).

### 1.6 Extracted model

Simulatable for the ideal limit; not simulatable for real machines.

```
energy books (P4, P5):     Q_house = W + Q_outdoors          (1 J + 27 J = 28 J; 1 J + 9 J = 10 J)
definition (P2):           W = Q_house / COP
ideal limit (added, C16):  COP_ideal = T_house / (T_house - T_outdoors),  T in kelvin
                           check against P4: 280 / (280 - 270) = 28   (matches)
                           check against P5: 300 / (300 - 270) = 10   (matches)
kelvin (added, C19):       T[K] = T[°C] + 273.15
real machines:             no model in the input; one data point: COP 3 to 5 at 10 °C / 20 °C (P10)
refrigerant cycle:         qualitative state sequence only (P7-P9); refrigerant temperatures are NOT in the input
```

The input states the ideal numbers but not the formula; the formula is taken from Wikipedia, "Coefficient of
performance", section "Theoretical performance limits" (https://en.wikipedia.org/wiki/Coefficient_of_performance,
[note](../../../raw/experiment-research/wikipedia-en-coefficient-of-performance.md)), and reproduces both input
examples, so it is an added claim with a source and a consistency check. The two interactive figures compute only
the kelvin conversion and this ideal formula; they never model a real machine.

Cause -> effect chain (heating mode): expansion valve drops pressure -> part of the liquid boils, the mixture
falls below the outdoor temperature -> outdoor air warms it, the rest boils (heat in) -> compressor squeezes the
vapour, temperature rises above the house -> house air cools it, vapour condenses (heat out) -> liquid back to
the valve. Bigger outdoor-to-house gap -> more lift per cycle -> more work per unit heat -> lower COP.

Failure chain used for the sequence (from P1 only, no invented history): refrigerant at outdoor temperature -> no heat
flows in; refrigerant still cold at the indoor coil -> heat would flow the wrong way, out of the house; warm liquid
back at the outdoor coil -> heat would flow out to the air. Each failure is fixed by one station.

### 1.7 Opportunity scan

| Opportunity | Kind | Use |
|---|---|---|
| heater 1 -> 1 vs heat pump 3 to 5 | comparison on one axis | dot strip, opening (scene 1) |
| heater 1 -> 1 vs heat pump 1 (+27) -> 28 | comparison, counts | unit pictogram, two aligned panels (scene 4) |
| -3 °C vs the coldest possible temperature | magnitude on a scale; the reader's own case | kelvin ruler with an outdoor-temperature slider (scene 3, interaction 1) |
| closed refrigerant loop with four stations | mechanism / process | black-box zoom, then key-frame panels on one temperature ladder, each opened by a failure (scenes 5-10) |
| COP falls 28 -> 10 as the house warms | trend over a variable | input-output figure with one slider, then the curve (scene 11, interaction 2) |
| ideal 29 vs real 3-5 vs heater 1 at 10/20 °C | comparison of quantities | dot strip on the scene-1 axis (scene 12) |

---

## 2. Strategy

Lead strategy per the selection guide row "Mechanism" in the [pattern catalogue](../../../wiki/patterns/README.md),
adapted to the exemplars' style that the owner chose for this page (G11;
[exemplar teardowns](../../../wiki/syntheses/exemplar-teardowns.md), sections 3 and 6): black-box zoom, a minimal
running example, folk models and naive loops made to fail visibly, key-frame panels on one expert-style
representation, two figures with one slider each, and one hue per part in prose, figure and control. No prediction,
self-explanation or recall prompt: none of the 16 measured exemplar pages has one (teardowns, section 3 item 10). (Update 2026-12-03, owner: two light self-explanation prompts were kept in scenes 10 and 11, a deliberate departure from the exemplars' style; still no prediction prompt.)

### 2.1 Chosen patterns

| Pattern | Why here (one line) |
|---|---|
| [Concrete hook](../../../wiki/patterns/concrete-hook.md) | Opens on the puzzle itself, shown as a figure: one kilowatt-hour gives a heater 1 and a heat pump 3 to 5 (P10). Stated, not asked. |
| [Wrong model made to fail](../../../wiki/patterns/wrong-model-made-to-fail.md) | M1, M2/M2b and M3 are tempting; each gets a fair statement and a visible failure from the input's own numbers. |
| [Flaw-and-fix path](../../../wiki/patterns/flaw-and-fix-path.md), physics-only form | Exemplar trait "sequence driven by failure": scenes 6, 7 and 9 first show the loop without the next station failing on the ladder (a grey ghost line, "no heat flows" or "wrong way"), then the station that fixes it. The failures follow from P1; no invented design history. |
| [Minimal running example](../../../wiki/patterns/minimal-running-example.md) | One house, -3 °C outside, starting at 7 °C inside (P4) and warming to 27 °C (P5), carried through every scene; the 10/20 °C case enters at the start and the end (review question F1, default "keep the source's numbers"). |
| [Bounded analogy](../../../wiki/patterns/bounded-analogy.md) | Water pump lifting water, for one relation (moving against the natural direction costs work, more for a bigger lift), breaking point stated in scene 2 and resolved in scene 10 (M3; review question F4, default "keep"). |
| [Instances before the rule](../../../wiki/patterns/instances-before-the-rule.md) | Water drying on skin, a pump warming as it squeezes air, water boiling at about 90 °C in a mountain town: felt instances of evaporation cooling, compression heating and pressure lowering the boiling point, each sourced (C26a, C26b, C32). |
| [Black-box zoom](../../../wiki/patterns/black-box-zoom.md) | Outdoor unit, indoor unit and one closed loop as a box first, then the four stations with a locator. |
| [Find the representation](../../../wiki/patterns/find-the-representation.md) | The temperature ladder (temperature vertical, station horizontal) makes the hidden link visible: heat flows downhill at both coils. A stripped-down cousin of the engineers' cycle diagrams (assumption that the simplification keeps the point). |
| [Key-frame panels](../../../wiki/patterns/key-frame-panels.md) | Four discrete state changes on a constant ladder, the station of the scene in its own hue, a "what changed" line each. No animation. |
| [One new thing per step](../../../wiki/patterns/one-new-thing-per-step.md) | Twelve scenes (review question F2, default), each adding one element over a constant scene. |
| [But/therefore spine](../../../wiki/patterns/but-therefore-spine.md) | Transitions written as "but"/"therefore"; in scenes 6-9 the "but" is the visible failure. |
| [Unit pictogram chart](../../../wiki/patterns/unit-pictogram-chart.md) | 28 equal squares, each 1 J: one in work colour, 27 in outdoor-heat colour. |
| [Input-output figure](../../../wiki/patterns/input-output-figure.md) | Two figures, **one slider each** (exemplar style): scene 3 outdoor temperature -> position on the kelvin ruler (own case); scene 11 house temperature -> ideal COP and energy split (goal). |
| [Slider becomes axis](../../../wiki/patterns/slider-becomes-axis.md) | Scene 11 shows the whole ideal-COP curve with the current setting as a dot, plus a static curve for a colder day. |
| [Colour-coded vocabulary](../../../wiki/patterns/colour-coded-vocabulary.md) | One hue per part, the same in the prose word, the figure and the slider knob (exemplar trait; teardowns section 3 item 5b). Table in section 4. |
| [Main line plus details](../../../wiki/patterns/main-line-plus-details.md) | Technical names, reversing valve, fridge, ideal formula in details boxes; the main line reads alone. |
| System level: [accent on grey](../../../wiki/patterns/accent-on-grey.md), [annotate the finding](../../../wiki/patterns/annotate-the-finding.md), [flagged simplifications and sources](../../../wiki/patterns/flagged-simplifications-and-sources.md), [layered figure description](../../../wiki/patterns/layered-figure-description.md), [page system from tokens](../../../wiki/patterns/page-system-from-tokens.md), [plan before render](../../../wiki/patterns/plan-before-render.md), [editorial lint pass](../../../wiki/patterns/editorial-lint-pass.md), [render, look, fix loop](../../../wiki/patterns/render-look-fix-loop.md), [test with questions, not ratings](../../../wiki/patterns/test-with-questions-not-ratings.md) | Always applied per the pipeline. Findings go in the "Notice ..." sentence after a figure, as in the exemplars, and as a short on-figure annotation where the figure is static. |

### 2.2 Considered and rejected

| Pattern | Reason for rejection |
|---|---|
| [Predict, then reveal](../../../wiki/patterns/predict-then-reveal.md) | Owner answer G11: this page has no prediction prompt (one of the two pages without; the other is legislation). The surprising number is stated in scene 1 instead. (It was interaction 1 before the review.) Unchanged by the 2026-12-03 decision to keep the self-explanation prompts. |
| [Self-explanation and recall prompts](../../../wiki/patterns/self-explanation-and-recall-prompts.md) | ~~Owner answer G11 read as "the exemplars' style": no reader prompts of any kind, so that this page differs cleanly from the prompted pages (interpretation; section 8 row 2 says how to revert). Replaced by "Notice ..." sentences that state what the prompt would have asked for.~~ **Now (owner decision 2026-12-03): used, lightly.** Two fill-in-the-reason prompts with a collapsed "Compare: One way to say it" answer: scene 10 (why heat flows from the air into the refrigerant and from the refrigerant into the house) and scene 11 (why the -15 °C curve lies below the solid one). They sit after the "Notice ..." sentences, which stay. The faded prompt (scene 11) and the recall prompts (scene 12) stay removed. Added to fix rubric E4; see [critique.md](critique.md) section 5. |
| [Simulation as argument](../../../wiki/patterns/simulation-as-argument.md) | A refrigerant simulation needs property data the input does not contain; inventing it would breach the fact binding. Only the ideal formula and the kelvin conversion are computed. |
| [Cast and scene](../../../wiki/patterns/cast-and-scene.md) | No agents with goals; personified components would be charm without mechanism (rubric D1). |
| [Reactive sentence](../../../wiki/patterns/reactive-sentence.md) | Draggable numbers in prose are harder to operate by keyboard and touch than native sliders, and both sliders need a figure anyway. |
| [Linked dual view](../../../wiki/patterns/linked-dual-view.md) | Linking the ladder to the COP curve would be a third interactive element; the owner capped interaction at one or two. Recorded as a later variant. |
| [Worked example, then faded twin](../../../wiki/patterns/worked-example-then-faded-twin.md) | Not a procedure to practise; and the faded prompt in scene 11 was removed with the other prompts (G11). |
| [Small multiples with shared scale](../../../wiki/patterns/small-multiples-shared-scale.md) | Covered by key-frame panels on a constant ladder. |
| [Swimlane and step list](../../../wiki/patterns/swimlane-and-step-list.md) | No actors or hand-offs; a step list would hide the temperature relation that is the point. |
| [Concreteness fade](../../../wiki/patterns/concreteness-fade.md) | The formula is secondary for this reader; W = Q / COP is named once after the pictogram, the ideal formula only in a details box. |
| [Attempt before instruction](../../../wiki/patterns/attempt-before-instruction.md) | A reader task; excluded with the other prompts (G11). |

Contested pairs (open question 1.6), decided for this plan only: tension-first rather than answer-first, but the
tension is a stated puzzle with a figure, not a question the reader must answer (G11); instance-first (skin, pump,
mountain town) before the analogy-heavy framing, with one bounded analogy (water pump) only for the
direction-of-flow idea.

---

## 3. Comprehension check

**Frozen on 2026-12-03 in [items.md](items.md)** (item freeze, README step 2). The renderer and the rubric reviewer
receive this plan **with section 3 removed** and never see `items.md`.

Summary of what was frozen (details, keys and evidence per option in `items.md`): 4 transfer items (T1 predict:
delivery temperature; T2 troubleshoot: expansion valve; T3 apply: open fridge in a closed kitchen; T4 two-tier: "no
heat at -10 °C"), 2 retention items (R1 compressor, R2 indoor coil), 1 open "why" answer W (coded for M1-M6
including M2b and M5b), 3 reserves (Q1 energy books, Q2 why colder than the air, Q6 M5b). ~~All items are prompt-far
(the page has no prompts).~~ Update 2026-12-03: the page has two self-explanation prompts, so T1, T2 and T4 are now
prompt-near, T3, R1, R2 far (see items.md, RB2 note). The RB1 proposals of the previous section 3.7 were applied at the freeze; the changes are
listed in the change log of `items.md`.

Constraints the freeze puts on the page (the renderer only needs these, not the items):
- No details box or sentence on heating-water or flow temperature (scene 11 varies the house temperature only).
- No open-fridge-in-a-room example; the fridge appears only as "a fridge is a heat pump too" (scene 10 details).
- The running example stays at -3 °C outside and 7-27 °C inside; the scene-3 slider default is -3 °C.

**Liking** (separate score, never added to comprehension): collected after reading and before the items, while the
page is still visible: VisAWI-S (4 items, 7-point, "site" reworded to "page"), 3 extraneous-load items
reverse-scored as perceived clarity (Leppink, 0-10), and 1 feeling-of-learning item (5-point). Details and sources in
the [README](../README.md#6-measuring-liking).

History of this section: first version Q1-Q6 as open answers; revised on 2026-12-03 to the measurement protocol
(T1-T4, R1-R2, W, reserves); RB1 proposals (former 3.7) written the same day; frozen and moved to `items.md` at the
owner review.

---

## 4. Storyboard

Running example everywhere: **one house on a -3 °C day** (P4).

**Colour binding** (one entity, one hue, in prose words, figures and slider knobs; exemplar style). Hues are the
shared page-system tokens (`../shared/page-system.css`; text in `--cN-text`, marks in `--cN-mark`):

| Hue | Bound to (all of these, nothing else) | Where the hue appears |
|---|---|---|
| blue `--c1` | the outdoors, the outdoor coil, heat taken from outdoors | outdoor band and coil, blue heat arrows and squares, scene-3 slider knob, the word "outdoor coil" and "heat from outdoors" in prose |
| reddish purple `--c4` | work: the electricity and the compressor | compressor, "work in" arrow, the 1-J square, the word "compressor" and "work" |
| vermillion `--c2` | the house, the indoor coil, heat delivered into the house | house band and coil, vermillion heat arrows and outlines, scene-11 slider knob, the words "indoor coil" and "heat into the house" |
| bluish green `--c3` | the expansion valve | the valve on the loop and the ladder, the word "expansion valve" |
| ink | the refrigerant | the refrigerant line on loop and ladder |
| grey `--context` | everything unrelated or not yet discussed: the heater, ideal markers, ghost lines of failing versions, stations not yet reached | |

At most four hues are visible at once (scenes 5 and 10); each coloured mark also carries a text label. Every figure
that shows temperature uses a vertical temperature axis, warmer up (the page's one deliberate variation axis).

**Text-figure unit** (exemplar trait, teardowns section 3 items 7-8): the sentence before a figure names the
coloured parts and ends with a colon; for an interactive figure it says what to drag. After the figure, a paragraph
starting "Notice ..." says what to see. Static figures also carry a short finding annotation.

Scope line under the title (flagged simplifications): "How a heat pump heats a house: the idea, the loop, and why
the numbers change. Ideal numbers are labelled as ideal; refrigerant temperatures are illustrative; heating mode
only."

### Scene 1. One kilowatt-hour in, three to five out
- **New thing:** the puzzle (a heat pump beats a heater).
- **Prose gist:** An electric heater turns each kilowatt-hour of electricity into one kilowatt-hour of heat (P10:
  COP 1.0). A well-designed heat pump, with 10 °C outside and 20 °C inside, delivers three to five (P10). Lead-in:
  "Here are the two on one scale:". After the figure, M1 voiced fairly: the obvious reading is that the heat pump
  makes heat from electricity, just more cleverly, and adverts that call it "300 % efficient" sound like a trick
  (the framing circulates, C22). "Notice that energy cannot come from nothing, so the extra must come from
  somewhere."
- **Figure:** one horizontal COP axis 0-30, labelled "heat delivered per unit of electricity": grey dot "electric
  heater 1.0", vermillion band "heat pump 3 to 5". Annotation: "Three to five times the heat of a heater for the same
  electricity." The axis runs to 30 now so that scene 12 can reuse it unchanged.
- **Interaction:** none.
- **Connective to 2:** But energy cannot come from nothing, so the extra must come from somewhere.

### Scene 2. Heat flows downhill on its own
- **New thing:** direction of heat flow; going against it needs work.
- **Prose gist:** Temperature says which way heat flows; heat is the energy that flows. Heat flows by itself from
  warmer to colder, never the other way (P1). Making it go from the cold outdoors into the warmer house needs work,
  here the electricity that runs a compressor (P1, P2). A water pump is a fair picture for this one idea: water runs
  down by itself, lifting it costs work, and lifting it higher costs more; the analogy breaks at one place, which we
  come back to ("a heat pump does not shove heat up; it does something cleverer").
- **Figure:** temperature axis (vertical, °C, -10 to 30); two horizontal bands: "outdoors -3 °C" (blue, low) and
  "house 7 °C" (vermillion, higher). A grey arrow downward labelled "by itself"; an upward arrow with a purple "work"
  input labelled "only with work". Annotation: "Heat runs downhill in temperature. Moving it up costs work." Small
  inset table for the analogy (two columns: water pump / heat pump; rows: natural direction, costs work, bigger lift
  costs more, "breaks here: ?"; the inset may become prose if the render critique finds it a second idea, rubric C2).
- **Interaction:** none.
- **Connective to 3:** But is there anything to move? -3 °C feels like "no heat at all".

### Scene 3. Cold air still holds heat (interaction 1)
- **New thing:** the absolute temperature scale; -3 °C is warm compared with the coldest possible temperature.
- **Prose gist:** Two tempting ideas, voiced fairly and separately: "heat pumps don't work in the cold" is a common
  public claim (C22), and behind it sits the idea that freezing air has no heat in it, or is full of "cold" that comes
  in (M2, M2b). Cold is not a substance; it is less heat. On a scale that starts at the coldest possible temperature,
  about -273 °C, where a body has the least energy it can have (C19b), -3 °C is 270 K and the house at 7 °C is 280 K
  (P4). The outdoor air is nearly as "full" of heat as the house; the step between them is small. Heat pumps do take
  heat from outdoor air below freezing (C31). Lead-in: "Drag the blue outdoor temperature down to the coldest day you
  remember:".
- **Figure (input-output, one slider):** vertical kelvin ruler from 0 K to 300 K, full height, proportional
  (graphical integrity: 0 must be at the bottom). Grey mark at 0 K ("coldest possible temperature, about -273 °C");
  blue tick for the outdoors; vermillion tick at 280 K ("house, 7 °C", fixed). A bracket between the two ticks,
  labelled with the gap ("the step the heat pump has to climb: 10 K"); a faint blue bracket from 0 K to the outdoor
  tick ("still above the coldest possible temperature: 270 K").
  - Slider: "outdoor temperature", -30 to 5 °C, step 1, default -3 °C, blue knob. Output: the blue tick, both
    brackets and a sentence ("-3 °C is 270 K: 270 K above the coldest possible temperature, 10 K below the house"),
    with K = °C + 273.15 rounded to whole kelvin (C19; matches P4's 270 and 280).
  - What it should make the reader think: dragging from -3 to -30 °C barely moves the tick on this scale; what grows
    is the gap to the house.
  - Default and no-JS state: -3 °C (270 K) plus a static second blue mark at -20 °C (253 K, computed) labelled "a very
    cold day", so the point is visible without dragging.
- **Notice:** "Notice that even at -30 °C the air is 243 K above the coldest possible temperature. Cold air has less
  heat, not none; what a frost changes is the size of the step."
- **Connective to 4:** Therefore the heat pump does not need to make heat; it can take it. How much?

### Scene 4. The energy books: 1 joule in, 28 joules out
- **New thing:** the energy balance (delivered = moved + work) and the name COP.
- **Prose gist:** In the ideal limit, with -3 °C outside and 7 °C inside, 1 joule of work delivers 28 joules of
  heat: 27 joules moved from outdoors and the 1 joule of work itself, which also ends up as heat in the house (P4).
  A heater only has its 1 joule. The ratio "heat delivered per unit of work" is called the coefficient of
  performance, COP; here it is 28, and the work needed is W = Q / COP (P2). Nothing is created, so "more than 100 %"
  is not a trick (M1 made to fail).
- **Figure:** two aligned panels, same scale, same unit square (1 square = 1 J). Left, "electric heater": 1 purple
  square in, 1 square out (vermillion outline). Right, "heat pump (ideal limit)": 1 purple square from the socket,
  27 blue squares from outdoors, all 28 arriving in the house (vermillion outline around the group). Labels on the
  groups, not in a legend: "1 J of work", "27 J taken from outdoor air", "28 J into the house". A struck-through
  grey ghost panel "what M1 would need: 28 J of electricity", marked "not what happens". Annotation: "The extra heat
  is moved, not made."
- **Notice:** "Notice that the 28 J are not 28 J of electricity: the meter counts only the purple square."
- **Interaction:** none.
- **Connective to 5:** But heat only flows downhill; so how does the machine get 27 joules up from -3 °C to 7 °C?

### Scene 5. Open the box: one loop of refrigerant
- **New thing:** the architecture (closed refrigerant loop, four stations).
- **Prose gist:** Inside is a closed loop of a fluid, the refrigerant, that circulates between an *outdoor coil* and
  an *indoor coil* (P6). Two more parts sit on the loop: a *compressor* and an *expansion valve* (P6). Each name is set
  in its hue. The refrigerant picks heat up outside and drops it off inside, every lap. Lead-in: "Here is the loop,
  with the outdoor unit on the left and the house on the right:".
- **Figure (black-box zoom level 1):** a rounded loop; left half in a box labelled "outdoor unit", right half in a
  box labelled "inside the house". Four stations as small labelled shapes in their hues: outdoor coil blue,
  compressor purple, indoor coil vermillion, expansion valve bluish green. Direction arrows on the loop (ink).
  Level-0 thumbnail (house plus box with "electricity in, heat in from outdoors, heat out indoors") in the corner as
  locator.
- **Notice:** "Notice that nothing leaves the loop: the same refrigerant goes round and round; only its temperature
  and state change."
- **Connective to 6:** Therefore follow one lap. Start outside, where the heat has to get in.

### Scenes 6-9: key-frame panels on one temperature ladder, each opened by a failure
Constant frame for all four: **temperature ladder.** Vertical axis temperature (°C), horizontal axis the four
stations in loop order (outdoor coil, compressor, indoor coil, expansion valve, back to outdoor coil), each station
label in its hue. Two fixed bands: outdoor air -3 °C (blue) and house 7 °C (vermillion). The refrigerant is an ink
line stepping through the stations. Refrigerant temperatures are **illustrative** (about -10 °C in the outdoor coil,
about 40 °C after the compressor; C28), marked with an "illustrative" tag on the axis; the only claims are "below the
outdoor band" (P8) and "above the house band" (P7). Stations not yet reached are grey; the station of the scene is in
its hue. A locator mini-loop from scene 5 highlights the same station. Each panel has a one-line "what changed".

**Failure-first rhythm** (scenes 6, 7, 9): the panel first shows the loop *without* the station of the scene as a
grey ghost line with a crossed or reversed heat arrow and a short label ("no heat flows", "wrong way"); the prose
says why it fails (heat flows only downhill, P1); then the station's segment in its hue fixes it. On narrow screens
the ghost and the fix stack as two small panels instead of overlapping.

### Scene 6. Outdoors: colder than the cold air
- **New thing:** the evaporator (refrigerant colder than outside; evaporating soaks up heat).
- **Failure first:** a refrigerant entering the outdoor coil at -3 °C, the same as the air: ghost line on the blue
  band, crossed arrow "no heat flows: same temperature".
- **Prose gist:** To take heat from -3 °C air without pushing, the refrigerant arrives colder than the air, so heat
  flows into it downhill (P8 "colder than", P9; C24). A fan blows outdoor air across the outdoor coil and the liquid
  refrigerant boils into vapour; evaporating takes heat, the way water drying on your skin after a shower makes you
  feel cold (C26a). For M2b: nothing cold is handed to the air; heat leaves the air.
- **Figure:** ladder; outdoor-coil segment (blue station) of the refrigerant line below the -3 °C band; blue arrows
  from the band down into the line, labelled "heat flows in (downhill)". What changed: "liquid -> vapour, heat taken
  from the air".
- **Connective to 7:** But now the vapour is still colder than the house; it cannot give heat to a warmer room.

### Scene 7. The compressor lifts the temperature
- **New thing:** compression raises temperature; this is where the work enters.
- **Failure first:** the cold vapour sent straight to the indoor coil: ghost line below the house band, a reversed
  grey arrow "wrong way: heat would flow out of the house".
- **Prose gist:** The compressor squeezes the vapour to a higher pressure; squeezing does work on it, and that makes
  it hotter (P7; C33), now hotter than the house. You can feel the same in a pump: a few hard strokes into a nearly
  full ball warm the pump's end, and the warmth comes from squeezing the air, not from friction (C26b). This is the
  only place the electricity goes in.
- **Figure:** ladder; a steep rise in purple from the outdoor-coil level to above the house band, with a purple arrow
  "work in" at the compressor. Bracket "lift" on the rise. What changed: "same vapour, squeezed: now hotter than the
  house".
- **Connective to 8:** Therefore the hot vapour can now give heat to the house the easy way.

### Scene 8. Indoors: hotter than the warm room
- **New thing:** the condenser (heat flows out downhill; vapour condenses).
- **Prose gist:** In the indoor coil the hot vapour is warmer than the room air, so heat flows out of it into the
  house, downhill again (P7). Giving up its heat, the vapour turns back into liquid; condensing gives off heat, the
  reverse of evaporating (C26a). The heat released is everything picked up outdoors plus the work added by the
  compressor (P4).
- **Figure:** ladder; indoor-coil segment (vermillion station) above the house band; vermillion arrows from the line
  down into the house band labelled "heat flows out (downhill)"; small stacked label "blue + purple = vermillion"
  (moved + work = delivered). What changed: "vapour -> liquid, heat given to the house".
- **Connective to 9:** But the liquid is now warm; sent outdoors like this it could not take any heat in.

### Scene 9. The expansion valve makes it cold again
- **New thing:** sudden pressure drop -> part boils off -> the rest chills below outdoor temperature.
- **Failure first:** the warm liquid sent straight back to the outdoor coil: ghost line above the blue band, reversed
  grey arrow "wrong way: heat would flow out to the air".
- **Prose gist:** Lower the pressure on a liquid and it boils at a lower temperature (C23): in a mountain town about
  3,100 m up, water boils at about 90 °C (C32). In the expansion valve the pressure drops so abruptly that part of the
  liquid boils off at once, and boiling takes heat from the rest, which chills below the outdoor temperature (P8).
  The loop is closed and the lap starts again (P9).
- **Figure:** ladder; a steep drop in bluish green from the indoor-coil level to below the outdoor band at the
  valve; the line joins its starting point. What changed: "pressure drops, part flashes to vapour, mixture now colder
  than outside".
- **Details box:** technical names from P7-P8: saturated vapour, superheated vapour, saturated liquid, adiabatic
  flash evaporation.
- **Connective to 10:** Therefore heat has gone from the cold outdoors into the warm house, yet it never flowed
  uphill anywhere.

### Scene 10. The whole lap: heat never flows uphill
- **New thing:** the synthesis (the compressor lifts the refrigerant, not the heat), and the water-pump breaking point.
- **Prose gist:** Put the four panels together: heat flows downhill into the refrigerant outdoors and downhill out of
  it indoors. What climbs is the refrigerant's temperature, raised by the compressor and dropped by the expansion
  valve. That is where the water-pump picture breaks: a water pump pushes the water itself up; a heat pump carries
  heat in a fluid it makes colder and then hotter than its surroundings (C24).
- **Figure:** full ladder, all four stations in their hues, both heat arrows in their colours, the compressor rise
  and valve drop annotated, the three ghost failures removed. Headline: "Heat only ever flows downhill; the
  compressor lifts the carrier." The analogy table from scene 2 reappears small with its last row filled: "breaks
  here: the pump lifts the carrier, not the heat".
- **Notice** (replaces the former self-explanation prompt): "Notice the two blue arrows at the outdoor coil: they
  point down, from the -3 °C air into a refrigerant that is colder still. That is the whole trick."
- **Details box:** reversing valve: run the loop the other way and the indoor coil becomes the cold one; the same
  machine cools the house (P6; OpenStax 15.5). A fridge is a heat pump too: it moves heat from its cold inside to the
  warmer kitchen (C27).
- **Interaction:** none.
- **Connective to 11:** But the lift is not free, and it is not always the same size.

### Scene 11. A steeper step costs more work (interaction 2)
- **New thing:** COP depends on the two temperatures (it is not a fixed property).
- **Prose gist:** As the house warms, the step from outdoors to indoors grows, so each joule of heat delivered needs
  more work: with the house at 27 °C the ideal COP has fallen from 28 to 10, and each joule of work now moves only 9
  joules (P3, P5). A colder day steepens the step from the other end (static curve). Lead-in: "Drag the vermillion
  house temperature up and watch what one joule of work still buys:".
- **Figure (input-output figure, one slider, plus slider becomes axis):**
  - Input: one slider "house" (5 to 35 °C, step 1, default 7 °C, vermillion knob). Outdoors fixed at -3 °C (the
    running example), printed as a blue label.
  - Output 1: the pictogram from scene 4, recomputed: 1 purple square + (COP - 1) blue squares, rounded to whole
    squares with the exact value printed ("ideal COP 28.0: 1 J of work + 27.0 J moved = 28.0 J").
  - Output 2: curve of ideal COP (vertical, 0-30) against house temperature (horizontal, 5-35 °C) for -3 °C outdoors,
    grey line; current setting as a vermillion dot; the step size (house minus outdoors, in K) printed next to the
    dot. A second, static grey dashed curve for -15 °C outdoors labelled "a colder day, -15 °C" (computed, C30; for
    example 12.7 at a house of 7 °C). Tag "ideal limit (reversed Carnot)" on the curves.
  - Computation: COP = (T_house + 273.15) / (T_house - T_out); shown to 1 decimal (C16, C19).
  - Default state: 7 °C, COP 28.0: the scene-4 finding untouched. No-JS state: the default plus a second static
    pictogram at 27 °C (COP 10.0).
  - Goal: "Find the house temperature at which one joule of work moves only 9 joules from outdoors." At 27 °C the
    reacting line says "Three times the step, about a third of the COP." (P5: 10.)
  - What it should make the reader think: the cost depends on the step, so a warmer outdoors or a cooler house helps.
- **Notice:** "Notice that the machine has not changed between the two dots, only the temperatures: COP is not a
  number printed on the box." (M4; P2 "instantaneous".)
- **Connective to 12:** But these are ideal numbers. What does a real machine reach?

### Scene 12. Ideal and real
- **New thing:** real machines sit far below the ideal limit, and still well above a heater.
- **Prose gist:** At 10 °C outside and 20 °C inside the ideal limit is about 29 (computed with the formula, C17), yet
  a well-designed heat pump typically reaches 3 to 5, and a heater 1.0 (P10); measured values are always well below
  the ideal (C18). Two reasons, both from the loop the reader has just followed: the refrigerant must be colder than
  the outdoors and hotter than the house, so it is lifted further than the gap between them (C24; the illustrative
  ladder showed this); and friction and other losses eat part of the work (C25). For M5b: better engineering can
  narrow these losses but cannot pass the ideal; the limit comes from heat flowing only downhill, not from today's
  technology (C16, C18). Even on very cold days a standard air-source heat pump still reaches a COP of around 2 at
  -20 °C (C21).
- **Figure:** the scene-1 axis (COP 0-30) unchanged: grey dot "electric heater 1.0"; vermillion band "real heat pump,
  3 to 5"; hollow grey dot "ideal limit about 29". Annotation: "Far below the ideal, still three to five times a
  heater." A small marker "at -20 °C, about 2" set apart with a dashed rule because its conditions differ.
- **Notice** (replaces the former recall prompts): "Notice where most of the heat came from in every figure on this
  page: the blue squares, the outdoors."
- **Close:** a short reflective close without a recap (exemplar ending; teardowns section 4), then the closing
  blocks: scope and simplifications list; sources (claims ledger rendered as a sources section with input passages
  and URLs); attribution and licence line for the Wikipedia excerpt (CC BY-SA 4.0); font credit (Literata, SIL OFL,
  from the shared template footer).

---

## 5. Claims ledger

"Input" = [input.md](input.md). Numbers verbatim from the source. "Added" = not in the input. Every added claim was
checked against its source on 2026-12-03; each source has a `raw/` note in `raw/experiment-research/`. Status of the
owner's rule "added claims sourced before rendering, else flagged or dropped": all added factual claims sourced; one
instance dropped (C26c); none left flagged.

| # | Claim on the page | Source | Status |
|---|---|---|---|
| C1 | Heat flows by itself from higher to lower temperature, not the reverse; the reverse needs work | P1 | input |
| C2 | The work needed is usually much less than the heat gained | P1 | input |
| C3 | W = Q / COP; W is the work on the working fluid by the compressor; Q the heat released in the higher-temperature reservoir | P2 | input |
| C4 | COP is instantaneous, at the temperatures at one instant | P2 | input |
| C5 | COP of a heat pump is greater than one; more efficient than electric heating | P3 | input |
| C6 | As the higher-temperature side warms, COP decreases and more work is needed per unit heat | P3 | input |
| C7 | "270 K (-3 °C)", "280 K (7 °C)", "maximum theoretical coefficient of performance is 28", "1 joule of work delivers 28 joules", "27 joules of heat are moved", the 1 J "ultimately ends up as thermal energy in the interior" | P4 | input, verbatim numbers |
| C8 | "300 K (27 °C)", COP "falls progressively to 10", "9 joules", "10 joules of heat are added" | P5 | input, verbatim numbers |
| C9 | These numbers are for an ideal heat pump on the reversed Carnot cycle | P4 | input |
| C10 | Circulating refrigerant absorbs heat in one place, is compressed (temperature rises), releases heat in another | P6 | input |
| C11 | Parts on the loop: compressor, expansion valve, two heat exchangers (outdoor = evaporator, indoor = condenser in heating mode); reversing valve selects heating or cooling mode; in cooling mode roles are reversed | P6 | input. Source says "eight main components" but lists seven; the page gives no count (inconsistency recorded). OpenStax 15.5 names the same four basic components |
| C12 | Vapour is compressed to higher pressure and higher temperature; the hot vapour is condensed; in heating mode its heat heats the building | P7 | input |
| C13 | Liquid passes an expansion valve, abrupt pressure reduction, part of the liquid flash-evaporates, the mixture becomes colder than the space being cooled | P8 | input. Source wording is cooling mode ("enclosed space to be refrigerated"); the page applies it to the outdoors in heating mode, consistent with P6's role swap and with OpenStax 15.5 (heating mode: fluid cooled through the valve before the outdoor coil) |
| C14 | A fan moves air across the coil; the air evaporates the liquid part of the refrigerant and is cooled; the vapour returns to the compressor | P9 | input |
| C15 | Electric resistance heater COP 1.0; well-designed heat pump typically COP 3 to 5 at 10 °C outside, 20 °C inside | P10 | input, verbatim numbers. Contradiction recorded: OpenStax College Physics 2e 15.5 gives "about 2 to 4" for real heat pumps without conditions; the page uses the input's figure |
| C16 | Ideal COP = T_hot / (T_hot - T_cold), temperatures in kelvin | Wikipedia, "Coefficient of performance", "Theoretical performance limits", https://en.wikipedia.org/wiki/Coefficient_of_performance ([note](../../../raw/experiment-research/wikipedia-en-coefficient-of-performance.md)) | added, sourced; reproduces C7 and C8 exactly |
| C17 | Ideal COP at 10 °C / 20 °C is about 29 (293.15 / 10 = 29.3) | computed from C16, C19 | added, computed |
| C18 | Measured values for real systems are always significantly below the theoretical maxima | same Wikipedia article ("Measured values for actual systems will always be significantly less than these theoretical maxima") | added, sourced |
| C19 | Kelvin starts at absolute zero; °C + 273.15 = K; one kelvin is the same step as one degree Celsius | Wikipedia, "Kelvin", https://en.wikipedia.org/wiki/Kelvin ([note](../../../raw/experiment-research/wikipedia-en-kelvin.md)) | added, sourced |
| C19b | Absolute zero is the coldest possible temperature, -273.15 °C (page: about -273 °C), where a body has the least energy it can have (not "no energy at all") | Wikipedia, "Absolute zero", https://en.wikipedia.org/wiki/Absolute_zero ([note](../../../raw/experiment-research/wikipedia-en-absolute-zero.md)) | added, sourced; replaces the earlier wording "no thermal energy at all", which the source contradicts (zero-point motion) |
| C20 | Kelvin values the scene-3 slider shows (for example -20 °C is about 253 K, -30 °C about 243 K) | computed from C19 | added, computed |
| C21 | A standard air-source heat pump still operates with a COP of around 2 at temperatures as low as -20 °C | Carbon Brief, "Factcheck: 18 misleading myths about heat pumps", Jan Rosenow, 21 March 2023, updated 28 August 2025, https://interactive.carbonbrief.org/factcheck/heatpumps/index.html ([note](../../../raw/experiment-research/carbon-brief-2023-heat-pump-myths-factcheck.md); the article attributes the field data to Gibb et al.) | added, sourced (secondary); shown set apart because conditions differ from P10 |
| C22 | "Heat pumps don't work when it's cold" is a common public claim; heat pumps are described in public as "200 %, 300 % or even more efficient" | same Carbon Brief URL and note | added, sourced; used to voice M1 (scene 1) and M2 (scene 3) |
| C23 | A liquid's boiling point falls when the pressure on it falls (boiling point = temperature at which its vapour pressure equals the surrounding pressure) | OpenStax, Chemistry 2e, 10.3 "Phase Transitions", https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions ([note](../../../raw/experiment-research/openstax-chemistry-2e-10-3-phase-transitions.md)); secondary: the keyed answer of TCE item 15, pressure cooker ([note](../../../raw/experiment-research/yeo-zadnik-2001-thermal-concept-evaluation.md)) | added, sourced; moved from a flagged details box into scene 9's main line |
| C24 | The refrigerant must be colder than the outdoors and hotter than the house, so its temperature lift is larger than the gap between them; this limits real COP | OpenStax, College Physics 2e, 15.5 (Example 15.5 and Figure 15.29), https://openstax.org/books/college-physics-2e/pages/15-5-applications-of-thermodynamics-heat-pumps-and-refrigerators ([note](../../../raw/experiment-research/openstax-college-physics-2e-15-5-heat-pumps-and-refrigerators.md)) | added, sourced (was "assumption, flagged") |
| C25 | Friction and other irreversible processes lower a real heat pump's COP | same OpenStax 15.5 | added, sourced; wording changed from "friction and imperfect parts" to the source's |
| C26a | Water evaporating from the skin takes heat from it (you feel cold after a shower); condensing gives heat off | OpenStax Chemistry 2e 10.3 (as C23) | added, sourced (instance; was "everyday experience") |
| C26b | Pumping hard into a nearly full ball warms the pump's end, and the warming comes from compressing the air, not from friction | University of Maryland Physics lecture demonstration I5-21 "Heating air by compression", https://lecdem.physics.umd.edu/i/i5/2395-i5-21.html ([note](../../../raw/experiment-research/umd-lecdem-i5-21-heating-air-by-compression.md)) | added, sourced (instance); the former caveat "partly friction" is removed because the source contradicts it |
| C26c | An aerosol can chills while spraying "for the same kind of reason" as the expansion valve | Physics Van (University of Illinois), "Cooling Sprays", https://van.physics.illinois.edu/ask/listing/18761 ([note](../../../raw/experiment-research/illinois-physics-van-cooling-sprays.md)): cooling "mostly" from gas expansion, evaporation only "another possible explanation"; other explainers say evaporation | **dropped**: the mechanism is disputed, so the instance could teach the wrong cause; replaced by C32 |
| C27 | A fridge is a heat pump too: it moves heat from its cold inside to the warmer room | OpenStax College Physics 2e 15.5 (as C24) | added, sourced (details box, scene 10; was "assumption") |
| C28 | Refrigerant temperatures of about -10 °C (outdoor coil) and about 40 °C (after compressor) | invented | illustrative numbers (owner decision 3), tagged "illustrative" in the figure |
| C29 | Reader persona, wrong-model voices, water-pump analogy, ghost lines of failing loops | invented | explanatory devices |
| C30 | Ideal COP for -15 °C outdoors as a function of house temperature (for example 280.15 / 22 = 12.7 at 7 °C) | computed from C16, C19 | added, computed; static curve in scene 11 |
| C31 | Heat pumps take heat from outdoor air even below freezing | OpenStax College Physics 2e 15.5 (as C24) | added, sourced (scene 3) |
| C32 | In Leadville, Colorado (about 3,100 m, typical air pressure 68 kPa) water boils at about 90 °C | OpenStax Chemistry 2e 10.3, Example 10.6 (as C23) | added, sourced; the page says "a mountain town about 3,100 m up" |
| C33 | Compressing a gas does work on it and raises its temperature | OpenStax, University Physics Volume 2, 3.6 "Adiabatic Processes for an Ideal Gas", https://openstax.org/books/university-physics-volume-2/pages/3-6-adiabatic-processes-for-an-ideal-gas ([note](../../../raw/experiment-research/openstax-university-physics-2-3-6-adiabatic-processes.md)) | added, sourced (scene 7, with C12) |

**Note on the OpenStax sources (C23-C27, C31-C33).** The OpenStax pages state a CC BY-NC-SA licence and that the books
may not be ingested into large language models or generative AI offerings without OpenStax's permission. They are
cited here as references for standard physics only; the `raw/` notes hold facts and citations, no quotes, and no
OpenStax text may be put into the generator's context. If the owner prefers sources without that condition, the same
claims can be re-sourced (open item, section 8).

---

## 6. Medium and tooling

- **Format:** one self-contained HTML file, no network requests, no libraries. Inline SVG for all figures, vanilla
  JS for the two sliders (about 120 lines expected). No KaTeX: W = Q / COP and the ideal formula (details box) set
  as HTML with `<var>` and `<sub>`.
- **Page system:** the shared experiment page system, `../shared/page-system.css` and `../shared/fonts.css`, inlined
  with `../shared/inline.py`, starting from `../shared/template.html` (see `../shared/README.md`). Font: **Literata,
  embedded** (owner answer G3; SIL OFL, credited in the template footer). Tokens unchanged from the shared file.
  Bound hues as in the section 4 table: `--c1` blue, `--c4` reddish purple, `--c2` vermillion, `--c3` bluish green;
  grey `--context` for bands of failing versions, the heater and ideal markers; `--scaffold` for gridlines and slider
  tracks. Width classes: scenes 2, 3 narrow; 4 wide (two panels); 5 column; 6-10 wide (ladder plus locator); 11 wide;
  1 and 12 column.
- **Register and variation axis:** calm technical register; the one deliberate variation is that every temperature
  is vertical, warmer up, in every figure (bands, ruler, ladder; the scene-11 curve's vertical axis is COP, so its
  temperature is horizontal, an exception stated in its caption).
- **Banned defaults:** no hero gradient, no card grid, no drop shadows, no emoji, no animated counters, no flowing
  dashes on the refrigerant line, no cream-and-terracotta palette, no Inter.
- **Reader prompts:** ~~no prediction, quiz, self-explanation, recall or "check yourself" element anywhere, including
  disclosures that ask a question (owner answer G11). Disclosures are used only for details and figure descriptions.~~
  Now (owner decision 2026-12-03): **no prediction prompt, no quiz, no recall or faded prompt, no "check yourself"**.
  Exactly two self-explanation prompts are allowed and kept: scene 10 and scene 11, fill-in-the-reason, answer in a
  closed "Compare" disclosure. Other disclosures are used only for details and figure descriptions.
- **Motion:** none required. Panel states are static. If any transition is added in rendering, it is under
  `prefers-reduced-motion: no-preference` only.
- **Accessibility:**
  - Every figure is a `<figure>` with SVG `role="img"`, short `aria-label` (alt), a visible long description in the
    fixed order (type and gist, frame, facts, pattern) in a `<details>` below, and the claim in the caption, kept
    separate ([layered figure description](../../../wiki/patterns/layered-figure-description.md)). Draft short alts:
    S1 "Number line: heater 1, heat pump 3 to 5"; S3 "Kelvin ruler: outdoors 270 K, house 280 K, 10 K apart";
    S4 "Squares: heater 1 in, 1 out; heat pump 1 work plus 27 moved, 28 delivered"; S6-S9 "Temperature ladder,
    station N highlighted, failing version shown in grey: ..."; S11 "Ideal COP curve against house temperature,
    current point marked".
  - Data tables for scenes 4, 11 (current values) and 12.
  - Both sliders: native `<input type="range">` with a visible `<label>` in the part's hue, `aria-valuetext`
    ("minus 3 degrees Celsius, 270 kelvin"; "7 degrees Celsius, ideal COP 28.0"), arrow-key steps of 1 °C; outputs
    in an `aria-live="polite"` sentence. Knob hit area at least 40 px. The knob colour is never the only cue: the
    label names the part.
  - Colour never the only cue: every coloured mark carries a text label; ghost lines are also labelled ("no heat
    flows", "wrong way").
  - Contrast: text 4.5:1 (`--cN-text` tokens), marks 3:1 against the ground.
  - Reflow at 320 px: ladder labels switch to a stacked narrow layout instead of shrinking below 12 px; failure and
    fix panels stack.

---

## 7. Self-check against the quality rubric (plan stage)

| ID | Criterion | Verdict | Note |
|---|---|---|---|
| A1 (G) | Finding worth showing | pass | one sentence with verbs; more than the topic |
| A2 | Named reader | pass | persona invented; kept by default (G1) |
| A3 | Form matches need | pass | understanding only; how-to kept out |
| A4 | Novelty | doubt | the temperature ladder is common in textbooks in other forms; novelty is the combination for lay readers (unverified) |
| B1 | Motivating opening | pass | the puzzle as a figure, no promise of importance and no prediction (G11) |
| B2 | Micro-motivation | pass | each connective states why the next scene is needed; in 6, 7, 9 the failure is shown |
| B3 | Causal spine | pass | but/therefore connectives written for every transition |
| B4 | Concrete before abstract | pass | pictogram before COP name; instances before stations; formula only after numbers |
| B5 | One new thing per step | doubt | scene 4 introduces the energy balance and the name COP together; scene 9 has pressure drop plus flash; consider splitting if the simulated reader stumbles |
| B6 | Misconception confronted | pass | M1 (1, 4), M2 and M2b (3, 6), M3 (2, 10), M4 (11), M5 and M5b (12), M6 (2, 11) |
| B7 | Focused | doubt | 12 scenes for 10-15 minutes (F2 default kept); scenes 6-9 can render as one wide four-panel figure to compress |
| B8 | Rediscoverable | pass | "to take heat from cold air, be colder than it" is a move the reader can make; the failure-first panels show why |
| C1 | Core ideas have figures | pass | every scene has a figure |
| C2 | One idea per figure | pass | removal test plausible for each; recheck scene 2 inset table (could be prose); scene 3 slider shows the ruler only, not COP |
| C3 | Form fits relation | pass | magnitude -> ruler; counts -> pictogram; process -> key frames; trend -> curve; comparison -> dot strip |
| C4 | Emphasis on the point | pass | the station of the scene in its hue; failing versions and context grey |
| C5 | Words at the parts | pass | direct labels; findings in "Notice" sentences and short annotations |
| C6 (G) | Graphical integrity | doubt | ruler must be proportional from 0 K (specified); ladder uses illustrative temperatures, tagged; real-COP band vs ideal dot on one linear axis is honest but makes 3-5 look small (intended) |
| C7 | Diagram stands alone | pass | typed titles, labelled arrows, one abstraction level per figure |
| C8 | Consistent colour vocabulary | pass | four bound hues, fixed roles, same in prose, figure and knob |
| D1 | No seductive details | pass | instances carry the mechanism; no decoration |
| D2 | Jargon handled | pass | technical terms only in details boxes |
| D3 | Bounded analogy | pass | relation table plus stated breaking point, resolved in scene 10 |
| D4 | Realistic examples | doubt | the running example has a house at 7 °C (source's choice, F1 default); framed as "a cold house warming up" |
| D5 | Personal voice | pass (to check in render) | |
| D6 | Concise | doubt | see B7 |
| E1 | Interaction buys thinking | pass | scene 3 own case (coldest remembered day), scene 11 goal (find 9 J); both defaults and no-JS states carry the point |
| E2 | Explanation, not just output | pass | sliders show the gap and the energy split, not just a number |
| E3 | Motion only for change | pass | no motion |
| E4 | Generative activity | ~~fail by design~~ addressed 2026-12-03 (re-score pending) | ~~no prompts (owner answer G11); this page is the no-prompt variant the experiment compares, so the rubric's default is overridden on purpose~~ two self-explanation prompts (scenes 10, 11) kept by owner decision 2026-12-03; they are generative, not predictive; no prediction prompt remains by design (G11). See critique.md section 5 |
| F1 (G) | Claims traceable | pass | ledger C1-C33; every added claim sourced with a `raw/` note; one instance dropped; number match checked automatically in step 6 |
| F2 | Simplifications flagged | pass | scope line, "ideal", "illustrative" tags |
| F3 | Limits stated | pass | heating mode only; ideal vs real; refrigerant temperatures illustrative |
| G1-G5 | Craft and accessibility | not yet checkable | specified in section 6; checked after render |
| H1-H3 | Outcome | not yet checkable | items frozen in `items.md` (2026-12-03); liking measured separately |

### Questions for the owner's review (all answered or defaulted, 2026-12-03)

- **R1 Research on learning success.** Answered (G8): RB1-RB3 as planned. RB1 done; results in section 1.5 and in
  `items.md`.
- **R2 Reader.** Default (G1): one persona per text; Jonas kept.
- **R3 Running example.** Default (F1): the source's numbers (-3 °C outside, house 7 -> 27 °C).
- **R4 Length.** Default (F2): 12 scenes.
- **R5 Font.** Answered (G3): one freely licensed text font embedded; Literata from the shared page system.
- **R6 Added claims.** Answered ("Zusatzbehauptungen vor dem Rendern belegen"): sourced; see section 5.
- **R7 Analogy.** Default (F4): water pump kept with its breaking point.
- **F5 Item T3.** Default: kept; the no-text data decide (if the crowd round runs; otherwise the pilot ceiling rule).

---

## 8. Owner review (2026-12-03): changes and reasons

Each change is a training case for the automatic plan critic (README section 1, purpose 3; category as in README
section 8). Source of the answers: [review sheet](../review-sheet.md#entscheidungen-des-owners-2026-12-03) and the
summary in [owner decisions](../../../wiki/syntheses/owner-decisions.md#first-experiment-plan-review-2026-12-03).

| # | Change | Owner answer | Category | Reason |
|---|---|---|---|---|
| 1 | Prediction prompt (former interaction 1) removed; scene 1 states the puzzle with the COP axis | G11 | pattern choice | the page has no prediction prompt, like legislation (was: "one of the two no-prompt pages"; since 2026-12-03 it still carries self-explanation prompts) |
| 2 | Self-explanation prompt (scene 10), faded prompt (scene 11) and recall prompts (scene 12) removed; replaced by "Notice ..." sentences. **Partly reversed 2026-12-03 (owner):** two new self-explanation prompts in scenes 10 and 11 (not the original wording; fill-in-the-reason form) were kept to fix E4; faded and recall prompts stay removed | G11 (interpretation), then owner decision 2026-12-03 | pattern choice | was: the measured exemplars have no prompts of any kind (teardowns 3.10); keeping them would mix the two variants. Now: the page is the self-explanation variant, so the prediction comparison is prediction vs self-explanation vs none, still confounded with text. To undo the reversal: delete the two `.self-explain` blocks in `page.html`. Consequence for items (written when the prompts were absent): T1, T2, T4 are now prompt-near, and reserve Q2 repeats the scene-10 prompt again (see items.md note) |
| 3 | Scenes 6, 7, 9 open with the failing loop (grey ghost line) before the station that fixes it; flaw-and-fix moved from rejected to chosen in a physics-only form | G11 | pattern choice | exemplar trait "sequence driven by failure"; the failures follow from P1, so no history is invented (the reason for the former rejection) |
| 4 | One slider per figure: new outdoor-temperature slider on the kelvin ruler (scene 3); scene 11 reduced from two sliders to one (house), with a static computed curve for -15 °C | G11; decision 2 (at most two interactive elements) | pattern choice | exemplar style; the freed interactive slot goes to M2/M2b, the best-documented misconception family |
| 5 | Colour binding extended to parts and controls; the expansion valve gets `--c3`; stations and failing versions grey until discussed | G11 | pattern choice | exemplar trait: same hue for a part in prose, figure and control, unrelated parts grey |
| 6 | Added claims C23-C27 sourced, C31-C33 added with sources, every source given a `raw/` note | "Zusatzbehauptungen vor dem Rendern belegen" | factual error (prevention) | owner rule; plan stage had four unsourced added claims |
| 7 | Aerosol-can instance dropped (C26c); replaced by the mountain-town boiling point (C32) | same | factual error | the sources dispute the can's mechanism, so the instance could teach the wrong cause |
| 8 | "Some of the pump's warmth is friction" caveat removed (C26b) | same | factual error | the sourced demonstration attributes the warming to compression |
| 9 | "A scale that starts where there is no thermal energy at all" corrected to "the coldest possible temperature, where a body has the least energy it can have" (C19b); T4 option a reworded to match | same | factual error | Wikipedia "Absolute zero": internal energy at a minimum, zero-point motion remains |
| 10 | Font: IBM Plex / system fallback replaced by the shared page system with Literata embedded | G3 | other | owner answer; shared system already built for all four pages |
| 11 | M2b voiced in scene 3 ("cold is not a substance") and scene 6; M5b answered in scene 12 ("the limit is not today's technology") | G8 (RB1 results) | wrong finding (misconception list) | RB1 found both documented; the plan had neither on the page |
| 12 | Items frozen with the RB1 distractor changes and moved to `items.md` (T2 C public form, T2 to -5 °C, reserve Q6 to M5b with new numbers, W codes extended, pilot free-text tier and crowd confidence rating) | G8, G10 (default "passt") | other | RB1 and RB3 proposals; the item rule "numbers differ from the page's" |
| 13 | "Flow temperature" removed from the details boxes | none (freeze consequence) | other | it would have taught item T1's answer directly |
| 14 | Defaults kept, no change: persona (G1), baseline in page layout (G5), add-on not run (G6), running example (F1), 12 scenes (F2), analogy (F4), T3 kept (F5) | defaults | - | unanswered questions count as pre-filled |
| 15 | Measurement scope: pilot with 5 readers from the owner's circle plus simulated readers; crowd round and its no-text group decided after the pilot | G4/G7, G9 | other | the items' no-text checks depend on the crowd round; until then the pilot ceiling rule applies (`items.md`) |

Open item for the owner (does not block rendering): the OpenStax licence condition on generative AI (section 5 note).
