# Plan: base rate fallacy (ad-hoc test 1, lean single pass)

Input: [input.md](input.md) (Wikipedia "Base rate fallacy", revision 1389274478, CC BY-SA 4.0; paragraphs P1-P10).
Process: steps 1-5 of the [text-to-explanation pipeline](../../wiki/processes/text-to-explanation-pipeline.md),
no plan review, no research block, no review round. Page system:
[shared README](../2026-12-first-four/shared/README.md).

## 1. Analysis

- **Content type**: quantity/data (a surprising number) carried by a concept (base rate) with a documented
  misconception; selection guide rows "Quantity / data" and "Concept" ([pattern catalogue](../../wiki/patterns/README.md)).
  Reader need: understanding. The input's model is fully simulatable: two inputs (share infected, false positive
  rate), no misses, expected counts (P6, P8).
- **Reader**: an adult without statistics training who reads health news or has just been told a screening test was
  positive. Knows percentages, not conditional probability. About 6 minutes. Target: can say why the same test is
  usually right in one group and usually wrong in another, and asks "how common is it among people like me?".
- **Core insight** (one sentence, with a verb): *How much a positive result means depends on how common the
  condition is in the tested group: the same test is right for 93 % of positives where 40 % are infected and for
  29 % where 2 % are infected.* Question it answers: "My test is positive; how likely am I to be infected?"
- **Misconception** (sourced, not generated): a test that is "95 % accurate" (5 % false positives) makes a positive
  result about 95 % likely to be right (P9 "appears to be '95% accurate'", P10 "confusion of the posterior ... with
  the prior probability of receiving a false positive", P5 experience from a high-prevalence population).
- **Unpacked terms**: base rate = prevalence = share of the tested group that has the condition (P1, P4);
  false positive = healthy but tested positive (P3); true positive; "accuracy" here means the false positive rate
  only (the input's test never misses).
- **Model**: infected = N·p; false positives = N·(1-p)·0.05; chance a positive is right = infected / (infected +
  false positives) (P6-P9).
- **Contradiction found in the input**: P4 says more false than true positives occur "when the prevalence ... is
  lower than the test's false positive rate". With the input's own numbers this is approximate: at 4.9 % prevalence
  there are 49 true and 47.55 false positives. The exact break-even here is p = 0.05/1.05 = 4.76 % (computed). The
  page states the rule as "roughly" and gives the exact value in a detail box, flagged *simplified*.
- **Opportunity scan**: counts in a population (icon array), the positive pile (part of whole), two populations
  (comparison), all prevalences at once (curve).

## 2. Strategy and patterns

| Scene | Pattern | Why | Rejected |
|---|---|---|---|
| 1 | [predict, then reveal](../../wiki/patterns/predict-then-reveal.md) + [concrete hook](../../wiki/patterns/concrete-hook.md) | definite, counter-intuitive number; the popular answer (95 %) is the input's misconception | answer-first headline: would spoil the prompt (E5) |
| 2-3 | [unit pictogram chart](../../wiki/patterns/unit-pictogram-chart.md) (1 dot = 1 person), [annotate the finding](../../wiki/patterns/annotate-the-finding.md) | the input already reasons in counts of 1,000 people; counts make the denominator visible | formula first (Bayes): not in this excerpt, abstract before concrete |
| 4 | [contrasting cases](../../wiki/patterns/contrasting-cases.md) + [small multiples, shared scale](../../wiki/patterns/small-multiples-shared-scale.md) + [wrong model made to fail](../../wiki/patterns/wrong-model-made-to-fail.md) | the input's A/B pair differs in exactly one feature (share infected); the belief "a test has one accuracy" fails across them | bounded analogy: no analogy in the input, and counts suffice |
| 5 | [input-output figure](../../wiki/patterns/input-output-figure.md) / [slider becomes axis](../../wiki/patterns/slider-becomes-axis.md) + [reactive sentence](../../wiki/patterns/reactive-sentence.md) | "depends on" content with a known formula; the curve shows every prevalence at once, the slider puts the reader's own case on it | full 1,000-dot grid redrawn by the slider: a third grid repeats Figs 2 and 4 |
| all | system patterns: accent on grey, colour-coded vocabulary, main line plus details, flagged simplifications and sources, layered figure description | default per catalogue | |

**Check questions** (backward design; not used for testing in this step):
1. A test never misses and wrongly flags 1 in 100 healthy people. Among 10,000 people, 10 are infected. About how
   many positives are real? (10 of about 110, so about 1 in 11.)
2. The same test is used first in a hospital ward, then in a mass screening of the public. Where is a positive result
   more trustworthy, and why?
3. True or false: "The test is 95 % accurate, so my positive result is 95 % likely to be right." Explain.

## 3. Storyboard (one new thing per scene)

Entities and colours: **infected** = c1 blue (they all test positive, so infected = true positives here);
**healthy but positive** (false positives) = c2 vermillion; healthy and negative = grey context. No other hue.
The page's 50 % line uses ink, not the accent, because the accent token equals c2.

| # | Claim (heading true on its own) | New thing | Visual | Connective |
|---|---|---|---|---|
| 0 | Title (neutral, E5): "What a positive test result tells you". Standfirst names the question. Scope line. | the question | none | |
| 1 | Prompt: test never misses, flags 5 % of healthy people; 2 in 100 infected; you test positive: about 95 %, about 70 %, about 30 %? Reveal: 29 %, guess and truth drawn on one 0-100 scale. | the reader's own guess | reveal scale | *but* the obvious answer is wrong |
| 2 | "Of 1,000 people tested, 20 infected and 49 healthy people test positive" | counting people instead of percentages | Fig 1: 1,000 dots, grouped | *therefore* count the positives |
| 3 | "Only 20 of the 69 positive results are real: 29 %" | the positive pile as the denominator | Fig 2: the 69 positives alone | *because* 5 % of a big group beats all of a small group |
| 4 | "The test did not change; the share of infected people did" (refutation: belief first, marked as belief) | prevalence changes the answer | Fig 3: town A and town B, same grid | *but* in town A the same test is right 93 % of the time |
| 5 | "Below roughly 5 % infected, most positives are false" | all prevalences at once; the reader's own case | Fig 4: curve 0-50 %, A and B marked, slider marker | *therefore* ask how common it is |
| 6 | Details box: names (base rate, prevalence, false positive, precision, prosecutor's fallacy), the exact 4.76 %, the camera example | names last | none | |

## 4. Figure specs

- **Fig 1** (w-column, viewBox 630): 50 × 20 dots in 10 × 10 blocks, filled row-major: 20 blue, 49 vermillion,
  931 grey. Right-aligned labels below with counts. Title states the counts.
- **Fig 2** (w-narrow/column): 69 dots, 23 per row, 3 rows; blue first. Brackets "20 infected", "49 healthy";
  finding annotation "20 of 69 = 29 %".
- **Fig 3** (w-column): two grids (town A 40 %: 400 / 30 / 570; town B 2 %: 20 / 49 / 931) stacked, same dot size,
  same order; each with its "right for X % of positives" label.
- **Fig 4** (w-column): x share infected 0-50 %, y chance a positive is right 0-100 %; curve p/(p+0.05(1-p));
  dashed ink line at 50 %; points A (40 %, 93 %) and B (2 %, 29 %); slider-driven marker; reactive sentence below
  the slider with counts per 1,000.
- All figures: role="img", title, caption, collapsed description with data table.

## 5. Interactive elements (two)

1. Prediction (scene 1), three buttons, a skip button, reveal with guess and truth on one scale; no-JS: question, then answer.
2. Slider "share infected" 0.5-50 %, step 0.5, default 2 % (the finding), driving the Fig 4 marker and one sentence.
   No-JS: the static curve with A and B carries the point.

## 6. Claims ledger

| ID | Claim | Status | Source |
|---|---|---|---|
| C1 | Base rate fallacy = ignoring the base rate (general prevalence) in favour of case-specific information | input | P1 |
| C2 | Also called base rate neglect / bias; prosecutor's fallacy in law (Thompson and Schumann 1987) | input | P1, P2 |
| C3 | Test: false positive rate 5 %, false negative rate zero | input | P6 |
| C4 | Town B: 1,000 people, 2 % infected → 20 true positives, 49 false positives, 931 true negatives | input | P8 |
| C5 | In B, 20 of 69 positives are infected: 29 % | input | P9 |
| C6 | Town A: 40 % infected → 400 true, 30 false positives, 570 negatives; over 93 % | input | P6, P7 |
| C7 | A test that "appears to be 95 % accurate"; confusing the two probabilities is a natural error | input | P9, P10 |
| C8 | Experience from a high-prevalence group misleads in a low-prevalence group | input | P5, P10 |
| C9 | Below roughly the false positive rate, more false than true positives | input, flagged simplified | P4; exact break-even 4.76 % computed (C10) |
| C10 | Exact break-even 0.05/1.05 ≈ 4.76 % for this test; curve values for other prevalences | input (computed from P6/P8 formula) | computed here |
| C11 | Camera example: 99 % accuracy, 10,000 people a day, mostly innocent | input | P3 |
| C12 | "About 70 %" option in the prompt | invented | distractor, not a claim |
| C13 | Typeface Literata, SIL OFL 1.1 | added | shared README, fonts/OFL.txt |

No fact is added from outside the input except C13.

## 7. Render spec

Shared page system v1 (Literata, tokens), `inline.py`, one file `page.html`; source `page.src.html` kept. Checks:
headless Chromium at 1280 × 900 and 390 × 844, console errors, no overflow, figure text ≥ 12 px.
