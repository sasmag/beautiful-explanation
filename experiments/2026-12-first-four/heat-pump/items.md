Status: frozen 2026-12-03 (item freeze, README step 2). Changes after this date only after the pilot, logged at the
end of this file. **Not given to the renderer or to the rubric reviewer** (README steps 3 and 5).

# Comprehension items: Heat pump

Page: [plan.md](plan.md) (approved by owner with changes, 2026-12-03). Format: the
[recommended minimal protocol](../../../wiki/syntheses/strand-measuring-explanations.md#recommended-minimal-protocol-for-this-project)
of the measuring-explanations strand, as applied in the [experiment README](../README.md#5-measuring-comprehension):
4 transfer items (three options; one predict, one troubleshoot, one apply to a new case, one two-tier misconception
item), 2 retention items, 1 open "why" answer (diagnostic), reserves. Misconception IDs (M1-M6) and their evidence
status are those of [plan section 1.5](plan.md#15-likely-misconceptions-of-this-reader), from research block RB1
([heat and heat-pump misconceptions](../../../wiki/concepts/heat-and-heat-pump-misconceptions.md)).

**(A)** marks an assumption of this item set.

## 0. Administration

- **When:** right after reading and after the liking ratings (README section 6), with the page removed.
- **Order:** T1, T2, T3, T4 (one per screen, no going back; the two-tier item last among the transfer items because
  its reason tier states a rule the others need), then R1, R2, then W. Retention comes after transfer because R1 and R2
  name the stations that T2 needs.
- **Options:** shuffled per reader, within each tier of T4 (A: shuffling is enough to remove position cues).
- **Scoring:** transfer 0-4 (primary; T4 scores 1 only for B + a); retention 0-2 (secondary, reported separately);
  W not scored, coded. T4 part 1 is also recorded alone (right answer for the wrong reason is the diagnostic signal).
- **Pilot only (RB3):** T4 part 1 is followed by a free-text "because ..." box before the reason options are shown.
  Reasons that two or more of the five pilot readers give, and that are not among a-c, are added as reason options
  (replacing the least chosen distractor) before the crowd round, and logged below.
- **Crowd round only (RB3):** after T4, one confidence rating, "How sure are you of your two answers?" (5-point,
  "not at all sure" to "completely sure"), so that wrong pairs can be split into confident and unconfident.
- **Prompt proximity (RB2):** ~~this page has no prediction prompt and no self-explanation or recall prompts (owner
  decision G11; plan change log). Every item is therefore prompt-far.~~ Re-tagged 2026-12-03, see the dated note
  below the list. The page has no prediction prompt but two self-explanation prompts (scenes 10, 11). Tags: **T1
  prompt-near, T2 prompt-near, T4 prompt-near; T3, R1, R2 prompt-far.** The two sliders are vary-and-watch figures,
  not prompts; T1 and T4 are the items closest to them (slider-near), logged for the interaction analysis
  (README 5.8).
  - *Note 2026-12-03 (owner kept the prompts, plan change log; items, stems, options and keys unchanged).* Rule used,
    as in [prompt-item overlap](../../../wiki/concepts/prompt-item-overlap.md): near = the item asks the same
    question type about the same structure as a prompt on the page. Prompt 1 (scene 10): why heat flows from the air
    into the refrigerant (refrigerant colder than the air) and from the refrigerant into the house (compressor makes it
    hotter than the house). Prompt 2 (scene 11): why the -15 °C curve lies below the solid one (colder outdoors, bigger
    lift, more work per joule, lower COP).
    - T1 near (prompt 2: a bigger step costs more work per unit of heat; T1 applies it to the hot side, with new
      numbers). T2 near (prompt 1: the refrigerant must be colder than the outdoor air). T4 near (prompt 2: colder
      outdoors raises only the work per unit of heat; reason a is that answer).
    - T3 far: asks what a fridge does to a closed kitchen; prompt 1's answer mentions that work ends up as heat only as
      a side clause (borderline, kept far). R1 far (which station takes the electricity; recall, not why). R2 far (what
      happens in the indoor coil; prompt 1 touches the heat flowing into the house but asks for a reason, not the
      station's job; borderline).
    - Reserves: Q2 near (same question as prompt 1, the reason it was dropped from the scored set); Q1, Q6 far.
    - Consequence: report near and far separately on this page too (README 5.6). Prompt-near items are 3 of 6
      scored items; the page minus baseline difference on them mixes self-explanation with the text.

## 1. Transfer items (scored, 0-4)

### T1 (predict)

> Same house, same outdoor temperature. The heat pump can heat its water either to 35 °C for underfloor pipes or to
> 55 °C for old radiators. With which setting does each kilowatt-hour of electricity bring more heat into the house?

- A) The 55 °C setting, because hotter water carries more heat into the house.
- B) The 35 °C setting, because the step up from the outdoor temperature is smaller.
- C) Both the same, because a heat pump's efficiency is a fixed property of the machine.

**Key:** B. A smaller step between the cold and the hot side means less work per unit of heat (page scene 11; input P3,
P5; the delivery temperature is the hot side, Wikipedia "Coefficient of performance", section "Improving the COP",
[note](../../../raw/experiment-research/wikipedia-en-coefficient-of-performance.md)).

| Option | Stands for | Evidence status (RB1) |
|---|---|---|
| A | M6: hotter output means more heat per kWh (heat and temperature conflated) | documented for students in the general form (Kean et al. 2008; TCE; HECI); lay-adult relative: Kempton's thermostat "valve theory" (abstract); the link to delivery temperature is (A) |
| C | M4: COP is a fixed number of the machine | not found; kept for the pilot only, replaced if fewer than one in five pilot readers choose it (threshold (A)) |

- *Transfer step:* the page varies the house temperature; the reader must map "hot side" to the water temperature. The
  page has no details box on flow temperature (removed at freeze so that T1 stays a transfer item).
- *No-text risk:* high (A). "Lower flow temperature is better" is common heat-pump advice.

### T2 (troubleshoot)

> On a -5 °C day a technician finds the refrigerant entering the outdoor coil at +2 °C. The house now gets little more
> heat than the electricity alone would give. What is the most likely explanation?

- A) The expansion valve: the refrigerant now arrives warmer than the outdoor air, so no heat flows in.
- B) The compressor: it no longer has the strength to pull heat out of air that is below freezing.
- C) No fault: in frost, any heat pump does little better than an electric heater would.

**Key:** A. After the valve the refrigerant must be colder than the air it takes heat from, because heat flows only
from warmer to colder (page scenes 6, 9; input P1, P8; OpenStax College Physics 2e 15.5,
[note](../../../raw/experiment-research/openstax-college-physics-2e-15-5-heat-pumps-and-refrigerators.md)).

| Option | Stands for | Evidence status (RB1) |
|---|---|---|
| B | M3: heat is pushed or pulled by force | plausible only (Bucher's argument, untested) |
| C | M2, public form: heat pumps do not work in the cold | documented as a public claim (Carbon Brief factcheck); the strong mechanism form ("no heat in cold air") is rare among students (5.9 % on the closest TCE option), so the option uses the outcome form |

- *Simplification:* a real fault search has more causes (for example refrigerant charge). The item asks for the part
  whose job the page explains. Pilot: drop or swap with reserve Q2 if readers read it as a repair question.
- *Numbers:* -5 °C, not the page's -3 °C.
- *No-text risk:* medium (A).

### T3 (apply to a new case)

> A fridge is a small heat pump: it moves heat from its inside to the coil at its back. It runs for an hour with its
> door open in a small, closed kitchen. What happens to the kitchen's temperature?

- A) It falls, because the open fridge cools the room air.
- B) It stays the same, because the fridge only moves heat from one place to another.
- C) It rises, because the moved heat stays in the room and the electricity adds heat too.

**Key:** C. Heat delivered = heat moved + work, and the work ends up as heat too (page scene 4, 8; input P4). Both
sides of the fridge are in the kitchen, so the moved heat cancels and the work remains.

| Option | Stands for | Evidence status (RB1) |
|---|---|---|
| A | a fridge makes cold that spreads (relative of M2b, cold as a substance) | M2b documented for students (TCE "cold transferred" 50.6 %); the fridge puzzle itself not found |
| B | heat is moved but the work is forgotten (partial model; mirror of M1) | not found; partial-model distractor |

- *No-text risk:* high (A). A well-known physics puzzle. Kept (review sheet question F5, default "keep"): it is the
  cleanest test of "the work ends up as heat too"; the human no-text group decides.

### T4 (two-tier misconception item)

> A neighbour says: "At -10 °C there is no heat left in the outside air for a heat pump to take."

*Part 1. Is he right?*
- A) He is right.
- B) He is wrong.
- C) He is half right: the air holds heat, but a heat pump cannot take any of it below 0 °C.

*Part 2. Which reason best supports your answer?*
- a) -10 °C is far above the coldest possible temperature (about -273 °C); only the work per unit of heat rises.
- b) Below 0 °C the air holds cold instead of heat, so the compressor has to make the heat.
- c) The refrigerant has to be warmer than the air to collect heat, and below 0 °C it cannot be.

**Key:** B + a, scored 1 only as a pair. Absolute zero is the coldest possible temperature (Wikipedia "Absolute zero",
[note](../../../raw/experiment-research/wikipedia-en-absolute-zero.md)); -10 °C is about 263 K (Kelvin article,
[note](../../../raw/experiment-research/wikipedia-en-kelvin.md)); heat is taken from outdoor air below freezing
(OpenStax 15.5); the cost per unit of heat rises with the step (P3, P5). Page scenes 3 and 11.

| Option | Stands for | Evidence status (RB1) |
|---|---|---|
| A | M2, strong form (no heat in freezing air) | strong form rare among students (5.9 %); kept because the stem voices it |
| C | M2, public outcome claim (does not work below freezing) | documented as a public claim (Carbon Brief) |
| b | M2b: cold as a substance; plus M1 (the compressor makes the heat) | M2b documented for students (TCE "cold" options 12.2-50.6 %); the best-grounded option of the item |
| c | M3 with the direction of heat flow reversed | plausible only |

- *Numbers:* -10 °C, not the page's -3 °C. The scene-3 slider can reach -10 °C, but its default and its static
  states do not show it (A: acceptable, since the reader must still draw the conclusion).
- *No-text risk:* high for part 1 (the myth is widely fact-checked), lower for part 2: only 53.0 % of Czech students
  chose the existence of a lowest temperature before instruction (TCE item 19; transfer to adults (A)).

## 2. Retention items (scored separately, 0-2)

### R1

> Where does the electricity go into the refrigerant loop?

- A) At the indoor coil, where it heats the refrigerant directly.
- B) At the compressor, which squeezes the vapour.
- C) At the expansion valve, which pushes the liquid round the loop.

**Key:** B (page scene 7; input P7). Distractors are station confusions, not misconceptions.

### R2

> What happens to the refrigerant in the indoor coil?

- A) It gives heat to the room and turns back into a liquid.
- B) It takes heat from the room and boils into a vapour.
- C) Its pressure drops suddenly and it turns cold.

**Key:** A (page scene 8; input P7). B describes the outdoor coil and C the valve, so the item also checks that the
stations were kept apart.

*Leak check:* T2 option B mentions the compressor in another role ("pull heat"); it names no station's job in R1's
words. T2 comes first and cannot be revisited (A: no leak worth rewriting).

## 3. Open diagnostic answer (not scored)

**W.** "In one or two sentences: how can a heat pump put more heat into a house than the electricity it uses, without
creating energy?" Paste disabled.

**Codes** (one answer can carry several):

| Code | What the answer says |
|---|---|
| OK | heat is taken from outside (moved, not made) and the work adds to it |
| M1 | the machine makes or multiplies heat from electricity |
| M2 | cold air has no heat to give (any strength) |
| M2b | cold is a thing that is removed, pushed out or comes in |
| M3 | heat is pumped or pushed uphill directly |
| M4 | the ratio is a fixed property of the machine |
| M5 | the ideal number is what a machine reaches, or the theory is wrong |
| M5b | the gap to the ideal is a matter of technology |
| M6 | hotter output means more heat |
| NEW | a wrong idea not on the list (quote it) |
| NONE | no mechanism given |

Coding by one human on all pilot answers; an LLM coder only after agreement is checked on at least 30 answers
(strand section 5; the count is (A)).

## 4. Reserve items (swap in if an item fails the pilot)

**Q1 (replaces T3 if all five pilot readers get T3 right, or if the no-text group gets it right as often as readers).** A heat pump delivers 4 kWh of
heat while its meter shows 1 kWh. Where do the other 3 kWh come from?
- From the outdoor air. *(key; P4, scene 4)*
- Made by the compressor out of the electricity. *(M1)*
- Stored in the refrigerant when it was filled. *(invented distractor; no evidence)*

**Q2 (replaces T2 if readers read it as a repair question).** Why must the refrigerant arriving at the outdoor coil be
colder than the outdoor air?
- Because heat only flows by itself from warmer to colder, so only then does heat flow into it. *(key; P1, P8)*
- Because a colder refrigerant lets the compressor pull the heat in with less effort. *(M3)*
- Because the refrigerant must pass its cold on to the air before it can take heat. *(M2b)*

**Q6 (M5b, scene 12; swapped in for any transfer item that fails the pilot when no reserve of the same type fits; the item mix then has no predict or no troubleshoot item, logged).** A
leaflet gives an ideal COP of 15 for its test conditions; the real machine reaches about 4 under the same conditions.
What explains the gap?
- 15 is a limit set by the two temperatures; no machine between them can beat it, and real ones lose more on the way.
  *(key; ledger C16, C18, C25)*
- Better engineering will reach 15 in the end; the gap is today's technology. *(M5b, documented for students:
  Brundage, Meltzer and Singh 2024)*
- The ideal is only reached on mild days; on the test day it was too cold. *(M4-type)*

## 5. Specification grid (RB3)

| Item | Proposition tested | Page scene(s) | Type | Options -> misconception |
|---|---|---|---|---|
| T1 | a bigger temperature step costs more work per unit of heat; the hot side is the delivery temperature | 11 | transfer: predict | A M6, C M4 |
| T2 | heat flows only downhill, so the refrigerant must be colder than the outdoor air after the valve | 6, 9 | transfer: troubleshoot | B M3, C M2 (public form) |
| T3 | delivered = moved + work; the work ends up as heat | 4, 8 | transfer: apply | A M2b relative, B partial model |
| T4 | cold air still holds heat; the step, not the cold itself, sets the cost | 3, 11 | transfer: two-tier | A M2, C M2 (public), b M2b + M1, c M3 reversed |
| R1 | the work enters at the compressor | 7 | retention | station confusion |
| R2 | the indoor coil gives heat and the vapour condenses | 8 | retention | station confusion |
| W | heat is moved, not made | 4, 10 | diagnostic | codes above |

Misconceptions covered by a scored item: M1 (T4 b, T3 B as mirror), M2 (T2, T4), M2b (T3, T4), M3 (T2, T4), M4 (T1),
M6 (T1). M5 and M5b: reserve Q6 and code W only (the scored set has four transfer items; scene 12 is not tested by a
scored item).

## 6. Screening status at freeze

| Check | Status |
|---|---|
| Haladyna lint (LLM critic) | not run; run before the pilot (README 5.2) |
| Option lengths, no word echo between stem and key | checked by hand at freeze; T2 options rebalanced so the key is not the longest |
| Numbers differ from the page's | yes: T2 -5 °C, T4 -10 °C, T1 35/55 °C (page uses -3 °C and 7-27 °C) |
| Leave-one-out | by hand; see R1/R2 leak check |
| No-text screen, model (frontier and weaker novice role-play) | not run |
| Human no-text group | round 2, if run (owner decision G4/G7: decided after the pilot) |

## 7. Change log

- 2026-12-03, freeze. From plan section 3 (revised 2026-12-03) with the RB1 proposals of plan section 3.7 applied:
  T1 A annotated as M6 with sources; T1 C kept with a pilot threshold; T2 C reworded to the documented public form;
  T2 stem moved to -5 °C (was the page's -3 °C) and options rebalanced; T4 a reworded to "coldest possible
  temperature" (absolute zero is not a state of no energy; Wikipedia "Absolute zero"); reserve Q6 replaced by M5b with
  new numbers (was 28 at -3 °C, the page's own example); reserve Q2 written out as multiple choice, since the page no
  longer has the scene-10 prompt it overlapped with; W codes extended by M2b, M5b, M6; pilot free-text tier and crowd
  confidence rating added (RB3); all items tagged prompt-far (RB2).
- 2026-12-03, after the freeze (owner kept the two self-explanation prompts on the page): RB2 prompt-proximity tags
  changed from all prompt-far to T1, T2, T4 prompt-near and T3, R1, R2 prompt-far (note in section 0). Stems, options and
  keys unchanged.
