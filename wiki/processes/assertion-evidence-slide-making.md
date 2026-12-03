---
title: Assertion-evidence slide making (Michael Alley)
type: process
tags: [process, slides, assertion-evidence, headline, presentation]
sources: [raw/process-layer/alley-craftscicom-ae-tutorial.md, raw/slides-course-material/alley-assertion-evidence-guidelines.md, raw/slides-course-material/garner-alley-2013-slide-design-study.md, raw/accessible-and-inclusive-explanations/microsoft-accessible-powerpoint.md, raw/tooling/slide-tools-readmes.md]
updated: 2026-12-02
---
# Assertion-evidence slide making

The working order recommended by [Michael Alley](../entities/michael-alley.md)'s assertion-evidence approach
for technical talks. Included because slides and course material are a target format; it is the only
slide-making *process* (as opposed to slide-design rules) the wiki has a source for.

**Source quality: thin.** The approach's tutorial (craftscicom.org, linked from assertion-evidence.org) and
landing pages were read only through a summarising fetch tool; the guideline numbers come from search snippets
of university pages citing Alley's book. No first-person account of how a particular deck was made was found,
and no team process. Treat this page as a documented recipe, not an observed practice.

## Steps and artefacts

| # | Step | What happens | Artefact | Source |
|---|---|---|---|---|
| 1 | Unlearn the default | Understand why the default bullet-list layout encourages too much text and shrinks graphics | - | [tutorial](../../raw/process-layer/alley-craftscicom-ae-tutorial.md) |
| 2 | Write the messages | Write the talk's main messages as complete sentences that together tell a coherent story; the approach "calls on you to filter noise" by fixing the messages first | ordered list of assertions | tutorial; landing pages |
| 3 | One message per slide | Each message becomes a slide headline: full sentence, flush left, at most two lines (snippet-level) | headline sequence | tutorial; [guidelines](../../raw/slides-course-material/alley-assertion-evidence-guidelines.md) |
| 4 | Evidence | Support each headline with visual evidence (photo, drawing, graph, equation) "rather than bulleted lists"; words only where needed; a reading-pace guideline of no more than 15 words per minute is reported (snippet-level) | slide body | tutorial; guidelines |
| 5 | Notes | Secondary detail moves into speaker notes | notes | tutorial |
| 6 | Practise | Explain the evidence "by fashioning sentences on the spot (after planning and practice)" rather than reading text | rehearsed talk | tutorial (step heading via fetch tool) |

## Iteration and testing points
- The documented checkpoint is the **message list** (step 2), reviewed as text before any slide exists. The
  pattern page adds a headline-only read-through: the headlines in order must tell the argument
  ([assertion-evidence slide](../patterns/assertion-evidence-slide.md); this test is the wiki's synthesis).
- Rehearsal is the only other loop named. No audience testing is described.

## Hardest part
Not stated by the source. By inference (assumption): turning topics into claims, because a sentence headline
forces the author to decide what the slide asserts; the same "find the clear thought" step that Corum and
[Kurzgesagt](../entities/kurzgesagt.md) call hardest ([common shape](common-shape.md)).

## Evidence for the result
Garner and Alley 2013 (110 engineering students): better comprehension, fewer misconceptions and lower perceived
load with assertion-evidence slides; an earlier study found conventional slides better for immediate recall of
simple statistics; small studies by the approach's proponents, read at abstract level
([concept page](../concepts/assertion-evidence-slide.md)).

## What transfers to generating explanations (assumption)
- The order maps one-to-one onto a generator: emit the headline sequence, check it reads as the argument
  ([but/therefore spine](../patterns/but-therefore-spine.md)), then one evidence spec per headline
  ([form from the question](../patterns/form-from-the-question.md)), then notes.
- Headlines in the real title placeholder serve screen-reader navigation
  ([accessible slides and documents](../concepts/accessible-slides-and-documents.md)).
- Markdown slide tools with a split rule and a theme are the natural renderer ([slide markdown tools](../entities/slide-markdown-tools.md)).
- The same step list can render as a slidedoc or web stepper ([one step list, many renders](../patterns/one-step-list-many-renders.md),
  [slidedocs and deck audience types](../concepts/slidedocs-and-deck-audience-types.md)).

## Related
[Common shape](common-shape.md) · [Backward-designed lesson](../patterns/backward-designed-lesson.md) ·
[Bullets and the cost of the list](../concepts/bullets-and-the-cost-of-the-list.md)
