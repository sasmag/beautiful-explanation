---
title: Seeing Theory (landing page and Chapter 1, Basic Probability)
author: Daniel Kunin et al. (Brown University)
year: n.d. on the pages read (press links on the landing page are dated 2017 and 2018)
url: https://seeing-theory.brown.edu/
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03 (mobile also with `isMobile: true`). The landing page and Chapter 1
(https://seeing-theory.brown.edu/basic-probability/index.html, three sections) were measured and
operated (buttons clicked, panels screenshotted per section). Other chapters were not rendered. Screenshots
inspected, not stored. Earlier text-only note: [seeing-theory](../interactive-articles/seeing-theory.md).

## Summary
An interactive probability and statistics textbook. The landing page (dark, full-screen, animated ring of
coloured circles, title, one "Start" button, a banner "This site is archived for reference") leads to six
chapters of three sections each. A chapter page is a split screen: a narrow scrolling text column on a pale
blue panel on the left, and a large white visualisation panel on the right that switches with the section in
view. Each section: a definition, sometimes a formula, a physical random experiment (coin, die, deck of cards)
with "once" and "100 times" buttons, and an instruction to change the setup by dragging or clicking.

## Key points
- Scroll-triggered figure: the right-hand panel (about 691 x 550-900px) is fixed while the text scrolls; when
  the reader reaches "Chance Events", "Expectation" or "Variance", the panel shows that section's chart
  (screenshots per section). A blue progress bar at the top of the text panel grows with reading.
- Colour carries the argument: theoretical quantities are blue (rgb 100,189,255: "true probability" bars, the
  dashed expectation line, the true-variance square), observed quantities green (rgb 0,208,161: observed bars,
  running mean, running variance). The prose names the colours in coloured words ("dragging the true
  probability bars (on the right in **blue**)", "running average of squared differences (in green) ...
  true variance (in blue)"). The word "green" in the text is rgb(70,200,178), close to but not the figure's
  green.
- Controls: buttons in the text column next to an icon of the apparatus (coin, die, card): "Flip the Coin" /
  "Flip 100 times", "Roll the Die" / "Roll 100 times", "Draw a Card" / "Draw 100 times". Direct manipulation in
  the figure: the true-probability bars are dragged up or down (cursor `row-resize`); cards are toggled in or
  out of the deck by clicking.
- After "Roll 100 times" the running mean (green line) visibly converges to the dashed blue 3.5 line
  (screenshot).
- Variance is drawn as an area: squared differences appear as squares, the true variance as a blue square
  labelled 8.25.
- Formula placement on Chapter 1: in "Expectation" and "Variance" the KaTeX formula comes after the definition
  sentence and before the experiment. This contradicts the earlier template note on the entity page ("the
  formula, placed after the experiment"), which was derived from a different, older repository chapter.

## Short quotes (optional, each < 40 words)
- "Draw cards randomly from a deck of ten cards. As you continue drawing cards, observe that the running average of squared differences (in green) begins to resemble the true variance (in blue)."
- "This site is archived for reference" (banner on every page)

## Measurements
Landing page (1280x900): background rgb(42,39,56); font Assistant, sans-serif; H1 "Seeing Theory" 40px
weight 400 white, centred; tagline 18px; one white pill button "Start"; chapter list below with H4 "Chapter n"
24px weight 300; 276 words in all. Ring of circles in five muted hues (teal, blue, olive, rust, raspberry) on
canvas.

Chapter 1 desktop (1280x900):
- Body text: `p` in Assistant, sans-serif; 18px / 25.2px (1.4); black on rgb(214,239,250) (pale blue panel).
  Column 435px inside a left panel of about 512px. Characters per line: 44-57 (median about 50).
- Paragraph spacing: 18px top and bottom margins.
- Headings: chapter cover H4 "Chapter 1" 18px, H1 "Basic Probability" 30px weight 600; section H3 32px weight
  400 (larger than the H1); one-sentence chapter intro set large and light (about 30px, screenshot estimate).
- Chapter cover: three white cards with a circular dark icon each (Chance Events, Expectation, Variance) act
  as a section menu.
- Buttons: `div.button-1`, white, 1px solid rgb(208,208,208), radius 6px, 12.8px text; the "100 times"
  button greys out while running.
- Figure panel: white, x = 550, 691px wide (1.6x the text column); chart text 11px axis ticks, 16px axis
  titles, black axes; marks only in the two hues above.
- Formulas: KaTeX display, centred in the text column.
- Count on Chapter 1: 3 sections, 3 visualisations (coin bars, die convergence line + bar chart, card variance
  squares), 6 run buttons, draggable true-probability bars (2 for the coin, one per face for the die), 10 toggleable cards. Ends with "Next:
  Compound Probability" link and Download / Share.

Mobile (390x844):
- The split layout is kept: text column 133px wide at 14px / 18.2px (19-20 characters per line), visualisation
  panel 211px on the right. The section heading overlaps the hamburger menu and chapter label (screenshot).
  Chart labels stay 11px in a 211px panel. Effectively not usable on a phone.

## Structure
- Opening move (chapter): a cover with the chapter number, title, one sentence ("This chapter is an
  introduction to the basic concepts of probability theory.") and three section cards. No question or hook.
- Sequence per section: definition paragraph -> (formula) -> "Consider the probabilistic experiment of ..." ->
  apparatus + once/many buttons -> instruction to change the distribution and observe.
- Figure introduction: the figure is always present (fixed panel); the text points at it by position and
  colour ("on the right in blue").
- Interaction: in every section; the reader runs one trial, then a hundred, then changes the true
  distribution and watches the observed one follow. The task is "do and observe", without a prediction step.
- Ending: no summary; a "Next" link to the following chapter.

## Why it matters for this wiki
The textbook unit, measured: uniform once/many apparatus, a fixed figure panel driven by scroll, and a strict
two-colour code for theory vs observation. Patterns:
- Confirms [linked dual view](../../wiki/patterns/linked-dual-view.md) in a "theoretical vs observed on one
  axis" form, and [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) with colour words
  in the prose.
- Confirms [input-output figure](../../wiki/patterns/input-output-figure.md) (drag the true distribution, see
  the observed one follow) and [accent on grey](../../wiki/patterns/accent-on-grey.md) only weakly: there is no
  grey context layer; both hues are full-weight accents.
- Partly confirms [instances before the rule](../../wiki/patterns/instances-before-the-rule.md): the
  experiment makes the law visible, but the definition and formula come first.
- Contradicts [concrete hook](../../wiki/patterns/concrete-hook.md) (cover sentence, no question) and lacks
  [predict then reveal](../../wiki/patterns/predict-then-reveal.md).
- Mobile failure is a counter-example for split-screen scroll layouts without a stacked fallback
  ([page system from tokens](../../wiki/patterns/page-system-from-tokens.md) width classes).
