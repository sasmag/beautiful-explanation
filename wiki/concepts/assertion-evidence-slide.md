---
title: Assertion-evidence slide
type: concept
tags: [slides, assertion-evidence, headline, evidence, dual-coding]
sources: [raw/slides-course-material/alley-assertion-evidence-guidelines.md, raw/slides-course-material/garner-alley-2013-slide-design-study.md, raw/slides-course-material/garner-2011-asee-assertion-evidence.md, raw/slides-course-material/alley-2006-sentence-headlines.md, raw/slides-course-material/garner-2009-asee-slide-survey.md, raw/slides-course-material/kosslyn-2012-powerpoint-flaws.md, raw/slides-course-material/sripradith-2023-ae-grammar.md, raw/slides-course-material/doumont-trees-maps-theorems.md, raw/accessible-and-inclusive-explanations/microsoft-accessible-powerpoint.md]
updated: 2026-12-03
---
# Assertion-evidence slide

**The design (from [Michael Alley](../entities/michael-alley.md)'s own papers and home page, read 2026-12-03).**
Replace the topic-title plus bullet-list slide with: (1) a headline written as a full sentence stating
the slide's claim, flush left from the upper left, at most two lines (bold sans serif in the tested design);
(2) beneath it, visual evidence for that claim: photo, drawing, graph, diagram or equation. Bullets are
avoided; words appear only where needed. In the experiments the assertion-evidence slides carried about
19 to 21 words each against about 30 to 42 for common-practice slides. A reading-pace limit of 15 words per
minute is quoted in a Penn State checklist snippet only and was not found in any text read; an earlier version
of this page said 20, which was wrong. The typeface and left-justification rules are the authors' observation
and craft, not tested separately. [Doumont](../entities/jean-luc-doumont.md)'s own checklist independently asks
for a complete-sentence title of about 12 words or fewer on up to two lines.

**Why it should work.** Pairs verbal claim with an image ([dual coding](dual-coding-theory.md),
[CTML](cognitive-theory-of-multimedia-learning.md)) and forces the author to know what each slide
asserts. A topic title ("MRI physics") lets the author avoid committing to a point.

**Evidence (primary papers read 2026-12-03; all by the approach's proponents).**
- Garner and Alley 2013 (110 engineering students, randomised, one 8-minute narrated MRI lesson; 59 assertion-evidence
  vs 51 common practice): essay total d = 0.81, correct causal links d = 0.60, fewer misconceptions d = 0.47,
  delayed sentence-completion test d = 0.89, perceived effort lower (d = -0.50). Immediate multiple choice: no
  overall difference; benefit on inference questions only. The two slide sets differed in headline form,
  bullets, words (21.2 vs 41.5 per slide) and cued reveal of graphics on 8 slides, so the study tests the bundle,
  not the headline. One topic; the paper itself gives the delay as one week in the method and ten days in the results
  ([note](../../raw/slides-course-material/garner-alley-2013-slide-design-study.md)).
- Garner, Alley et al. 2011 (earlier MRI version, 55 vs 56 viewers): A-E better on complex concepts (p = .038 on
  combined step questions); no difference in recall of primary statistics shown on both slide sets (immediate 87% vs
  87%; delayed 79% vs 82%); but secondary statistics printed only on the topic-subtopic slides were recalled better
  by that group (69% vs 39%, p < .000). So the earlier wording "conventional slides gave better immediate recall of
  simple statistics" was too broad: it holds only for details present on one group's slides and absent from the
  other's ([note](../../raw/slides-course-material/garner-2011-asee-assertion-evidence.md)).
- Alley et al. 2006 (geoscience course, four sections of about 200): 79% vs 69% correct on 15 questions about
  assertions moved into sentence headlines (7 questions significantly better, 2 significantly worse); sections were
  different semesters and the redesign also replaced bullets by visuals
  ([note](../../raw/slides-course-material/alley-2006-sentence-headlines.md)).
- Common practice is common: 72 ASEE conference talks averaged 33 words and 7.5 lines per slide, about half of
  slides headline plus bullets ([survey](../../raw/slides-course-material/garner-2009-asee-slide-survey.md)).
- Independent support is indirect: Kosslyn et al. 2012 found bullet-heavy, dense slides in almost every one of 140
  web slideshows, but did not test learning ([note](../../raw/slides-course-material/kosslyn-2012-powerpoint-flaws.md)).
- One experiment from outside the proponents' group: Sripradith 2023 (59 Thai EFL students in two class sections,
  grammar lessons): assertion-evidence group scored far higher on the immediate test (M 64.2 vs 35.8), an
  implausibly large gap by my calculation (about 2.9 SD); the delayed test had no control group, so no retention
  advantage is shown ([note](../../raw/slides-course-material/sripradith-2023-ae-grammar.md)). Another 2022
  article on slide structure (Kuwait-hosted journal, doi 10.36909/jer.16963) was located but its full text was behind
  a bot wall; its authors and independence were not checked.
- Still missing: a well-controlled replication outside the Alley / Garner group on a non-process topic.

**Generating it from text.** For each paragraph or step, an LLM must (a) extract the one claim as a
complete sentence with a verb, (b) decide what evidence type fits the claim (see
[chart choice by relationship](chart-choice-by-relationship.md), [one diagram per concept](one-diagram-per-concept.md)),
(c) put detail in speaker notes or a [handout](slidedocs-and-deck-audience-types.md), not on the slide.
Test: reading only the headlines in order must tell the argument
(the same property as [answer-first structures](answer-first-structures.md)).

**Limits.** A headline sentence needs a claim; definitions, procedures and reference tables do not always
have one. Boundary conditions from the studies: the tested topics were causal processes (MRI, a geoscience
course) where relations between parts matter; a benefit for isolated facts was not shown, and details dropped
from the slide were recalled worse than when they were on it (2011 study). Participants in the 2013 study rated
the assertion-evidence slides as having a less appropriate amount of text, so audience preference may run against
the design. The slides were shown with narration; the effect on read-alone slidedocs is untested. Tufte-style dense evidence ([bullets page](bullets-and-the-cost-of-the-list.md)) argues against
shrinking everything to one picture.

## Accessibility (accessibility strand)
A sentence headline in the real title placeholder is a usable, unique slide title for screen-reader navigation (Microsoft's rule: every
slide needs a unique, descriptive title); the visual needs a short alt and a longer description, which can live in the notes.
See [accessible slides and documents](accessible-slides-and-documents.md).
