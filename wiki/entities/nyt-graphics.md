---
title: New York Times Graphics desk and The Upshot
type: entity
tags: [newsroom, data-storytelling, static-first, annotation, tools]
sources: [raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md, raw/data-storytelling/nyt-ai2html-and-archieml.md, raw/data-storytelling/pearce-2016-chart-diary-and-tools.md, raw/data-storytelling/bostock-2014-how-to-scroll.md, raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md, raw/data-storytelling/goldenberg-2017-how-to-implement-scrollytelling.md, raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md, raw/production-processes/storybench-nyt-graphics-ebola.md, raw/production-processes/corum-see-think-design-produce-3.md]
updated: 2026-12-03
---
# New York Times Graphics desk and The Upshot

The New York Times graphics desk is the newsroom most often cited as the benchmark for visual explanation
in journalism, and the one whose change of mind about interactivity is best documented. This page collects
what this strand could verify about how it works. Much of the desk's output and several well-known talks
could not be reached from the research sandbox, so the page is thinner on people than on methods.

## What it contributed to this wiki

- **The static-first rules.** Deputy graphics director Archie Tse's 2016 talk "Why We Are Doing Fewer
  Interactives": readers just want to scroll; anything beyond scrolling must be spectacular; assume no one
  sees a tooltip; most visuals are static; more text is written and edited
  ([Static first](../concepts/static-first-visual-storytelling.md)).
- **The annotation doctrine.** "The annotation layer is the most important thing we do", attributed to
  Amanda Cox ([Annotation layer](../concepts/annotation-layer.md); original context unverified).
- **Scroll rules.** Mike Bostock wrote "How To Scroll" (3 November 2014) while at the Times (Wikipedia lists him as a Times graphics editor, leaving in 2015)
  ([Mike Bostock](mike-bostock.md), [Scrollytelling](../concepts/scrollytelling.md)).
- **Prediction as interaction.** "You Draw It" (Aisch, Cox, Quealy) is cited by Sarma and Kay as the
  newsroom example of interaction designed for learning rather than exploration
  ([Prediction before reveal](../concepts/prediction-before-reveal.md)).
- **Tools** (both open source):
  - **ai2html**: converts Adobe Illustrator artwork into HTML; the art becomes an image and the labels become
    HTML text on top; one artboard per screen width. Presented by Tse as "a tool for making responsive
    graphics with Adobe Illustrator".
  - **ArchieML**: a forgiving structured-text format for writing the words and data of a graphic in a
    shared Google Doc ([Steps as data](../concepts/steps-as-data.md)).
  - ScrollStory, a jQuery scroll library "used for some projects at The New York Times" (per Goldenberg).

## How the desk works, as far as documented

- **Illustrator-finished static graphics** are the main product; code (D3) often generates a starting point
  that is then refined by hand (Pearce's diary; ai2html docs).
- **Editing by redesign.** Pearce records Tse's intervention on a bubble chart that needed mouse-over:
  change the scale so every player can be labelled directly.
- **Fit one screen.** Charts are squeezed until the whole comparison is visible at once, on a phone too.
- **Deadline pragmatism.** Forms are simplified when data arrives late; a rough working version comes
  quickly and most time goes into refinement (Pearce).
- **Stand-alone visual stories** have replaced many small graphics embedded in articles (Tse).

## People named in this strand

- **Archie Tse**: deputy graphics director in 2016; author of the three rules and of ai2html.
- **Amanda Cox**: source of the annotation line; co-author of "You Draw It". Further detail unverified.
- **Mike Bostock**: creator of D3; author of "How To Scroll".
- **Gregor Aisch**: "The Clubs That Connect The World Cup" (named by Vallandingham as a scroll exemplar);
  his Information+ 2016 talk and 2017 post "In Defense of Interactive Graphics" are the counterweight to
  reading Tse's rules as "never interactive" (via Sarma and Kay and search summaries).
- **Adam Pearce**: moved from Bloomberg Graphics to the NYT in 2016 (inferred from his diary, which marks his first NYT byline); his chart diary is the best first-hand process record
  found; author of graph-scroll.js and swoopy-drag.

## Exemplars named in the sources (not opened by us)

- "The Clubs That Connect The World Cup" (2014):
  http://www.nytimes.com/interactive/2014/06/20/sports/worldcup/how-world-cup-players-are-connected.html
- "How Far Is Europe Swinging to the Right?" (2016):
  http://www.nytimes.com/interactive/2016/05/22/world/europe/europe-right-wing-austria-hungary.html
- Hurricane Harvey rainfall map (2017):
  https://www.nytimes.com/interactive/2017/08/24/us/hurricane-harvey-texas.html

## Gaps

No NYT page could be opened; Amanda Cox's talks, Hannah Fairfield's "The Power of the Reveal" (listed in
OpenVis Conf 2015 notes) and the desk's year-end collections remain to be read.

## Teardown (2026-12-03)

A browser teardown of "You Draw It" was attempted on 2026-12-03
(https://www.nytimes.com/interactive/2015/05/28/upshot/you-draw-it-how-family-income-affects-childrens-college-chances.html).
Both curl (HTTP 403) and headless Chromium were refused: the page rendered only a bot wall ("You have been
blocked from The New York Times because we suspect that you're a robot."). No measurements were taken and
no raw note was written; the claims about "You Draw It" on this page still rest on Sarma and Kay. A
teardown needs either a logged-in browser run by the owner or a different access route.

## Related

- [The Pudding](the-pudding.md), [Reuters Graphics](reuters-graphics.md),
  [FT Visual Vocabulary](ft-visual-vocabulary.md)

## Desk workflow (strand: production-processes)
Assess resources and visual potential; read drafts for opportunities; brainstorm; sketch; assign; graphics
editor shapes the piece; final edit and art direction by the graphics director; separate desktop and mobile
versions as planned cost ([note](../../raw/production-processes/storybench-nyt-graphics-ebola.md)).
Sketching philosophy: [Jonathan Corum](jonathan-corum.md),
[sketch-before-build](../concepts/sketch-before-build.md).
