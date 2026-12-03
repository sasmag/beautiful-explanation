---
title: Prediction before reveal
type: concept
tags: [explorable-explanations, interaction-pattern, learning-science, self-explanation]
sources: [raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/case-evolution-of-trust.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/learning-science/tversky-2002-animation-can-it-facilitate.md, raw/experiment-research/kim-reinecke-hullman-2017-explaining-the-gap.md, raw/experiment-research/rogha-2024-elicitation-recall-news-visualization.md, raw/experiment-research/belief-elicitation-follow-ups-2017-2025.md, raw/experiment-research/crouch-2004-and-hegarty-2003-predict-before-observing.md, raw/experiment-research/brod-2018-and-theobald-brod-2021-prediction-and-surprise.md, raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md]
updated: 2026-12-03
---
# Prediction before reveal

Ask the reader to commit to an answer before showing it. [Nicky Case](../entities/nicky-case.md)
calls the pattern "Place Your Bets"; the research literature frames it as belief elicitation and
self-explanation.

## Mechanism
"Learning requires thinking. That's why simply giving someone 'the answer' often fails." Building a
full puzzle for every point is impractical, so do the next best thing: "give them the answer, but
only after they've wrestled with the question." Committing to a guess forces the reader to consult
their current model; the gap between guess and reality makes the answer land - Case reports their
own "holy-crap moment" at having underestimated the opioid epidemic in a You Draw It chart. It is
also the cheapest way to make a reader "love the question" (the Strogatz point Case quotes: teaching
fails when it answers questions the student has not thought to ask).

## Forms seen in the sources
- **Draw the line**: the reader completes a trend line, then the real data is drawn over it (NYT
  Upshot "You Draw It" series).
- **Pick the winner**: bet on which strategy wins a tournament; the result text refers back to the
  bet ([The Evolution of Trust](../entities/evolution-of-trust.md)).
- **Estimate a number**, then compare ([The Pudding](../entities/the-pudding.md)'s Birthday Paradox, as cited by Case).
- **Low-stakes quiz with feedback** after a section (Hohman et al., under the testing effect).
- **Run it and see**: "run this simulation a few times. what happens?" - an implicit prediction
  ([Parable of the Polygons](../entities/parable-of-the-polygons.md)).

## Evidence
Hohman et al. report: self-explanation has a positive effect on learning; a study of visualisations
as prediction prompts found they encourage self-explanation and improve recall; adding the
predictions of *other* readers was not shown to improve recall; quizzes improve later recall (testing
effect), more so with feedback and when repeated over time. The prediction study is Kim, Reinecke and Hullman,
"Explaining the gap: Visualizing one's predictions improves recall and comprehension of data" (CHI 2017), read in
full on 2026-12-03 (details below).

**Kim, Reinecke and Hullman 2017, read in full**
([note](../../raw/experiment-research/kim-reinecke-hullman-2017-explaining-the-gap.md)). 378 crowd workers, nine
between-subject conditions, voting data (12 values). With a chart, predicting some values and then seeing the
prediction drawn against the data lowered later recall error by 2.3-4.1 percentage points; adding a written
explanation of the gap or automatic feedback also improved recall of the trends. With the same data as text,
predicting had no effect, and only writing explanations helped. With unfamiliar data, predicting alone no longer
helped (predict plus explain or plus feedback did); with familiar data nothing helped. Readers' recalled values leaned
toward their own predictions. The outcome was recall of data after a three-minute distraction, not transfer: the
"comprehension" in the title means recalling trends.

**What later and other studies add** (RB2, 2026-12-03):

- **No recall benefit in a larger news-article test.** Rogha et al. 2024 (Prolific, N = 306 and 320): drawing or
  categorizing a trend before seeing it in a news article raised surprise but did not lower recall error against no
  elicitation ([note](../../raw/experiment-research/rogha-2024-elicitation-recall-news-visualization.md)). Other
  follow-ups agree on more surprise and attention to the gap, with mixed effects on recall, judgement and attitudes;
  belief elicitation reduced false discoveries in one analysis task and narrowed exploration in another
  ([note](../../raw/experiment-research/belief-elicitation-follow-ups-2017-2025.md)).
- **Predicting before observing a mechanism.** Students who predicted a demonstration's outcome understood the
  concept better than those who only watched, who did no better than students who saw no demonstration (Crouch et
  al. 2004). Questions that required predicting a machine's behaviour from static diagrams improved comprehension,
  while animation did not beat static diagrams (Hegarty et al. 2003)
  ([note](../../raw/experiment-research/crouch-2004-and-hegarty-2003-predict-before-observing.md); abstracts, no
  effect sizes seen).
- **Surprise is the mechanism.** Predicting raised surprise and learning for expectancy-violating outcomes; in
  children, predicting before a conflicting outcome revised misconceptions more than a control (d = 0.56)
  ([note](../../raw/experiment-research/brod-2018-and-theobald-brod-2021-prediction-and-surprise.md)).
- **A prompt is also a prequestion.** Prequestions raise later performance on the questioned material (g = 0.54) and
  hardly on anything else (g = 0.04), so a prediction prompt mainly helps test items close to it
  ([prompt-item overlap](prompt-item-overlap.md)).

**Conditions that the evidence attaches to the benefit.** The reader holds a confident wrong or vague prior (a gap
to be surprised by); the gap is shown, preferably drawn in the figure next to the truth rather than only stated in
text; the prompt is followed by feedback or a request to explain the gap, especially when the topic is unfamiliar; and
the reveal explicitly corrects the wrong guess, because guesses anchor recall. Expected size when these hold: small
to moderate on material close to the prompt, about zero elsewhere (assumption drawn from the studies above; no study
measured transfer from a single prompt on a reading page).

**Added from the learning-science strand.** Brod (2021, a theory review restricted to simple
declarative material) treats predicting as a retrieval-based learning strategy in its own right:
committing to a prediction increases surprise at an unexpected answer, which draws attention to
the correct answer; a follow-up found memory boosted most for highly unexpected outcomes
(raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md). Related pooled
estimates: self-explanation g = 0.55, practice testing g = 0.5-0.7
([self-explanation](self-explanation.md),
[retrieval practice](retrieval-practice-and-desirable-difficulties.md)). In
[ICAP](icap-framework.md) terms, a prediction turns an "active" widget into a "constructive" one.
Tversky et al. (2002) note that prediction alone is known to help and was a confound in early
pro-animation studies ([animation versus static graphics](animation-versus-static-graphics.md)).

## When to use / when not
Use when there is a definite answer and the reader plausibly holds a wrong or vague prior. Case's
fit statement: "teaching topics with a clear right or wrong answers". Not for open questions (use
role play) and not when the reader has no basis for any guess - a blind guess is noise (assumption).
Avoid making the reader feel foolish: Trust's feedback is playful whichever way the bet went.

## Generating it from text
Find claims in the source that are quantitative, comparative or counter-intuitive. For each: phrase
the question, choose the input form (number, choice, drawn line), keep the answer hidden until
commitment, then show guess and truth together with one sentence explaining the gap. Draw the reader's guess in the
figure next to the truth (Kim et al. found no benefit when the gap was only given in text), and follow the reveal
with one "why is it different?" line or explicit feedback.

## Fits
Interactive HTML: input then reveal. Static page: question in the text, answer after a visual break
or behind a fold. Slides: question slide, pause, reveal slide - no technology needed (assumption).

Related: [Explorable narrative structure](explorable-narrative-structure.md),
[Mnemonic medium](mnemonic-medium.md) (prompts after reading, for retention rather than surprise),
[Prompt-item overlap](prompt-item-overlap.md) (why a prompt inflates test items close to it),
[Learner control and interactivity evidence](learner-control-and-interactivity-evidence.md).
