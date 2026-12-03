---
title: Measuring liking and aesthetics (perceived beauty, clarity and engagement scales)
type: concept
tags: [evaluation, measurement, aesthetics, questionnaire, engagement, measuring-explanations]
sources: [raw/measuring-explanations/lavie-tractinsky-2004-perceived-visual-aesthetics.md, raw/measuring-explanations/moshagen-thielsch-visawi.md, raw/measuring-explanations/he-2022-beauvis-scale.md, raw/measuring-explanations/obrien-2018-user-engagement-scale-short-form.md, raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md, raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md, raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md, raw/production-processes/distill-review-process-and-worksheet.md, raw/measuring-explanations/obrien-2018-ues-sf-items-and-scoring.md, raw/measuring-explanations/knol-2016-instructional-skills-questionnaire.md]
updated: 2026-12-03
---
# Measuring liking and aesthetics

The second half of owner decision 1 is "perceived clarity and beauty". Validated short scales exist for each part.
Using them instead of ad-hoc questions makes scores comparable across rounds and with published benchmarks.

## Beauty

| Instrument | Object | Items | Reliability and validity | Notes |
|---|---|---|---|---|
| Lavie & Tractinsky 2004 ([note](../../raw/measuring-explanations/lavie-tractinsky-2004-perceived-visual-aesthetics.md)) | web site | 2 x 5 adjectives: *classical* (aesthetic, pleasant, clear, clean, symmetric) and *expressive* (original, sophisticated, fascinating, creative, uses special effects) | two-factor CFA | "clear" mixes clarity into beauty; criticised as too abstract to guide redesign |
| VisAWI / VisAWI-S, Moshagen & Thielsch 2010/2013 ([note](../../raw/measuring-explanations/moshagen-thielsch-visawi.md)) | web site or interface | 18 items in 4 facets (simplicity, diversity, colourfulness, craftsmanship); short form 4 items, 7-point | full alpha .94; short alpha .76-.81, r = .91 with full; r = .34 with content intelligibility | German and English versions; benchmarks for German sites; at least 20 raters per site recommended |
| BeauVis, He et al. 2022 ([note](../../raw/measuring-explanations/he-2022-beauvis-scale.md)) | a visual representation | "To what extent do you agree that this visual representation is ...": enjoyable, likable, pleasing, nice, appealing; 7-point | alpha about .95; r > .5 with classical aesthetics | excludes comprehension terms; validated on first impressions; English only |

**Which to use (assumption).** The output is a single-file HTML page with SVG figures
([owner decision 2](../syntheses/owner-decisions.md)). For the page, use **VisAWI-S**: four items, under a minute,
an official German version, and a published floor of 20 raters. For a single figure, use **BeauVis**, for example
when two figure treatments are compared in isolation. Do not use Lavie and Tractinsky's classical scale as a beauty
score, because its "clear" item is the comprehension side of the split. Its *expressive* items are the only
published measure of distinctiveness and could track the "AI look"
([distributional convergence](distributional-convergence-and-the-ai-look.md)). They are untested for that purpose
(assumption).

Both validated scales say their scores are relative: compare designs with them, do not read them as absolute
verdicts. BeauVis says the mean "should be seen in comparison and not be interpreted as an absolute measurement".

## Perceived clarity

No validated "explanation clarity" scale was found in this strand, nor in research block RB3, which found
validated clarity scales only for lectures and teachers (ISQ Explication, TCSI) and a satisfaction scale for AI
explanations; see [perceived clarity scales](perceived-clarity-scales.md). The nearest validated items are the
extraneous-load items of cognitive-load questionnaires ([cognitive load ratings](cognitive-load-ratings.md)):

- Leppink et al. 2013 (0-10): "The instructions and/or explanations during the activity were very unclear";
  "... were, in terms of learning, very ineffective"; "... were full of unclear language"
  ([note](../../raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md)).
- Klepsch et al. 2017 (7-point, German original available): "During this task, it was exhausting to find the
  important information"; "The design of this task was very inconvenient for learning"; "During this task, it was
  difficult to recognize and link the crucial information" (alpha .86;
  [note](../../raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md)).

Reverse-scored, either set serves as a perceived-clarity score (assumption: wording adapted from "task" or
"activity" to "explanation" keeps the validity). Distill's reviewer worksheet rates writing style and readability
1-5 ([explanation quality rubrics](explanation-quality-rubrics.md)). It is an expert rubric, not a reader scale.

## Feeling of learning

One item, after Deslauriers et al.: "I feel like I learned a great deal from this" on a 5-point agreement scale
([note](../../raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md)). It is recorded to
measure the gap to the test score, not as a quality score
([perceived versus actual learning](perceived-versus-actual-learning.md)).

## Engagement

The User Engagement Scale short form (UES-SF) has 12 items in four subscales: focused attention, perceived
usability, aesthetic appeal and reward, rated 1-5 ([full-text note](../../raw/measuring-explanations/obrien-2018-ues-sf-items-and-scoring.md)
with the item wordings; earlier [snippet note](../../raw/measuring-explanations/obrien-2018-user-engagement-scale-short-form.md)).
Examples: "I lost myself in this experience" (focused attention), "I found this Application X confusing to use"
(usability, reverse-scored), "This Application X was attractive" (aesthetic appeal), "Using Application X was
worthwhile" (reward). Subscale score = mean of its three items; the authors allow rewording "Application X" and using
single subscales if engagement as a whole is not claimed. Subscale omegas were .70-.88. It is the standard choice
when an interactive element is under test. For static pages its aesthetic and usability subscales duplicate VisAWI-S
and the clarity items, so only focused attention and reward would add information (assumption).

## Administration

- **When:** right after reading and before the comprehension test. BeauVis was validated on first impressions and
  warns that ratings given after a task are coloured by the task. Deslauriers et al. asked about feelings before
  the test.
- **Mean of items** as the score. Report alpha in the sample.
- **Do not sum with comprehension.** Liking and learning can move in opposite directions
  ([perceived versus actual learning](perceived-versus-actual-learning.md)). VisAWI-S correlates only .34 with
  content intelligibility.

## Related

[Strand: aesthetics](../syntheses/strand-aesthetics.md) ·
[Visualization evaluation methods](visualization-evaluation-methods.md) ·
[Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
