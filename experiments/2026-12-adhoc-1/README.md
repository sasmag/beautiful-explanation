# Ad-hoc test 1: one page from one text, single lean pass

Date: 2026-12-03. Status: rendered once, checked once in headless Chromium, **not reviewed** (no plan review, no
research block, no review round, no reader test, no simulated reader).

## Purpose

See how much of the quality from the first experiment ([2026-12-first-four](../2026-12-first-four/README.md))
survives when a page is made in one pass from what the wiki says, without the owner's plan review, research blocks
and two review rounds. The main output is the list of places where the wiki was silent or ambiguous
([section 5](#5-where-the-wiki-was-silent-or-ambiguous)).

## 1. Files

| File | What |
|---|---|
| [input.md](input.md) | Wikipedia "Base rate fallacy", revision 1389274478 (latest edit 20:09, 2 December 2026), lead + "False positive paradox" + "Example 1: Disease", 898 words, paragraphs labelled P1-P10, CC BY-SA 4.0 attribution |
| [plan.md](plan.md) | analysis, core insight, misconception, patterns with reasons, storyboard, figure specs, two interactive elements, claims ledger |
| [page.src.html](page.src.html) | page source with the two `data-inline` links to the shared page system |
| [page.html](page.html) | the self-contained page (195 KB; built with `../2026-12-first-four/shared/inline.py`) |

The revision id came from the article's `action=info` page; the MediaWiki API answered with a rate-limit message.

## 2. Wiki pages used

- Process: [text-to-explanation pipeline](../../wiki/processes/text-to-explanation-pipeline.md) (steps 1-5 and the
  skim rule), [quality rubric](../../wiki/processes/quality-rubric.md) (used as a checklist while writing, not as a
  review).
- Catalogue: [pattern catalogue and selection guide](../../wiki/patterns/README.md).
- Pattern pages read: [wrong model made to fail](../../wiki/patterns/wrong-model-made-to-fail.md),
  [predict, then reveal](../../wiki/patterns/predict-then-reveal.md),
  [unit pictogram chart](../../wiki/patterns/unit-pictogram-chart.md),
  [contrasting cases](../../wiki/patterns/contrasting-cases.md),
  [input-output figure](../../wiki/patterns/input-output-figure.md),
  [reactive sentence](../../wiki/patterns/reactive-sentence.md),
  [flagged simplifications and sources](../../wiki/patterns/flagged-simplifications-and-sources.md) (How it works only).
- Raw note found by grep: [Mosca, Ottley and Chang 2021](../../raw/experiment-research/mosca-ottley-chang-2021-interaction-bayesian-reasoning.md)
  (icon arrays for Bayesian problems; the only place the wiki touches this content type).
- Page system: [shared README](../2026-12-first-four/shared/README.md), `template.html`, `page-system.css`
  (selectors only), `inline.py`.

## 3. Patterns chosen and why

| Pattern | Where | Why |
|---|---|---|
| Predict, then reveal (+ concrete hook) | scene 1 | a definite, counter-intuitive number; the tempting answer (95 %) is the misconception the input itself names (P9, P10). Guess and truth drawn on one 0-100 scale, skip button, no-JS path |
| Unit pictogram chart (1 dot = 1 person) | Figs 1-3 | the input already reasons in expected counts per 1,000; counts make the denominator (the 69 positives) visible |
| Annotate the finding | all figures | figure titles state the count or share; direct labels in the entity's colour |
| Contrasting cases + small multiples, shared scale | Fig 3 | the input's populations A and B differ in exactly one feature (share infected) |
| Wrong model made to fail | scene 4 | belief voiced as a belief ("It feels as if a test carries one accuracy"), heading states the correct rule, town A vs B makes it fail |
| Slider becomes axis / input-output figure + reactive sentence | Fig 4 | "depends on" content with the formula in the input; the curve shows all prevalences, the slider places the reader's own case and a sentence recomputes |
| Main line plus details | end | names (base rate, prosecutor's fallacy), the exact crossing, the camera example kept off the main line |
| System patterns | all | accent on grey (two hues: infected = c1, healthy-but-positive = c2, rest grey), colour-coded vocabulary, layered figure description, claims ledger |

Rejected: a Bayes formula (not in the excerpt; abstract before concrete), a bounded analogy (none needed), a third
1,000-dot grid driven by the slider (would repeat Figs 1 and 3).

## 4. Browser check (once, then fixed)

Headless Chromium, 1280 × 900 and 390 × 844, deviceScaleFactor 1. Final state: no console errors or warnings, no
network requests, no horizontal overflow, 62 characters per line at 1280 px and 41 at 390 px, smallest figure text
12.9 px (desktop) and 12.4 px (phone). Main-line text (without ledger, descriptions, details and SVG): 944 words,
against 898 words of input.

Fixed after the first look: Fig 4 on the phone (the 1.5× figure-text scale made the curve run through the y-axis
title, the two "0 %" labels collide and the axis title touch the ticks; title moved above the plot, x "0 %" dropped);
coloured `<tspan>`s in Fig 3 rendered in ink (the page system styles `svg text.c1` but not `tspan.c1`; page CSS
added); Fig 3 titles said "93 % right", which reads as the test's accuracy, the very misconception the page refutes
(now "93 % of positives real"). Not fixed (known, unreviewed): Fig 3 repeats Fig 1's town B grid; the page is longer
than its input; dot radius on the phone is about 2.3 px.

## 5. Where the wiki was silent or ambiguous

Each item: what I needed, what the wiki says, what I decided.

1. **No pattern for conditional-probability content.** The selection guide has rows for quantity, concept and
   comparison, but nothing for "probability of A given B": natural frequencies, icon arrays, frequency trees, 2 × 2
   tables. [Unit pictogram chart](../../wiki/patterns/unit-pictogram-chart.md) is about "memorable counts", not about
   a part of a part (positives inside a population). The only trace is the Mosca et al. raw note, which says the base
   design of an icon array (grouped, aligned, randomized) changed results, but the wiki does not say which design to
   use. Decided: grouped, 10 × 10 blocks, filled block-first from the top left, then a zoom on the positives only.
2. **Prompt first vs finding in the title.** The rubric names the tension (A1/B9/C9 vs E5) and the experiment notes
   say "neutral titles" fixed spoiled prompts, but no rule says where the finding goes on a page that opens with a
   prediction, or whether a neutral title passes the skim test. Decided: neutral H1 and standfirst; the finding in
   the first H2 after the prompt and in every later heading.
3. **No ledger status for computed values.** Statuses are input / added / assumption / invented. The curve, the
   slider sentence and the exact 4.76 % crossing are computed from the input's formula; they are neither quoted nor
   added. Decided: status "input" with "computed on this page" in the source column. A status "derived" with the
   formula would be clearer.
4. **Contradiction inside the input.** The schema says contradictions *between* sources go on the page; nothing
   covers an input that is approximate by its own numbers (P4's rule "prevalence lower than the false positive rate":
   at 4.9 % there are still more true than false positives; exact crossing 0.05/1.05 = 4.76 %). The `simplified` flag
   is defined for the page's own simplifications. Decided: "about 5 %" in the main line, a `simplified` flag, the
   exact value in the details box and the ledger.
5. **Invented prompt options.** Predict-then-reveal asks for distractors from documented misconceptions "else
   (assumption)"; owner decision 3 says explanatory devices get no flag. A made-up middle option (70 %) is neither a
   documented misconception nor clearly a "device". Decided: no flag on the page, ledger row "invented".
6. **Accent colour already bound.** The page system's `--accent` equals `--c2-mark` and is the colour for thresholds.
   When c2 is bound to an entity (here: false positives), the shared README does not say what a threshold uses.
   Decided: ink-soft dashed line with a text label. (System-level.)
7. **`tspan` colour binding missing from the page system.** Coloured words inside an SVG sentence need
   `svg tspan.cN`; only `svg text.cN` exists. Added in page CSS. (System-level.)
8. **No floor for mark size.** The rubric and shared README set a floor for figure text (12 px) but none for marks.
   A 1,000-dot array in a column figure gives dots of about 2.3 px radius at 390 px. Decided: kept, unverified on
   readers; a phone twin with fewer dots per row would be the alternative.
9. **Repeating a panel for a contrast.** C2's removal test and the defect class "figure repeats a neighbour" pull
   against small multiples, which need the earlier case beside the new one (Fig 3 repeats Fig 1's town B). The wiki
   does not say when a repeat is legitimate. Decided: kept the repeat.
10. **No lean variant of the pipeline.** The pipeline has gates (plan review, simulated reader, two reviews) but no
    rule for which steps are mandatory in a single pass, no length budget (D6 asks "could 10 % be cut" but gives no
    target relative to the input; this page is longer than its input), and no scene or figure budget. Check
    questions are to be kept "out of the generator's later context", which is impossible when one agent writes plan
    and page. Decided: wrote them in the plan, did not use them.
11. **Licence and naming of the source on the page.** Nothing in the wiki covers the licence of input texts or
    attribution on a page made from a CC BY-SA text (ShareAlike applies to the adaptation), and D2 bans "the input"
    but does not say how the page should refer to its source in prose. Decided: attribution and licence in the
    footer and ledger intro, page shared under CC BY-SA 4.0, prose says "Wikipedia's article" once (scope line) and
    once in the details box.
12. **Reveal drawing unspecified.** Predict-then-reveal says to draw the guess against the truth, but gives no form.
    Decided: a 0-100 % scale with a dashed guess mark and a solid truth mark inside the reveal.
13. **Health topic, advice-like close.** The last heading ("ask how common the condition is among those tested")
    is practical advice on a health test. The wiki has no guidance on risk communication or on when an explanation
    needs a "not medical advice" line. Decided: no disclaimer; the scope line says the test is idealised and the
    numbers are not from a real test.
14. **Build sources for repetitive marks.** The pipeline says to keep build sources in the repository; this task
    said hand-written SVG and scripts outside the repo. Decided: no generator at all; the dot arrays are SVG
    `<pattern>` tiles filled by a few `<rect>`s, so `page.src.html` is the whole source. Only the curve path was
    computed once (formula in the ledger, C10). This trick is not in the wiki.

## 6. Effort

About 37 tool calls in this session (file reads, two fetches, writes, one build, three screenshot runs, one
round of fixes). No token count was logged.
