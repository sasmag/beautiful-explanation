---
title: Seeing Theory
type: entity
tags: [project, interactive-textbook, statistics, course-material, d3]
sources: [raw/interactive-articles/seeing-theory.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md]
updated: 2026-12-03
---
# Seeing Theory

"A visual introduction to probability and statistics" at https://seeing-theory.brown.edu/, created by
Daniel Kunin at Brown University with D3.js; source at https://github.com/danielkunin/Seeing-Theory
([note](../../raw/interactive-articles/seeing-theory.md)). The repository version read for this wiki has
five units of three sections each. The live site (checked 2026-12-03) is marked "archived for reference" and lists six chapters (Basic Probability, Compound Probability, Probability Distributions, Frequentist Inference, Bayesian Inference, Regression Analysis), three sections each; the template analysis below comes from the older repository chapter.

Seeing Theory is the **textbook form** of the genre. Where a [Distill](distill-pub.md) or Ciechanowski article is one long
argument, Seeing Theory is a grid of uniform units meant to sit beside a course.

## The section template

Every section read follows the same recipe:

1. Two or three sentences that define the concept.
2. One large visualisation built on a physical random experiment: a coin, a die, points dropped on a
   square with an inscribed circle.
3. A pair of buttons: do it once ("Flip the Coin") and do it many times ("Flip 100 times").
4. An instruction to change the setup ("Change the 'weight' of the coin by dragging...") and watch the
   observed result follow.
5. The formula, placed after the experiment has been introduced, next to numbers that update live.

## What makes it work

- **Once, then many.** A single trial shows the mechanism. A batch shows the law (the running average
  converging to the expected value). The pair lets the reader control the jump from event to distribution.
  See [interaction vocabulary](../concepts/interaction-vocabulary.md).
- **Observed versus theoretical on the same axes.** The reader sees the empirical quantity chase the
  theoretical one, and can move the theoretical one.
- **Concrete apparatus.** Estimation is taught by estimating pi with dropped points, not by an abstract
  estimator.
- **Uniform template.** Readers learn the interface once. Authors fill slots. This is the property that
  makes the format suitable for generated course material (assumption).
- **Embeddable units.** Each visualisation can be embedded on its own by iframe with a unit and section
  number, so teachers can drop single units into their own pages.
- **Designer involvement** (unverified): a search summary of a 2018 Brown Daily Herald article says the
  project began as a class project and that a RISD-trained designer reshaped its visual design.

## Limits

- Text is thin. It is explicitly a supplement to a textbook and a teacher, not a stand-alone explanation
  (README).
- No narrative arc across sections and no motivating question. Compare
  [anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md).

## Teardown (2026-12-03)
The landing page and Chapter 1 were rendered, operated and measured
([note](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md)). A chapter is a split screen: a
435px text column (Assistant 18px / 25.2px, about 50 characters per line) on a pale blue panel, and a fixed
691px visualisation panel that switches with the section scrolled into view. Theory is blue, observation green,
and the prose names these colours. The once / 100-times buttons and draggable true-probability bars match the
template above, but on Chapter 1 the formula comes before the experiment, not after it: the template is not
uniform across chapters. On a 390px phone the split layout is kept (text column 133px, about 20 characters per
line, overlapping header): effectively unusable.

## Related

- [Setosa "Explained Visually"](setosa-explained-visually.md)
- [Interaction vocabulary](../concepts/interaction-vocabulary.md)
- [Affordances of interactive articles](../concepts/affordances-of-interactive-articles.md)
