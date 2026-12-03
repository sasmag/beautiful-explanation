---
title: Martini glass structure
type: concept
tags: [data-storytelling, narrative-structure, author-driven, exploration]
sources: [raw/data-storytelling/segel-heer-2010-narrative-visualization.md, raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md, raw/data-storytelling/rosling-presentation-technique-secondary.md, raw/data-storytelling/propublica-data-style-guide.md, raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md]
updated: 2026-12-03
---
# Martini glass structure

A two-phase structure named by Segel and Heer (2010): the piece starts with a tightly guided, author-driven
narrative (the narrow **stem**) and, once the author's point is made, opens into free, reader-driven
exploration (the wide **bowl**)
([note](../../raw/data-storytelling/segel-heer-2010-narrative-visualization.md); sections 4.3-4.4 of the
paper were read directly on 2026-12-03). In the paper the stem is introduced by "questions, observations, or
written articles"; occasionally no text is used and the piece relies on an interesting default view or
annotations. The authors report it as the most common structure across the interactive examples they
examined.

## How it works

1. **Stem.** A linear sequence with messaging: the author introduces the visual, teaches how to read it, and
   walks through the main observations. The reader's only job is to advance.
2. **Transition.** The same visual stays on screen; controls appear or become active.
3. **Bowl.** The reader filters, selects or looks up their own case. By now they know the encoding and the
   headline finding, so exploration has a frame.

The reason for the order: exploration needs a mental model of the chart and a question worth asking; the
stem supplies both (assumption; this is the usual reading of the pattern).

## Exemplars

- **Hans Rosling's talks** are a live martini glass turned inside out: the Gapminder tool is fully
  reader-driven, and the talk imposes a stem on it: axes explained, an expectation stated, then the animation
  played and narrated ([Hans Rosling](../entities/hans-rosling.md); details unverified).
- **Sarma and Kay's study materials**: their "narrative + interactivity" versions used scrolling or
  steppers to advance the narrative, followed by an exploratory section
  ([note](../../raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md)).
- **News applications** in ProPublica's sense, pieces that "let readers see how they're personally
  affected", commonly open with a short framing story before the look-up
  ([note](../../raw/data-storytelling/propublica-data-style-guide.md)) (the link to the martini glass is our
  reading; assumption).

## What the evidence says about the bowl

In Sarma and Kay's experiment the stem did the work: narrative raised recall by about 10 points; adding the
exploratory part added about 2, statistically indistinguishable from nothing. On time and
interactions, narrative may have had a small positive effect on time spent and likely did not raise the
number of non-trivial interactions (wide intervals). An earlier version of this page said narrative readers
spent less time in the exploratory section; the paper does not say that (corrected 2026-12-03). Newsroom
experience points the same way, with a caveat: Aisch measured that most readers did not click a prominent
button in some 2015 graphics, and warns against reading that as "readers ignore interactives"
([Static first](static-first-visual-storytelling.md)).

So the bowl is not where the explanation happens. Reasons to include one anyway:

- **Personal relevance**: "what about my country / my income / my town".
- **Trust**: sceptical readers can check that the author did not cherry-pick (Aisch's argument in his 31 March 2017 post
  "In Defense of Interactive Graphics"; untested per Sarma and Kay).
- **Reference use**: the piece doubles as a look-up tool after the story is read.

## When to use / when not

Use when the dataset has an obvious "find yourself" dimension or when credibility depends on showing the
full data. Skip when the content is a single argument with no instance the reader would look up; a plain
author-driven sequence is cheaper and loses nothing measurable.

## Generating it from text

- Extract the linear argument first and build the stem as an ordinary step sequence
  ([Scrollytelling](scrollytelling.md), [Steps as data](steps-as-data.md)).
- Identify the one dimension a reader would want to vary (entity, place, year, personal value). No such
  dimension, no bowl.
- The bowl reuses the final graphic of the stem with at most one or two controls, and a one-line prompt
  saying what to try. ProPublica's top-matter rule applies: tell the reader how to start using the
  interactivity.
- The stem must be complete without the bowl.

## Fits

- Interactive HTML: yes.
- Slides: the stem only; the bowl becomes a live demo by the presenter (Rosling's format) or a link.
- Static: the stem only; a small-multiples panel or a table can stand in for the bowl (assumption).

## Related

- [Narrative visualisation design space](narrative-visualization-design-space.md)
- [Explorable narrative structure](explorable-narrative-structure.md)
- [Explanatory narrative vs exploratory interactivity](explanatory-narrative-vs-exploratory-interactivity.md)
