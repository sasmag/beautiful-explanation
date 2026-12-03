---
title: Cognitive load ratings (Paas single item, Leppink, Klepsch, NASA-TLX)
type: concept
tags: [evaluation, measurement, cognitive-load, questionnaire, measuring-explanations]
sources: [raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md, raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md, raw/measuring-explanations/nasa-tlx-and-raw-tlx.md, raw/learning-science/sweller-2019-cognitive-load-theory.md]
updated: 2026-12-03
---
# Cognitive load ratings

[Cognitive load theory](cognitive-load-theory.md) explains many of this wiki's design rules through the load an
explanation imposes. Self-report scales measure that load cheaply, as a check on *why* an explanation worked or
failed. They are not a measure of learning.

## The instruments

- **Paas (1992) mental effort, one item, 9 points.** Wording as reproduced by Leppink et al.: "In the lecture that
  just finished I invested" 1 "very, very low mental effort" ... 9 "very, very high mental effort"
  ([note](../../raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md)). It takes seconds and is widely
  used as an estimate of overall load. In Leppink's confirmatory analysis it loaded weakly on all three load types,
  probably because it captures overall load.
- **Leppink et al. 2013, ten items, 0-10.** Intrinsic (3: complexity of topic, formulas, concepts), extraneous (3:
  instructions or explanations unclear, ineffective, full of unclear language) and germane (4: the activity
  enhanced understanding). Alphas .75-.82. Developed on statistics lectures; the first three studies had no learning
  measure.
- **Klepsch et al. 2017, "naive rating", 7 points, German and English.** Intrinsic 2 items, germane 2 (a third only
  when germane load is varied on purpose), extraneous 3. Extraneous alpha .86. The scales separated tasks designed
  to be high or low on each load type (extraneous d = 0.94)
  ([note](../../raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md)).
- **NASA-TLX.** Six subscales: mental, physical and temporal demand, performance, effort, frustration. The full
  procedure weights them by 15 pairwise comparisons; the unweighted "raw TLX" is common in visualization studies. The
  weighting step adds frustration more than time
  ([note](../../raw/measuring-explanations/nasa-tlx-and-raw-tlx.md); the Hart papers were not read). It was built for
  operator workload, and reading has no physical or temporal demand worth rating (assumption).

## Use in this project (assumption)

- The **extraneous items** double as the perceived-clarity score
  ([measuring liking and aesthetics](measuring-liking-and-aesthetics.md)). Use Klepsch's three items for
  German-speaking readers and Leppink's three otherwise, reworded from "task" or "activity" to "explanation".
- **Paas single item**: optional. It helps interpret a result. For example, a low score with low effort suggests the
  reader skimmed, while a low score with high effort suggests the explanation was too hard.
- **Germane items** ("enhanced my understanding") are self-assessed learning. Keep them out of the comprehension
  score ([perceived versus actual learning](perceived-versus-actual-learning.md)).
- **NASA-TLX**: not recommended for reading tasks.

## Related

[Segmenting and pre-training](segmenting-and-pre-training.md) · [Expertise reversal effect](expertise-reversal-effect.md) ·
[Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
