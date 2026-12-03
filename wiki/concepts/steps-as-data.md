---
title: Steps as data (the text-to-graphic interface newsrooms already use)
type: concept
tags: [data-storytelling, pipeline, archieml, schema, generation, accessibility]
sources: [raw/data-storytelling/reuters-graphics-components-scroller.md, raw/data-storytelling/nyt-ai2html-and-archieml.md, raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md, raw/data-storytelling/scrollama-readme.md, raw/data-storytelling/svelte-scroller-readme.md, raw/data-storytelling/vallandingham-2015-so-you-want-to-build-a-scroller.md, raw/data-storytelling/pudding-scrollytelling-sticky.md, raw/data-storytelling/goldenberg-2017-responsive-scrollytelling.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md, raw/how-to-exemplars/google-developer-style-guide-procedures.md, raw/how-to-exemplars/wikihow-writers-guide.md, raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md]
updated: 2026-12-03
---
# Steps as data (the text-to-graphic interface newsrooms already use)

Three newsrooms whose tooling could be read (NYT, Reuters, The Pudding) separate a visual story into two
artefacts: a **plain document** holding the words and the sequence, and **components** that render graphic
states. The document is written by reporters and editors, not programmers. This is the closest existing
practice to "generate an explanation from text", and it tells us what the intermediate format should look
like.

## The practice

- **NYT**: ArchieML was "created at The New York Times to make it easier to write and edit structured text
  on deadline that could be rendered in web pages, or more specifically, rendered in interactive graphics".
  It is designed to live in a shared Google Doc, to ignore anything that is not data ("there is no such
  thing as a parsing error"), and to be editable by people who have never seen markup
  ([note](../../raw/data-storytelling/nyt-ai2html-and-archieml.md)).
- **The Pudding**: the starter template lists "ArchieML for micro-CMS powered by Google Docs and Sheets";
  every page has a copy document; a command pulls the latest text into the build
  ([note](../../raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md)).
- **Reuters**: the Scroller component takes an array of steps, and the docs show the same array written in
  an ArchieML doc ([note](../../raw/data-storytelling/reuters-graphics-components-scroller.md)).

## The schema that emerges

Reuters' step object, as documented:

```
step:
  background:      which graphic (a component or exported artwork)
  backgroundProps: parameters for it (optional)
  foreground:      the step text (markdown) or a custom component
  altText:         description of the graphic at this step
section:
  foregroundPosition: left | middle | right
  backgroundWidth:    e.g. fluid
  stackBackground:    true | false
```

Their own example is three steps over three versions of one map: the neighbourhood; the same map with one
street highlighted; the same map with three locations highlighted.

The runtime contract underneath is equally small
([Scrollama](../entities/scrollama.md), svelte-scroller): an ordered list of step elements, an active
`index`, a direction, an optional 0-to-1 progress.

## Design rules implied by the practice

1. **Order lives in the document.** Reordering steps is a text edit.
2. **Each step is a full state, not a diff.** Reuters names a complete background per step; Vallandingham
   found that incremental "show this, hide that" functions break under fast scrolling unless every
   intermediate step is replayed
   ([note](../../raw/data-storytelling/vallandingham-2015-so-you-want-to-build-a-scroller.md)).
3. **Alt text is a field of the step**, not an afterthought. Writing "the same map now highlights 98th
   Street" also forces the author to say what changed.
4. **Layout is a switch, not content.** Side-by-side, overlay or stacked are properties of the section; the
   steps do not change. The same steps can therefore be rendered as a scroller, a stepper, a stack of static
   figures, or slides ([Scroller vs stepper](scroller-vs-stepper.md)).
5. **Tolerant format.** The document may contain notes and drafts that never render.
6. **Source order is reading order.** With CSS sticky, a page whose script fails still shows text and
   graphic in sequence.

## A generation target (proposal)

This section is our inference (assumption), extending the Reuters schema with what the other pages in this
strand call for:

```
explanation:
  claim:    one sentence, the finding
  intro:    2-4 lines: why it matters, how to read the page
  graphic:  the base form (chart type or diagram) and its data
  steps:
    - text:       1-2 sentences, one claim
      show:       elements visible in this state
      highlight:  the 1-3 marks the text names
      annotate:   callouts/labels bound to data points
      alt:        what the graphic shows now, and what changed
  outro:    the claim restated; optional exploration (martini glass)
  render:   scroller | stepper | stack | slides
```

An LLM's job then splits cleanly: (a) turn source text into this structure, (b) render the structure with
fixed, tested templates. Step (a) is checkable by a human editor in plain text before anything is drawn,
which mirrors the newsroom division of labour.

## What this does not solve

- Choosing the base graphic ([Chart choice by relationship](chart-choice-by-relationship.md)).
- Whether there is a finding worth stepping through ([Finding before form](finding-before-form.md)).
- Hand-finished artwork: at Reuters and the NYT the backgrounds are often Illustrator files exported with
  ai2html or ai2svelte. The schema carries the sequence, not the craft of the picture.

## Related

- [Scrollytelling](scrollytelling.md), [Annotation layer](annotation-layer.md),
  [Progressive construction](progressive-construction.md)
- [Reuters Graphics](../entities/reuters-graphics.md), [NYT Graphics](../entities/nyt-graphics.md),
  [The Pudding](../entities/the-pudding.md)

## Accessible linear fallback (accessibility strand)
Because order, per-step text and per-step `altText` are data, a static renderer can emit the whole sequence as a stacked
document (step text, figure, caption, long description) for no-JS, print, narrow or reduced-motion viewing, and a stepper
with Next/Previous buttons gives keyboard operation. This follows from the schema; no newsroom documentation read here
describes such a fallback (assumption). Extend `altText` with a longer description field and a "what changed" sentence.
Details: [accessible interactive figures](accessible-interactive-figures.md), [describing explanatory figures](describing-explanatory-figures.md).

## Procedural steps as data (added 2026-12-03)

The newsroom step object sequences a *story*. When the input is a procedure, the how-to and procedural strands suggest
extra fields per step so that one step list can render as a tutorial, a how-to page, a slide build and a job aid
(our synthesis; field sources in brackets):

```
step:
  location:   where the action happens, first            # Google developer style guide
  goal:       why this step, before the action           # Google
  action:     one imperative action, verb first          # Google; wikiHow
  result:     what the performer should see next         # Google; Diataxis "narrative of the expected"
  check:      how to tell it worked / signs of going wrong  # Diataxis; ATK and Evans exemplars
  decision:   if-then branch, with an undo or way back   # Burian emergency checklists
  visual:     key frame, performer's viewpoint for hand work  # see animation page
  routine:    true | false (job aid vs supportive explanation)  # 4C/ID
```

Rationale and evidence: [event segmentation and step structure](event-segmentation-and-step-structure.md) (step
grammar, step size), [checklists and job aids](checklists-and-job-aids.md) (rendering the same list as a checklist),
[perform now vs learn for later](perform-now-versus-learn-for-later.md) (which render to choose),
[animation vs static graphics](animation-versus-static-graphics.md#human-movement-and-procedural-motor-knowledge).
Sources: [Google style guide](../../raw/how-to-exemplars/google-developer-style-guide-procedures.md),
[wikiHow](../../raw/how-to-exemplars/wikihow-writers-guide.md), [Burian 2014](../../raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md),
[Diataxis](../../raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md). The `routine` flag is an
assumption about how 4C/ID's split would be encoded ([four-component instructional design](four-component-instructional-design.md)).
