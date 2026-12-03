---
title: Assertion-evidence slide
type: pattern
tags: [slides, headline, claim, accessibility, markdown-slides]
sources: [raw/slides-course-material/alley-assertion-evidence-guidelines.md, raw/slides-course-material/garner-alley-2013-slide-design-study.md, raw/slides-course-material/tufte-cognitive-style-of-powerpoint.md, raw/slides-course-material/reynolds-presentation-zen.md, raw/slides-course-material/doumont-trees-maps-theorems.md, raw/accessible-and-inclusive-explanations/microsoft-accessible-powerpoint.md, raw/tooling/slide-tools-readmes.md]
updated: 2026-12-02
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
- Alley's assertion-evidence guidelines (https://course.ccs.neu.edu/cs7976f19/Materials/Slide-guidelines.html;
  snippet-level).
- Quarto presentations (https://quarto.org/docs/presentations/).

## Evidence
- Garner and Alley 2013, 110 engineering students: better comprehension, fewer misconceptions, lower perceived
  load; an earlier study found conventional slides better for immediate recall of simple statistics; authors
  are proponents, samples small ([assertion-evidence slide](../concepts/assertion-evidence-slide.md);
  snippet-level).
- Lists hide relations ([bullets and the cost of the list](../concepts/bullets-and-the-cost-of-the-list.md)).
- Unique descriptive titles ([accessible slides and documents](../concepts/accessible-slides-and-documents.md)).
- Markdown slide tools ([slide markdown tools](../entities/slide-markdown-tools.md)).
- Redundant on-screen text harms narrated multimedia but showed no significant effect in one slideshow study
  ([strand: slides and course material](../syntheses/strand-slides-course-material.md)).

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
