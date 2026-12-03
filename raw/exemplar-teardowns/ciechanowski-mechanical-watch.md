---
title: Mechanical Watch - browser teardown
author: Bartosz Ciechanowski
year: 2022 (dated May 4, 2022 on the page)
url: https://ciechanow.ski/mechanical-watch/
type: example
accessed: 2026-12-03
fetched: full
---
## Summary
Rendered in headless Chromium (Playwright, viewport 1280x900 and 390x844 mobile), measured with
`getComputedStyle`, text and figure order extracted from the live DOM, a sample of figures operated by drag.
The article builds a complete automatic watch movement from a single spring to the self-winding rotor in
11 content sections, with 93 WebGL demonstrations (one `<canvas>` per `.drawer_container`), 82 sliders and
155 prose paragraphs outside figures (about 8,100 words of page text). Almost every figure has exactly one
slider; the prose names parts in coloured words that match the colour of the part in the 3D model, and
everything not under discussion is drawn in light grey. There are no HTML captions.

## Key points
- **One figure per 1.7 paragraphs.** 93 figures, 155 paragraphs. Sections range from 3 figures (Escapement)
  to 22 figures (Keyless Works).
- **One control per figure is the rule.** Sliders per figure: 0 sliders 14 figures, 1 slider 77, 2 sliders 1,
  3 sliders 1 (the balance-tuning figure, where the prose names stiffness and moment of inertia as the two parameters; the third slider's role was not checked). Other controls:
  17 play/pause buttons, 6 restart buttons, 2 segmented controls. 31 sliders carry the class
  `slider_assembly`, i.e. they move parts into place (assembly / exploded-view amount); others scrub time or
  turn a part (crown turn, crown pull, arbor).
- **Colour binds word, part and slider.** 14 prose colour classes, used 490 times in prose spans
  (e.g. `color_blue` 81, `color_yellow` 75, `color_red` 55). The screenshot of the date section shows the
  minute wheel red, cannon pinion green, driving gear blue, hour wheel yellow in the model, the same colours
  in the sentence, a red slider for the red part, and the rest of the movement in pale grey. Action words
  get their own colours: `color_turn` (#D87070) and `color_pull` (#738DC2), matching the crown sliders.
  Up to five parts are coloured at once, so the accent is multi-hue, not single.
- **Text announces each figure, then directs the eye.** Most figure-introducing sentences end with a colon
  ("...the cannon pinion turns ... the date:"). The paragraph after a figure typically starts "Notice that..."
  (25 occurrences) or "As you can see". Interaction instructions are given in the prose ("by dragging the
  slider, you can change the viewing size"), never in a caption.
- **Repair-driven sequence.** Naive attempts are shown failing: attaching a hand to the barrel ("the hand
  spins way too fast"), a single gear pair with absurd proportions, direct date drive. Each failure motivates
  the next section (power -> gears -> escapement -> balance), then the assembly sections (Mainplate, Click,
  Motion Works, Date, Keyless Works, Automatic Winding) mount the parts in order.
- **No reader questions or prediction prompts.** No question marks in prose paragraphs, no quizzes, no
  "predict" prompts; "Recall" is used 3 times as a backward reference.

## Measurements
- Page ground `rgb(248,248,248)`; body text IBM Plex Sans 400, 19.2px / 30.72px (1.6), `#444`; paragraphs have
  13.44px padding top and bottom, margin 0, so 26.9px between paragraphs.
- Column 704px; average measured line length about 72 characters (all paragraphs over 200 characters).
- Title and section headings are both `h1`: Inter 600, 38.4px, `#535353`, padding 15.36px top / 9.6px bottom.
  Date line 16px `#aaa`. Header band blue (from screenshot; CSS value in the earlier note: `#2052BB`).
- Links: external `rgb(1,129,235)`, underline 1.15px, offset 1.92px. In-prose action links (`a.link_button`,
  e.g. "globally pause", "bottom side") `rgb(202,152,57)` ochre, underlined; they change a figure.
- Figure containers: margin 36.8px above, 32px below; widths 450px (83 of 93), 300-520px for the rest, i.e.
  about 64% of the text column, centred. Slider track below the figure, 40px circular knob, default `#777`,
  recoloured per part (`slider_red` 7, `slider_yellow` 9, `slider_blue` 6, `slider_crown_turn` 6,
  `slider_crown_pull` 7 ...).
- Prose colour values: red `#E75B55`, orange `#E48850`, yellow `#D3A832`, green `#6D9C37`, cyan `#4BAFA7`,
  blue `#4590CE`, violet `#AB70B6`, jewel `#DA8C9C`, gray `#999`, dark gray `#666`, bridge `#7E7E7E`,
  hand `#242424`, turn `#D87070`, pull `#738DC2`.
- Captions: none (0 caption elements). Content images: none (the 13 `<img>` are heading anchor icons).
- Document height at 1280px: about 75,000px.
- Mobile (390x844): font size unchanged 19.2px / 30.72px, column 352px, about 35 characters per line, figures
  shrink to the column width (352px), no horizontal overflow.
- Drag: sampled 3D figures (19, 29, 63) changed on drag, consistent with the opening instruction that the
  device can be dragged to change the viewing angle (sample, not all figures tested).

## Structure
- **Opening move:** two sentences of context (mechanical watches ran without batteries), then the complete
  movement as the first figure: "You can drag the device around ... and you can use the slider to peek at
  what’s going on inside". Then a promise to explain every part, a reassurance that names will be
  colour-coded, the global animation pause link, and a second figure isolating the seven timekeeping parts.
- **Sequence:** Power (spring, mainspring, barrel, arbor) -> Gears (ratio, going train) -> Escapement
  (escape wheel, pallet fork, jewels) -> Balance (torsion oscillator, tuning, impulse) -> Mainplate (mount
  everything) -> Click -> Motion Works (hands) -> Date -> Keyless Works (crown, setting modes) -> Automatic
  Winding -> The Size of it All -> Further Watching and Reading -> Final Words.
- **How figures are introduced:** a sentence names the parts in their colours and ends with a colon; the
  figure follows; the next paragraph tells the reader what to notice. Parts not under discussion are hidden
  ("I’ll first hide all the unrelated parts") or greyed.
- **Where interaction appears and what it asks:** from the first figure on. Mostly a single slider that winds,
  assembles or scrubs time; some figures autoplay with a pause button; restart buttons for spring releases;
  segmented controls to switch views. The reader is asked to move one thing and watch the consequence, not
  to explore freely.
- **How it ends:** a true-scale figure with a slider sized against a credit-card outline ("if you have one
  handy, you can put it on screen"), then further reading (videos, George Daniels' book), then a short
  reflective close about quartz replacing mechanical watches.

## Short quotes (optional, each < 40 words)
- "you shouldn’t feel pressured to remember them – the names and parts will be color-coded for easy reference."

## Why it matters for this wiki
Confirms (measured): [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) at scale,
[one new thing per step](../../wiki/patterns/one-new-thing-per-step.md), [flaw and fix path](../../wiki/patterns/flaw-and-fix-path.md),
[wrong model made to fail](../../wiki/patterns/wrong-model-made-to-fail.md) (naive attachments shown failing),
[input-output figure](../../wiki/patterns/input-output-figure.md) with one control.
Partly contradicts [accent on grey](../../wiki/patterns/accent-on-grey.md): grey ground for context is used, but
with up to five accent hues at once rather than one reserved accent. Contradicts or is silent on
[predict then reveal](../../wiki/patterns/predict-then-reveal.md) and
[self-explanation and recall prompts](../../wiki/patterns/self-explanation-and-recall-prompts.md) (none present),
and on [annotate the finding](../../wiki/patterns/annotate-the-finding.md) (no captions; the prose carries all
meaning). [Black-box zoom](../../wiki/patterns/black-box-zoom.md) only in its opening (whole device first), after
which it builds bottom-up rather than opening levels. No sandbox at the end
([guided path then sandbox](../../wiki/patterns/guided-path-then-sandbox.md) not used).
Entity: [Bartosz Ciechanowski](../../wiki/entities/bartosz-ciechanowski.md).
