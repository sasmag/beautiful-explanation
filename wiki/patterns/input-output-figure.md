---
title: Input-output figure
type: pattern
tags: [interaction, figure, default-state, goal, ICAP, interactive]
sources: [raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/setosa-explained-visually.md, raw/production-processes/redblobgames-making-of.md, raw/explorable-explanations/victor-magic-ink.md, raw/explorable-explanations/case-neurotic-neurons-design-patterns.md, raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md, raw/learning-science/chi-wylie-2014-icap-framework.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/red-blob-and-distill-hexagons.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md]
updated: 2026-12-03
---
# Input-output figure

Merges "Input-output figure", "Informative default, optional interaction", "Zero-interaction completeness
check", "Controls-algorithm-view diagram skeleton", "Instruction line per widget", "Goal-attached widget",
"Cognitive gate" and "Interactive-or-explanation gate".

## Intent
The default interactive figure: the reader changes two or three inputs (slider for scalars, drag the object
for positions) and the output updates continuously. The figure with nothing touched already shows the point;
every control has a stated goal; the prose above says exactly what to do.

## When to use / when not
- Use when the text says "depends on", "as X increases", or a position or shape matters.
- Replace by small multiples when the reader's only output would be "moved the control"
  ([small multiples with shared scale](small-multiples-shared-scale.md)).
- Not as a substitute for an explanation: an output-only figure shows what, not why; decompose into concept
  figures ([one new thing per step](one-new-thing-per-step.md)).

## How it works
1. **Skeleton**: controls -> input state -> algorithm -> output -> view; default to redrawing everything on
   change.
2. **Few inputs**: two or three; slider for abstract scalars, direct manipulation for positions and sizes.
3. **Informative default**: pre-set to a meaningful value where the behaviour is visible; the page untouched
   answers the reader's main question; remove clicks that carry no choice.
4. **Constraints**: clamp ranges, snap to meaningful values, handle degenerate inputs, show invalid input
   visibly.
5. **Instruction line**: one imperative line before the widget saying what to do or look for, ending in a
   colon (in the sentence above, not in a caption: the majority practice measured); prose after it reacts to
   what was just seen in one to four short lines ("Notice that ...").
6. **Goal**: attach a question or target state ("make the line reach the corner in fewer steps"), with
   commit-then-check where possible. Optional **gate**: withhold the next part until the reader shows the
   prerequisite (explicit task or a puzzle solvable only with the idea).
7. **Affordance**: cursor change, bolder handles than passive labels, hit areas larger than visible handles,
   touch capture, stable sizes; keyboard operation and a non-drag alternative.
8. **Review gate**: does this figure merely show the output or show why?

## Exemplars
- [Distill](../entities/distill-pub.md) momentum hero figure with two sliders, opening at a setting where the behaviour is on screen
  (https://distill.pub/2017/momentum/).
- [Red Blob Games](../entities/red-blob-games.md) diagrams; Patel's checklist and diagram structure (https://www.redblobgames.com/making-of/diagram-structure/).
- Setosa: invalid matrix input turns red instead of failing (https://setosa.io/ev/).

Measured in a browser on 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)):
- One control per figure is the norm on the most admired page: 77 of 93 figures in Ciechanowski's Mechanical Watch
  have exactly one slider, 14 none (watch only). The Engine has 29 watch-only figures; GPS has the most multi-control
  figures (15 with two or three sliders) ([Watch](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md),
  [Engine](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md), [GPS](../../raw/exemplar-teardowns/ciechanowski-gps.md)).
- Instruction above: Ciechanowski ends the introducing sentence with a colon; Red Blob A* sets it in bold inside the
  paragraph ("Step through to see the expansion process:"); Polygons sets a separate bold centred 25 px line; samwho
  writes an instruction paragraph ("When you're ready, press play")
  ([A*](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md), [Polygons](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md),
  [load balancing](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md)).
- Exceptions: Distill GP puts instructions in the caption below ("By dragging the handles you can adjust ...") and the
  momentum hero has only a question caption, "What is going on?"
  ([GP](../../raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md), [momentum](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md)). This partly
  contradicts step 5.
- Informative default varies: samwho's hashing grids start in their end state; its load-balancing simulations wait for
  play ([hashing](../../raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md)).
- Goals are rare. The nearest are GPS's clock-bias figures (find the one value where all circles meet), Pockets'
  object test ("Click an item below to test the fit in each pocket") and Seeing Theory's drag-the-true-distribution
  task ([GPS](../../raw/exemplar-teardowns/ciechanowski-gps.md), [Pockets](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md),
  [Seeing Theory](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md)). None of the 16 measured pages asks for a commitment
  before the reveal, so step 6 is our addition from learning science, not exemplar practice.

## Evidence
- Observed practice: [interaction vocabulary](../concepts/interaction-vocabulary.md) ("let the reader change
  the inputs ... then I show the outputs", Patel); Patel's "Now I have an interactive diagram. But this
  isn't an explanation" ([one diagram per concept](../concepts/one-diagram-per-concept.md)).
- Minimise interaction (Victor's Magic Ink) vs keep something interactive (Case): reconciled by
  distinguishing navigation from thinking ([interaction as a cost](../concepts/interaction-as-a-cost.md)).
- Newsrooms: few readers interact; nothing essential behind an interaction
  ([static-first visual storytelling](../concepts/static-first-visual-storytelling.md)).
- ICAP: manipulation alone is "active"; a goal or prediction makes it constructive
  ([ICAP](../concepts/icap-framework.md)); free learner control has equivocal evidence
  ([learner control](../concepts/learner-control-and-interactivity-evidence.md)).
- Gating after playtests (Earth: A Primer, via Case) ([explorable narrative structure](../concepts/explorable-narrative-structure.md)).
- Slider and drag accessibility contracts ([accessible interactive figures](../concepts/accessible-interactive-figures.md)).

## Generating it from text
Map text cues to controls (see the table on [interaction vocabulary](../concepts/interaction-vocabulary.md)).
Emit {inputs with default/range/step, update function, output view, instruction line, goal question,
expected answer}. Lint: default state shows the effect (render and check), at most three inputs, instruction
present, goal present, keyboard path present.

## Fits
Interactive HTML: native. Static: the default state plus two contrasting states. Slides: the default state,
then a build with a changed input.

## Related patterns
[Reactive sentence](reactive-sentence.md) · [Slider becomes axis](slider-becomes-axis.md) ·
[Guided path, then sandbox](guided-path-then-sandbox.md) · [Predict, then reveal](predict-then-reveal.md)
