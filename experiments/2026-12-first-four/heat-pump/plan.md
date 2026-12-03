Status: awaiting owner review - not rendered. Section 3 (comprehension check) revised on 2026-12-03 to the
measurement protocol in [../README.md](../README.md); the revision note is at the top of section 3.

# Plan: Heat pump (mechanism)

Input: [input.md](input.md) (English Wikipedia, "Heat pump", revision 1386235921, excerpt, CC BY-SA 4.0).
Pipeline: steps 1-4 of the [text-to-explanation pipeline](../../../wiki/processes/text-to-explanation-pipeline.md)
(DRAFT). Owner decisions applied: [owner decisions](../../../wiki/syntheses/owner-decisions.md) 1-4 (single-file
HTML, static first, at most two interactive elements; devices free, new facts sourced or flagged "added";
this plan reviewed before rendering; comprehension and liking measured separately). Output language: English.
Date: 2026-12-03.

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
each half) and is the piece this plan makes explicit.

### 1.3 Named reader

**Reader: Jonas, 45, owns a 1970s house with an old gas boiler and is weighing a heat pump.** (assumption: invented
persona.)
- Prior knowledge: school physics long ago; knows that a fridge is cold inside and warm at the back, that a bike
  pump gets warm, that sweat cools; uses °C, has never used kelvin; has heard "300 % efficient" and "heat pumps
  don't work in the cold" and half-distrusts both.
- Does not know: COP, reservoir, saturated/superheated vapour, flash evaporation, why compression heats.
- Start level: everyday intuition. Target level: can explain where the extra heat comes from, trace one loop of the
  refrigerant and say at each coil which way heat flows and why, and predict how COP changes with outside and
  delivery temperature.
- Purpose: understand, so he can judge claims he meets in adverts and arguments. Not a buying guide.
- Time: 10-15 minutes, desktop or phone, self-paced.

### 1.4 Unpacked implicit terms and skipped steps

| Term or gap | What the expert text leaves implicit | How the page handles it |
|---|---|---|
| heat vs temperature | P1 uses both; the reader conflates them | one sentence at scene 2: temperature says which way heat flows; heat is the energy that flows |
| work | P2: "work performed on the working fluid by the compressor"; for Jonas this is the electricity bill | gloss once: "work (here: the electricity that runs the compressor)" |
| reservoir | P2 | avoided in prose; "the outdoors", "the house" |
| COP | P2-P3 | named only after scene 4 has shown "1 in, 28 out" (instances before the rule) |
| "instantaneous" COP | P2: COP depends on the temperatures at one instant | made the point of scene 11 (COP is not a label number) |
| kelvin | P4 gives K with °C in brackets; never says why K matters | scene 3: a ruler from absolute zero; -3 °C = 270 K (P4) |
| cold air still holds energy | not stated anywhere; the text assumes it | scene 3 (misconception M2) |
| **the hidden link** | P7 says compression makes the refrigerant hot; P8 says the expansion makes it "colder than the space"; nowhere does it say that this is why heat can flow *in* outdoors and *out* indoors without ever flowing uphill | scenes 6-10, temperature ladder |
| evaporating absorbs heat, condensing releases it | P9 "warm air evaporates the liquid part ... the circulating air is cooled" | scene 6 with an everyday instance (sweat; added) |
| boiling point depends on pressure | needed to see why a pressure drop makes the liquid flash and chill (P8) | scene 9 kept at the level "sudden pressure drop -> part boils -> rest chills" plus an aerosol-can instance (added); the pressure-boiling-point link goes into a details box flagged "added (assumption)" |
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
the `raw/` notes are linked there. Rows M2b, M5b and M6 were added by RB1 because the search found them documented;
they are candidates for distractors, not new scenes.

| ID | Wrong model (as Jonas would say it) | RB1 status | Evidence (RB1, 2026-12-03) | Where it fails | Scene |
|---|---|---|---|---|---|
| M1 | "A heat pump makes heat from electricity, just more cleverly; more than 100 % efficient sounds like a trick." | **plausible only** for lay adults | The "200%, 300% or even more efficient" framing is documented in public debate (Carbon Brief factcheck, https://interactive.carbonbrief.org/factcheck/heatpumps/index.html; the article itself also says a heat pump "uses one unit of electricity to make three of heat"). No study of what lay adults think the extra heat is. Adjacent student evidence: students do not use the second law to judge whether a cyclic device is possible (Cochran and Heron 2006, abstract, https://doi.org/10.1119/1.2198889; Smith et al. 2015, https://arxiv.org/abs/1508.04104: 11 of 64 upper-division students saw that a better-than-Carnot engine violates the laws). Bucher's "about two thirds failed" is his summary of Cochran and Heron, not checked (unverified) | to make 28 J from electricity you would need 28 J of electricity; the meter shows 1 J (P4) | 1, 4 |
| M2 | "When it is freezing outside there is no heat out there to take." | **documented** as a public outcome claim; mechanism form **plausible only** | The claim "heat pumps don't work when it's cold", and questions about performance below freezing, are documented in UK media (Carbon Brief, same URL); the factcheck states it as an outcome, never as "no heat in cold air". Student evidence on the mechanism (Thermal Concept Evaluation, Yeo and Zadnik 2001, https://doi.org/10.1119/1.1424603, items read via Kácovský 2015, https://doi.org/10.33225/jbse/15.14.194): the strong form "ice does not contain any heat" was chosen by 5.9 % of 492 Czech students before instruction; only 53.0 % chose the existence of a lowest temperature (item 19) | -3 °C is 270 K (P4), far above absolute zero; the input's own example extracts 27 J from air at -3 °C (P4) | 3, 12 |
| M2b | "Freezing air is full of cold, not heat; cold comes in." (cold as a substance) | **documented** for school students | TCE options chosen before instruction (Czech, N = 492): "the cold has been transferred" 50.6 %, "contains more cold" 17.9 %, "ice contains more cold than wood" 12.2 % (Kácovský 2015); "metals hold cold" in interviews with students, with adults also holding intuitive ideas (Lewis and Linn 1994, abstract, https://doi.org/10.1002/tea.3660310607). Prevalence varies with language (Kácovský's interpretation); for German *Kälte* (assumption) | same as M2: cold is less heat, and heat flows in downhill at the outdoor coil | 3, 6 |
| M3 | "The machine pushes heat uphill directly from cold air into the warm room, like a water pump." | **plausible only** | No study of this belief found. Bucher (https://arxiv.org/abs/physics/0611222) argues that the textbook pipeline diagram shows energy bookkeeping and is silent on the second-law constraint; a search found no test of that argument (one citing work in OpenAlex) | at each coil heat flows downhill; the compressor lifts the refrigerant's temperature, not heat by force | 2 (analogy with stated breaking point), 6-10 |
| M4 | "COP is a fixed number of the machine, like horsepower." | **not found** | No study found. The factcheck confirms the refutation (COP "declines as outside temperature falls") but reports no one believing the opposite | P2 "instantaneous ... at the temperatures prevailing"; P3/P5 COP falls from 28 to 10 as the house warms | 11 |
| M5 | "The ideal number is what you get" (or its mirror: "if real machines only reach 3-5, the theory is wrong") | **not found** in either form | Neither form found. A related form is documented (M5b) | ideal at 10/20 °C is about 29 (computed, formula sourced in ledger); P10 reports 3 to 5 | 12 |
| M5b | "The ideal limit is a matter of technology; better machines will get there or beyond." | **documented** for introductory physics students | Brundage, Meltzer and Singh 2024 (https://arxiv.org/abs/2408.00944): 46-67 % correct on "no heat engine can be more efficient than a reversible engine"; answers such as "the tech does not exist yet", "It can always be more efficient". Kean et al. 2008 (https://peer.asee.org/4479.pdf) report engineering seniors believing 100 % engine efficiency is reachable if losses are removed; their cited source does not show it (unverified). Heat engines, not heat pumps | the ideal limit follows from heat flowing only downhill (P1, P4); no machine between the same temperatures beats it (ledger C16, C18) | 12 |
| M6 | "Hotter output means more heat for the same electricity." (heat and temperature conflated) | **documented** for students in the general form; lay-adult relative found | Heat-temperature equivalence ("a body at a higher temperature always contains more energy") is the first of five themes in the thermal-misconception literature (Kean et al. 2008; also TCE, HECI). Lay adults: the thermostat "valve theory", estimated for 25-50 % of Americans (Kempton 1986, abstract, https://doi.org/10.1207/s15516709cog1001_3); the link to flow temperature is (assumption) | a bigger temperature step costs more work per unit heat (P3, P5) | 11 |

RB1 found no concept inventory with lay-adult items or with a heat-pump or COP item; the student instruments (TCE,
HECI, STPFaSL, TCI) were checked as far as their texts or abstracts were available. All "documented" entries above are for students or for public claims, so their
transfer to Jonas remains (assumption); the human no-text group and the open answer W (section 3.3) are the first
test of it for this reader. Distractor consequences are proposed in section 3.7.

### 1.6 Extracted model

Simulatable for the ideal limit; not simulatable for real machines.

```
energy books (P4, P5):     Q_house = W + Q_outdoors          (1 J + 27 J = 28 J; 1 J + 9 J = 10 J)
definition (P2):           W = Q_house / COP
ideal limit (added, URL):  COP_ideal = T_house / (T_house - T_outdoors),  T in kelvin
                           check against P4: 280 / (280 - 270) = 28   (matches)
                           check against P5: 300 / (300 - 270) = 10   (matches)
real machines:             no model in the input; one data point: COP 3 to 5 at 10 °C / 20 °C (P10)
refrigerant cycle:         qualitative state sequence only (P7-P9); refrigerant temperatures are NOT in the input
```

The input states the ideal numbers but not the formula; the formula is taken from Wikipedia, "Coefficient of
performance", section "Theoretical performance limits" (https://en.wikipedia.org/wiki/Coefficient_of_performance),
and reproduces both input examples, so it is an added claim with a source and a consistency check. The interactive
figure computes only this ideal formula; it never models a real machine.

Cause -> effect chain (heating mode): expansion valve drops pressure -> part of the liquid boils, the mixture
falls below the outdoor temperature -> outdoor air warms it, the rest boils (heat in) -> compressor squeezes the
vapour, temperature rises above the house -> house air cools it, vapour condenses (heat out) -> liquid back to
the valve. Bigger outdoor-to-house gap -> more lift per cycle -> more work per unit heat -> lower COP.

### 1.7 Opportunity scan

| Opportunity | Kind | Use |
|---|---|---|
| heater 1 -> 1 vs heat pump 1 (+27) -> 28 | comparison, counts | unit pictogram, two aligned panels (scene 4) |
| -3 °C vs absolute zero | magnitude on a scale | kelvin ruler (scene 3) |
| closed refrigerant loop with four stations | mechanism / process | black-box zoom, then key-frame panels on one temperature ladder (scenes 5-10) |
| COP falls 28 -> 10 as the house warms | trend over a variable | input-output figure, then the curve (scene 11) |
| ideal 29 vs real 3-5 vs heater 1 at 10/20 °C | comparison of quantities | dot strip on one COP axis (scene 12) |
| "how much heat for 1 kWh?" | surprising number | prediction at the opening (scene 1) |

---

## 2. Strategy

Lead strategy per the selection guide row "Mechanism" in the [pattern catalogue](../../../wiki/patterns/README.md):
black-box zoom (fixed architecture, no problem history in the text), a minimal running example, a folk model made
to fail, key-frame panels on one expert-style representation, and one input-output figure.

### 2.1 Chosen patterns

| Pattern | Why here (one line) |
|---|---|
| [Predict, then reveal](../../../wiki/patterns/predict-then-reveal.md) | The 3-to-5 (P10) is the surprising number; committing to a guess makes M1 visible to the reader himself (interaction 1). |
| [Concrete hook](../../../wiki/patterns/concrete-hook.md) | Opens on the prediction about one kilowatt-hour, not on a promise that heat pumps matter. |
| [Wrong model made to fail](../../../wiki/patterns/wrong-model-made-to-fail.md) | M1 and M2 are tempting and named in the public debate; each gets a fair statement and a failure case from the input's own numbers. |
| [Minimal running example](../../../wiki/patterns/minimal-running-example.md) | One house, -3 °C outside, starting at 7 °C inside (P4) and warming to 27 °C (P5), carried through every scene; the 10/20 °C case enters once, late, as the realistic second example. |
| [Bounded analogy](../../../wiki/patterns/bounded-analogy.md) | Water pump lifting water (the word "pump" invites it anyway); used for one relation (moving against the natural direction costs work, more for a bigger lift) with its breaking point stated in scene 2 and resolved in scene 10 (M3). |
| [Instances before the rule](../../../wiki/patterns/instances-before-the-rule.md) | Sweat, bike pump and aerosol can as felt instances of evaporation cooling, compression heating, sudden expansion chilling before each station is named. |
| [Black-box zoom](../../../wiki/patterns/black-box-zoom.md) | The input describes a fixed architecture; show outdoor unit, indoor unit and one closed loop as a box first, then open the four stations with a locator. |
| [Find the representation](../../../wiki/patterns/find-the-representation.md) | The temperature ladder (temperature vertical, station horizontal) makes the hidden link visible: heat flows downhill at both coils. It is a stripped-down cousin of the cycle diagrams engineers use (pressure-enthalpy, temperature-entropy; (assumption) that this simplification keeps the point). |
| [Key-frame panels](../../../wiki/patterns/key-frame-panels.md) | The cycle is four discrete state changes; four panels on a constant ladder, the changed station in accent, a "what changed" line each. No animation needed. |
| [One new thing per step](../../../wiki/patterns/one-new-thing-per-step.md) | Twelve scenes, each adding one element over a constant scene. |
| [But/therefore spine](../../../wiki/patterns/but-therefore-spine.md) | Scene transitions are written as "but"/"therefore" (see storyboard connectives). |
| [Unit pictogram chart](../../../wiki/patterns/unit-pictogram-chart.md) | 28 equal squares, each 1 J: one in work colour, 27 in outdoor-heat colour; countable, memorable. |
| [Input-output figure](../../../wiki/patterns/input-output-figure.md) | Two sliders (outdoor, house temperature), ideal COP and energy split as output, a goal question (interaction 2). |
| [Slider becomes axis](../../../wiki/patterns/slider-becomes-axis.md) | The same figure shows the whole ideal-COP curve with the current setting as a highlighted dot, so the reader sees all values after varying one. |
| [Self-explanation and recall prompts](../../../wiki/patterns/self-explanation-and-recall-prompts.md) | One why-prompt after the ladder (scene 10) and two recall questions instead of a summary (scene 12). |
| [Main line plus details](../../../wiki/patterns/main-line-plus-details.md) | Technical names, reversing valve, pressure and boiling point, flow temperature in details boxes; the main line reads alone. |
| System level: [accent on grey](../../../wiki/patterns/accent-on-grey.md), [colour-coded vocabulary](../../../wiki/patterns/colour-coded-vocabulary.md), [annotate the finding](../../../wiki/patterns/annotate-the-finding.md), [flagged simplifications and sources](../../../wiki/patterns/flagged-simplifications-and-sources.md), [layered figure description](../../../wiki/patterns/layered-figure-description.md), [page system from tokens](../../../wiki/patterns/page-system-from-tokens.md), [plan before render](../../../wiki/patterns/plan-before-render.md), [editorial lint pass](../../../wiki/patterns/editorial-lint-pass.md), [render, look, fix loop](../../../wiki/patterns/render-look-fix-loop.md), [test with questions, not ratings](../../../wiki/patterns/test-with-questions-not-ratings.md) | Always applied per the pipeline. |

### 2.2 Considered and rejected

| Pattern | Reason for rejection |
|---|---|
| [Flaw-and-fix path](../../../wiki/patterns/flaw-and-fix-path.md) | The input describes a fixed architecture, not a problem history; a "why not just a pipe?" path would need invented failure stages (the pattern page warns a fabricated flaw is worse than none). The natural question "how do you get heat out of cold air? make something colder" survives as the framing of scene 6. |
| [Simulation as argument](../../../wiki/patterns/simulation-as-argument.md) | A refrigerant simulation needs property data (pressures, boiling curves) the input does not contain; inventing it would breach the fact binding. Only the ideal formula is computed. |
| [Cast and scene](../../../wiki/patterns/cast-and-scene.md) | No agents with goals; personified components would be charm without mechanism (rubric D1). |
| [Reactive sentence](../../../wiki/patterns/reactive-sentence.md) | Would fit "outside -3 °C, inside 7 °C -> 28", but draggable numbers in prose are harder to operate by keyboard and touch than native sliders, and the curve needs a figure anyway. |
| [Linked dual view](../../../wiki/patterns/linked-dual-view.md) | Linking the ladder to the COP curve would be a third interactive element; the owner capped interaction at one or two. Recorded as a later variant. |
| [Worked example, then faded twin](../../../wiki/patterns/worked-example-then-faded-twin.md) | Not a procedure to practise; the energy-books arithmetic gets one faded prompt inside scene 11 instead (P5: COP 10 -> how many joules moved?). |
| [Small multiples with shared scale](../../../wiki/patterns/small-multiples-shared-scale.md) | Covered by key-frame panels on a constant ladder, which are small multiples of one state sequence. |
| [Swimlane and step list](../../../wiki/patterns/swimlane-and-step-list.md) | No actors or hand-offs; a step list would hide the temperature relation that is the point. |
| [Concreteness fade](../../../wiki/patterns/concreteness-fade.md) | The formula is secondary for this reader; it is named once (W = Q / COP) after the pictogram, not faded to. |
| [Attempt before instruction](../../../wiki/patterns/attempt-before-instruction.md) | An open design task ("invent a way to get heat out of cold air") costs time this reader may not give; the prediction in scene 1 is the cheaper generative act. Candidate for an A/B variant later. |

Contested pairs (open question 1.6), decided for this plan only: tension-first (prediction, then answer) rather
than answer-first, because the reader comes with distrust, not with a question; instance-first (sweat, pump, can)
before the analogy-heavy framing, with one bounded analogy (water pump) only for the direction-of-flow idea.

---

## 3. Comprehension check (written before the storyboard; revised 2026-12-03)

Kept out of the page and out of the renderer's context: the renderer receives this plan with section 3 removed.
The format follows the measurement protocol in the [experiment README](../README.md#5-measuring-comprehension),
which applies the [measuring-explanations strand](../../../wiki/syntheses/strand-measuring-explanations.md):
4 transfer items (three-option multiple choice; one predict, one troubleshoot or why, one apply to a new case, one
two-tier misconception item), 2 retention items, 1 open diagnostic answer. Answered right after reading, with the
page removed. Order: transfer items first, one per screen, no going back, the two-tier item last; then retention; then the open answer.
Option order is shuffled per reader (assumption: shuffling is enough to avoid position cues). Each item is about
one point, distractors are the misconceptions of section 1.5, and the wording paraphrases the page rather than
quoting it ([comprehension test design](../../../wiki/concepts/comprehension-test-design.md)).

**Revision note (2026-12-03).** The first version (Q1-Q6, open answers) was revised where the measurement strand
calls an item weak:
- All items were open answers. They are now three-option multiple choice, with one two-tier item (T4). Reason:
  closed items correlate highly with constructed answers when the stem is shared and avoid LLM-written free text
  from crowd readers (Rodriguez, snippet level; Veselovsky et al.).
- **Q2 overlapped the page's own prompt.** Scene 10 asks "why does the refrigerant have to be colder than -3 °C at
  the outdoor coil?", and Q2 asked the same. Q2 is replaced by the troubleshooting item T2, which needs the same
  model in a situation the page does not show. The original Q2 is kept as a reserve for the case that the scene-10
  prompt is cut.
- Q1 (4 kWh in, 1 kWh electricity) is moved to the reserve. Its content (energy books) is tested by T3, and the
  item set needed a troubleshooting item.
- Two retention items (R1, R2) were added. Transfer and retention are reported separately (Mayer).
- One open "why" answer (W) was added as a diagnostic. It is read for misconceptions and not scored.
- "Ideally after a delay" is replaced by immediate testing, with an optional delayed retest after 3-5 days (README).
- Liking is no longer "clarity 1-5 and beauty 1-5 after the questions". It is now the protocol's instruments,
  collected before the items while the page is visible (3.6).
- Ledger C20 (-10 °C is about 263 K) is no longer used by any item. T4 uses only page content (absolute zero,
  about -273 °C, scene 3).

### 3.1 Transfer items (scored; the primary comprehension score, 0-4)

**T1 (predict; M4; from Q3).** Same house, same outdoor temperature. The heat pump can heat water either to 35 °C for
underfloor pipes or to 55 °C for old radiators. With which setting does each kilowatt-hour of electricity bring more
heat into the house?
- A) The 55 °C setting, because hotter water carries more heat into the house.
- B) The 35 °C setting, because the step up from the outdoor temperature is smaller.
- C) Both the same, because a heat pump's efficiency is a fixed property of the machine.
- *Key:* B. *Distractors:* A = hotter output means more heat per kWh (assumption, a plausible lay error); C = M4.
- *Transfer step:* the page uses "the house" as the hot side; the reader must map it to the water temperature.
- *No-text risk:* high (assumption). "Lower flow temperature is better" is common heat-pump advice.

**T2 (troubleshoot; M3, M2; new).** On a -3 °C day a technician finds the refrigerant entering the outdoor coil at
+2 °C. The house now gets little more heat than the electricity alone supplies. What is the most likely explanation?
- A) The expansion valve: the refrigerant is no longer colder than the outdoor air, so no heat flows into it.
- B) The compressor: it is too weak to pull the heat out of the cold outdoor air.
- C) No fault: at -3 °C the outdoor air holds too little heat to take any.
- *Key:* A (P8: after the valve the mixture is colder than the space it draws heat from; heat flows only downhill,
  P1). *Distractors:* B = M3 (heat is pushed or pulled by force); C = M2.
- *Simplification:* a real fault search has more causes (for example refrigerant charge). The item asks for the
  part whose job the page explains. Flagged for the pilot: drop the item if readers read it as a repair question.
- *No-text risk:* medium (assumption).

**T3 (apply to a new case; M1, M3; from Q5).** A fridge works like a heat pump: it moves heat from its inside to the
coil at its back. It runs for an hour with its door open in a small, closed kitchen. What happens to the kitchen's
temperature?
- A) It falls, because the open fridge cools the room air.
- B) It stays the same, because the fridge only moves heat from one place to another.
- C) It rises, because the moved heat stays in the room and the electricity adds heat too.
- *Key:* C (energy books: delivered = moved + work, P4). *Distractors:* A = a fridge makes cold (mirror of M1);
  B = heat is moved but the work is forgotten (partial model).
- *No-text risk:* high (assumption). This is a well-known physics puzzle. Kept because it is the cleanest test of
  "the work ends up as heat too"; the human no-text group decides.

**T4 (two-tier misconception item; M2; from Q4).** A neighbour says: "At -10 °C there is no heat left in the outside
air for a heat pump to take."
- *Part 1. Is he right?*
  - A) He is right.
  - B) He is wrong.
  - C) He is half right: the air holds heat, but a heat pump cannot take any of it below 0 °C.
- *Part 2. Which reason best supports your answer?*
  - a) -10 °C is far above the point where air holds no heat at all (about -273 °C); only the work per unit of heat
    rises.
  - b) Below 0 °C the air holds cold instead of heat, so the compressor has to make the heat.
  - c) The refrigerant has to be warmer than the air to collect heat, and below 0 °C it cannot be.
- *Key:* B + a, scored 1 only as a pair. Record part 1 alone as well (right answer, wrong reason is the diagnostic
  signal; Treagust). *Distractors:* A and b = M2; C = the public claim "heat pumps don't work in the cold" (Carbon
  Brief factcheck, section 1.5); c = M3 with the direction of heat flow reversed.
- *No-text risk:* high for part 1 (assumption), because the myth is widely fact-checked; lower for part 2.

### 3.2 Retention items (scored separately, 0-2)

**R1.** Where does the electricity go into the refrigerant loop?
- A) At the indoor coil, where it heats the refrigerant directly.
- B) At the compressor, which squeezes the vapour.
- C) At the expansion valve, which pushes the liquid round the loop.
- *Key:* B (scene 7; P7).

**R2.** What happens to the refrigerant in the indoor coil?
- A) It gives heat to the room and turns back into a liquid.
- B) It takes heat from the room and boils into a vapour.
- C) Its pressure drops suddenly and it turns cold.
- *Key:* A (scene 8; P7). B describes the outdoor coil and C the valve, so the item also checks that the stations
  were kept apart.

### 3.3 Open diagnostic answer (not scored)

**W.** In one or two sentences: how can a heat pump put more heat into a house than the electricity it uses, without
creating energy? (Paste disabled. Coded for M1-M5 and for misconceptions not on the list.)

### 3.4 Reserve items (swap in if an item fails the pilot)

- **Q1 (M1).** A heat pump delivers 4 kWh of heat while its meter shows 1 kWh. Where do the other 3 kWh come from?
  Three options: from the outdoor air (key); made by the compressor from the electricity (M1); stored in the
  refrigerant (invented distractor).
- **Q2 (M3; original wording).** Usable only if the scene-10 prompt is dropped from the page.
- **Q6 (M5).** A leaflet says "theoretical COP of 28 at -3 °C outside". Why will the machine not reach it? Three
  options: 28 is the ideal limit and real machines reach far less (key); the leaflet is wrong, the theory does not
  apply to real machines (mirror of M5); 28 is reached only on mild days (M4-type).

### 3.5 Screening status

| Check | Status |
|---|---|
| Haladyna lint (LLM critic) | not run |
| Option lengths balanced, no word echoes between stem and key | checked by hand at writing |
| Leave-one-out (no item gives away another) | by hand: R1/R2 name stations that T2 needs, so retention comes after transfer, with no going back |
| No-text screen, model (novice role-play with a weaker model) | not run |
| Human no-text group | round 2 (README) |

### 3.6 Liking (separate score, never added to comprehension)

Collected after reading and before the items, while the page is still visible: VisAWI-S (4 items, 7-point,
"site" reworded to "page"), 3 extraneous-load items reverse-scored as perceived clarity (Leppink, 0-10), and 1
feeling-of-learning item (5-point). Details and sources in the [README](../README.md#6-measuring-liking).

### 3.7 RB1 implications for distractors (proposed 2026-12-03; apply at the item freeze)

Research block RB1 (section 1.5) checked which distractors stand for documented misconceptions. Proposed changes,
not yet applied to the items above:

| Item | Option | RB1 finding | Proposal |
|---|---|---|---|
| T1 | A (hotter water carries more heat) | grounded: M6, heat-temperature conflation documented for students; Kempton's valve theory as a lay-adult relative | keep; change its note from "(assumption, a plausible lay error)" to M6 with source |
| T1 | C (efficiency fixed) | M4 not found | keep for the pilot as the only option voicing M4; replace if fewer than one in five pilot readers choose it (threshold (assumption)) |
| T2 | B (compressor too weak to pull heat) | M3 plausible only | keep; pilot decides |
| T2 | C (at -3 °C the air holds too little heat) | the strong "no heat" form is rare among students (5.9 % on the closest TCE option); the public claim is about performance | reword to the documented public form: "No fault: in frost a heat pump cannot do much better than an electric heater." (avoids echoing the stem) |
| T3 | A (open fridge cools the room) | relative of M2b (cold as a substance, documented for students); the fridge puzzle itself not found | keep |
| T3 | B (heat only moved, work forgotten) | not found | keep (partial-model distractor) |
| T4 | part 1 C (no heat taken below 0 °C) | documented as a public claim (performance below freezing questioned) | keep |
| T4 | part 2 b (air holds cold instead of heat) | M2b documented (three TCE "cold" options chosen by 12-51 % of students) | keep; now the best-grounded option of the item |
| T4 | part 2 c (refrigerant must be warmer than the air) | M3 reversed, plausible only | keep |
| T4 | no-text risk | only 53 % of Czech students chose the lowest-temperature option (TCE item 19) | keep "lower for part 2": the absolute-zero reason is not common knowledge among students (transfer to adults (assumption)) |
| Q6 (reserve) | "the theory does not apply to real machines" | mirror of M5 not found | replace with M5b, documented for students: "Better engineering will reach 28 in the end; the gap is today's technology." |
| W (open answer) | coding scheme | M2b, M5b and M6 were not in the scheme | add them to the codes |

No item is added: the documented misconceptions are already covered by T1, T2, T4 and the reserve.

---

## 4. Storyboard

Running example everywhere: **one house on a -3 °C day** (P4). Bound colours (one entity, one colour, in prose,
figures and controls): **heat from outdoors** = blue (`--c1`), **work / electricity** = reddish purple (`--c4`),
**heat delivered into the house** = vermillion (`--c2`). Refrigerant line = ink. Everything else grey. Every figure
that shows temperature uses a vertical temperature axis, warmer up (the page's one deliberate variation axis).

Scope line under the title (flagged simplifications): "How a heat pump heats a house: the idea, the loop, and why
the numbers change. Ideal numbers are labelled as ideal; refrigerant temperatures are illustrative; heating mode
only."

### Scene 1. One kilowatt-hour in, how much heat out?
- **New thing:** the puzzle (a heat pump beats a heater).
- **Prose gist:** An electric heater turns each kilowatt-hour of electricity into one kilowatt-hour of heat (P10:
  COP 1.0). A well-designed heat pump, with 10 °C outside and 20 °C inside, gets more. Before reading on, guess how
  much.
- **Figure:** none before the guess. After the guess: one horizontal COP axis 0-30 with three dots: heater 1.0
  (grey), heat pump 3 to 5 (vermillion band), and the reader's guess (ink ring, labelled "your guess"). Headline
  annotation: "A heat pump delivers three to five times the heat of a heater for the same electricity." Axis label
  "heat delivered per unit of electricity".
- **Interaction 1 (prediction):** four buttons: "less than 1 kWh", "exactly 1 kWh", "about 3 to 5 kWh", "more
  than 20 kWh". The answer stays hidden until a button is pressed. What it should make the reader think: "if it is
  more than 1, where does the extra come from?" Default state (no JS, or before choosing): the question and a
  "show the answer" disclosure, so the page carries the point untouched. Reveal sentence ties back to the choice
  ("You picked ... "); the "more than 20" option is acknowledged as "the ideal limit, see the end" (callback in
  scene 12).
- **Connective to 2:** But energy cannot come from nothing, so the extra must come from somewhere.

### Scene 2. Heat flows downhill on its own
- **New thing:** direction of heat flow; going against it needs work.
- **Prose gist:** Heat flows by itself from warmer to colder, never the other way (P1). Making it go from the cold
  outdoors into the warmer house needs work, here the electricity that runs a compressor (P1, P2). A water pump is
  a fair picture for this one idea: water runs down by itself, lifting it costs work, and lifting it higher costs
  more; the analogy breaks at one place, which we come back to (bounded analogy, breaking point stated: "a heat
  pump does not shove heat up; it does something cleverer").
- **Figure:** temperature axis (vertical, °C, -10 to 30 shown); two horizontal bands: "outdoors -3 °C" (grey band,
  low) and "house 7 °C" (grey band, higher). A grey arrow downward labelled "by itself"; a blue arrow upward with a
  purple "work" input labelled "only with work". Annotation: "Heat runs downhill in temperature. Moving it up costs
  work." Small inset table for the analogy (two columns: water pump / heat pump; rows: natural direction, costs
  work, bigger lift costs more, "breaks here: ?").
- **Interaction:** none.
- **Connective to 3:** But is there anything to move? -3 °C feels like "no heat at all".

### Scene 3. Cold air still holds heat
- **New thing:** the absolute temperature scale; -3 °C is warm compared with absolute zero.
- **Prose gist:** The idea that freezing air has no heat in it is tempting because "cold" feels like the opposite
  of heat (M2, voiced fairly). On a scale that starts where there is no thermal energy at all, -3 °C is 270 K and the
  house at 7 °C is 280 K (P4). The outdoor air is nearly as "full" of heat as the house; the step between them is
  small.
- **Figure:** vertical kelvin ruler from 0 K to 300 K, full height, proportional. Grey marks at 0 K ("absolute zero,
  -273 °C" added), blue tick at 270 K ("outdoors, -3 °C"), vermillion tick at 280 K ("house, 7 °C"). A bracket on the
  10 K gap, accent, labelled "the step the heat pump has to climb: 10 K". Second, faint bracket from 0 to 270 K
  labelled "thermal energy still in the outdoor air". Headline: "At -3 °C the air is still 270 K above having no heat."
- **Interaction:** none.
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
  ghost panel "what M1 would need: 28 J of electricity" in grey, marked "not what happens". Annotation: "The extra
  heat is moved, not made."
- **Interaction:** none.
- **Connective to 5:** But heat only flows downhill; so how does the machine get 27 joules up from -3 °C to 7 °C?

### Scene 5. Open the box: one loop of refrigerant
- **New thing:** the architecture (closed refrigerant loop, four stations).
- **Prose gist:** Inside is a closed loop of a fluid, the refrigerant, that circulates between a coil outdoors and a
  coil indoors (P6). Two more parts sit on the loop: a compressor and an expansion valve (P6). The refrigerant picks
  heat up outside and drops it off inside, every lap.
- **Figure (black-box zoom level 1):** a rounded rectangle loop; left half in a box labelled "outdoor unit", right
  half in a box labelled "inside the house". Four stations as small labelled shapes on the loop, all grey: "outdoor
  coil", "compressor", "indoor coil", "expansion valve". Direction arrows on the loop (ink). Level-0 thumbnail
  (house plus box with "electricity in, heat in from outdoors, heat out indoors") in the corner as locator.
  Annotation: "The same refrigerant goes round and round; only its temperature and state change."
- **Interaction:** none.
- **Connective to 6:** Therefore follow one lap. Start outside, where the heat has to get in.

### Scenes 6-9: key-frame panels on one temperature ladder
Constant frame for all four: **temperature ladder.** Vertical axis temperature (°C), horizontal axis the four
stations in loop order (outdoor coil, compressor, indoor coil, expansion valve, back to outdoor coil). Two fixed
grey bands: outdoor air -3 °C, house 7 °C. The refrigerant is an ink line stepping through the stations. Refrigerant
temperatures are **illustrative** (about -10 °C in the outdoor coil, about 40 °C after the compressor), marked with
an "illustrative" tag on the axis; the only claims are "below the outdoor band" (P8) and "above the house band" (P7).
The station of the current scene is in accent; finished stations stay ink; later ones grey. A locator mini-loop
from scene 5 highlights the same station. Each panel has a one-line "what changed".

### Scene 6. Outdoors: colder than the cold air
- **New thing:** the evaporator (refrigerant colder than outside; evaporating soaks up heat).
- **Prose gist:** To take heat from -3 °C air without pushing, the refrigerant arrives colder than the air, so heat
  flows into it downhill (P8 "colder than", P9). A fan blows outdoor air across the coil and the liquid refrigerant
  boils into vapour; boiling soaks up heat, the way drying sweat cools your skin (instance, added).
- **Figure:** ladder; outdoor-coil segment of the refrigerant line below the -3 °C band; blue arrows from the band
  down into the line, labelled "heat flows in (downhill)". What changed: "liquid -> vapour, heat taken from the air".
- **Interaction:** none.
- **Connective to 7:** But now the vapour is still colder than the house; it cannot give heat to a warmer room.

### Scene 7. The compressor lifts the temperature
- **New thing:** compression raises temperature; this is where the work enters.
- **Prose gist:** The compressor squeezes the vapour to a higher pressure, which also makes it hotter (P7), now hotter
  than the house. You can feel the same effect in a bicycle pump's barrel after hard pumping (instance, added; flagged
  that some of that warmth is friction). This is the only place the electricity goes in.
- **Figure:** ladder; a steep accent rise from the outdoor-coil level to above the house band, with a purple arrow
  "work in" at the compressor. Bracket "lift" on the rise. What changed: "same vapour, squeezed: now hotter than the
  house".
- **Interaction:** none.
- **Connective to 8:** Therefore the hot vapour can now give heat to the house the easy way.

### Scene 8. Indoors: hotter than the warm room
- **New thing:** the condenser (heat flows out downhill; vapour condenses).
- **Prose gist:** In the indoor coil the hot vapour is warmer than the room air, so heat flows out of it into the
  house, downhill again (P7). Giving up its heat, the vapour turns back into liquid. The heat released is everything
  picked up outdoors plus the work added by the compressor (P4).
- **Figure:** ladder; indoor-coil segment above the house band; vermillion arrows from the line down into the house
  band labelled "heat flows out (downhill)"; small stacked label "blue + purple = vermillion" (moved + work =
  delivered). What changed: "vapour -> liquid, heat given to the house".
- **Interaction:** none.
- **Connective to 9:** But the liquid is now warm; sent outdoors like this it could not take any heat in.

### Scene 9. The expansion valve makes it cold again
- **New thing:** sudden pressure drop -> part boils off -> the rest chills below outdoor temperature.
- **Prose gist:** The liquid passes through a narrow valve where its pressure drops abruptly; part of it boils off
  at once and that chills the rest, down below the outdoor temperature (P8). An aerosol can gets cold in your hand
  while you spray for the same kind of reason (instance, added). The loop is closed and the lap starts again (P9).
- **Figure:** ladder; a steep accent drop from the indoor-coil level to below the outdoor band at the valve; the line
  joins its starting point. What changed: "pressure drops, part flashes to vapour, mixture now colder than outside".
- **Interaction:** none.
- **Details box (added, flagged):** "Why a pressure drop makes a liquid boil: the boiling point of a liquid falls
  when its pressure falls (added; general physics, not in the source text)." Technical names from P7-P8: saturated
  vapour, superheated vapour, saturated liquid, adiabatic flash evaporation.
- **Connective to 10:** Therefore heat has gone from the cold outdoors into the warm house, yet it never flowed
  uphill anywhere.

### Scene 10. The whole lap: heat never flows uphill
- **New thing:** the synthesis (the compressor lifts the refrigerant, not the heat), and the water-pump breaking point.
- **Prose gist:** Put the four panels together: heat flows downhill into the refrigerant outdoors and downhill out of
  it indoors. What climbs is the refrigerant's temperature, raised by the compressor and dropped by the valve. That is
  where the water-pump picture breaks: a water pump pushes the water itself up; a heat pump carries heat in a fluid it
  makes colder and then hotter than its surroundings.
- **Figure:** full ladder, all four stations in ink, both heat arrows in their colours, the compressor rise and valve
  drop annotated. Headline: "Heat only ever flows downhill; the compressor lifts the carrier." The analogy table from
  scene 2 reappears small with its last row filled: "breaks here: the pump lifts the carrier, not the heat".
- **Prompt (self-explanation):** "In one sentence: why does the refrigerant have to be colder than -3 °C at the
  outdoor coil?" with a disclosure showing a model answer.
- **Details box:** reversing valve: run the loop the other way and the indoor coil becomes the cold one; the same
  machine cools the house (P6). A fridge is the same loop (added, assumption-level general knowledge; flagged).
- **Interaction:** none.
- **Connective to 11:** But the lift is not free, and it is not always the same size.

### Scene 11. A steeper step costs more work
- **New thing:** COP depends on the two temperatures (it is not a fixed property).
- **Prose gist:** As the house warms, the step from outdoors to indoors grows, so each joule of heat delivered needs
  more work: with the house at 27 °C the ideal COP has fallen from 28 to 10, and each joule of work now moves only 9
  joules (P3, P5). Instruction line before the figure: "Drag the house temperature up and watch what one joule of
  work still buys:".
- **Figure (interaction 2, input-output figure plus slider becomes axis):**
  - Inputs: slider "outdoors" (-20 to 15 °C, step 1, default -3 °C, blue knob); slider "house" (5 to 35 °C, step 1,
    default 7 °C, vermillion knob). Constraint: house at least 1 °C above outdoors; if the reader drags below,
    the slider clamps and a line says "the house must be warmer than outdoors for heating".
  - Output 1: the pictogram from scene 4, recomputed: 1 purple square + (COP - 1) blue squares, rounded to whole
    squares with the exact value printed ("ideal COP 28.0: 1 J of work + 27.0 J moved = 28.0 J").
  - Output 2: curve of ideal COP (vertical, 0-30) against house temperature (horizontal, 5-35 °C) for the current
    outdoor temperature, grey line; current setting as a vermillion dot; the step size (house minus outdoors, in K)
    printed next to the dot. Tag "ideal limit (reversed Carnot)" on the curve.
  - Computation: COP = (T_house + 273.15) / (T_house - T_out); shown to 1 decimal.
  - Default state: -3 °C / 7 °C, COP 28.0: shows the scene-4 finding untouched.
  - Goal: "Find the house temperature at which one joule of work moves only 9 joules from outdoors." When the reader
    reaches 27 °C (outdoors still -3 °C) the reacting line says "Notice: three times the step, about a third of
    the COP." (P5: 10).
  - What it should make the reader think: the cost depends on the step, so warmer outdoors or cooler delivery helps.
- **Faded prompt:** "At COP 10, how much of the 10 joules came from outdoors?" (answer 9, P5) in a disclosure.
- **Connective to 12:** But these are ideal numbers. What does a real machine reach?

### Scene 12. Ideal and real
- **New thing:** real machines sit far below the ideal limit, and still well above a heater.
- **Prose gist:** At 10 °C outside and 20 °C inside the ideal limit is about 29 (computed with the formula, added),
  yet a well-designed heat pump typically reaches 3 to 5, and a heater 1.0 (P10). Real machines lose to friction,
  imperfect parts and the fact that heat only crosses a coil if there is a temperature difference, so the refrigerant
  must be lifted further than the room-to-outdoor gap (added, assumption; ties back to the illustrative ladder). Even
  on very cold days a standard air-source heat pump still reaches a COP of around 2 at -20 °C (added, source: Carbon
  Brief factcheck). Callback to the reader's guess from scene 1.
- **Figure:** one horizontal COP axis 0-30 (same as scene 1): grey dot "electric heater 1.0"; vermillion band "real
  heat pump, 3 to 5"; hollow grey dot "ideal limit about 29"; the reader's guess ring if made. Annotation: "Far below
  the ideal, still three to five times a heater." A small marker "at -20 °C, about 2 (added)" set apart with a
  dashed rule because its conditions differ.
- **Recall prompts (instead of a summary):** "Where does most of the heat a heat pump delivers come from?" and "Name
  the two places where heat flows, and say which way it flows at each." Each with a disclosure.
- **Closing blocks:** scope and simplifications list; sources (claims ledger rendered as a sources section with
  input passages and URLs); attribution and licence line for the Wikipedia excerpt (CC BY-SA 4.0).

---

## 5. Claims ledger

"Input" = [input.md](input.md). Numbers verbatim from the source. "Added" = not in the input.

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
| C11 | Parts on the loop: compressor, expansion valve, two heat exchangers (outdoor = evaporator, indoor = condenser in heating mode); reversing valve selects heating or cooling mode; in cooling mode roles are reversed | P6 | input. Source says "eight main components" but lists seven; the page gives no count (inconsistency recorded) |
| C12 | Vapour is compressed to higher pressure and higher temperature; the hot vapour is condensed; in heating mode its heat heats the building | P7 | input |
| C13 | Liquid passes an expansion valve, abrupt pressure reduction, part of the liquid flash-evaporates, the mixture becomes colder than the space being cooled | P8 | input. Source wording is cooling mode ("enclosed space to be refrigerated"); the page applies it to the outdoors in heating mode, consistent with P6's role swap (interpretation, flagged in a details note) |
| C14 | A fan moves air across the coil; the air evaporates the liquid part of the refrigerant and is cooled; the vapour returns to the compressor | P9 | input |
| C15 | Electric resistance heater COP 1.0; well-designed heat pump typically COP 3 to 5 at 10 °C outside, 20 °C inside | P10 | input, verbatim numbers |
| C16 | Ideal COP = T_hot / (T_hot - T_cold), temperatures in kelvin | https://en.wikipedia.org/wiki/Coefficient_of_performance ("Theoretical performance limits") | added, sourced; reproduces C7 and C8 exactly |
| C17 | Ideal COP at 10 °C / 20 °C is about 29 (293 / 10 = 29.3) | computed from C16 | added, computed |
| C18 | Measured values for real systems are always significantly below the theoretical maxima | same Wikipedia COP article ("Measured values for actual systems will always be significantly less than these theoretical maxima") | added, sourced |
| C19 | Kelvin starts at absolute zero; °C + 273.15 = K; absolute zero is -273.15 °C (page shows -273 °C) | https://en.wikipedia.org/wiki/Kelvin | added, sourced |
| C20 | -10 °C is about 263 K (was used in the first version's Q4 key; no item uses it since the 2026-12-03 revision) | computed from C19 | added, computed |
| C21 | A standard air-source heat pump still operates with a COP of around 2 at temperatures as low as -20 °C | Carbon Brief, "Factcheck: 18 misleading myths about heat pumps", Jan Rosenow, 21 March 2023, updated 28 August 2025, https://interactive.carbonbrief.org/factcheck/heatpumps/index.html (the article attributes the field data to Gibb et al.) | added, sourced (secondary); shown set apart because conditions differ from P10 |
| C22 | "Heat pumps don't work when it's cold" is a common public claim | same Carbon Brief URL | added, sourced; used to voice M2 |
| C23 | Boiling point of a liquid falls when its pressure falls | none fetched | added (assumption: standard physics), details box only, flagged |
| C24 | Heat crosses a coil only if there is a temperature difference, so the real refrigerant lift exceeds the room-to-outdoor gap; one reason real COP < ideal | none fetched | added (assumption), flagged on the page |
| C25 | Real machines lose to friction and imperfect parts | none fetched | added (assumption), flagged |
| C26 | Drying sweat cools skin; a bicycle pump barrel warms with pumping (partly friction); an aerosol can chills while spraying | everyday experience | explanatory devices (instances), marked "added" where they make a physical claim |
| C27 | A fridge runs the same kind of loop | none fetched; P8-P9 describe refrigeration wording | added (assumption), details box |
| C28 | Refrigerant temperatures of about -10 °C (outdoor coil) and about 40 °C (after compressor) | invented | illustrative numbers (owner decision 3), tagged "illustrative" in the figure |
| C29 | Reader persona, wrong-model voices, water-pump analogy | invented | explanatory devices |

---

## 6. Medium and tooling

- **Format:** one self-contained HTML file, no network requests, no libraries. Inline SVG for all figures, vanilla
  JS for the two interactions (about 150 lines expected). No KaTeX: one formula (W = Q / COP) and the ideal formula
  in a details box set as HTML with `<var>` and `<sub>`. Fonts: the token set names IBM Plex Sans; for a single file
  without network, fall back to `system-ui` unless the owner wants the font embedded as base64 (size cost, see R5).
- **Page system:** the default token set from [page system from tokens](../../../wiki/patterns/page-system-from-tokens.md)
  unchanged (ground #F8F8F8, ink #444444, `--measure: 35em`, leading 1.6, width classes narrow / column / wide).
  Bound hues: `--c1` blue = heat from outdoors, `--c4` reddish purple = work, `--c2` vermillion = heat delivered;
  grey `--context` for bands, the heater, ideal markers; `--scaffold` for gridlines and slider tracks. Three bound hues
  per view at most. Width classes: scenes 2, 3 narrow; 4 wide (two panels); 5 column; 6-10 wide (ladder plus locator);
  11 wide; 1 and 12 column.
- **Register and variation axis:** calm technical register; the one deliberate variation is that every temperature
  is vertical, warmer up, in every figure (bands, ruler, ladder, slider-curve's knob colours).
- **Banned defaults:** no hero gradient, no card grid, no drop shadows, no emoji, no animated counters, no flowing
  dashes on the refrigerant line, no cream-and-terracotta palette, no Inter.
- **Motion:** none required. Panel highlight changes are static states. If any transition is added in rendering, it
  is under `prefers-reduced-motion: no-preference` only.
- **Accessibility:**
  - Every figure is a `<figure>` with SVG `role="img"`, short `aria-label` (alt), a visible long description in the
    fixed order (type and gist, frame, facts, pattern) in a `<details>` below, and the claim in the caption, kept
    separate ([layered figure description](../../../wiki/patterns/layered-figure-description.md)). Draft short alts:
    S1 "Number line: heater 1, heat pump 3 to 5"; S3 "Kelvin ruler: outdoors 270 K, house 280 K, 10 K apart";
    S4 "Squares: heater 1 in, 1 out; heat pump 1 work plus 27 moved, 28 delivered"; S6-S9 "Temperature ladder,
    station N highlighted: ..."; S11 "Ideal COP curve against house temperature, current point marked".
  - Data tables for scenes 4, 11 (current values) and 12.
  - Interaction 1: native `<button>`s in a `fieldset` with a `legend`; reveal in an `aria-live="polite"` region;
    works without JS via `<details>`.
  - Interaction 2: native `<input type="range">` with `<label>`, `aria-valuetext` ("7 degrees Celsius"),
    arrow-key steps of 1 °C; outputs in an `aria-live="polite"` sentence ("Ideal COP 28.0: 1 joule of work moves 27
    joules"). Knobs at least 40 px hit area.
  - Colour never the only cue: every coloured mark carries a text label; heat arrows also differ by label text.
  - Contrast: text 4.5:1, marks 3:1 against the ground (token values already computed on the pattern page).
  - Reflow at 320 px: ladder labels switch to a stacked narrow layout instead of shrinking below 12 px.

---

## 7. Self-check against the quality rubric (plan stage)

| ID | Criterion | Verdict | Note |
|---|---|---|---|
| A1 (G) | Finding worth showing | pass | one sentence with verbs; more than the topic |
| A2 | Named reader | pass | persona invented; owner may prefer a different reader |
| A3 | Form matches need | pass | understanding only; how-to kept out |
| A4 | Novelty | doubt | the temperature ladder is common in textbooks in other forms; novelty is the combination for lay readers (unverified) |
| B1 | Motivating opening | pass | prediction, no promise of importance |
| B2 | Micro-motivation | pass | each connective states why the next scene is needed |
| B3 | Causal spine | pass | but/therefore connectives written for every transition |
| B4 | Concrete before abstract | pass | pictogram before COP name; instances before stations; formula only after numbers |
| B5 | One new thing per step | doubt | scene 4 introduces the energy balance and the name COP together; scene 9 has pressure drop plus flash; consider splitting if the simulated reader stumbles |
| B6 | Misconception confronted | pass | M1 (scene 4), M2 (scene 3), M3 (scenes 2, 10), M4 (11), M5 (12) |
| B7 | Focused | doubt | 12 scenes may be long for 10-15 minutes; scenes 6-9 can render as one wide four-panel figure to compress |
| B8 | Rediscoverable | pass | "to take heat from cold air, be colder than it" is a move the reader can make |
| C1 | Core ideas have figures | pass | every scene has a figure (scene 1's appears after the guess) |
| C2 | One idea per figure | pass | removal test plausible for each; recheck scene 2 inset table (could be prose) |
| C3 | Form fits relation | pass | magnitude -> ruler; counts -> pictogram; process -> key frames; trend -> curve; comparison -> dot strip |
| C4 | Emphasis on the point | pass | one accent station per panel; context grey |
| C5 | Words at the parts | pass | direct labels and finding headlines specified |
| C6 (G) | Graphical integrity | doubt | ruler must be proportional from 0 K (specified); ladder uses illustrative temperatures, tagged; real-COP band vs ideal dot on one linear axis is honest but makes 3-5 look small (intended) |
| C7 | Diagram stands alone | pass | typed titles, labelled arrows, one abstraction level per figure |
| C8 | Consistent colour vocabulary | pass | three bound hues, fixed roles |
| D1 | No seductive details | pass | instances carry the mechanism; no decoration |
| D2 | Jargon handled | pass | technical terms only in details boxes |
| D3 | Bounded analogy | pass | relation table plus stated breaking point, resolved in scene 10 |
| D4 | Realistic examples | doubt | the running example has a house at 7 °C (source's choice); a reader may find 7-27 °C indoors odd; framed as "a cold house warming up" |
| D5 | Personal voice | pass (to check in render) | |
| D6 | Concise | doubt | see B7 |
| E1 | Interaction buys thinking | pass | 1 = prediction, 2 = goal; both defaults carry the point |
| E2 | Explanation, not just output | pass | sliders show the step size and the energy split, not just a number |
| E3 | Motion only for change | pass | no motion |
| E4 | Generative activity | pass | prediction, self-explanation prompt, faded prompt, recall prompts |
| F1 (G) | Claims traceable | pass | ledger C1-C29; number match to be checked automatically in step 6 |
| F2 | Simplifications flagged | pass | scope line, "ideal", "illustrative", "added" tags |
| F3 | Limits stated | pass | heating mode only; ideal vs real; refrigerant temperatures illustrative |
| G1-G5 | Craft and accessibility | not yet checkable | specified in section 6; checked after render |
| H1-H3 | Outcome | not yet checkable | items T1-T4, R1-R2, W ready (section 3, revised 2026-12-03); liking measured separately |

### Questions for the owner's review

- **R1 (research on learning success; per your note "falls wir über Lernerfolg recherchieren müssen").** *Answered (G8, 2026-12-03): approved as RB1; done 2026-12-03, results in section 1.5 and 3.7.* The
  misconceptions M1, M3-M5 are predictions, not documented for lay adults. A quick search found physics-education
  research on heat engines and refrigerators (Smith et al. 2015; Cochran and Heron 2006; Bucher's comment) and the
  Thermal Concept Evaluation (Yeo and Zadnik 2001), all for students, plus public-myth factchecks. Proposed
  research block before or alongside rendering: ingest these as `raw/learning-science/` notes, look for a heat or
  thermodynamics concept inventory with lay-adult items, and check whether "pipeline diagrams hide the second law"
  (Bucher) has been tested. Approve as a parallel task?
- **R2 Reader.** Is a homeowner weighing a heat pump the right reader, or do you want a student or a trainer
  audience for this experiment (the other three inputs may suggest a common reader)?
- **R3 Running example.** The input's worked case is a house at 7 °C warming to 27 °C on a -3 °C day; the realistic
  10/20 °C case appears only at the start and end. Keep the source's numbers (traceable) or switch the running
  example to 20 °C indoors with computed ideal values (more realistic, all added)?
- **R4 Length.** Twelve scenes. Accept, or compress scenes 6-9 into one four-panel figure with one paragraph?
- **R5 Font.** Single file without network means system fonts unless IBM Plex is embedded (about 100-200 KB,
  estimate). Which do you prefer?
- **R6 Added claims.** C23-C25 and C27 are flagged assumptions without a fetched source. Keep them flagged, source
  them now, or drop them (scene 12 would lose the "why real < ideal" sentence)?
- **R7 Analogy.** The water-pump analogy is the obvious one (the name invites it); it is used with a stated breaking
  point. Keep, or leave it out and rely on the instances only?
