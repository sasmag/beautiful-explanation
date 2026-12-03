---
title: Hexagonal Grids
author: Amit Patel (Red Blob Games)
year: 2013 (page states "Mar 2013 – Apr 2026")
url: https://www.redblobgames.com/grids/hexagons/
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03. Measurements are `getComputedStyle` / `getBoundingClientRect` values; screenshots were inspected
but are not stored in the repo. Font stacks are the declared stacks; which font actually rendered depends on
the machine (on the test machine a fallback rendered).

## Summary
A long reference guide (about 9,000 words of page text, document height about 40,750 px at 1280 wide) to
hexagonal grid geometry, coordinate systems and algorithms for game developers. It is organised as a matrix:
each H2 is an operation (neighbours, distances, line drawing, range, rotation, rings, hex-to-pixel, ...),
and most H2s repeat H3s per coordinate system (cube, axial, offset, doubled). Almost every section has a
small SVG diagram that responds to hover, and global toggles in the prose switch every diagram between
"flat top" and "pointy top".

## Key points
- Opening move: a scope statement and provenance (what the guide covers, that the author has collected hex
  grid resources for 35 years, whose guides it starts from), a note that most of the page is interactive,
  and that code is pseudo-code with a separate implementation guide. No hook, puzzle or question.
- Sequence: Geometry (one hexagon: size, spacing, angles) -> Coordinate systems (offset, cube, axial,
  doubled, others, a recommendations table) -> Coordinate conversion -> Neighbours -> Distances -> Line
  drawing -> Movement range -> Rotation -> Reflection -> Rings -> Field of view -> Hex to pixel -> Pixel to
  hex -> Rounding -> Map storage -> Wraparound maps -> Pathfinding -> More. 22 H2 and about 40 H3 headings.
- Figures are introduced by the prose directly above them, often with an instruction ("Try highlighting a
  hex with r at 0, 1, 2, 3 ..."), and are mostly uncaptioned; only 7 `figcaption`s were found (the four
  offset-layout variants, the two doubled variants and the reflection axis), each a short label set centred
  under a small diagram.
- Colour-coded vocabulary throughout: the coordinate `q` is green (rgb(43,128,0)), `r` blue
  (rgb(0,119,179)), `s` magenta (rgb(184,20,184)) in prose, in code blocks and in diagram labels, and the
  prose refers to the diagram by these colours. This confirms the earlier "(unverified)" claim on the entity
  page.
- Interaction kinds: hover over hexes (424 elements carry `cursor: pointer`), inline toggle buttons inside
  sentences ("flat top" / "pointy top", 11 buttons inside paragraphs), radio buttons choosing the coordinate
  system per diagram (36), one range slider (movement range limit), number inputs (rings, map width and
  height), and click-or-drag to toggle walls in the field-of-view and pathfinding diagrams.
- Ending: a pathfinding diagram, then "More": links to the implementation guide and libraries, a paragraph
  on how the page itself is built (partly generated from the implementation guide; Vue diagrams), and an
  invitation to suggest changes. No summary or takeaways.

## Short quotes (optional, each < 40 words)
- "Try the same for q (green) and s (purple)."
- "Mouse over a hex in the diagram to see the path to it. Click or drag to toggle walls."

## Measurements
Desktop (1280x900):
- Body text: `p` in "Iowan Old Style", Cambria, Georgia, serif; 20px / 30px (line-height 1.5); colour
  rgb(51,51,51) on white; column width 660px (left edge 40px, a table of contents in a right column at
  about x=955). Characters per line over 12 paragraphs: 59-77 (median about 70).
- Paragraph spacing: 30px (one line) margin between paragraphs.
- Headings and UI in "Avenir Next", Candara, Ubuntu, "Fira Sans", system-ui, sans-serif. H1 40px/45px bold,
  white, centred on a red textured banner. H2 25px/30px bold, white text on a red band (rgb(172,57,57)) with
  hex texture, 810px wide, bleeding 35px left of the text column, 30px margin above and below. H3 22.5px/30px
  bold, rgb(51,51,51).
- Links: rgb(172,57,57) with an underline in a pale tint rgb(214,194,194).
- Code blocks: 45 `pre` blocks, pale grey background with hairline rules above and below, variables
  coloured as in the figures.
- Page background outside the body: rgb(228,228,224); body white.
- Figures: 37 `figure` elements, 37 SVGs wider than 120px, no canvas, no raster images. Widths 200-522px
  (one 1198px); text column 660px, so figures are 0.3-0.8x the text column. Several figures float beside
  the text in the right-hand area instead of interrupting it (negative vertical gaps between consecutive
  figures; seen in screenshots at x about 750-1200).
- Captions: 15px/16.5px Avenir Next stack, rgb(51,51,51), centred, under the figure.
- Single accent hue: the red of headings, links and banner; figure colour is reserved for the three axes.

Mobile (390x844):
- Font size scales with viewport: `p` 13.9px / 20.85px, column 354px, 47-61 characters per line. H1
  27.8px, H2 17.375px.
- Figures scale down to fit (354px or less; paired figures 149-170px each).
- `scrollWidth` exceeded the viewport; the widest element is an SVG group 2079px wide (probably a clipped
  decorative or off-screen group; visible horizontal scrolling was not checked).

## Structure
- Opening move: scope + provenance + "most parts of this page are interactive"; then the single hexagon.
- Sequence of sections: geometry of one cell -> ways of naming cells -> converting between names -> a long
  run of operations, each solved once per coordinate system. The ordering is "build vocabulary, then
  reference" rather than one argument.
- Figure introduction: a sentence above states what the figure shows and, where interactive, what to do;
  many figures carry no caption at all; labels live inside the diagram.
- Where interaction appears and what it asks: from the first section (orientation toggle inside a
  sentence) to the last; the reader is asked to hover a hex and watch neighbours, distances, lines, rings,
  field of view or paths update, to switch coordinate system, and in two places to draw walls. Interaction
  is mostly "hover to see the output for this cell", i.e. pointing as input.
- Ending: practical next steps (implementation guide, libraries), production notes, an invitation for
  feedback.

## Why it matters for this wiki
Shows a reference-shaped explanation, not a narrative: low-cost interaction (hover, toggles) repeated
across dozens of small diagrams, and colour-coded vocabulary bound across prose, code and figure. Patterns:
- Confirms [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) (q/r/s colours in
  text, code and figure; prose instructions by colour).
- Confirms [contrasting cases](../../wiki/patterns/contrasting-cases.md) (four offset variants side by
  side; flat vs pointy).
- Partly confirms [reactive sentence](../../wiki/patterns/reactive-sentence.md) as a variant: toggles
  inside sentences change all diagrams, but no draggable numbers.
- Confirms [input-output figure](../../wiki/patterns/input-output-figure.md) in its pointing form (hover
  as input), and [page system from tokens](../../wiki/patterns/page-system-from-tokens.md) (one hue,
  measure by characters, line-height 1.5, font size scaled with width).
- Contradicts [concrete hook](../../wiki/patterns/concrete-hook.md) for reference pages: an admired page
  opens with scope and provenance, not a puzzle.
- Does not follow [one new thing per step](../../wiki/patterns/one-new-thing-per-step.md) after the
  coordinate-system section; the operation x coordinate-system matrix is a reference layout.
