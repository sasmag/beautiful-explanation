---
title: Life After Death on Wikipedia - browser teardown
author: Russell Samora (The Pudding)
year: 2018 (dated August 2018 on the page)
url: https://pudding.cool/2018/08/wiki-death/
type: example
accessed: 2026-12-03
fetched: full
---
## Summary
Rendered in headless Chromium (Playwright, 1280x900 and 390x844), measured with `getComputedStyle`, text
and scroll steps read from the live DOM. A data essay on English Wikipedia pageviews of famous people after
their death (July 2015 to August 2018). It is the classic Pudding scrollytelling layout: one full-width
sticky chart under six text cards, which moves from one person (Beyoncé, alive, as a yardstick) to one
death (Prince) to all 84 people above half a million pageviews, and then to comparison events. After the
scroll sequence the essay switches to stacked static-but-explorable figures: a ranked table, a grouped
list and a ridgeline chart with annotations. One accent colour (purple) on a grey page.

## Key points
- **Yardstick first.** Before any death, the reader sees a living celebrity's spike: Beyoncé's pageviews
  around the release of Lemonade ("Her pageviews increased tenfold from about 30 thousand to nearly 300
  thousand."). Then Prince is drawn on the same axes, with Beyoncé greyed, and the axis has to grow to 12M
  for his spike ("over 11 million pageviews").
- **Scroll sequence of six steps** (text cards, in order): Beyoncé's baseline; Lemonade spike with a purple
  callout "Lemonade is released"; Prince before death; Prince after death; all 84 people as dots over
  three years; non-death events for scale (LeBron James NBA Finals, Donald Trump inauguration, Meghan
  Markle royal wedding) as hollow purple circles with a legend "= Living celebrity". Each step changes one
  thing: the series, the scale, or the set.
- **One accent, grey everything else.** Data marks are near-black `rgb(40,40,40)` and greys; the accent
  `rgb(153,50,204)` is used for callouts, the living-celebrity markers and their labels (`rgb(122,40,163)`
  for annotation text). The opening line sets the tone: "It's a big deal." with the three words in three
  purples (`rgb(61,20,81)`, `rgb(107,35,143)`, `rgb(153,50,204)`).
- **Prose ends on a bold instruction that introduces the next figure.** "Let's look at the percent increase
  in pageviews compared to a typical day." / "Here are the number of weeks after death until pageviews
  returned to normal." / "Let's look at the one-week moving average ..." are set in bold as the last
  sentence before each figure.
- **Figure forms after the scroll:** (1) a ranked table of 84 people (name, description, pageviews before,
  48 hours after, percent increase as a dark bar cell), truncated with "SHOW MORE"; (2) a grouped list of
  names by weeks until traffic returned to normal (0 to 13+, and TBD); (3) a ridgeline chart of one-week
  moving averages, 120 days after death, with boxed purple annotations ("Dolores O'Riordan has had the
  highest sustained increase ...") and an "annotations" toggle switch.
- **Definitions placed where they are needed.** A small italic note under the first chart defines
  "adjusted pageviews"; the grouped list carries its own definition of "normal traffic"; the full rules sit
  in "Data & Methods".
- **A filter appears after the scroll sequence:** a fixed "FILTER" tab at the bottom of the viewport with
  cause of death (12 values) and industry (8 values).
- **First person.** The author enters at the turn of the essay ("After Anthony Bourdain died, it seemed
  like everybody (myself included) couldn't talk about anything else.") and Bourdain motivates the second
  half (long-term attention).

## Measurements
- Page ground `rgb(233,233,233)` (light grey). Body text Atlas Grotesk Web 300 (light), 21px / 35.7px (1.7),
  `rgb(63,63,63)`, column 560px, about 49 characters per line, 24px between paragraphs.
- Opening lines 40px / 60px, weight 200, 935px wide, first clause bold.
- Scroll cards: 560px wide, background the page grey, `box-shadow: rgba(63,63,63,.25) 0 0 10px 2px`,
  padding 16px, text 21px light; each step block about 1,000-1,075px tall (more than one viewport).
- Sticky figure 1264x900 (`position: sticky; top: 48px`), i.e. full viewport width; chart SVG 1232x720.
  Later figures: table 720px, ridgeline figure 944-960px; the text column is 560px, so figures run 1.3x (table) to
  2.3x (sticky chart) the column.
- Chart type: axis labels Menlo 11px uppercase `rgb(131,131,131)`; dotted gridlines; annotation labels Atlas
  12px. Table: names Atlas 12px, numbers Menlo 12px, percent cell dark grey `rgba(91,91,91,.8)`.
- Section heads: one h3 only ("Data & Methods", 24px bold). The body has no other headings.
- Links in prose: text colour, 1px solid bottom border.
- Controls: 1 "SHOW MORE" button, 1 annotation toggle, the fixed filter panel (20 options). No sliders.
- Document height about 14,000px at 1280px.
- Mobile 390x844: text 16px / 27.2px, about 40 characters per line; the sticky chart fills the screen
  (374x844) with cards scrolling over its lower part; the table collapses the description columns; the
  ridgeline stays readable at 374px; horizontal overflow was detected (`scrollWidth` > viewport).

## Structure
- **Opening move:** a two-line statement in large type ("When a famous person dies, articles are written,
  tweets are tweeted, and Wikipedia is updated. It's a big deal.") with the first chart already visible
  below it, then "But just how big?"
- **Sequence:** scroll sequence (one person alive -> one death -> all deaths -> deaths vs big events) ->
  prose on why Wikipedia traffic is a proxy -> percent increase table -> weeks-to-normal list -> sustained
  attention ridgeline -> short reflective close -> Data & Methods.
- **How each figure is introduced:** inside the scroll sequence, each card says what to look at in the
  current state; after it, a bold closing sentence of the paragraph names the measure the next figure shows.
- **Where interaction appears and what it asks:** scrolling changes the chart state; afterwards the reader
  can expand the table, toggle annotations off and filter by cause or industry. No predictions, no inputs.
- **How it ends:** "There are many ways to process death. For me, quantifying the public reaction offers a
  different way to look at these often unexpected, tragic events." Then methods (date range, inclusion
  thresholds, the definition of a return to normal, link to code and to the live-streamed development).

## Short quotes (optional, each < 40 words)
- "When a famous person dies, articles are written, tweets are tweeted, and Wikipedia is updated."

## Why it matters for this wiki
Confirms [accent on grey](../../wiki/patterns/accent-on-grey.md) (one purple),
[concrete hook](../../wiki/patterns/concrete-hook.md) and
[instances before the rule](../../wiki/patterns/instances-before-the-rule.md) (Beyoncé, then Prince, then all
84), [one new thing per step](../../wiki/patterns/one-new-thing-per-step.md) (each card changes one aspect),
[contrasting cases](../../wiki/patterns/contrasting-cases.md) (living celebrity events as the comparison
set), [annotate the finding](../../wiki/patterns/annotate-the-finding.md) (callouts in the chart, annotation
toggle) and [main line plus details](../../wiki/patterns/main-line-plus-details.md) (definitions in notes,
methods at the end). The scroll-then-stack shape matches the static-first reading of
[scrollytelling](../../wiki/concepts/scrollytelling.md): scroll-driven only where the transitions carry
meaning (scale change, set change). Silent on [predict, then reveal](../../wiki/patterns/predict-then-reveal.md).
The bold "Let's look at ..." sentence before each figure is a figure-introduction move worth naming (the
prose tells the reader which measure is coming).
Entity: [The Pudding](../../wiki/entities/the-pudding.md).
