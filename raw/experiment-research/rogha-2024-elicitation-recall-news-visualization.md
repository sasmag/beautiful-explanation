---
title: "The Impact of Elicitation and Contrasting Narratives on Engagement, Recall and Attitude Change With News Articles Containing Data Visualization"
author: Milad Rogha, Subham Sah, Alireza Karduni, Douglas Markant, Wenwen Dou
year: 2024
url: https://doi.org/10.1109/tvcg.2024.3355884
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
IEEE TVCG 2024 (arXiv 2401.05511, full text fetched; abstract, conditions, recall results and discussion read).
Two online experiments, modelled on a New York Times "draw it" article, test whether eliciting readers' beliefs
before showing a trend chart changes recall, engagement and attitudes. A later, larger test of the mechanism in
Kim, Reinecke and Hullman 2017, with news articles instead of bare data.

## Key points
- Three conditions in Study 1: **Draw trend** (drag points to draw the expected line, as in the NYT piece),
  **Categorize trend** (pick a verbal description such as "slight increase" from a menu), and **No elicitation**
  (chart and text shown, as in a normal article). Study 2 added contrasting narratives (other charts that make the
  focal chart look different).
- Participants from Prolific: 306 in Study 1 and 320 in Study 2.
- Recall: participants redrew the three trends later; error as normalized RMSE, analysed with Bayesian multilevel
  models. **Neither elicitation condition differed credibly from no elicitation.** Draw had lower recall error than
  Categorize (difference -0.02, 95% HDI [-0.04, -0.003]). Study 2 had higher recall error in all conditions; the
  authors suspect the extra elicitations added load.
- Engagement: drawing raised self-reported surprise. Attitudes changed in all conditions, with no extra change from
  elicitation.
- The authors note that the recall task matched the Draw elicitation (both draw a line), which may favour Draw over
  Categorize.

## Short quotes (optional, each < 40 words)
- "neither the Draw nor Categorize elicitation conditions led to noticeable differences in recall error from the
  Control condition with no elicitation."

## Why it matters for this wiki
A Prolific sample reading article-like pages, close to our crowd round. The recall benefit that Kim et al. found
against a no-prediction control did not appear here; only drawing beat choosing a category. Surprise went up anyway.
This is the result to expect if a prediction prompt mainly makes a page feel more engaging. See
[prediction before reveal](../../wiki/concepts/prediction-before-reveal.md).
