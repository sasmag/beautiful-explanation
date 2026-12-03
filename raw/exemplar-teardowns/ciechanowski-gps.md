---
title: GPS - browser teardown
author: Bartosz Ciechanowski
year: 2022 (dated January 18, 2022 on the page)
url: https://ciechanow.ski/gps/
type: example
accessed: 2026-12-03
fetched: full
---
## Summary
Rendered in headless Chromium (Playwright, 1280x900 and 390x844), measured with `getComputedStyle`, text and
figure order extracted from the live DOM, a sample of figures dragged. Unlike the two machine articles, GPS
explains a method, not an object: it invents a toy positioning system on a small landscape (measuring tapes,
then drones, then sound, then broadcast signals with an unknown clock bias, then 3D) and only then moves to
orbits, Keplerian elements, time, atmosphere, the navigation message and signal correlation. 62 WebGL
demonstrations, 53 sliders, 30 in-prose action links, 24 play/pause buttons, 170 prose paragraphs (about
9,700 words of page text), 5 displayed equations. The most control-dense and most link-driven of the three.

## Key points
- **A running toy world.** The same small landscape with a yellow figurine and three coloured landmarks is
  used from "Simple Positioning" through "Leveling Up" (about 25 figures). The reader can grab the figurine
  and drag the landscape. Most of these figures show a 3D scene and a 2D map side by side (704px wide).
- **Each method fails, and the failure names the next step.** Measuring tapes -> drones (time of flight) ->
  sound with responding landmarks ("it has a fatal flaw" once a second user appears) -> passive emitters
  that beep on the minute -> unknown user clock bias -> solving for bias with a third landmark -> 3D needs
  a fourth emitter -> "This method of measuring pseudoranges to at least four emitters at known positions is
  exactly what GPS uses". Section headings are playful and two are questions ("Do you hear me?",
  "Do I hear you?").
- **More controls per figure.** Sliders per figure: 0 sliders 27 figures, 1 slider 20, 2 sliders 12,
  3 sliders 3. Named slider classes show what they bind to: time (14), bias (8), the six Keplerian
  elements (one slider each), landmark colours, code offset. The time slider's knob is red
  `rgb(233,37,37)`, the same colour as "our clock" (`user_clock`) in the prose.
- **Action links in sentences.** 30 ochre underlined links (`a.link_button`) put the figure into the state
  the sentence describes: "is synchronized", "running behind", "all three signals", "one value", "above the
  ground level", "eccentricity is 0", "satellite 1/2/3" and so on. The prose can therefore stage a specific
  moment rather than ask the reader to find it with a slider.
- **Reader-adapted text.** A link switches imperial and metric units throughout the prose; the play/pause
  instruction says "clicking" or "tapping" depending on the device (paired `click_word` / `tap_word` spans).
- **Colour vocabulary is larger and partly one-off.** 33 prose colour classes (about 170 uses) plus 36
  distinct inline colour styles (about 94 uses), including a nine-step gradient legend written as coloured
  words. Some coloured terms are set on a tinted rounded background (`rounded_bg`: unknown position x, y, z
  in the equations and the landmark names).
- **Not everything is a canvas.** The "Navigation Message" section (9 paragraphs) has no WebGL figure; its
  frame / subframe / word structure is drawn as an HTML table with the same colour classes.
- **Signal section as stacked panels.** "GPS Signals" has 15 figures, 13 with play/pause; the screenshot
  shows stacked waveform strips with centred in-figure labels ("Carrier Removed", "Code 1 Replica",
  "Carrier Removed x Code 1 Replica", "Summed Areas") sharing one horizontal time axis, colour-matched to
  the prose words (replica ochre, input signal violet, difference blue).
- **Full-bleed dark figures.** Twice the page breaks out of the light column into a full-width black band
  (the opening satellite constellation is one).
- **Math as an aside, not a gate.** "Before we continue developing our simple system, it may be worth pausing
  for a second to show the math underpinning the hand-wavy sphere resizing we’ve been doing so far."
- **No prediction prompts or questions to the reader** in the prose (headings excepted).

## Measurements
- Same base system as the other articles: ground `rgb(248,248,248)`, IBM Plex Sans 400 19.2px / 30.72px
  `#444`, 26.9px between paragraphs, 704px column, about 71 characters per line; headings Inter 600
  38.4px `#535353`; date 16px `#aaa`.
- Links: external `rgb(1,129,235)` underlined (27 in prose); action links `rgb(202,152,57)` underlined (30).
- Figure widths: 704px (25, scene + map, full column), 580px (16), 430px (20), 550px (1). Figure margin
  36.8px above, 32px below. Slider knob 40px, coloured by binding.
- Example prose colours: figurine `#D6B301`, landmark blue `#4CA3E3`, landmark green `#359E12`, landmark red
  `#CD5353`, user clock `#E92525`, system clock `#4C6DD0`, bias `#C29739`, inclination `#E92525`,
  longitude `#20B9EA`, perigee `#4F8E29`, replica `#AA8113`, data `#145AAF`.
- Captions: none in HTML; labels are drawn inside the canvas (screenshot). Content images: none (15 `<img>` are
  heading anchors).
- Document height at 1280px: about 65,200px.
- Mobile 390x844: text 19.2px unchanged, about 36 characters per line; side-by-side figures scale to the
  column (352x211 for the 704x422 scene + map), so the 2D map becomes small; no horizontal overflow.
- Drag: sampled figures 3, 8 and 40 changed on drag; one signal plot (55) did not.

## Structure
- **Opening move:** two sentences on why GPS matters, then the live constellation of satellites as a dark,
  full-width, draggable figure, then a promise (how satellites help a receiver find itself, how signals are
  decoded) and the plan: start with a simple system and improve it step by step.
- **Sequence:** Simple Positioning (landmarks, uncertainty, distance circles, trilateration) -> Time of
  Flight (drones) -> Do you hear me? (sound, active landmarks) -> Do I hear you? (passive emitters, clock
  bias) -> Leveling Up (3D, spheres, fourth emitter, the equations) -> Higher, Better, Faster, Stronger (radio,
  altitude) -> Orbits -> GPS Orbits (coverage) -> Keplerian Elements -> Time -> Signal Propagation ->
  Navigation Message -> GPS Signals (modulation, chipping codes, correlation) -> Further Watching and
  Reading -> Final Words.
- **How figures are introduced:** sentence names coloured items, ends with a colon or with an instruction
  ("In the simulation below you can control the progress of time with the slider"); the next paragraph
  starts "Notice..." (21 times) or uses action links to step the figure through cases.
- **Where interaction appears and what it asks:** direct manipulation (grab the figurine, drag an object into
  orbit), scrubbing time, tuning a hidden variable (bias) until circles meet, and action links that jump to
  a named state. The bias figures are the closest any of the three articles comes to a goal task: find
  the one value at which all circles intersect.
- **How it ends:** three further sources (a Stanford GPS course, a textbook, an oral-history interview), then
  three closing paragraphs that widen to the people and technologies (rockets, atomic clocks, microchips)
  behind the system.

## Short quotes (optional, each < 40 words)
- "Our initial approach will be quite simple, but we’ll step-by-step improve upon it to build an understanding of the positioning method used by GPS."

## Why it matters for this wiki
Confirms [minimal running example](../../wiki/patterns/minimal-running-example.md) (toy landscape kept for about
25 figures), [flaw and fix path](../../wiki/patterns/flaw-and-fix-path.md),
[linked dual view](../../wiki/patterns/linked-dual-view.md) (3D scene and map),
[colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) (including slider knobs),
[small multiples shared scale](../../wiki/patterns/small-multiples-shared-scale.md) (stacked signal strips),
[main line plus details](../../wiki/patterns/main-line-plus-details.md) (math announced as a pause).
Extends [reactive sentence](../../wiki/patterns/reactive-sentence.md): the sentence does not hold draggable numbers
but clickable phrases that set the figure state (a variant the pattern page should name). Partly supports
[simulation as argument](../../wiki/patterns/simulation-as-argument.md) (orbit drag-and-release) and
[input-output figure](../../wiki/patterns/input-output-figure.md). Contradicts or is silent on
[predict then reveal](../../wiki/patterns/predict-then-reveal.md),
[self-explanation and recall prompts](../../wiki/patterns/self-explanation-and-recall-prompts.md),
[annotate the finding](../../wiki/patterns/annotate-the-finding.md) and
[guided path then sandbox](../../wiki/patterns/guided-path-then-sandbox.md) (no closing sandbox).
Entity: [Bartosz Ciechanowski](../../wiki/entities/bartosz-ciechanowski.md).
