---
title: Learning gain and study design (pre/post, gain scores, delay, power, counterbalancing)
type: concept
tags: [evaluation, measurement, experiment-design, statistics, power, measuring-explanations]
sources: [raw/measuring-explanations/hake-1998-normalized-gain.md, raw/measuring-explanations/nissen-2018-normalized-gain-vs-cohens-d.md, raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md, raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md, raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md, raw/measuring-explanations/judd-2012-stimuli-as-random-factor.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/llm-generated-explanations/learn-your-way-google.md, raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md]
updated: 2026-12-03
---
# Learning gain and study design

What design turns reader answers into a credible statement such as "explanation A teaches better than B" or
"this explanation brings novices to 70% on transfer items"? Item writing is covered on
[comprehension test design](comprehension-test-design.md).

## Pretest and posttest

**Normalized gain.** Hake's g = (post - pre) / (100 - pre) expresses the gain as a share of what was still possible
to gain. Across 62 physics courses, traditional courses averaged 0.23 and interactive-engagement courses 0.48
([note](../../raw/measuring-explanations/hake-1998-normalized-gain.md)). Hake chose g because it hardly correlated
with the pretest mean (+0.02) across those courses.

**Against normalized gain.** In 4551 students on several concept inventories, Nissen et al. found that g is biased
towards populations with high pretest means: pretest mean and SD, together with d, explained 92% of g's variance.
Their recommendation is to report Cohen's d together with the pre-post correlation, or better, to model post scores
with the pretest as a covariate ([note](../../raw/measuring-explanations/nissen-2018-normalized-gain-vs-cohens-d.md)).
The two papers disagree, and a 2020 rebuttal defends g (not read). For this project: report d and the descriptives,
and add g only for comparison with physics-education numbers.

**A pretest changes the posttest.** Questions asked before studying ("prequestions") raise later performance on
exactly those questions: g = 0.54 across 97 effect sizes. Their effect on material that was not asked about is nearly
zero, g = 0.04 ([note](../../raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md)). A
same-item pretest therefore acts as a reading guide. It inflates the post score and makes the explanation look better
than it would without it. The testing effect (retrieval strengthens memory) makes the same point for any repeated
test ([testing effect](retrieval-practice-and-desirable-difficulties.md);
[note](../../raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md)). Options:

- **Posttest only, randomized**, with a separate **no-text control group** that answers the same items without
  reading. Comparing the two gives the gain without contaminating the readers (recommended here; assumption).
- A pretest on *parallel* items (same concept, different surface) when individual gains are needed; the overlap of
  concepts still primes attention (assumption).
- A short prior-knowledge screen on unrelated items, used only as a covariate.

**Delay.** Tests straight after reading measure retrieval strength as well as understanding. Learn Your Way's
retention check came 3-5 days later ([note](../../raw/llm-generated-explanations/learn-your-way-google.md)). A delayed
retest of a subsample on the same items is the cheapest way to see whether an explanation's advantage lasts. The
retest is a second exposure, though, so it measures retention after one test (assumption).

**Ceiling.** Short explanations of ordinary topics, read by educated crowd workers, risk a ceiling: if most readers
score 90%, differences between explanations cannot show. Guards: a no-text baseline per item; pilot the items and drop
or harden those that more than about 90% of readers get right; aim for an average around the middle of the scale
(assumption: middle difficulty discriminates best; no source read here).

## How many readers

Brysbaert's reference numbers assume 80% power, two-tailed alpha .05 and a default smallest interesting effect of
d = 0.4, which is roughly the average replicable effect in psychology
([note](../../raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md)). They are two groups of 100 for a
between-subjects comparison and 52 people for a within-subjects comparison. This wiki's own computation (statsmodels
`TTestIndPower` / `TTestPower`, same assumptions) gives the same figures and extends them:

| Effect (d, or dz within) | Between: n per group | Within: N |
|---|---|---|
| 0.2 | 394 | 199 |
| 0.3 | 176 | 90 |
| 0.37 (pooled multimedia effect, see below) | 116 | 60 |
| 0.4 | 100 | 52 |
| 0.5 | 64 | 34 |
| 0.8 | 26 | 15 |

For a within-subject design, dz = d / sqrt(2(1 - r)), where r is the correlation between a reader's scores in the two
conditions. With d = 0.4, r = 0.3 needs 71 readers and r = 0.7 needs 32.

What effect sizes to expect: the independent pooled effects of Mayer's principles range from about g = 0.15
(redundancy) to 0.78 (temporal contiguity), and a pooling of Mayer's own studies gives g = 0.37
([cognitive theory of multimedia learning](cognitive-theory-of-multimedia-learning.md);
[note](../../raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md)). Two competent generated
explanations of the same text will usually differ by less than one such principle (assumption). So:

- **Comparing two versions** needs about 50-90 readers within-subject or 100-180 per group. With 20 readers per
  version (between), power at d = 0.4-0.5 is about 23-34%; with 20 readers reading both (within, r = 0.5) it is
  about 40-56% (computed). Neither should be reported as a result.
- **Describing one explanation** needs fewer readers. With an SD of 20-25 percentage points, the 95% CI half-width
  of mean percent correct is about ±12-16 points at 10 readers, ±9-11 at 20, ±7-9 at 30 and ±6-7 at 50 (computed;
  the SD is an assumption).
- **Small pilots** find problems but do not estimate effects. Brysbaert warns that pilot effect sizes are unreliable,
  and effects that reach significance in underpowered studies are inflated.

More items per reader raise power without adding readers, because averaging equivalent observations raises
reliability and with it the standardized within-subject effect (Brysbaert).

## Within-subject designs with counterbalanced topics

Deslauriers et al. crossed condition with topic: group A had active statics and passive fluids, group B the
reverse. With two instructors and randomization at the student level, the same students contributed to both
conditions ([note](../../raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md)). For
explanations, each reader reads two texts, one in each condition, with the text-condition pairing and the order
balanced (a Latin square for more conditions). This saves about half the readers compared with a between-groups
design at the same power (table above). The cost is carry-over: reading one explanation of a style may change how
the next is read (assumption).

**Texts are a sample too.** When participants respond to a sample of stimuli, both should be random factors in the
analysis. Averaging over stimuli inflates false positives
([note](../../raw/measuring-explanations/judd-2012-stimuli-as-random-factor.md); snippet level). The first experiment
has four texts ([owner decision 5](../syntheses/owner-decisions.md)), which is too few to estimate between-text
variance. Report results per text and do not generalize "the generator beats the baseline" beyond those texts
(assumption).

## What to report

Per explanation and condition: N after exclusions (with the exclusion rules), mean and SD of transfer and retention
scores separately, 95% CIs, the no-text baseline per item, item difficulty and item-rest correlation, reliability of
the item set, and d (with the pre-post correlation if there was a pretest). For comparisons, also the design, the
model (e.g. mixed model with reader and item random effects) and the a-priori power. Following Nissen et al., give
enough descriptives for later pooling.

## Related

[Perceived versus actual learning](perceived-versus-actual-learning.md) ·
[Cheap reader studies](cheap-reader-studies.md) ·
[Evaluating generated explanations](evaluating-generated-explanations.md) ·
[Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
