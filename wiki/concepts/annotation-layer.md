---
title: Annotation layer
type: concept
tags: [data-storytelling, annotation, labelling, messaging, static, charts]
sources: [raw/data-storytelling/pearce-2016-chart-diary-and-tools.md, raw/data-storytelling/nyt-ai2html-and-archieml.md, raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md, raw/data-storytelling/propublica-data-style-guide.md, raw/data-storytelling/ft-visual-vocabulary.md, raw/data-storytelling/goldenberg-2017-responsive-scrollytelling.md, raw/data-storytelling/zhi-2019-linking-and-layout.md, raw/data-storytelling/segel-heer-2010-narrative-visualization.md, raw/data-storytelling/rosling-presentation-technique-secondary.md, raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md, raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md]
updated: 2026-12-02
---
# Annotation layer

The annotation layer is everything written **on** a graphic to say what it shows: the headline that states
the finding, direct labels on marks, callouts with arrows to specific points, shaded and labelled regions,
reference lines, and short explanatory notes. In newsroom practice it is treated as the part that turns a
chart into an explanation.

> "The annotation layer is the most important thing we do"

The line is attributed to Amanda Cox of the New York Times graphics desk; the only written source
this strand could reach is the epigraph of Adam Pearce's swoopy-drag README
([note](../../raw/data-storytelling/pearce-2016-chart-diary-and-tools.md)); its original context is
(unverified).

## Why it carries so much weight

- **It is the messaging.** In Segel and Heer's terms annotation is the messaging tactic applied inside the
  graphic. Sarma and Kay found authored messaging plus ordering raised recall by about 10 points
  ([evidence page](explanatory-narrative-vs-exploratory-interactivity.md)).
- **It replaces hidden interaction.** Tse: assume no one sees a tooltip; do not hide what matters. On mobile
  Goldenberg replaces hover events "with some fixed text or annotation". An annotation is a tooltip that the
  author chose and pinned open.
- **It tells the reader where to look.** A chart shows everything with equal weight; the annotation picks
  the three things that matter. The FT's guidance for ranking charts says it in one line: "Don't be afraid
  to highlight the points of interest."
- **It links words to marks.** Zhi et al. found explicit text-chart linking raised engagement and, in a
  slide layout, recall (abstract-level, unverified details).

## Kinds of annotation

| Kind | Job | Example |
|---|---|---|
| Finding headline | States the conclusion, not the topic | "Crossovers now outsell sedans" rather than "Car sales by type" (illustrative, ours) |
| Direct label | Names a mark where it is, replacing a legend | Player names beside each row in Pearce's finals chart |
| Callout with connector | Explains one specific point | Text plus a curved arrow ("swoopy") to an outlier |
| Region or band | Marks a period or range and names it | Shaded recession years |
| Reference line | Gives the comparison baseline | Average, target, zero, "today" |
| Reading instruction | Teaches the encoding once | "Each dot is one country"; Rosling explains the axes before any data moves |
| Step caption | Says what changed in this state | Step text of a [scroll sequence](scrollytelling.md) |

The taxonomy is ours (assumption), assembled from the practices in the sources.

## Practices documented in the sources

- **Direct labelling over legends.** ProPublica: "It's preferable to label items in a chart directly"; if a
  legend is unavoidable it must be visible with the chart and in the same order. Rosling's labels sit next
  to the data points throughout (secondary, unverified).
- **Redesign until the labels fit.** Pearce's diary: a bubble chart needing mouse-over became a stacked
  layout with room for every name; 500 job titles were printed small rather than tooltipped.
- **Hand placement.** swoopy-drag exists so that annotation text and arrows can be dragged into place in the
  browser and their positions saved: annotation positions are an editorial decision, not a layout
  algorithm's output. Pearce notes that positioning annotations in an unusual coordinate system "was slow
  and tedious".
- **Text as real text.** ai2html exports the artwork as an image and the labels as HTML text on top, so
  labels keep a readable size on every screen and editors can fix wording without redrawing. It "works
  well" for "diagrams or maps in which labels are placed organically around the artwork".
- **Per-width layouts.** The same tool takes one artboard per screen width: annotation layout is redone for
  narrow screens, not scaled.
- **Collision handling.** [The Pudding](../entities/the-pudding.md)'s starter ships a `checkOverlap` action that hides overlapping labels
  and `keepWithinBox` to keep floating elements inside their parent.
- **Say what readers will wrongly assume.** FT, on correlation charts: unless told otherwise, many readers
  will assume the relationship is causal. An annotation is the place to tell them.
- **Flag constructed data.** ProPublica: do not show interpolated or predicted data without saying so.

## Generating it from text

The annotation layer is where source text and graphic meet, so it is the most direct thing an LLM can
produce from prose:

1. **Headline** = the claim of the passage, as a sentence with a verb.
2. For each sentence that mentions a specific entity, value, date or threshold: emit a **callout** bound to
   that data point (anchor by data coordinates, not pixels).
3. For each named period or range: a **band**. For each "compared with / above / below X": a **reference
   line**.
4. **Direct labels** for every series or category the text names; unnamed ones go grey and unlabelled.
5. One **reading instruction** if the chart form is unfamiliar.
6. Budget: about three to five annotations per view (assumption); more than that, split into steps and show
   one or two per step ([Progressive construction](progressive-construction.md)).
7. Use the same word and the same colour in the text and on the chart for the same thing.
8. Check collisions at narrow width; move or drop labels rather than shrinking them below legibility.

## Fits

Static: essential, it is the only narration available. Slides: one annotation per build. Interactive HTML:
annotations per step; tooltips only for precision beyond the annotated points
([Details on demand](details-on-demand.md)).

## Open questions

- No controlled study on annotation density or placement was found in this strand.
- The source and date of the Cox quote need confirming.

## Related

- [Static first](static-first-visual-storytelling.md), [Scrollytelling](scrollytelling.md)
- [Chart choice by relationship](chart-choice-by-relationship.md)
- [NYT Graphics](../entities/nyt-graphics.md)
