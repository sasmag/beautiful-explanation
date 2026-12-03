---
title: Slider becomes axis
type: pattern
tags: [structure, abstraction, ladder-of-abstraction, interaction, small-multiples, process]
sources: [raw/explorable-explanations/victor-ladder-of-abstraction.md, raw/explorable-explanations/victor-learnable-programming.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/interactive-articles/seeing-theory.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md]
updated: 2026-12-03
---
# Slider becomes axis

Merges "Slider becomes axis (ladder of abstraction)", "Three views of time" and "Run once / run many".

## Intent
After the reader has varied something by hand on one concrete case (time, a parameter, the input data, a
random trial), show all its values at once (a trail, an overlay, small multiples, a plot against that
variable, a hundred trials), keeping one highlighted concrete case linked across views so the reader can
always step back down.

## When to use / when not
- Use for systems with a progress variable (time, step), parameters and an outcome measure: algorithms,
  physical processes, simulations, stochastic processes.
- Use "run once / run many" for any stochastic idea: one trial shows the mechanism, many show the law
  emerging against the theoretical value.
- Not for content without variables; use [contrasting cases](contrasting-cases.md).

## How it works
1. **Rung 0**: one concrete running instance, one setting.
2. **Control**: a slider (or step/scrub control) for time; one for a parameter.
3. **Abstract over time**: replace the time slider by drawing every time step (trail, filmstrip, table of
   states). Three views of time: stepping, scrubbing, and the whole run laid out spatially.
4. **Abstract over a parameter**: overlay runs for all values, or plot an outcome metric against the
   parameter.
5. **Abstract over the data**: vary the environment; use small multiples when overlays become unreadable.
6. **Step down**: pointing at a spot in an abstract view shows the concrete case it stands for.
7. For stochastic content: two buttons, "run once" and "run 100 times", with the theoretical value drawn.

## Exemplars
- Victor, "Up and Down the Ladder of Abstraction": a car-steering algorithm abstracted over time, turning
  rate and road bend (https://worrydream.com/LadderOfAbstraction/).
- [Parable of the Polygons](../entities/parable-of-the-polygons.md): board, automatic run with a segregation-over-time graph, bias slider
  (https://ncase.me/polygons/).
- [Seeing Theory](../entities/seeing-theory.md): flip once / flip many against the expected value (https://seeing-theory.brown.edu/).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): in Ciechanowski's Engine the crank angle the reader scrubbed by hand in earlier figures
  becomes the x-axis of the late plots (pressure, torque, angular velocity), with the traced part red and the rest
  grey and the stroke names as axis labels ([raw](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md),
  https://ciechanow.ski/internal-combustion-engine/). Polygons sets a segregation-over-time graph beside each
  automatic board ([raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)); Seeing Theory's running mean converges to the dashed
  expected value after "Roll 100 times" ([raw](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md)).

## Evidence
- Verified against Victor's essay in the fact-check pass ([ladder of abstraction](../concepts/ladder-of-abstraction.md));
  Victor stresses that the most abstract view is only understandable after stepping down to a concrete case.
- "Start constant, then vary", "start with one, then make many"
  ([learnable programming principles](../concepts/learnable-programming-principles.md)).
- Practitioner design; no experiment on the ladder itself was found. Linked views are discussed in
  [linked representations](../concepts/linked-representations.md); small multiples in
  [small multiples](../concepts/small-multiples.md).
- Upper rungs survive in static form (assumption).

## Generating it from text
Identify a canonical instance, the progress variable, parameters, environment inputs and an outcome
measure. Emit: the instance; one view per abstracted variable; a consistent highlight for the original
instance in every view. Compute all runs in code. If the text names no outcome measure, ask or mark the
chosen one "(assumption)".

## Fits
Interactive HTML: native, with linked views. Static: rung 0 as an annotated example, each higher rung as the
next figure, the highlighted case carried through. Slides: one rung per slide.

## Related patterns
[Small multiples with shared scale](small-multiples-shared-scale.md) · [Input-output figure](input-output-figure.md) ·
[Simulation as argument](simulation-as-argument.md) · [Linked dual view](linked-dual-view.md)
