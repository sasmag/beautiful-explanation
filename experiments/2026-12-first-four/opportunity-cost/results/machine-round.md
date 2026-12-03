---
title: "Opportunity cost: machine round (simulated readers)"
date: 2026-12-03
page: ../page.html
items: ../items.md (frozen 2026-12-03)
protocol: ../../README.md section 5.2 (no-text screen) and the simulated readers of the owner answer G4/G7
status: SIMULATED. Not evidence of human learning.
---

# Opportunity cost: machine round (simulated readers)

**Everything in this file is simulated.** One model (the frontier model running this round, not a weaker
novice-role model) answered the items without the page and then in the role of three invented readers. These are
predictions to be compared later with the pilot readers and, if run, the human no-text group (README 5.4). They say
nothing about whether the page teaches a human reader. The weaker-model novice run that README 5.2 asks for is
**not** part of this round and is still open.

## 0. Method

- Items: `items.md` sections 1-2 (T1-T4, R1-R2) and the open answer W (sketched and coded, not scored).
- **Contamination note (stronger than in the heat-pump round).** `items.md` interleaves every stem with its
  `**Key:**` line and a distractor table naming the misconception behind each option. While locating the stems, a
  search over the file printed the key lines of all six items before any answer was fixed. The answers below were
  then given as each reader would give them, but they were **not blind to the key**. In addition, section 0 of
  `items.md` states that T4's reason tier "spells out the 'best alternative, net of its cost' rule that T1 needs",
  which itself cues T1. Option labels were not shuffled. For any later machine or human screen, use a stripped item
  sheet (stems and options only, shuffled), and run it with a model that has not seen `items.md`.
- No-text screen: answered "as a well-educated adult from general knowledge", without the page, and fixed in a
  scratch note before the page text was extracted.
- Page text: visible text of `page.html` with scripts and styles removed (Python `html.parser`), including headings,
  on-figure SVG text, figure captions, the "Figure n in words" long descriptions, data tables, details boxes
  (collapsed on the page, but in the DOM), the "Your turn" prompts and model answers, scope and sources.
- Readers (all invented):
  - **(a) Careful persona:** Mira, 31, freelance UX designer, no economics training (plan section 1.3); reads
    everything, does the prediction and the "Your turn" prompts, opens the details boxes.
  - **(b) Hurried reader:** reads headings, figures (on-figure labels and captions) and only the first sentence of
    each paragraph; skips the "in words" descriptions and collapsed details boxes; does not open the model answers.
  - **(c) Misconception holder:** holds **M4** ("a cost is money leaving my account; my own unpaid time and my
    savings cost nothing"). Chosen as the plan's main misconception because it is the persona's stated prior model
    (plan 1.3: "thinks of 'cost' as money that leaves her account") and the core-insight question (plan 1.2: "what
    does a choice really cost, if not the price you pay for it") is built against it; M1 (free = no cost) is its
    special case for a free ticket. The plan names no single main misconception, so this choice is the round's
    (assumption); M3 is the most chosen wrong answer among economists, not the persona's model. Reads at normal pace
    but interprets through M4.
- Scoring: transfer 0-4 (T4 = 1 only for A + b), retention 0-2, as in `items.md` section 0.

## 1. No-text screen (frontier model, simulated educated adult)

| Item | Answer | Key | Correct | Basis claimed | Likely answer of a lay adult without the model (assumption) |
|---|---|---|---|---|---|
| T1 predict | B | B | yes | textbook rule: a free option must beat the best alternative's net value; cinema net falls from $18 to $12 | A (the dearer alternative "costs more") |
| T2 why | B | B | yes | sunk-cost fallacy is widely known among educated adults | B; A for a reader with the sunk-cost effect (M5) |
| T3 apply | C | C | yes | standard implicit-cost exercise: $30,000 - $40,000 - $3,000 | B (salary counted, savings forgotten) or A |
| T4 two-tier | A + b | A + b | yes (pair) | net value of the other concert ($80 - $45) plus the forgone sale ($20) | C + c or B + a |
| R1 retention | B | B | yes | the textbook definition ("value of the best alternative forgone") is general knowledge | B or C |
| R2 retention | B | B | yes | forgone pay for one's own time is the stock example of an implicit cost; the stem's "Mira" is not needed | B |

No-text score: **transfer 4/4, retention 2/2.** Because of the contamination note, this score is an upper bound even
for a frontier model; the "lay adult" column is a guess, not data.

Open answer W (no text): "Whether she would earn more in a job, and what her own capital would earn elsewhere,
because the books do not charge her own time or money." Codes: correct model (economic profit), no misconception.

## 2. Simulated readers after the page

| Item | Key | (a) careful Mira | (b) hurried | (c) M4 holder |
|---|---|---|---|---|
| T1 predict | B | B (1) | B (1) | B (1) |
| T2 why | B | B (1) | B (1) | B (1) |
| T3 apply | C | C (1) | **B (0)** | **B (0)** |
| T4 two-tier | A + b | A + b (1) | A + b (1) | **B + a (0)** |
| **Transfer (0-4)** | | **4** | **3** | **2** |
| R1 | B | B (1) | B (1) | **C (0)** |
| R2 | B | B (1) | B (1) | B (1) |
| **Retention (0-2)** | | **2** | **2** | **1** |
| T4 part 1 alone | A | A | A | B |

Reasoning in character:

- **(a) Careful Mira.** **T1** scene 3 rule and Figure 3 ("worth it only if Clapton is worth more than this"): the
  threshold is the best other road's net value, $32 - $14 = $18 before, $32 - $20 = $12 after, so it goes down.
  **T2** scene 7 and the scene-8 prompt: the $400 is on every road. **T3** scene 6 waterfall (subtract the salary in
  the best other job) plus scene 5's definition of implicit costs ("your time, your equipment, your savings"):
  $30,000 - $40,000 - $3,000 = -$13,000. **T4** scene 7's last paragraph (keeping something saleable costs its sale
  value) plus scenes 3-4 (count the other road net, each piece once): $20 + ($80 - $45) = $55, reason b. **R1** scene
  3 quote "the value of the best alternative forgone". **R2** scene 5, the $25 hour.
  W sketch: "What her time and savings would earn elsewhere; the books leave out the road not taken." Codes: correct.
- **(b) Hurried reader.** **T1** Figure 3 labels ("cost of choosing Clapton: $10", "worth it only if Clapton is worth
  more than this") and Figure 4 ("$50 - $40"): the threshold is the other road's value minus its ticket, so a dearer
  ticket lowers it; B, with low confidence. **T2** scene 7 heading and Figure 7 ("Already spent is on every road, so
  it cannot tip the choice"). **T3** Figure 6 waterfall, which has a salary line but no line for the owner's capital:
  $30,000 - $40,000 = -$10,000, B. The only place the page names savings as an implicit cost is the second sentence
  of a scene-5 paragraph ("Notice the right-hand column. Implicit costs are what you give up by using ... your
  savings ..."), which this reader does not read. **T4** the net rule from Figure 4 gives $35 for the other concert;
  $35 is not offered, so the reader adds the $20 sale to reach $55 and then recognises reason b. Correct, but by
  elimination over the options, not from scene 7's resale point (the paragraph's first sentence, "Not everything
  Mira has paid for is sunk", does not carry the rule). **R1** heading of scene 3 and Figure 3 headline ("A free
  ticket still costs the best evening you give up"), plus scene 4's "$40 treats Dylan's ticket as the thing you
  lose" against C. **R2** Figure 5 label "on no receipt: $25, an hour of pay (implicit)".
  W sketch: "What a job would pay her, because the books don't include her salary." Codes: salary only, capital
  missing (partial M4).
- **(c) M4 holder.** **T1** thinks in cash: going to the museum now "saves" $20 instead of $14, so the museum needs
  to be worth less; B, right answer for a cash reason (the item cannot tell the two reasons apart). **T2** the page's
  scene 7 is explicit, and the $350 job is also cash; B. **T3** accepts from scene 6 that a job's salary is a
  comparison (it is cash she would receive), but keeps "my own savings cost nothing": B, -$10,000. **T4** counts the
  cash amounts in the stem: the $20 she would get and the $45 she would pay; B + a (the M2 option, reached from M4).
  **R1** reads the repeated "value" as a money price; picks C (low confidence; B and C differ in one word by design,
  items.md section 7). **R2** the $25 hour is drawn and labelled on the page; B.
  W sketch: "Whether a job would pay more than $36,000." Codes: salary only, capital and non-money value missing
  (M4, partial).

## 3. Items the no-text screen answered correctly (possibly non-discriminating)

All six items were answered correctly without the page: **T1, T2, T3, T4, R1, R2 are all flagged.** This follows the
README 5.2 expectation that a frontier model answers nearly every item from world knowledge, and here it is
additionally inflated by the key being seen (section 0). It is not a rewrite rule; the human no-text group (README
5.4) or the pilot ceiling rule (README 5.3) decides. Item-specific notes:

- **R2**: answerable from the stem alone ("pay she could have earned in the hour" is the textbook implicit cost; A is
  a receipt, C is last year's spending). Correct for every simulated reader and the no-text screen. Strongest
  candidate for a ceiling.
- **T2**: correct for every simulated reader and the no-text screen; the sunk-cost rule is widely known. Its
  discriminating power rests on readers with the sunk-cost effect (M5), whom no simulated reader held.
- **R1**: the definition is general knowledge in the form "value of the best alternative forgone"; only the M4
  reader's value/price confusion separates it.
- **T1**: all three readers correct, the M4 reader possibly for a cash reason; T1 does not separate the model from
  a cash intuition. `items.md` section 0 also cues T1's rule through T4's reason tier, which is why T4 comes last.
- **T3** and **T4**: these separated the readers here (hurried and M4 readers wrong on T3; M4 reader wrong on T4).

## 4. Observations

- **Scenes the hurried reader missed.**
  - Scene 5, savings as an implicit cost: carried only by the second sentence of a paragraph; Figure 5's table lists
    the owner's salary but not her capital; Figure 6's waterfall has no capital line. This cost the hurried reader
    T3. A page fix (for the pilot to confirm, not decided here): name savings in a figure label or a waterfall row.
  - Scene 7, resale value as a cost of keeping: the rule sits in the second sentence of the last paragraph and in no
    figure (Figure 8's map has no resale). The hurried reader got T4 right only because $35 is not an option; with
    $35 offered, the prediction is that this reader would choose it.
  - Scene 3's "staying home is not added" is carried by a Figure 3 label ("not counted: only the best alternative
    counts"), so it survived skimming.
  - Collapsed details boxes (scene 1 students, scene 3 caveat "best choice is made", scene 4 "Is $10 the only right
    answer?") and all "Your turn" model answers were skipped; none of the scored items depends on them.
- **The M4 reader** shows the page's strongest message (net value of the road not taken) not reaching the owner's
  own capital, and T4 drawing M4 toward the M2 option (cash amounts summed). The open answer W would code these
  readers' "salary only" answers as partial M4; W's coding table may need a "capital missing" code (assumption).
- **Retention vs transfer**: the hurried reader has full retention and 3/4 transfer; the M4 reader 1/2 and 2/4.
  Neither pattern is evidence; the README's "low transfer with high retention" reading applies only to human data.
- **Comparison with the heat-pump round** (`../../heat-pump/results/machine-round.md`): same model, same reader
  roles adapted, same contamination problem, here worse (key lines seen). Both rounds recommend a stripped item
  sheet before any further machine screen.
