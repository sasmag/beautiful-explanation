---
title: "Does Interaction Improve Bayesian Reasoning with Visualization?"
author: Ab Mosca, Alvitta Ottley, Remco Chang
year: 2021
url: https://doi.org/10.1145/3411764.3445176
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
CHI 2021 (arXiv 2103.01701; full text fetched, introduction, related work, design and main results read). Two
crowdsourced experiments add interaction to static icon-array visualizations of a Bayesian reasoning problem (the
mammography type) and measure whether people answer more accurately. The interaction adds no information: it only
filters, highlights or rearranges what the static chart already shows.

## Key points
- Experiment 1: 530 Mechanical Turk workers recruited, 472 analysed. Checkboxes that toggle icon groups vs the
  same static chart, across three base designs (grouped, aligned, randomized icon arrays). 53% correct with
  checkboxes vs 57% with the static chart; no significant difference.
- Experiment 2: 2,149 workers recruited. Five interactions (two checkbox variants, drag and drop, hover linking text
  and chart, tooltips) vs static. No interaction improved accuracy. Among participants with high spatial ability,
  hover lowered accuracy against static (chi-square(1, N = 332) = 12.44, p < 0.001; difference in proportions 95% CI
  [9.43, 30.37] points); among those with low spatial ability, techniques did not differ. Effects also depended on
  the base design.
- Related work summarised by the authors: Theis et al. found a static uncertainty visualization preferable to its
  interactive version on accuracy and speed; Ragan et al. found no comprehension or recall difference between
  interactive and automatic view control; Zhi et al. found linking increased engagement.

## Short quotes (optional, each < 40 words)
- "a well designed static visualization can be as, if not more, effective than an interactive one."

## Why it matters for this wiki
One of the few large controlled A-B tests of "the same figure, static vs interactive". Interaction that adds no
information and asks no question did not help reasoning and sometimes hurt. It supports the rule that an interactive
element must buy a thought (a prediction, a goal), and predicts no comprehension gain from our pages' interactive
versions over their no-JavaScript fallbacks on that account alone. See
[learner control and interactivity evidence](../../wiki/concepts/learner-control-and-interactivity-evidence.md).
