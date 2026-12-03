---
title: Internal Combustion Engine - browser teardown
author: Bartosz Ciechanowski
year: 2021 (dated April 29, 2021 on the page; date from the earlier entity check)
url: https://ciechanow.ski/internal-combustion-engine/
type: example
accessed: 2026-12-03
fetched: full
---
## Summary
Rendered in headless Chromium (Playwright, 1280x900 and 390x844), measured with `getComputedStyle`, text and
figure order extracted from the live DOM, a sample of figures dragged. The article has two arcs: first a toy
single-cylinder four-stroke engine built from a hand crank via a cannon, then a realistic inline-four engine
assembled part by part (block, crankshaft, pistons, head and valvetrain, injection and ignition), ending in
torque and flywheel plots. 69 WebGL demonstrations, 42 sliders, 17 play/pause buttons, 117 prose paragraphs
(about 5,900 words of page text). Same typographic system as the other articles; colour-coded part names;
no captions.

## Key points
- **Toy model first, then the real thing.** The first section ("Crank", 14 figures) goes crank -> cannon as
  force source (the ball is "long gone" after a partial turn) -> piston, rod and crankshaft in a cylinder ->
  valves, spark -> the four strokes shown together. Then: "While functional, the engine we’ve built is more of
  a toy example..." and "Let’s build on the principles we’ve devised so far by constructing a more realistic
  machine – an engine that one could find in a car."
- **Flaw-driven steps inside the realistic arc as well**: putting the crankshaft directly into the block
  "wouldn't really work" (rubbing) -> bearings -> oil pressure; valves that "magically opened" in the toy
  engine -> springs, keepers, cams, camshafts, timing belt.
- **Control density is lower than in the Watch.** Sliders per figure: 0 sliders 29 figures, 1 slider 39,
  3 sliders 1 (the cam-profile figure; the prose names height, angular span and angles as what the reader controls). 17 figures autoplay with a pause
  button. In a drag sample, 3D figures rotated on drag (cursor `move`); a 2D cross-section and a plot did not.
- **Plots appear late and are tied to a picture.** The last section (Combustion) switches to 700px-wide
  figures (8 of them) that pair a cross-section of the cylinder on the left with a plot on the right
  (pressure, torque, inertial torque, total torque of four cylinders, angular velocity with and without
  flywheel). The screenshot of the angular-velocity plot shows the traced part of the curve in red, the
  rest in light grey, the stroke names (power, exhaust, intake, compression) as axis labels, and a title
  inside the figure. The slider drives the crank angle that both views share.
- **Equations sparingly**: 3 displayed equations (displacement; torque and angular acceleration;
  F = ma analogue), each introduced by a sentence.
- **Simplification flagged in passing**: the flame front "is quite complex, and what you see here is a
  simplified visualization" (with a link to a video).
- **No reader questions or prediction prompts** in the prose.

## Measurements
- Ground `rgb(248,248,248)`; body IBM Plex Sans 400, 19.2px / 30.72px, `#444`; 26.9px between paragraphs
  (13.44px padding top and bottom); column 704px; average line length about 72 characters.
- Headings `h1` Inter 600, 38.4px, `#535353`; date 16px `#aaa`.
- Links: external `rgb(1,129,235)` underlined (33 in prose, many to Wikipedia and YouTube); action links
  `a.link_button` `rgb(202,152,57)` underlined (6: global pause/unpause, "cylindrical openings", "90° turn",
  "look", "smaller hole") that set the figure to a state named in the sentence.
- Prose colour classes (prefix `ice_`), used 198 times: red `#F74139` (61), blue `#5BADDC` (41),
  yellow `#D6B239` (40), green `#66B64A` (29), gray `#888` (12), plus oil `#E2AD57`, dark gray and
  `ice_stroke` (`#444`, stroke names). More saturated than the Watch palette.
- Figure widths: 450px (56 of 69), 700px plots (8), 300-400px (5). Margin 36.8px above, 32px below.
  Slider knob 40px `#777` (not recoloured in this article; no colour slider classes found).
- Captions: none; labels and plot titles are drawn inside the canvas. Content images: none (8 `<img>` are
  heading anchors).
- Document height at 1280px: about 54,700px.
- Mobile 390x844: 19.2px text unchanged, about 36 characters per line, figures scaled to 352px column width
  (screenshot: cannon figure with grey slider full column width), no horizontal overflow.

## Structure
- **Opening move:** one paragraph of context (the engine revolutionised transport, but its operation "may be
  cryptic"), then the finished engine as a draggable 3D figure, the global pause link, then the promise:
  build it from first principles, starting with "a significantly simpler way of generating a rotational
  motion".
- **Sequence:** Crank (toy engine, four strokes) -> Engine Block -> Crankshaft (journals, bearings, oil
  film) -> Pistons (rings, pin, rod, stroke and displacement) -> Closing the Lid (head, valves, springs,
  cams, camshafts, valve timing, timing belt) -> Combustion (injection, spark, pressure, torque, flywheel,
  starter) -> Further Watching -> Final Words.
- **How figures are introduced:** sentence names the coloured parts and ends with a colon; the next
  paragraph explains what happens or says "Notice..." (9 times, fewer than in Watch/GPS). Hidden parts are
  announced ("I’ll hide the rest of the engine so that we get a better view").
- **Where interaction appears and what it asks:** single sliders scrub the crank angle or assembly; autoplay
  for running mechanisms; one three-slider figure lets the reader shape a cam and see valve lift. The
  reader is asked to watch one cause and its effect, not to set goals.
- **How it ends:** the flywheel and starter, a paragraph listing what was left out (cooling, transmission),
  three recommended video sources, and a two-paragraph reflective close ("harnessing fire in a truly
  Promethean way").

## Short quotes (optional, each < 40 words)
- "An engine like this may seem complicated, but we will build it up from first principles."

## Why it matters for this wiki
Confirms [flaw and fix path](../../wiki/patterns/flaw-and-fix-path.md) (cannon -> piston; toy -> real),
[colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md),
[one new thing per step](../../wiki/patterns/one-new-thing-per-step.md),
[linked dual view](../../wiki/patterns/linked-dual-view.md) (cross-section beside plot, shared crank angle),
[slider becomes axis](../../wiki/patterns/slider-becomes-axis.md) (crank angle scrubbed by hand in early
figures becomes the x-axis of the late plots), [accent on grey](../../wiki/patterns/accent-on-grey.md) in the plots
(traced curve red, remainder grey) and [flagged simplifications and sources](../../wiki/patterns/flagged-simplifications-and-sources.md)
(simplification note, further watching). Also a two-stage version of
[minimal running example](../../wiki/patterns/minimal-running-example.md): a toy model completed, then replaced.
Silent on [predict then reveal](../../wiki/patterns/predict-then-reveal.md),
[self-explanation and recall prompts](../../wiki/patterns/self-explanation-and-recall-prompts.md) and
[annotate the finding](../../wiki/patterns/annotate-the-finding.md) (plots titled with the quantity, not with a
conclusion sentence). Entity: [Bartosz Ciechanowski](../../wiki/entities/bartosz-ciechanowski.md).
