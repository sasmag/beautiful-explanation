---
title: Assertion-evidence slide
type: pattern
tags: [slides, headline, claim, accessibility, markdown-slides]
sources: [raw/slides-course-material/alley-assertion-evidence-guidelines.md, raw/slides-course-material/garner-alley-2013-slide-design-study.md, raw/slides-course-material/garner-2011-asee-assertion-evidence.md, raw/slides-course-material/alley-2006-sentence-headlines.md, raw/slides-course-material/kosslyn-2012-powerpoint-flaws.md, raw/slides-course-material/tufte-cognitive-style-of-powerpoint.md, raw/slides-course-material/reynolds-presentation-zen.md, raw/slides-course-material/doumont-trees-maps-theorems.md, raw/slides-course-material/mayer-slides-redundancy-segmenting.md, raw/accessible-and-inclusive-explanations/microsoft-accessible-powerpoint.md, raw/tooling/slide-tools-readmes.md]
updated: 2026-12-03
---
# Assertion-evidence slide

Merges "Claim-headline plus evidence slide", "Assertion headline as unique slide title", "Markdown-split
slide generation" and the slide case of "Replace the bullet list with a relation-specific form".

## Intent
Each slide states one claim as a full-sentence headline (at most two lines, flush left) and shows one visual
as evidence for it; read in order, the headlines alone tell the argument.

## When to use / when not
- Use for projected and read decks that make an argument or explain a mechanism.
- Definitions, procedures and reference tables do not always have a claim; use a slidedoc page, a step list
  or a table there.
- The tests used narrated causal-process lessons; benefits for isolated facts, read-alone decks or non-process
  topics are not shown, and listeners rated the text-light slides as having less appropriate text (2013).
- Tufte argues for dense, prose-like evidence rather than one picture per slide; density is unresolved.

## How it works
1. Extract one claim per slide as a sentence with a verb.
2. Pick the evidence form from the claim ([form from the question](form-from-the-question.md)): photo,
   drawing, graph, diagram or equation; no bullet list unless the items are genuinely unrelated.
3. Detail goes into speaker notes or a slidedoc, not on the slide.
4. Put the headline in the real title placeholder: unique per slide, usable for screen-reader navigation;
   visual alt text and a longer description in the notes.
5. Test: read only the headlines in order; they must tell the story (same property as answer-first).
6. Generation format: one markdown file with a slide-split rule and a theme (Marp, Slidev, reveal.js,
   Quarto), one assertion per slide.

## Exemplars
- Alley's assertion-evidence site (https://www.assertion-evidence.com/; home page read, rules checked against his
  ASEE papers) and Doumont's slide checklist (https://www.principiae.be/pdfs/TM&Th-3.3-checklist.pdf; read).
- Quarto presentations (https://quarto.org/docs/presentations/).

## Evidence
- Garner and Alley 2013 (read in full; 59 vs 51 students, one 8-minute narrated MRI lesson): essay score d = 0.81,
  misconceptions d = 0.47, delayed test d = 0.89, lower perceived effort; the slide sets differed in several features
  at once (21 vs 42 words, cued graphics), so the bundle is tested, not the headline alone. The 2011 version found
  no loss on facts shown on both slide sets, but details printed only on the topic-subtopic slides were recalled
  better by that group (69% vs 39%). Alley et al. 2006: 79% vs 69% on 15 assertion questions, mixed per question,
  different semesters. All by the approach's proponents; one process-type topic; see
  [assertion-evidence slide](../concepts/assertion-evidence-slide.md).
- Kosslyn et al. 2012 (140 web slideshows): dense, long-bullet, item-per-list rule violations in more than 90%;
  heuristic rules (two lines per bullet, at most four items) not tested against learning there
  ([note](../../raw/slides-course-material/kosslyn-2012-powerpoint-flaws.md)).
- Lists hide relations ([bullets and the cost of the list](../concepts/bullets-and-the-cost-of-the-list.md)).
- Unique descriptive titles ([accessible slides and documents](../concepts/accessible-slides-and-documents.md)).
- Markdown slide tools ([slide markdown tools](../entities/slide-markdown-tools.md)).
- Mayer et al. 2018 (196 students, learner-paced GIS slideshow): revealing each step in turn instead of the whole
  slide at once gave d = 0.34 on transfer, and adding narration that repeated the printed text made no significant
  difference; the effect is for learner-paced coherent steps, not instructor-timed bullet builds
  ([note](../../raw/slides-course-material/mayer-slides-redundancy-segmenting.md)).
- Conflict: Tufte wants dense, side-by-side evidence; Doumont says text-heavy slides that double as reports "fall
  short of both objectives"; neither is tested ([bullets and the cost of the list](../concepts/bullets-and-the-cost-of-the-list.md)).

## Generating it from text
Emit the headline sequence first and check it reads as the argument ([but/therefore spine](but-therefore-spine.md));
then one evidence spec per headline; then notes. Lint: every title is a sentence, unique, at most two lines;
no slide has more than one claim; bullets only with a "no relation" label.

## Fits
Slides: native. Static: the same as a slidedoc or a figure series with claim captions. Interactive: steps with
claim headings ([one step list, many renders](one-step-list-many-renders.md)).

## Related patterns
[Annotate the finding](annotate-the-finding.md) · [Backward-designed lesson](backward-designed-lesson.md) ·
[One step list, many renders](one-step-list-many-renders.md)
