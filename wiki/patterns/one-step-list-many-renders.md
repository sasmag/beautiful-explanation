---
title: One step list, many renders
type: pattern
tags: [structure, steps-as-data, scrollytelling, stepper, slides, accessibility, system]
sources: [raw/data-storytelling/nyt-ai2html-and-archieml.md, raw/data-storytelling/reuters-graphics-components-scroller.md, raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md, raw/data-storytelling/vallandingham-2015-so-you-want-to-build-a-scroller.md, raw/data-storytelling/bostock-2014-how-to-scroll.md, raw/data-storytelling/goldenberg-2017-responsive-scrollytelling.md, raw/data-storytelling/mckenna-2017-visual-narrative-flow.md, raw/data-storytelling/zhi-2019-linking-and-layout.md, raw/slides-course-material/duarte-slidedocs.md, raw/llm-generated-explanations/learn-your-way-google.md]
updated: 2026-12-03
---
# One step list, many renders

Merges "Steps as data", "Stepped reveal over a pinned graphic (scrollytelling)", "Stacked static steps",
"Scroll-or-stack decision rule", "Format by iteration cost", "Per-step alt text", "Stacked linear fallback
for stepped explanations", "Deck type split" and "One source, many representations".

## Intent
Author the explanation once as an ordered list of complete steps, each {text, graphic state, highlight,
annotations, alt text, what changed}, in a plain document; then render the same list as a scroller, a
stepper, a stack of static figures, a slide deck, a read-alone slidedoc or a no-script fallback.

## When to use / when not
- Use for every stepped explanation: progressive construction, zooms, data stories, processes.
- Render choice:
  - **Stack** (static annotated charts in sequence) by default, on small screens, and when transitions
    carry no meaning. It is also the no-script, print and keyboard fallback.
  - **Pinned scroller** only if consecutive steps share one base graphic and the change between them is the
    point (time, movement); the page monitors scrolling and never hijacks it.
  - **Stepper** when position-in-sequence matters or for slides.
  - **Projected deck / slidedoc / facilitator deck**: different outputs from the same steps (few words
    plus notes; full sentences; prompts and tasks).
- Prefer the format whose later revisions are cheapest (stacks are cheapest; assumption from newsroom
  practice).

## How it works
1. Write the steps document (ArchieML-style plain text is editable by non-programmers).
2. Each step is a full state, not a diff, so fast scrolling and jumps cannot desynchronise it.
3. Each step carries alt text describing what the graphic shows now and what changed; writing it also
   checks that the step has a point.
4. The layout (side-by-side, overlay, stacked) is a section switch, not content.
5. Source order is reading order, so a failed script still shows text and graphic in sequence.

## Exemplars
- Reuters graphics Scroller component: steps array with background, foreground and altText
  (https://github.com/reuters-graphics/graphics-components).
- NYT ArchieML (http://archieml.org/) and [The Pudding](../entities/the-pudding.md)'s starter with a Google Doc per page
  (https://github.com/the-pudding/svelte-starter).
- [Scrollama](../entities/scrollama.md) (https://github.com/russellsamora/scrollama).
- Bostock, "How To Scroll" (https://bost.ocks.org/mike/scroll/).

## Evidence
- Newsroom practice: [steps as data](../concepts/steps-as-data.md), [scrollytelling](../concepts/scrollytelling.md),
  [static-first visual storytelling](../concepts/static-first-visual-storytelling.md).
- Scroll vs step is unresolved: practitioners prefer scrolling to reduce attrition; McKenna et al. found
  level of control may not change engagement; Zhi et al. found better comprehension with a slideshow
  (abstract-level) ([scroller vs stepper](../concepts/scroller-vs-stepper.md)). Kosara critiques
  scrollytelling as brittle ([critiques of the explainer canon](../concepts/critiques-of-the-explainer-canon.md)).
- Deck types: [slidedocs and deck audience types](../concepts/slidedocs-and-deck-audience-types.md)
  (synthesis; Duarte's web pages read, the ebook not; Doumont independently argues for a companion document). Redundancy rules apply to narrated slides, not to read documents.
- One grounded source for several representations: Learn Your Way (n = 60; 78% vs 67%)
  ([Learn Your Way](../entities/learn-your-way.md); search-snippet level).
- Accessibility: stacked linear fallback and per-step descriptions
  ([accessible interactive figures](../concepts/accessible-interactive-figures.md)).

## Generating it from text
Make the step list the LLM's main output; render with fixed, tested templates. The list is reviewable as
text before anything is drawn. Schema proposal on [steps as data](../concepts/steps-as-data.md):
claim, intro, base graphic, steps[{text, show, highlight, annotate, alt}], outro, render target.

## Fits
All by construction: interactive (scroller, stepper), static (stack), slides (one step per slide or build).

## Related patterns
[One new thing per step](one-new-thing-per-step.md) · [Key-frame panels](key-frame-panels.md) ·
[Layered figure description](layered-figure-description.md) · [Plan before render](plan-before-render.md) ·
[Do-see-fix step](do-see-fix-step.md) (the step object for procedures to be performed) · [Lesson plus job aid](lesson-plus-job-aid.md)
