---
title: "Explaining the Gap: Visualizing One's Predictions Improves Recall and Comprehension of Data"
author: Yea-Seul Kim, Katharina Reinecke, Jessica Hullman
year: 2017
url: https://doi.org/10.1145/3025453.3025592
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
CHI 2017 paper (University of Washington). Full text read from the authors' copy at
https://mucollective.northwestern.edu/files/2017-ExplainingTheGap-CHI.pdf (the ACM PDF returned 403). Tests whether
asking people to predict data before seeing it, to self-explain it, or both, improves later recall of the data, and
whether this differs when the data are shown as a chart or as text. Research block RB2 of the first experiment
(`experiments/2026-12-first-four/README.md`, section 4).

## Key points
- **Conditions.** Five elicitation techniques: None (examine the data several times), Explain-Only (type
  self-explanations while viewing), Predict-Only (predict omitted data, then see prediction against data),
  Predict-Explain (predict, then explain the gap in writing), Predict-Feedback (predict, then textual and visual
  feedback on the gap: direction of the error, "You guessed 66%, but the true answer is 23%", and a pattern statement
  when violated). Crossed with modality (visualization vs text), except Predict-Feedback, which had no text version:
  9 between-subject conditions. Participants who did not predict retyped a paragraph about US elections so that
  interaction time was similar.
- **Material and sample.** Percentage of Hispanic, White and Black voters voting Republican in 2008 by two income
  levels, for Colorado and Connecticut (12 data points). Chosen in a pre-survey of 100 Mechanical Turk workers as
  neither clearly familiar nor unfamiliar. Main study: 378 Mechanical Turk workers, 42 per condition (from a power
  analysis on pilots), paid $1.50; mean time 19.4 minutes. Predict conditions predicted one of three groups.
- **Outcome.** After a three-minute paper-folding distractor task, participants recalled all values in the same
  modality. Dependent variables: absolute error per recalled value and "trend error" (difference between recalled and
  true slope). The "comprehension" in the title is this trend recall; there is no transfer or inference test.
- **Visual conditions (main dataset).** All four techniques lowered absolute recall error against None-Vis:
  Predict-Explain -4.08 percentage points (t = -4.02), Predict-Feedback -3.54, Explain-Only -3.52, Predict-Only -2.30
  (p < .05). No difference among the four techniques. Only Predict-Explain (-2.06) and Predict-Feedback (-2.79)
  lowered trend error.
- **Text conditions.** Only Explain-Only-Text lowered absolute error (-2.00, p < .05). Predict-Only and
  Predict-Explain in text had no effect on absolute or trend error. Overall, absolute errors were 3.76 points (36%)
  higher with charts than with text.
- **Spread beyond the predicted points.** Although only one group was predicted, recall error fell across all data
  points, and self-explanations mentioned the other groups.
- **Anchoring.** For 75.9% of predicted data points, the recalled value was biased in the same direction as the
  prediction (weak correlation of predicted and recalled values, R^2 = 0.176).
- **Self-explanation quantity and quality** (coded after Chi) did not predict recall.
- **Replications (visual conditions only).** Low-familiarity dataset (mouse blood glucose): Explain-Only (-1.78),
  Predict-Explain (-1.27) and Predict-Feedback (-1.31) lowered absolute error; Predict-Only did not (t = -1.43,
  p = .152); no trend effects. High-familiarity dataset (fast-food calories): no effect of any technique. The authors
  suggest the initial gap was too small, and that with unfamiliar data a prediction needs reinforcement (an explain
  prompt or feedback) to work.
- **Design space.** What to predict (values, categories, clusters, model outcomes); contextualization (reference
  marks shown before predicting; axis range: with a full 0-100% axis, guesses drifted to the middle of the range);
  feedback (accuracy, direction, granular; visual or visual plus text expected to work better than text; animating
  the user's marks to the true positions suggested). Social feedback (others' predictions) should come after the
  user's own prediction.
- **Limitations named by the authors.** One data structure, 12 points, one predicted group, contextualization not
  varied.

## Short quotes (optional, each < 40 words)
- "We observed no effect from the Predict-Explain and the Predict-Only techniques in the text modality conditions
  when we compared them to the None-Text condition"
- "This suggests that a designer need not require a user to predict every data point in the visualization to engage
  users with the entire dataset."

## Why it matters for this wiki
It is the only study behind the claim, repeated from Hohman et al., that prediction prompts improve recall
([prediction before reveal](../../wiki/concepts/prediction-before-reveal.md)). Read in full, it supports a narrower
claim: predicting, then seeing the gap drawn in a chart, improved immediate recall of the shown values by 2-4
percentage points for moderately familiar data; it did not help when the gap was shown in text or when the data were
familiar, and predicting alone failed with unfamiliar data. It measured recall of data, not understanding of a
mechanism, so its effect sizes cannot be carried over to transfer items. The anchoring result matters for
misconception prompts: a wrong prediction can persist into recall unless the reveal corrects it explicitly.
