---
title: Narrative visualisation design space (Segel and Heer)
type: concept
tags: [data-storytelling, taxonomy, genres, author-driven, reader-driven, messaging]
sources: [raw/data-storytelling/segel-heer-2010-narrative-visualization.md, raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md, raw/data-storytelling/mckenna-2017-visual-narrative-flow.md]
updated: 2026-12-03
---
# Narrative visualisation design space (Segel and Heer)

Segel and Heer's 2010 paper "Narrative Visualization: Telling Stories with Data" gave the field its
vocabulary. Read directly from the paper (abstract and section 4) on 2026-12-03; the tactic labels below are
the paper's own ([note](../../raw/data-storytelling/segel-heer-2010-narrative-visualization.md)). An earlier
version of this page rested on search summaries and flagged the labels as unverified.

## What they did

They collected 58 examples, mostly from online journalism, also from graphic design, comics, business, art
and visualisation research, and described each along three dimensions.

## 1. Genre: the overall visual form

Seven genres: **magazine style** (a figure embedded in a page of text), **annotated chart**, **partitioned
poster** (several views side by side), **flow chart**, **comic strip**, **slide show**, **film/video/animation**.
The list is theirs; the glosses in brackets are ours (assumption). The paper says genres differ mainly in
number of frames and ordering, and are not mutually exclusive.

Genres combine. A scroll-driven article is roughly a slide show whose slides are annotated charts, advanced
by scroll ([Scrollytelling](scrollytelling.md)) (assumption).

## 2. Visual narrative tactics: helping the reader follow

- **Visual structuring**: show the shape of the whole and where the reader is (progress bar, checklist,
  consistent frame).
- **Highlighting**: direct attention to the element under discussion (colour, motion, zoom).
- **Transition guidance**: keep the reader oriented when the view changes (animated transitions, object
  continuity).

## 3. Narrative structure tactics: who controls what

- **Ordering**: the path through the views (linear, user-directed path, random access).
- **Interactivity**: what the reader can manipulate.
- **Messaging**: the words: headlines, captions, annotations, introductions, summaries.

## The author-driven / reader-driven spectrum

| | Author-driven | Reader-driven |
|---|---|---|
| Ordering | Strict linear path | No prescribed order |
| Messaging | Heavy | None |
| Interactivity | None | High |

Most real pieces are hybrids. Three hybrid structures recur:

- **[Martini glass](martini-glass-structure.md)**: guided narrative first, free exploration after.
- **Interactive slideshow**: a fixed sequence of slides; the reader may explore within each before moving
  on. Suits complex stories with several distinct points (assumption).
- **Drill-down story**: an overview presents the theme; the reader picks instances to open. The author
  still decides which details exist and where they sit.

## Later refinement

McKenna et al. 2017 analysed 80 stories and named seven "flow-factors": navigation input, level of
control, navigation progress, story layout, role of visualisation, story progression, navigation feedback
([note](../../raw/data-storytelling/mckenna-2017-visual-narrative-flow.md)). They read as a finer split of
Segel and Heer's ordering and interactivity dimensions (assumption).

## Using it

**As a spec sheet.** Before generating an explanation, fill in: genre; ordering; what is interactive, if
anything; where the messaging sits (headline, per-step text, on-chart annotation, closing summary).

**As a completeness check.** For each view of a generated piece:

1. Does the reader know where they are in the whole? (structuring)
2. Is it obvious where to look? (highlighting)
3. If the view just changed, can the reader tell what changed? (transition guidance)
4. Is there a sentence that says what this view means? (messaging)

**As a mapping to output formats** (assumption):

| Target | Natural genre | Structure |
|---|---|---|
| Static visualisation | Annotated chart or partitioned poster | Author-driven; order implied by layout |
| Slides | Slide show | Author-driven; one message per slide |
| Interactive HTML | Magazine style + scroll-driven slide show | Author-driven, optionally martini glass |

## Evidence on the spectrum

Sarma and Kay tested the two ends as ingredients: authored narrative helped recall, exploratory
interactivity hardly did
([Explanatory narrative vs exploratory interactivity](explanatory-narrative-vs-exploratory-interactivity.md)).

## Related

- [Explorable narrative structure](explorable-narrative-structure.md) (the same question for explorables)
- [Interactive article anatomy](interactive-article-anatomy.md)
- [Static first](static-first-visual-storytelling.md)
