---
title: Scrollytelling (scroll-driven sequence with a pinned graphic)
type: concept
tags: [data-storytelling, scrollytelling, layout, sticky-graphic, responsive, implementation]
sources: [raw/data-storytelling/goldenberg-2017-how-to-implement-scrollytelling.md, raw/data-storytelling/goldenberg-2017-responsive-scrollytelling.md, raw/data-storytelling/pudding-scrollytelling-sticky.md, raw/data-storytelling/scrollama-readme.md, raw/data-storytelling/svelte-scroller-readme.md, raw/data-storytelling/bostock-2014-how-to-scroll.md, raw/data-storytelling/vallandingham-2015-so-you-want-to-build-a-scroller.md, raw/data-storytelling/reuters-graphics-components-scroller.md, raw/data-storytelling/pearce-2016-chart-diary-and-tools.md, raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md, raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md, raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md]
updated: 2026-12-02
---
# Scrollytelling (scroll-driven sequence with a pinned graphic)

**Definition** (Russell Goldenberg, The Pudding): scrollytelling is when content, e.g. a graphic, is
revealed or changed as the reader scrolls. "It does not alter scroll behavior, but simply monitors it."
Its opposite is **scrolljacking**, where script takes over the scroll mechanics, "generally considered bad
practice" ([note](../../raw/data-storytelling/goldenberg-2017-how-to-implement-scrollytelling.md)).

It became the newsroom default because it needs no input other than the one every reader already performs
([Static first](static-first-visual-storytelling.md)): Tse's guidance is that if motion is needed, it
should be triggered by scroll.

## Anatomy: the sticky graphic pattern

```
[ ordinary article text ]
+---------------------------------------------+
| scroll section                              |
|  step 1 text   |                            |
|  step 2 text   |   graphic, pinned while    |
|  step 3 text   |   the steps scroll past    |
|  ...           |                            |
+---------------------------------------------+
[ ordinary article text ]
```

- **Steps**: an ordered list of short text blocks. Each is a trigger: when it crosses a line in the viewport
  (by default the middle), the graphic switches to that step's state.
- **Graphic**: scrolls into view, sticks for the duration of the steps, then releases, because "often the
  scrollytelling portion is not the entire story".
- **Two layouts**: side by side (text column beside the graphic) and overlay (text boxes scroll over a
  full-width graphic) ([sticky note](../../raw/data-storytelling/pudding-scrollytelling-sticky.md)).
- **State model** shared by [Scrollama](../entities/scrollama.md), svelte-scroller and Reuters'
  ScrollerBase: `index` (active step), `offset` or step progress (0 to 1 within the step), overall
  `progress`. Discrete changes hang off `index`; continuous ones off the progress values.
- Adam Pearce's graph-scroll.js dims inactive text steps (its README example uses opacity .3) so the reader
  sees which sentence the graphic currently answers to.

## Rules

Bostock's "How To Scroll" (3 November 2014) gives five; the headings below are verbatim from the essay
([note](../../raw/data-storytelling/bostock-2014-how-to-scroll.md)):

1. Prefer scrolling to clicking.
2. Allow rapid, incremental, reversible scrolling.
3. Provide instantaneous, consistent feedback.
4. Avoid unwanted disruptions.
5. Support standard keyboard controls.

Practical corollaries from the other sources:

- **Something must always move.** If the reader scrolls and nothing responds, the page feels broken
  (Bostock, rule 3). The moving step text provides this for free in the side-by-side layout.
- **Every step defines a complete state.** Fast scrolling can skip step events. Vallandingham's fix: draw
  everything once, give each step a function that shows its own elements and hides its neighbours', and on a
  jump run all intermediate steps in order
  ([note](../../raw/data-storytelling/vallandingham-2015-so-you-want-to-build-a-scroller.md)). Simpler
  still: make each step a declarative description of what is visible.
- **Going up works like going down.** Libraries report direction; leaving a step upwards restores the
  previous state.
- **Pin with CSS.** `position: sticky` replaces the JavaScript that used to fix and release the graphic;
  script only detects the active step. Unsupported browsers fall back to source order.
- **No `vh` units for step heights** on mobile; browser toolbars resize the viewport while scrolling and
  shift the triggers. Measure in pixels.
- **No parallax by default**; svelte-scroller's README warns it "can be unpleasant for people with high
  motion sensitivity".
- **Alt text per step.** Reuters' component takes an `altText` for the graphic at each step
  ([note](../../raw/data-storytelling/reuters-graphics-components-scroller.md)).
- **Keep it short.** "A few steps to grab the user and make your point and then you're out" (Goldenberg).

## When it is worth it, and when to stack instead

Goldenberg's test: keep the scroll-driven graphic only "if the transitions are truly meaningful, and not
just something to make it pop". Change over time and spatial movement qualify. Otherwise **stack**: show
the steps as a vertical series of static charts, each with its text. Stack when:

- the steps are understood as well or better as stand-alone charts;
- many animations would hurt performance;
- a small screen needs a different chart form anyway;
- time is short: a static chart is quicker to build and debug.

Pearce's diary records the same decision made in production: a scroll transition between two charts "felt a
little superfluous" and became two static charts.

A sharper version of the test (assumption): pin the graphic when consecutive steps share most of their
marks and the reader benefits from seeing *what stays the same* (same axes, same map, one element added or
highlighted). Stack when consecutive steps are different pictures.

## Criticism

Robert Kosara's "The Scrollytelling Scourge" (2016) calls the form often "awkward, brittle, and gets in
the way", objecting chiefly to scroll-jacking and to pages where scrolling merely advances an animation instead
of moving content; his advice is to follow Bostock if you must scroll at all, but "even better: don't" (checked against the
post of 25 May 2016; [debate note](../../raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md)). The
definition at the top of this page already excludes what he attacks most. The remaining dispute is covered
in [Scroller vs stepper](scroller-vs-stepper.md).

## Exemplars

From Scrollama's "in the wild" list (URLs in the
[README note](../../raw/data-storytelling/scrollama-readme.md); not opened by us): The Pudding, "Women's
Pockets are Inferior" (https://pudding.cool/2018/08/pockets/); ProPublica, "The Billionaire Playbook";
Washington Post, "How the opioid epidemic evolved"; Jared Wilber, "The Permutation Test"
(https://www.jwilber.me/permutationtest/). Named by Vallandingham: NYT, "The Clubs That Connect The World
Cup"; Bloomberg, "American Truck Addiction".

## Generating it from text

- Segment the input into 3 to 8 steps, one claim each, one or two sentences per step.
- Choose one base graphic that all steps share; express each step as a state of it (what is shown, what is
  highlighted, which annotation is on). See [Steps as data](steps-as-data.md) and
  [Progressive construction](progressive-construction.md).
- If no single base graphic serves all steps, emit a stack of static figures instead.
- Emit markup in reading order (step text and its graphic state adjacent), so the page degrades to the
  stacked version without script, and so the same content can be cut into slides.

## Fits

Interactive HTML: native. Slides: each step becomes a build of one slide. Static: stack, or small multiples.

## Related

- [Scroller vs stepper](scroller-vs-stepper.md), [Steps as data](steps-as-data.md),
  [Annotation layer](annotation-layer.md)
- [Progressive construction](progressive-construction.md),
  [Interactive article anatomy](interactive-article-anatomy.md)
- [The Pudding](../entities/the-pudding.md), [Scrollama](../entities/scrollama.md),
  [Mike Bostock](../entities/mike-bostock.md)

## Accessibility (accessibility strand)
[Chartability](../entities/chartability.md) fails scroll-driven experiences that cannot be altered (must be optional, with a "next" control for keyboard
users); WCAG 2.3.3 allows scrolling but not added scroll-linked motion such as parallax unless disableable. No empirical
study of scrollytelling with screen readers was found. Rules and the stacked fallback: [accessible interactive figures](accessible-interactive-figures.md).
