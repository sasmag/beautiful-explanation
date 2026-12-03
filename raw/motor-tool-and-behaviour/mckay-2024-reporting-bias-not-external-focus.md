---
title: "Reporting Bias, Not External Focus: A Robust Bayesian Meta-Analysis and Systematic Review of the External Focus of Attention Literature"
author: Brad McKay, Abbey E. Corson, Jeswende Seedu, Celeste S. De Faveri, Hibaa Hasan, Kristen Arnold, Faith C. Adams, Michael J. Carter
year: 2024
url: https://doi.org/10.1037/bul0000451
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
Psychological Bulletin 150(11), 1347-1362. Read as the published PDF posted in the Carter lab's public paper
repository on GitHub (https://raw.github.com/cartermaclab/carterlab-papers/main/2024_mckay-etal_reporting-bias-not-external-focus-a-robust-bayesian-meta-analysis-and-systematic-review-of-the-external-focus-of-attention.pdf).
A re-analysis of the data set of Chua et al. (2021) with robust Bayesian meta-analysis (RoBMA), which averages over
models with and without publication bias, instead of assuming bias is absent.

## Key points
- Notes that seven earlier meta-analyses all reported primary random-effects estimates that assume no reporting bias,
  and that each concluded that an external focus beats an internal focus. Chua et al. (2021) had reported g = 0.58 for
  learning and g = 0.26 for performance.
- Found moderate to strong evidence of publication bias in every analysis (re-checked 2026-12-03 against the PDF:
  all effect sizes, the BF01 range 1.3-5.75, the "seven meta-studies" count and the quoted sentence are correct).
  Bayes factors for publication bias (all studies included): performance 162,651.73, retention 5.92, transfer 6.45,
  EMG 26.40, distance effect 31.18. The Bayes factors for the null are modest (BF01 1.3 to 5.75), so "favoured the
  null" means weak to moderate evidence, not strong evidence of no effect.
- **Bias-corrected mean effects were negligible:** performance g = 0.01, retention g = 0.15, transfer g = 0.09,
  EMG g = 0.06, distance effect g = -0.01. Bayes factors favoured the null in each analysis, from BF01 = 1.3
  (retention) to 5.75 (performance).
- Clear heterogeneity in every analysis: the effect of attentional focus may depend on unknown contextual factors.
- The authors do **not** claim a nil effect: "uncertainty remains"; the posteriors include interesting effects, there
  may be moderators, and the correction may over-correct. They call for preregistration, Registered Reports and
  multisite, well-powered studies, and for caution in applied settings until then.
- They report that of the seven earlier meta-analyses only two (Chua et al. 2021; Kim et al. 2017) found funnel-plot
  asymmetry, two found none and three did not test for reporting bias; none corrected the primary estimate.
- Limitation they name: inherited Chua et al.'s search (English-language, published studies only). No validated
  manipulation checks exist for whether participants actually adopted the instructed focus.

## Short quotes (optional, each < 40 words)
- "Our findings impugn the evidential basis for the superiority of an external focus of attention." (Recommendations
  and Conclusions)

## Why it matters for this wiki
This is the clearest case in the action-knowledge strands of a widely taught instruction rule whose effect shrinks to
roughly zero once publication bias is modelled. For the wiki it means: keep "describe the effect, not the body
movement" as a harmless wording default, but do not cite it as a proven learning gain, and do not let a generator
justify design choices with the 2021 effect sizes alone. It is also a general warning for this strand: small-sample
lab literatures on single instruction tweaks (focus wording, implementation intentions) shrink under bias correction.
