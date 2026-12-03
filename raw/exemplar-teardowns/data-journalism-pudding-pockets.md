---
title: Women's Pockets are Inferior - browser teardown
author: Jan Diehm and Amber Thomas (The Pudding)
year: 2018 (dated August 2018 on the page)
url: https://pudding.cool/2018/08/pockets/
type: example
accessed: 2026-12-03
fetched: full
---
## Summary
Rendered in headless Chromium (Playwright, 1280x900 and 390x844), measured with `getComputedStyle`, text
read from the live DOM, one control clicked. A short data essay: the authors measured the front and back
pockets of 80 pairs of jeans (men's and women's, skinny and straight, 20 brands, all with a 32 inch
waistband) and show that women's front pockets are smaller and hold fewer everyday objects. One
three-step scroll sequence, then two explorable figures and two sets of small multiples, then a history
section and a methods box. About 3,300 words of page text including the labels of the 80 jeans cards.

## Key points
- **Two colours carry the whole argument.** Women red (stroke `rgb(231,80,63)`, fill the same at 30 %),
  men yellow (stroke `rgb(246,194,47)`). Every other mark is a pale blue-grey (80 pocket outlines with
  fill `rgba(152,189,228,0.2)`, strokes `rgb(86,118,152)` and `rgb(35,55,75)`).
- **The text names the colour key by styling the words.** In the scroll step "Check out the average sizes
  for both women and men", the words *women* and *men* are set as small boxed tags in the same colours
  (`women-span`: background `rgb(248,202,197)`, 2px border `rgb(231,80,63)`; `men-span`: background
  `rgb(252,237,193)`, border `rgb(246,194,47)`). The result sentence of the fit tool ("40% of women's
  pockets and 100% of men's pockets can fit this item") uses the same boxed tags for the numbers.
- **Scroll sequence of three states.** A sticky 640x409 SVG (`position: sticky; top: 225px`) under three
  step boxes: (1) all 80 front pockets overlaid as grey outlines ("Here are the front pockets in 80 pairs
  of blue jeans."), (2) the women's and men's averages drawn in red and yellow on top of the grey crowd,
  (3) the two averages moved onto each other with their dimensions labelled (5.6" vs 9.1" deep, 6" vs 6.4"
  wide) and the step states the finding: "On average, the pockets in women's jeans are 48% shorter and
  6.5% narrower than men's pockets." Grey-then-accent, then superimposition for direct comparison.
- **An opt-out before the scroll sequence.** A small note in 14px blue-grey: "Heads up, you're about to
  experience some scroll-driven animations. If you'd like to skip that, you can jump ahead to the final
  state."
- **A test-it-yourself figure.** "Click an item below to test the fit in each pocket." Seven object
  buttons (iPhone X, Samsung Galaxy, Google Pixel, front wallet, pen, woman's hand, man's hand). Clicking
  iPhone X placed the phone inside the average women's and men's pocket shapes and updated the sentence to
  "40% of women's pockets and 100% of men's pockets can fit this item." Below, a grid of all 80 pockets as
  cards (four columns, 225px each, women left, men right), each with the object drawn in and the card faded
  where it does not fit; three filters (style, 20 brands, price) and a "SHOW ALL" button for the truncated
  grid. Fit was computed (largest rectangle with the object's aspect ratio, per the methods).
- **Anticipated objection answered in the text.** "If you're thinking 'But men are bigger than women,' then
  sure, on average that's true. But here we measured 80 pairs of jeans that all boasted a 32 inch
  waistband".
- **Small multiples with highlight buttons.** Two sets (front by style, back by style) of four panels
  (women's skinny, men's skinny, women's straight, men's straight), each an overlay of its pockets; three
  buttons "Highlight the Average / Biggest / Smallest" select which outline is emphasised.
- **Decorative but meaningful header.** The title "POCKETS" is drawn as stitched pocket outlines with a
  poem by Sharon Owens; the full poem is set in 4px type inside the "O" pocket (the credits say it was
  hidden "in the seditious pockets of this essay").

## Measurements
- Page ground `rgb(231,238,248)` (pale blue). Body text Publico Text Web 400, 17px / 28.9px (1.7),
  `rgb(40,40,40)`, column 640px (`max-width: 640px`), about 66 characters per line, 32px between
  paragraphs (margin 32px top and bottom, collapsed).
- Section heads (h3) Atlas Grotesk Web 400, 24px / 36px, same colour, no extra top margin. No h1/h2 in the
  article body; the title is the illustrated header.
- Links: text colour, no text-decoration, 1px solid bottom border in the text colour.
- Scroll step text Publico 17px in a 382px box; on screen the box is light blue with an inset dashed
  border (screenshot); the step container is 448px wide and 900px tall (one viewport per step).
- Figure widths: scroll graphic 640px (= text column); fit tool and jeans grid figure 1020px (1.6x the
  column); small-multiple rows 900px; each small multiple 200x250px. In-figure labels Atlas Grotesk 17px.
- Controls: 7 object tiles, 3 selects, 7 buttons (SHOW ALL, 2x Average/Biggest/Smallest), 1 skip link. No
  sliders, no hover-only information found.
- Document height about 10,950px at 1280px.
- Mobile 390x844: text 16px / 27.2px, about 39 characters per line; scroll graphic becomes full width
  (390x255) and the step boxes slide over it; the 80-card grid becomes two columns of 150px cards; no
  horizontal overflow; document height about 13,700px.

## Structure
- **Opening move:** illustrated title with poem, byline, then a relatable frustration ("There are few
  things more frustrating than collecting your belongings only to realize that the pockets in your pants
  are too small to hold them"), the gap in evidence ("complaints and anecdotes galore but little data"),
  and the act: "So, we went there. We measured the pockets ... Take a look at what we found."
- **Sequence:** intro (4 paragraphs) -> scroll sequence, 3 steps (all pockets -> averages -> overlay with
  the number) -> "Fashion over function: What can actually fit?" (fit tool + 80-card explorer) -> caveat
  paragraph (bigger men? same waistband) -> "What about different styles?" (small multiples) -> "What about
  back pockets?" (small multiples; the gap is small there) -> history of pockets (medieval tie-on pockets to
  Dior) -> argument about equality -> call to action -> methods box with data download.
- **How each figure is introduced:** a sentence directly above it says what is shown ("Here are...",
  "Click an item below to test the fit in each pocket.", "Highlight the"), and section heads are the
  reader's questions.
- **Where interaction appears and what it asks:** scroll (three states); click an object to test it
  (a question the reader brings: will my phone fit?); filter and expand the grid; pick which outline to
  highlight. No prediction prompt.
- **How it ends:** a historical and political turn, a one-line chant ("What do we want? Functional
  pockets. When do we want it? NOW, but really like several centuries ago."), then methods in a framed box
  with a data download link.

## Short quotes (optional, each < 40 words)
- "We measured the pockets in both men's and women's pants in 20 of the US' most popular blue jeans brands. Take a look at what we found."

## Why it matters for this wiki
Confirms [accent on grey](../../wiki/patterns/accent-on-grey.md) (80 grey outlines, two accent averages),
[colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) (words boxed in the figure colours),
[concrete hook](../../wiki/patterns/concrete-hook.md),
[small multiples with shared scale](../../wiki/patterns/small-multiples-shared-scale.md),
[annotate the finding](../../wiki/patterns/annotate-the-finding.md) (the third step states the number on the
figure), [main line plus details](../../wiki/patterns/main-line-plus-details.md) (methods box) and
[flagged simplifications and sources](../../wiki/patterns/flagged-simplifications-and-sources.md) (computed
curvature and fit rules disclosed). The fit tool is a reader-question version of
[input-output figure](../../wiki/patterns/input-output-figure.md) and a light
[guided path, then sandbox](../../wiki/patterns/guided-path-then-sandbox.md) (scroll path, then explorer).
Silent on [predict, then reveal](../../wiki/patterns/predict-then-reveal.md) and
[self-explanation and recall prompts](../../wiki/patterns/self-explanation-and-recall-prompts.md). The skip
link to the final state is an accessibility move not yet named on a pattern page (see
[accessible interactive figures](../../wiki/concepts/accessible-interactive-figures.md)).
Entity: [The Pudding](../../wiki/entities/the-pudding.md).
