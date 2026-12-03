---
title: A Visual Exploration of Gaussian Processes
author: Jochen Görtler, Rebecca Kehlbeck, Oliver Deussen
year: 2019
url: https://distill.pub/2019/visual-exploration-gaussian-processes/
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03. Values from `getComputedStyle` / `getBoundingClientRect`; screenshots inspected, not stored.
Byline as rendered: University of Konstanz, published April 2, 2019, DOI 10.23915/distill.00017.

## Summary
A mid-length tutorial (about 6,100 words of page text including references) that builds Gaussian processes
from the multivariate normal distribution: marginalisation and conditioning, then kernels, prior, posterior
and kernel combination. Set in the later Distill template: system sans throughout, figures exactly as wide
as the text column, captions under figures in small grey sans, controls as native range sliders, radio
buttons and checkboxes next to the plots.

## Key points
- Opening move: title (50px bold sans), a one-line subtitle stating the promise ("How to turn a collection
  of small building blocks into a versatile tool for solving regression problems."), then a full-bleed hero
  band (1280px wide, background rgb(246,248,249)) with a regression curve, a shaded confidence band and
  three dashed placeholder points marked "(click to enable)". Two annotations are written on the plot, with
  the words "(line)" and "(shaded)" in the colour of the mark they name.
- The first paragraphs then argue relevance ("chances are that you have never heard of Gaussian processes",
  "a powerful tool in the machine learning toolbox") and announce the plan, inviting the reader to "follow
  along using the interactive figures".
- Sequence: Multivariate Gaussian distributions (Marginalization and Conditioning) -> Gaussian Processes
  (Kernels, Prior Distribution, Posterior Distribution, Combining different kernels) -> Conclusion ->
  Acknowledgments, Discussion and Review, Further Reading, footnotes, references, updates, reuse, citation.
- Static explanatory diagrams sit between interactive ones: a three-panel strip (10 test points as a
  pink-to-purple colour ramp -> 10x10 covariance matrix with the same ramp on its axes -> one sampled
  10-dimensional vector drawn as stems in the same ramp), each panel with its own short caption underneath.
  The kernel-combination section shows a static figure ("KernelCombinationsStatic") before the interactive
  one.
- Colour binds text and figure: caption words "samples" and "function" in magenta rgb(198,13,136), the
  colour of the sampled curves; the index ramp is the same in all three panels and in later matrices.
- Interaction kinds: 10 native range sliders, each with a numeric field (variance, length scale,
  periodicity, offset), 3 radio buttons (RBF / Periodic / Linear), 3 checkboxes for combining kernels, 8
  drag handles (`cursor: grab`) on the bivariate distribution and sample plots, click to draw samples or
  add training points, hover on the covariance matrix to see each point's influence.
- Instructions live in captions, not in the paragraph above: "By dragging the handles you can adjust the
  variance along each dimension ...", "When grabbing a slider, information on how the current parameter
  influences the kernel will be shown on the right."
- Ending: the kernel-combination figure (checkboxes over kernels already introduced) is the last
  interactive element; the conclusion summarises, names open research (learning kernels, links to deep
  learning) and points to further reading and two Python notebooks.

## Short quotes (optional, each < 40 words)
- "How to turn a collection of small building blocks into a versatile tool for solving regression problems."
- "Using the checkboxes, different kernels can be combined to form a new Gaussian process."

## Measurements
Desktop (1280x900):
- Body text: `p` -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, ..., Arial, sans-serif;
  16.96px / 28.832px (line-height 1.7); rgba(0,0,0,0.8) on white; column 704px (left edge 288px); 69-85
  characters per line (median about 79), wider than the other three pages. 17px (1em) between paragraphs.
- Headings: H1 50px/55px weight 700, black, left-aligned in the column. H2 36px/45px weight 600, 32px above,
  24px below. Content H3 20px/28px weight 700, 40px above. Byline labels 9.6px uppercase at 50% black.
- Links in prose: rgba(0,0,0,0.8); computed `text-decoration` none on the first three prose links, yet the
  in-text figure references ("following figure", "figure below") show an underline in the screenshots, so
  it is drawn by another mechanism (unverified which).
- Figures: 10 `figure` / `d-figure` elements, 25 SVGs wider than 120px, no canvas. The hero band is
  full-bleed (1280px, plot 700px); every other figure is 704px wide (1.0x the text column), with sub-panels
  of 136-497px. 42px above and below figures (74px below one).
- Captions: 17 captions; `figcaption` 13px/19.5px sans, rgba(0,0,0,0.6), left-aligned, full column width
  (704px), under the figure; panel captions under each panel.
- Colour: a sequential pink-to-purple ramp for indices and density, magenta for functions/samples, yellow-orange
  (seen in screenshots, not measured) for drag handles and "(click to enable)" prompts, blue
  native slider thumbs.
- 3 footnotes and 10 citation elements.

Mobile (390x844):
- `p` 14px / 22.4px, column 358px, 44-55 characters per line. H1 40px, H2 24px.
- Figures reflow to 358px (hero 390px); the document does not overflow horizontally, although the hero
  curve is cropped at the right edge (screenshot) and some SVG content is wider than the viewport.

## Structure
- Opening move: promise in the subtitle + an annotated, clickable hero showing the end result (a regression
  with confidence band), then relevance and plan.
- Sequence of sections: building block (multivariate normal) -> operations on it (marginalise, condition)
  -> reinterpretation (a function as a long vector) -> kernel -> prior -> posterior -> combinations.
- Figure introduction: the paragraph above points to it ("The following figure shows ..."), the caption
  below explains the encoding and how to operate it.
- Where interaction appears and what it asks: in every section after the introduction; drag handles to
  change covariance, drag a sample to see its probability, move kernel sliders, click to resample, hover the
  matrix, add training points, toggle kernels. The reader varies inputs and watches; no prediction or goal
  is set.
- Ending: last figure is a constrained playground of already-introduced kernels, then a prose conclusion
  with what was covered and where to go next.

## Why it matters for this wiki
A second Distill layout generation with a sans text face, text-width figures and native controls; a good
example of a static explanatory strip between interactive figures. Patterns:
- Confirms [annotate the finding](../../wiki/patterns/annotate-the-finding.md) (hero annotations on the
  plot, with colour-matched words) and [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md)
  (index ramp across three panels and matrices; magenta words in captions).
- Confirms [linked dual view](../../wiki/patterns/linked-dual-view.md) (sample plot <-> bivariate
  distribution; hover on covariance matrix highlights influence).
- Confirms [key-frame panels](../../wiki/patterns/key-frame-panels.md) and a static twin (the three-panel
  strip; static kernel-combination figure before the interactive one).
- Confirms [guided path then sandbox](../../wiki/patterns/guided-path-then-sandbox.md) (the last figure
  combines only kernels already introduced, followed by a conclusion).
- Partly contradicts [input-output figure](../../wiki/patterns/input-output-figure.md): the instruction
  sits in the caption below rather than the prose above, and controls have no stated goal.
- Contradicts [concrete hook](../../wiki/patterns/concrete-hook.md) in the prose opening (relevance and
  "powerful tool" claims), although the hero figure itself shows a concrete result.
