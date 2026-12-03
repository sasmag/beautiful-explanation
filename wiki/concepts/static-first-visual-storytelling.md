---
title: Static first: the newsroom rules for when to make something interactive
type: concept
tags: [data-storytelling, interactivity, newsroom, rules, tooltip, mobile]
sources: [raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md, raw/data-storytelling/pearce-2016-chart-diary-and-tools.md, raw/data-storytelling/propublica-data-style-guide.md, raw/data-storytelling/goldenberg-2017-responsive-scrollytelling.md, raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md, raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md, raw/data-storytelling/nyt-ai2html-and-archieml.md]
updated: 2026-12-03
---
# Static first: the newsroom rules for when to make something interactive

Around 2016 the graphics desks that had made interactive news graphics famous changed their default. The
clearest statement is Archie Tse's talk "Why We Are Doing Fewer Interactives"
([slides note](../../raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md)). This page
states the rules, shows them applied, and records where other sources draw the line differently.
It complements [Interaction as a cost](interaction-as-a-cost.md) (the same conclusion reached from the
explorable-explanations side) and [Cost of interactivity](cost-of-interactivity.md) (the author's cost).

## The observation

The [NYT graphics desk](../entities/nyt-graphics.md) used to build steppers, tabs and sliders, often as a
way to let readers "see more stuff". Readers were not getting to all of that content. Tse's explanation is
one line: "Readers just want to scroll." The slides give no numbers (checked against the slide deck,
2026-12-03). A figure that "85% of the Times' page visitors online simply ignore interactive infographics"
circulated after a 2016 conference talk, but its source, Gregor Aisch, later disowned that reading: the number
was the share of readers who did not click a prominent button in a couple of 2015 graphics, and "the 85% of
readers didn't ignore the graphic, they just didn't click the button" (vis4.net, 31 March 2017;
[debate note](../../raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md)). Sarma and Kay cite
Aisch and Tse for the weaker claim that a large percentage of readers do not use interactive elements.

## Tse's three rules (2016)

1. **Anything beyond scrolling must be spectacular.** "If you make the reader click or do anything other
   than scroll, something spectacular has to happen."
2. **Assume hidden content is never seen.** "If you make a tooltip or rollover, assume no one will ever see
   it. If content is important for readers to see, don't hide it."
3. **Interactivity is expensive**, because it has to work on every platform.

Consequences he lists for the desk: most visuals are static; much more text is written and edited; motion,
where needed, is triggered by scrolling; interactives still exist "but the bar is now VERY high".

## The rules applied: three redesigns

All from Adam Pearce's 2016 chart diary
([note](../../raw/data-storytelling/pearce-2016-chart-diary-and-tools.md)):

| First version | Problem | Published version |
|---|---|---|
| Two D3 charts that morphed into each other on scroll | The transition explained nothing ("felt a little superfluous") | Two static charts, cleaned up by hand |
| Bubble chart of NBA finals streaks; names on mouse-over | Non-fans had to hover every bubble to read it | Y scale changed to stack players so every one is labelled directly (Tse's suggestion) |
| Scatter of 500+ occupations; job titles in tooltips | Reading it meant hundreds of hovers | All titles printed small on screen; the links, not the labels, appear on hover |

The pattern in all three: when information sits behind an interaction, **redesign the layout until it fits
in view**, or drop it. The third case is worth copying as a move of its own: put the labels on the page and
the data behind the pointer, the reverse of the usual tooltip.

## Where exactly the line is

Sources agree on the direction, not on the strictness:

- **NYT (Tse):** assume no one sees a tooltip.
- **ProPublica style guide:** hover for further detail is fine, but never "when seeing more than one of
  them at the same time is needed to understand" the graphic; every hover needs a touch equivalent; hovers
  in text need a visible marker
  ([note](../../raw/data-storytelling/propublica-data-style-guide.md)).
- **[The Pudding](../entities/the-pudding.md) (Goldenberg):** on mobile, remove hover events and replace them with fixed text or
  annotation; stray touches happen while scrolling
  ([note](../../raw/data-storytelling/goldenberg-2017-responsive-scrollytelling.md)).
- **Gregor Aisch (post of 31 March 2017, read directly):** knowing most readers do not click buttons "means
  that you should not hide important content behind interactions"; interactivity still earns trust by letting
  sceptical readers inspect the data, and the static version should be great on its own.

A rule that satisfies all four: **the message must be complete with zero interaction; interaction may add
precision, personal relevance or the ability to check, never the point itself.**

## What the evidence says

- Sarma and Kay's experiment: adding an authored narrative raised recall by about 10 percentage points;
  adding exploratory interactivity added about 2, with a confidence interval including zero
  ([Explanatory narrative vs exploratory interactivity](explanatory-narrative-vs-exploratory-interactivity.md)).
- The exception with positive evidence is interaction that makes the reader commit to a prediction
  ([Prediction before reveal](prediction-before-reveal.md)). That is a different category from tabs,
  filters and tooltips, and arguably meets Tse's "spectacular" bar (assumption).

## What "static" means in practice

Not a screenshot. The NYT's ai2html tool exports hand-finished artwork as an image with the labels as real
HTML text on top, drawn once per screen width
([note](../../raw/data-storytelling/nyt-ai2html-and-archieml.md)). Static therefore means: composed,
annotated, responsive, and readable without input. See [Annotation layer](annotation-layer.md).

## Checklist for a generated explanation

1. Read the page without touching it. Is every claim of the text visible in some graphic state?
2. For each control: what would be lost if it were replaced by two or three static panels? If nothing, emit
   the panels (small multiples or a [scroll sequence](scrollytelling.md)).
3. For each tooltip: is the value needed to get the point? Then print it as a label.
4. Does it work with touch, keyboard and a narrow screen? If that costs more than the control is worth,
   remove the control.
5. Spend the saved effort on the words: headline, step text, annotations.

## Open points

- The reader-behaviour claim rests on internal newsroom analytics that were never published in detail
  (as far as this strand could find); the one number that circulated (85%) measured clicks on one button, not
  attention (see above).
- "Spectacular" is undefined. Candidates from other strands: a simulation the reader steers, a personal
  result, a prediction that gets checked (assumption).

## Related

- [Interaction as a cost](interaction-as-a-cost.md), [Cost of interactivity](cost-of-interactivity.md),
  [Details on demand](details-on-demand.md)
- [Scrollytelling](scrollytelling.md), [Scroller vs stepper](scroller-vs-stepper.md)
- [Martini glass structure](martini-glass-structure.md)
