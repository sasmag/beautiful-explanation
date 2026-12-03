---
title: Why Momentum Really Works
author: Gabriel Goh
year: 2017
url: https://distill.pub/2017/momentum/
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03. Values from `getComputedStyle` / `getBoundingClientRect`; screenshots inspected, not stored.
Content notes for this article already exist in
[goh-2017-why-momentum-really-works](../interactive-articles/goh-2017-why-momentum-really-works.md); this note
adds what only the rendered page shows. Byline as rendered: Gabriel Goh, UC Davis, April 4 2017.

## Summary
A long mathematical article (about 10,600 words of page text including references; 504 rendered maths
elements) that replaces the heavy-ball story of momentum with an exact analysis on the convex quadratic. Set
in the first-generation Distill template: Georgia body text at 20px, wide figures that break out of the text
column to about 1.5x its width, captions in small grey sans set beside or above figures, numbered
citations and footnotes.

## Key points
- Opening move: a hero figure 984px wide directly under the 56px centred title: the orange path of the
  iterates over grey-blue contour lines, with labels "Starting Point", "Optimum" and "Solution" on the marks,
  a draggable starting point (hand icon), two custom sliders (step-size alpha, momentum beta) and a caption
  to their right that ends "What is going on?". The prose then voices the popular story (man walking downhill,
  heavy ball) and says it "isn't wrong, but it fails to explain" key behaviour.
- Sequence (rendered headings): First Steps: Gradient Descent (Decomposing the Error, Choosing A Step-size)
  -> Example: Polynomial Regression -> The Dynamics of Momentum (The Critical Damping Coefficient, Optimal
  parameters) -> Example: The Colorization Problem -> The Limits of Descent (Adventures in Algorithmic Space,
  The Resisting Oracle) -> Momentum with Stochastic Gradients -> Onwards and Downwards. The fact-check note's
  heading list lacked "The Limits of Descent"; the rendered page has it.
- Equations are designed objects: in the R^k formula the terms in focus are black and the rest grey
  (rgb(170,170,170)); a physical-analogy figure annotates each term of the update rule with a short phrase
  ("We can think of -y as velocity", "which is dampened at each step").
- Captions refer to figure elements by colour swatch: the eigencomponent caption shows small coloured bars
  for components 1, 2, 3 inline in the text; the error-decomposition figure uses the same pink-to-magenta
  ramp.
- Interaction: no native form controls at all; sliders are custom SVG (690 elements carry
  `cursor: ew-resize`), plus a draggable starting point in the hero and draggable observations in the
  polynomial-regression figure ("Drag the observations to change fit."). 13 elements carry
  `cursor: pointer`.
- Ending: "Onwards and Downwards" points to further reading and other interpretations of momentum, then
  acknowledgements, footnotes, references, updates and corrections, citation block.

## Short quotes (optional, each < 40 words)
- "This standard story isn't wrong, but it fails to explain many important behaviors of momentum."
- "What is going on?" (end of the hero caption)

## Measurements
Desktop (1280x900):
- Body text: `p` Georgia, serif, 20px / 31px (line-height 1.55), rgba(0,0,0,0.8) on white; column 648px
  (left edge 316px); 52-78 characters per line (median about 66). Paragraph margins 20px top / 24px bottom,
  so 24px between paragraphs. Page chrome and captions in -apple-system, BlinkMacSystemFont, Roboto,
  Helvetica, sans-serif at 16px base.
- Headings: H1 56px/56px HoeflerText-Regular, Cochin, Georgia, serif, weight 400, letter-spacing -1.12px,
  centred, 100px above. H2 30px/37.5px same family, weight 400, 48px above, 24px below. H3 26px/36.4px italic,
  36px above.
- Links: rgba(0,0,0,0.6) underlined; citation markers in rgba(5,57,97,0.7) sans, set as "[1, 2, 3]".
- Figures: 21 `figure` elements, 68 SVGs and 5 canvases wider than 120px. Widths: hero 984px (1.52x the
  text column), most others 900-984px (1.4-1.5x), some 470-750px; small multiples of 122px and 170px.
  48px above and below each figure.
- Captions: 67 caption-like elements; `figcaption` 13px/19.5px sans, rgba(0,0,0,0.6), left-aligned, placed
  beside the controls (hero) or above the figure (error decomposition), 350-420px wide; many short
  annotation captions sit around a figure rather than under it.
- Colour: orange accent for the iterate path and slider knobs on grey-blue contours; pink-magenta ramp for
  eigencomponents; dark blue for some area plots; equations black and grey.
- 11 footnote / citation elements in the margin system.

Mobile (390x844):
- `p` 17px / 26.35px, column 342px, 40-49 characters per line. H1 40px, H2 26px.
- Figures keep their desktop widths (984px, 940px, ...): the document overflows horizontally, the hero is
  cropped on the right and the momentum slider is cut off (screenshot). Figure margins drop to 30px.

## Structure
- Opening move: puzzle figure + question caption, then the familiar but insufficient story, then the choice
  of the simplest model that still shows the behaviour.
- Sequence of sections: the simpler algorithm first (gradient descent, analysed exactly), then momentum on
  the same model; theory sections alternate with "Example:" sections; then limits (lower bounds) and the
  stochastic case.
- Figure introduction: the paragraph above ends in a colon or a sentence leading into the figure ("we can
  visualize the contributions of each error component to the loss."); captions sit above or beside the
  figure and explain the encoding, not the action; instructions to act are rare and short.
- Where interaction appears and what it asks: hero (drag start, set alpha and beta), step-size slider on the
  error decomposition, drag observations in polynomial regression, parameter sliders on the momentum
  dynamics and convergence-rate figures. The reader is mostly asked to vary parameters and watch regimes
  change; no prediction is requested.
- Ending: open directions and further reading; no summary.

## Why it matters for this wiki
The rendered page shows the Distill "wide figure, narrow text" layout and how much of the explanation is
carried by annotation and greying, not by interaction. Patterns:
- Confirms [wrong model made to fail](../../wiki/patterns/wrong-model-made-to-fail.md) and
  [concrete hook](../../wiki/patterns/concrete-hook.md) (hero puzzle with a question).
- Confirms [accent on grey](../../wiki/patterns/accent-on-grey.md) both in figures (orange on grey-blue)
  and in equations (focus terms black, rest grey).
- Confirms [annotate the finding](../../wiki/patterns/annotate-the-finding.md) (names on marks, phrase
  annotations on equation terms) and [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md)
  via swatches in captions.
- Confirms [minimal running example](../../wiki/patterns/minimal-running-example.md) (the convex
  quadratic held throughout).
- Partly contradicts [input-output figure](../../wiki/patterns/input-output-figure.md): the hero has no
  stated goal or instruction in the prose above; the caption asks a question instead.
- Contradicts the mobile rule in [page layout and figure-width ladder](../../wiki/concepts/page-layout-and-figure-width-ladder.md)
  ("wide figures reflow, not shrink"): here they do neither and overflow.
