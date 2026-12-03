---
title: Predict, then reveal
type: pattern
tags: [strategy, interaction, prediction, retrieval, all-formats]
sources: [raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/case-evolution-of-trust.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/explanation-structure/rozenblit-keil-2002-illusion-of-explanatory-depth.md, raw/other-traditions-and-critiques/wagenschein-aeschlimann-meschede-2021-socratic.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/explanation-structure/zemla-corral-2024-mechanistic-framing.md]
updated: 2026-12-03
---
# Predict, then reveal

Merges "Prediction before reveal (Place Your Bets)", "Predict, then reveal", "Three-way choice opener",
"Prediction gate against fluency", "Spoken-ideas collection step" and the prediction half of
"Predict, reveal, refute".

## Intent
Have the reader commit to a guess (a number, a choice, a drawn line, a sentence) before showing the
answer, then show guess and truth together with one sentence explaining the gap.

## When to use / when not
- Use when a claim has a definite, non-obvious answer and the reader plausibly holds a wrong or vague
  prior: quantities, trends, which-option-wins, what-happens-next.
- Use after a polished diagram as a "what if" check, because fluent text and diagrams produce an
  illusion of understanding.
- Not for open questions (use [branching scenario](branching-scenario.md) or discussion) and not where
  the reader has no basis for any guess (a blind guess is noise; assumption).
- Avoid making the reader feel foolish: feedback stays friendly whichever way the guess went.

## How it works
1. Pick the claim; phrase the question; offer options whose wrong answers are real misconceptions (a
   three-way choice where the popular answer is wrong works well).
2. Choose the input: number field, buttons, draw-the-line, or (low-tech) "write down your guess".
3. Hide the answer until commitment.
4. Reveal guess and truth in the same frame; one sentence on why the gap exists; if the wrong option was
   a misconception, continue with [wrong model made to fail](wrong-model-made-to-fail.md).
5. Optionally refer back later ("you bet on X...").

## Exemplars
- NYT Upshot "You Draw It": readers draw a trend line before the data appears (described via Case and
  Hohman et al.; story pages not opened).
- [The Evolution of Trust](../entities/evolution-of-trust.md): bet on which strategy wins (https://ncase.me/trust/).
- [Parable of the Polygons](../entities/parable-of-the-polygons.md): "run this simulation a few times. what happens?" (https://ncase.me/polygons/).
- Sanderson's praised entries: which path does a ball take when the rope is released? (three-way choice;
  [motivation](../concepts/motivation-macro-and-micro.md)).
- Wagenschein classrooms collect pupils' own spoken expectations before the experiment
  ([genetic, Socratic, exemplary teaching](../concepts/genetic-socratic-exemplary-teaching.md)).

## Evidence
- Hohman et al. report that visualisations used as prediction prompts improve recall (Kim, Reinecke and
  Hullman, CHI 2017, identified from the reference list); showing other readers' predictions was not shown
  to help ([prediction before reveal](../concepts/prediction-before-reveal.md)).
- Brod (2021): predicting is a retrieval-based strategy; surprise at unexpected outcomes boosts memory
  (same page; restricted to simple declarative material).
- Related pooled estimates: practice testing g = 0.50-0.70, self-explanation g = 0.55
  ([retrieval practice](../concepts/retrieval-practice-and-desirable-difficulties.md),
  [self-explanation](../concepts/self-explanation.md)); in [ICAP](../concepts/icap-framework.md) terms a
  prediction turns an active widget into a constructive one.
- Illusion of explanatory depth (Rozenblit and Keil 2002, full paper read 2026-12-03): university students
  rated their understanding of devices and natural phenomena lower after writing a step-by-step explanation
  and did not drop further after a diagnostic question; independent raters agreed with the lower ratings.
  No drop for procedures or narratives. Evidence that explaining deflates overconfidence, not that
  prediction prompts raise learning (that is Hohman, Brod, retrieval literature above). Zemla and Corral
  2024 add that mechanistic questions deflate the rating, functional ones do not
  ([illusion of explanatory depth](../concepts/illusion-of-explanatory-depth.md)).
- Both the explorable and the newsroom camps endorse this one interaction type
  ([strand: data storytelling](../syntheses/strand-data-storytelling.md)).

## Generating it from text
Scan the input for quantitative, comparative or counter-intuitive claims. For each candidate: write the
question, the input type, two or three distractors drawn from documented misconceptions (else mark
"(assumption)"), the true answer with its source, and one gap sentence. Limit to a few per piece, placed at
load-bearing points; the true answer must be computed or quoted, never estimated by the model.

## Fits
Interactive HTML: input then reveal, native. Static page: question, then the answer after a visual break
or behind a fold. Slides: question slide, pause, reveal slide.

## Related patterns
[Wrong model made to fail](wrong-model-made-to-fail.md) · [Concrete hook](concrete-hook.md) ·
[Self-explanation and recall prompts](self-explanation-and-recall-prompts.md) ·
[Input-output figure](input-output-figure.md)
