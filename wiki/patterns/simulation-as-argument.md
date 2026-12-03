---
title: Simulation as argument
type: pattern
tags: [strategy, interaction, simulation, explorable, counter-intuitive]
sources: [raw/explorable-explanations/case-i-do-and-i-understand.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/explorable-explanations/case-evolution-of-trust.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md, raw/explorable-explanations/case-neurotic-neurons-design-patterns.md, raw/non-stem-and-professional-explanation/ncase-wbwwb-postmortem.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md]
updated: 2026-12-03
---
# Simulation as argument

Merges "Mechanical plot twist (simulation as argument)", "Do it by hand, then automate" and "Ratchet
enactment".

## Intent
Turn a Cause -> Effect claim into a few visible rules, let the reader first execute the rule by hand on a
small case, then run it automatically in staged runs so that the reader derives the counter-intuitive
result; state the model's limits at the end.

## When to use / when not
- Use only for claims that are consequences of a statable rule set (segregation from mild preferences,
  cooperation from repeated games, rich-get-richer).
- A one-rule variant without parameters (an asymmetric rule the player repeats) can teach a feedback
  dynamic, as in We Become What We Behold.
- Not when the rules are not in the source: a persuasive simulation of an invented model is still wrong.
- Not for topics without a mechanism ([branching scenario](branching-scenario.md) for judgement).

## How it works
1. Write the idea as a causal chain, then as 2-4 numbered rules.
2. Make the whole state visible (a board, a population, a graph).
3. **By hand**: the reader moves the pieces under the rule on a tiny board.
4. **Automate**: the same rule runs; a graph of the outcome over time appears.
5. Order runs so each overturns the expectation the previous one created.
6. Expose one parameter so the reader finds where the outcome flips.
7. Close with the model's source, what it leaves out, and an empirical check.

## Exemplars
- Parable of the Polygons (https://ncase.me/polygons/): drag unhappy shapes, then automatic runs and a bias
  slider ([Parable of the Polygons](../entities/parable-of-the-polygons.md)).
- [The Evolution of Trust](../entities/evolution-of-trust.md) (https://ncase.me/trust/).
- We Become What We Behold (https://ncase.itch.io/wbwwb), discussed in Case's post-mortem.
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): samwho load balancing builds the argument from 15 runs of one simulation component, then
  switches to static percentile charts for the latency comparison, and ends with a limits disclaimer
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md)). Polygons: 19 embedded canvases, six large playables on dark
  full-bleed bands ([raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)).
- Maintenance risk, observed: Setosa's playground no longer loads (inferred mixed-content block) and Seeing Theory is
  marked "archived for reference" ([raw](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md),
  [cost of interactivity](../concepts/cost-of-interactivity.md)).

## Evidence
- Practitioner reports: [proving it to yourself](../concepts/proving-it-to-yourself.md) (Case's
  "mechanical plot twists"; procedural rhetoric after Bogost); Hohman et al. single out manual execution
  before simulation.
- Learning science is cautious: free manipulation ranks low in ICAP unless the reader must produce
  something ([ICAP](../concepts/icap-framework.md)); evidence on learner control and exploration is
  equivocal ([learner control and interactivity evidence](../concepts/learner-control-and-interactivity-evidence.md)).
- No study comparing an explorable with an equally good static version was found
  ([strand: explorable explanations](../syntheses/strand-explorable-explanations.md)).

## Generating it from text
Precondition: the source states or clearly implies the rules. Extract them; if a rule must be supplied,
mark it "(assumption)" in the visible limits section. Generate: rule cards, initial state for the by-hand
step, a scripted run order with the expectation each run breaks, one parameter with range and default, and
a limits paragraph. Run the simulation in code to confirm the claimed outcome before writing prose about it.

## Fits
Interactive HTML: native. Static: rules plus key-frame panels of the runs ([key-frame panels](key-frame-panels.md)).
Slides: one run per slide, or a live demo.

## Related patterns
[Slider becomes axis](slider-becomes-axis.md) · [Guided path, then sandbox](guided-path-then-sandbox.md) ·
[Predict, then reveal](predict-then-reveal.md) · [One new thing per step](one-new-thing-per-step.md)
