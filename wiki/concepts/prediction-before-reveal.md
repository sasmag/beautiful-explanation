---
title: Prediction before reveal
type: concept
tags: [explorable-explanations, interaction-pattern, learning-science, self-explanation]
sources: [raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/case-evolution-of-trust.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/learning-science/tversky-2002-animation-can-it-facilitate.md]
updated: 2026-12-02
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
effect), more so with feedback and when repeated over time. The prediction study is, per the article's reference list, Kim, Reinecke and Hullman, "Explaining the
gap: Visualizing one's predictions improves recall and comprehension of data" (CHI 2017); the match between
claim and reference is by position in the text (the article's inline citations are not numbered), so
verify before quoting effect sizes, which are not given.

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
commitment, then show guess and truth together with one sentence explaining the gap.

## Fits
Interactive HTML: input then reveal. Static page: question in the text, answer after a visual break
or behind a fold. Slides: question slide, pause, reveal slide - no technology needed (assumption).

Related: [Explorable narrative structure](explorable-narrative-structure.md),
[Mnemonic medium](mnemonic-medium.md) (prompts after reading, for retention rather than surprise).
