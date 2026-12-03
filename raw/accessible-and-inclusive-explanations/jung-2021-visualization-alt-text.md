---
title: "Communicating Visualizations without Visuals: Investigation of Visualization Alternative Text for People with Visual Impairments"
author: Crescentia Jung, Shubham Mehta, Atharva Kulkarni, Yuhang Zhao, Yea-Seul Kim
year: 2021 (arXiv 2108.03657; IEEE TVCG / VIS 2021)
url: https://arxiv.org/pdf/2108.03657
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Read abstract, introduction, the interview findings section (5.2) and the recommendations (6.1-6.3) from the arXiv
PDF; the guideline survey (phase 1) and the corpus of alt texts from VIS/TVCG/ASSETS/CHI papers (phase 2) were only
skimmed. Three phases: consolidate existing alt-text guidelines, survey current practice, interview 22 people with
visual impairments while they listened to four styles of alt text (brief, detailed, trends, data points).

## Key points
- Participants actively **build a mental picture** of the chart while listening and want to do the same tasks
  sighted readers do (retrieve a value, compare two dates, find their own state).
- Preferred **order**: chart type plus one-line summary first; then detail (axes, ranges, mapping, trend); then data.
  A cue such as "Details of the visualization are as follows" lets listeners stop after the summary.
- **Chart type first** works as a "template" for imagining the rest; explain uncommon types by reference to
  common ones (a bubble chart "like a scatterplot").
- Give **axis ranges** (the scope); tick increments are usually unnecessary.
- Describe trends by **referencing the data, not the visual attribute** ("the English cluster", not "the orange
  cluster"), and give the range over which a trend holds ("increasing between Jan 3 and Feb 3").
- Colour: guidelines say skip it; several participants **wanted to be told colours** (helps share a picture with
  sighted people). Make the mapping optional and brief.
- Most participants preferred **more than two sentences**, contrary to most guidelines, because charts carry
  information the article text does not.
- Every participant wanted the **underlying data**. Tables should be sorted the way the chart is sorted, carry a
  caption that says what is in them, how they are sorted and how fields were computed, use short column names
  (screen readers repeat them), and sample large data with a note.
- **Plain language** ("shade", not "gradient") and **objective tone**: words like "only" or "very large gap"
  read as opinion.
- Wish for sentence-by-sentence navigation, which some screen readers do not offer inside alt text; SVG `<desc>`
  support is uneven, so the authors suggest an `alt` on an image element as a fallback.
- Limitations: charts were shown as raster images; static charts only; mainly participants without residual vision.

## Short quotes (optional, each < 40 words)
- P14: "Ideally [I'd like a] brief description and summarization that covers all the vital points, followed by more data."
- P17 on tone: decorating a trend with "only" "feels like a little bit of an opinion."

## Why it matters for this wiki
Provides the ordering rule and several mechanically checkable rules (chart type first, ranges stated, no colour-only
references, no evaluative adverbs, table sorted like the chart). Agrees with Lundgard and Satyanarayan on objectivity;
disagrees with DIAGRAM/Poet on mentioning colour. Used in [describing explanatory figures](../../wiki/concepts/describing-explanatory-figures.md).
