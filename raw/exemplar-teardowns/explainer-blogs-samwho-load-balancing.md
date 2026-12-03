---
title: Load Balancing
author: Sam Rose (samwho.dev)
year: 2023 (page states 2023-04-10, updated 2026-10-25)
url: https://samwho.dev/load-balancing/
type: example
accessed: 2026-12-03
fetched: full
---
Access note: rendered in headless Chromium (Playwright) at 1280x900 and 390x844, deviceScaleFactor 1, on
2026-12-03 (mobile also with `isMobile: true`). Measurements are `getComputedStyle` /
`getBoundingClientRect` values, including inside the Lit web components' shadow roots; screenshots were
inspected but are not stored in the repo. Font stacks are the declared stacks; which font rendered depends on
the machine. This is the October 2026 Lit rewrite of the post (the README says the code was rewritten then; an
older version is kept at old.samwho.dev, not checked).

## Summary
A narrative explanation of HTTP load-balancing algorithms (about 2,500 words of page text, page height about
17,500 px at 1280 wide). It builds one simulation scene (a load balancer sending coloured request dots to a
row of servers) and re-runs it under more and more realistic conditions and better algorithms: round robin,
weighted round robin, dynamic weighted round robin, least connections, PEWMA. A middle section switches from
live simulations to static charts of measured latency percentiles. It ends with a disclaimer and a full
playground.

## Key points
- One scene, many runs: 15 `<s-simulation>` instances, all the same component with different parameters and
  controls, plus 7 chart components and 1 EWMA explainer figure.
- Each simulation is paused until the reader presses play ("When you're ready, press play"), with a speed
  slider (tortoise to hare). Later runs add a reset button, then a "shuffle server power" button, then a
  checkbox, and the final playground exposes 8 range sliders and a select.
- Colour-coded vocabulary as inline chips: 77 `<t->` term elements in the prose. Each is bold and carries a
  small icon in the colour of the thing in the simulation: "request(s)" green (oklch 0.528 0.110 165), "server(s)"
  slate grey (oklch 0.551 0.027 264), "drop / dropped / dropping" orange-red (oklch 0.557 0.153 48), "slider"
  amber (oklch 0.572 0.120 77); control words ("play", "shuffle", "reset") are bold with the control's icon;
  "blue line" is set in the blue of the chart line.
- Visual encoding explained in prose: "Darker greys are more powerful" (server power as grey value); request
  cost as how long a dot takes to disappear.
- A "did you notice?" move after the PEWMA run (the leftmost server stops receiving requests), and an
  explicit contrast of median vs tail latency ("You might not have expected it, but round robin has the best
  median latency").
- Honest limits at the end: the simulations ignore real constraints (server slow start, network latency) and
  are set up to display specific properties; readers must benchmark their own workloads.

## Short quotes (optional, each < 40 words)
- "Watch this next simulation for a little while and see how well it distributes requests."
- "Obligatory disclaimer: You must always benchmark your own workloads over taking advice from the Internet as gospel."

## Measurements
Desktop (1280x900):
- Body text: `p` in Seravek, "Gill Sans Nova", Ubuntu, Calibri, "DejaVu Sans", source-sans-pro, sans-serif;
  18.67px / 28px (line-height 1.5); colour oklch(0.216 0.006 56.043) (near-black, warm). Column 748px
  (x = 266). Characters per line over 15 paragraphs: 60-93 (median about 77).
- Paragraph spacing: 25.6px margin-top between paragraphs (gap measured 26px).
- Headings: "Iowan Old Style", "Palatino Linotype", "URW Palladio L", P052, serif (serif headings over sans
  body). H1 48px / 57.6px bold, centred; H2 32px / 38.4px bold, left, with an amber "#" anchor in front. 8 H2,
  no H3. Date and "updated" line centred under the H1, small caps label.
- Links: rgb(0,114,178), underlined in the same colour.
- Figures: no `figure`/`figcaption`; every figure is a custom element 748px wide (= text column, ratio 1.0).
  The visible simulation frame inside is narrower (about 480px in the screenshots), with a 1px hairline border
  (alpha 0.16), 16px radius, background oklch(0.97 0.001 106). Chart components 748 x 433px; simulations
  748 x 259-541px. Vertical gap text-to-figure about 25-30px.
- Hero: an animated "plinko"-style canvas of coloured coins falling through pegs into bins, 748 x 398px, above
  the title, no controls.
- No captions anywhere; each figure is introduced by the paragraph above it and read out by the paragraph below.
- Page chrome: light grey header band with the SAMWHO logo tile and a light/dark theme toggle; html
  background oklch(0.923 0.003 48.7).
- Count: 15 simulations, 7 charts, 1 EWMA figure, 1 hero, 2 full-bleed newsletter blocks. Controls inside
  figures: 15 play buttons, 15 speed sliders, 10 reset buttons, 4 shuffle buttons, 1 checkbox, 1 "resume
  requests" button, 8 sliders + 1 select in the playground. Pointer cursor on 51 light-DOM elements and
  11-46 shadow elements per simulation (tooltips on hover).

Mobile (390x844):
- Same type size (18.67px / 28px); column 358px (16px margins), 36-45 characters per line.
- Components shrink to the column; the simulation stays usable (servers, controls and slider fit; screenshot).
  No horizontal scroll (`scrollWidth` 390). Page grows from 17,472 to 22,297px.

## Structure
- Opening move: a plain context paragraph (applications outgrow one server; load balancers distribute
  requests) and a road map ("We'll start from the bottom and work our way up"). Animated hero above. No
  puzzle.
- Sequence of sections: Visualising the problem (1 server, 1 rps; then 3 rps and drops; then a second server
  = round robin) -> When round robin doesn't cut it (variable request cost; queues; variable server power) ->
  Improving on round robin (weighted, dynamic weighted) -> Moving away from round robin (least connections) ->
  Optimizing for latency (static charts: median, tail percentiles, histogram, dropped requests) -> One last
  algorithm (PEWMA; EWMA explainer with a slider; PEWMA charts) -> Conclusion -> Playground.
- Figure introduction: one paragraph above says what changed in this run and what to look for or press
  ("Let's see what happens when we vary cost ... some requests taking longer to disappear"); the paragraph
  below interprets ("The faster rate causes some requests to get dropped").
- Interaction: from the first figure; the reader presses play, sets speed, later resets and shuffles server
  power while the run continues ("If you pick a server that's particularly strong, and then click shuffle
  ..."). Most interaction is "run and watch"; the reader's task is observation, not prediction.
- Ending: author's reflection, a limits disclaimer, edits after reader discussion (missing algorithms such as
  "power of 2 choices"), how it was made (PixiJS originally, now Lit + SVG), then a full-parameter playground.

## Why it matters for this wiki
Shows the "one scene, re-run with one change" design at full length, with prose-to-figure binding done by
inline colour-and-icon chips rather than coloured words alone. Patterns:
- Confirms [one new thing per step](../../wiki/patterns/one-new-thing-per-step.md): each simulation changes
  one condition (rate, server count, cost variance, queue, power variance, algorithm).
- Confirms [simulation as argument](../../wiki/patterns/simulation-as-argument.md) and
  [guided path then sandbox](../../wiki/patterns/guided-path-then-sandbox.md) (controls added one at a time;
  playground last, after a limits statement).
- Confirms [colour-coded vocabulary](../../wiki/patterns/colour-coded-vocabulary.md) in a stronger form: term
  chips with an icon of the on-screen object, also for controls ("press play").
- Confirms [contrasting cases](../../wiki/patterns/contrasting-cases.md) (same parameters, three algorithms,
  compared on the same charts) and [flagged simplifications and sources](../../wiki/patterns/flagged-simplifications-and-sources.md)
  (disclaimer on what the simulations ignore).
- Partly contradicts [input-output figure](../../wiki/patterns/input-output-figure.md): the untouched figure
  does not show the point; every simulation is paused until play is pressed.
- Contradicts [concrete hook](../../wiki/patterns/concrete-hook.md): opens with context and a road map, not a
  puzzle (the hero animation is decoration, not a question).
- Does not use [predict then reveal](../../wiki/patterns/predict-then-reveal.md); surprise is delivered by
  "did you notice" and "you might not have expected it" after the run.
