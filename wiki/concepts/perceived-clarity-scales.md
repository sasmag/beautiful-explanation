---
title: Perceived clarity scales (how readers rate the clarity of an explanation)
type: concept
tags: [evaluation, measurement, clarity, questionnaire, liking, measuring-explanations]
sources: [raw/measuring-explanations/knol-2016-instructional-skills-questionnaire.md, raw/measuring-explanations/froment-2025-teacher-clarity-short-inventory.md, raw/measuring-explanations/titsworth-2015-teacher-clarity-meta-analyses.md, raw/measuring-explanations/hoffman-2023-measures-for-explainable-ai.md, raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md, raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md, raw/measuring-explanations/obrien-2018-ues-sf-items-and-scoring.md]
updated: 2026-12-03
---
# Perceived clarity scales

[Owner decision 1](../syntheses/owner-decisions.md) scores "perceived clarity" separately from comprehension. The
[measuring-explanations strand](../syntheses/strand-measuring-explanations.md) found no validated reader scale for the
clarity of an explanation and used reversed extraneous-load items instead. Research block RB3 of the
[first experiment](../../experiments/2026-12-first-four/README.md) searched again. The result: validated clarity
scales exist for **teachers and lectures** and a satisfaction scale exists for **explanations of AI systems**, but
none was found for a written explanation read on its own.

## What exists

| Instrument | Object | Items on clarity | Evidence of validity | Fit for an explanation page |
|---|---|---|---|---|
| Extraneous load, Leppink et al. 2013 ([note](../../raw/measuring-explanations/leppink-2013-cognitive-load-instrument.md)) | a learning activity | 3, 0-10: explanations "very unclear", "in terms of learning, very ineffective", "full of unclear language" | factor structure, alpha .75; Studies I-III had no learning measure | wording already about explanations; built as a load measure |
| Extraneous load, Klepsch et al. 2017 ([note](../../raw/measuring-explanations/klepsch-2017-naive-rating-cognitive-load.md)) | a learning task | 3, 7-point: finding important information exhausting; design inconvenient for learning; crucial information hard to link | separated designed high- and low-load tasks (d = 0.94); German original | about the task's design; German version |
| ISQ Explication, Knol et al. 2016 ([note](../../raw/measuring-explanations/knol-2016-instructional-skills-questionnaire.md)) | one lecture | 4, 7-point: "explains the subject matter clearly"; "is unclear"; "explanations are hard to follow"; "gives clarifying examples" | 14,298 forms, teacher-level alpha .95-.97, seven-factor fit; validated only against self-rated learning | closest wording; "the instructor" would become "this page" |
| TCSI, Chesebro and McCroskey 1998, Spanish adaptation 2025 ([note](../../raw/measuring-explanations/froment-2025-teacher-clarity-short-inventory.md)) | a teacher over a course | 10, 5-point; a content factor (concepts defined clearly, clear examples, "I understand") and a process factor (assignments, objectives) | alpha .92 originally; one factor disputed, two factors in 2025 | content items only |
| Explanation Satisfaction Scale, Hoffman et al. 2023 ([note](../../raw/measuring-explanations/hoffman-2023-measures-for-explainable-ai.md)) | explanations of an AI system | 7, 1-5: "From the explanation, I know how ... works", satisfying, sufficient detail, complete, useful | psychometric work claimed, no reliability reported in the article | measures felt understanding, not clarity |
| UES-SF perceived usability ([note](../../raw/measuring-explanations/obrien-2018-ues-sf-items-and-scoring.md)) | an application | 3, 5-point: frustrated, confusing to use, taxing | omega .70-.86 | about using an interface, not about understanding |

## What the instruments agree on

The validated teaching and load scales converge on the same few statements: the explanation is clear or unclear,
hard to follow, uses unclear language, gives clarifying examples. That convergence supports the strand's choice of
the three Leppink extraneous items as a clarity score: they already speak of "explanations" and differ from the ISQ
Explication items mainly in being negatively worded. Treating them as a validated clarity scale for pages remains an
assumption: no study found has tested any of these items on a written explanation against a comprehension score.

## What perceived clarity is evidence of

- In two meta-analyses of teacher clarity, perceived clarity related more strongly to **affective** than to
  **cognitive** learning, with heterogeneous effects. The authors recommend moving back from "high-inference
  perceptual measurements" to "low-inference behavioral measurements"
  ([Titsworth et al. 2015](../../raw/measuring-explanations/titsworth-2015-teacher-clarity-meta-analyses.md), abstract).
- The ISQ and TCSI were validated against self-rated learning and other perception scales, not against tests.
- Hoffman et al. warn that people report satisfaction with explanations they understand only "piecemeal or flawed".

So perceived clarity belongs on the liking side of the split, beside beauty, and must not stand in for comprehension
([perceived versus actual learning](perceived-versus-actual-learning.md)).

## Low-inference clarity measures

The behavioural counterpart for a page is where readers get lost, not how clear they say it was (assumption, after
Titsworth et al.):

- **Confusion marks.** Readers tag a location with *I'm confused* or *I have a question* (the Evans categories,
  [learner feedback loops](learner-feedback-loops.md)). Count marks per page and per scene; two or more readers at
  the same place is the experiment's pilot fix threshold.
- **Rereading and dwell** per scene, if the reading hook logs scroll position (assumption: a log of time per
  section can be added at test time like the interaction log).
- **Item-level misreadings**: answers that show the reader took a figure or sentence to mean something else.

## Recommendation for this project (assumption)

- Keep the three Leppink extraneous items, reverse-scored and reworded to "this explanation", as the perceived
  clarity score; report alpha in each sample.
- Do not add the ISQ or TCSI items to the crowd round: they repeat the same content and lengthen the rating block.
  If a positively worded item is wanted to balance the three negative ones, ISQ Expl 1 reworded ("This page explains
  the subject matter clearly") is the closest validated wording.
- Do not use the Explanation Satisfaction Scale as a clarity score: its first item is self-assessed understanding.
- Report confusion marks from the pilot and from simulated readers (S3) as the behavioural clarity measure.

## Related

[Measuring liking and aesthetics](measuring-liking-and-aesthetics.md) · [Cognitive load ratings](cognitive-load-ratings.md) ·
[Pedagogical clarity checklist](pedagogical-clarity-checklist.md) · [Explanation quality rubrics](explanation-quality-rubrics.md) ·
[Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
