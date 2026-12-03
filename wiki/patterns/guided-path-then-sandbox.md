---
title: Guided path, then sandbox
type: pattern
tags: [structure, interaction, martini-glass, sandbox, playground, interactive]
sources: [raw/data-storytelling/segel-heer-2010-narrative-visualization.md, raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md, raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/case-neurotic-neurons-design-patterns.md, raw/interactive-articles/setosa-explained-visually.md, raw/visual-math-craft/sanderson-2023-some3-results.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md]
updated: 2026-12-03
---
# Guided path, then sandbox

Merges "Martini glass (stem then bowl)", "Sandbox last", "Playground with presets", "Playground at the
end" and "Watch, then touch, then play".

## Intent
Hand control to the reader gradually: an author-driven argument first (watch-only figure, one control,
linked views, presets), and only at the end an optional free playground that contains only controls
already introduced, never blank, followed by explicit takeaways.

## When to use / when not
- Use the bowl only where there is a "find yourself" dimension, a trust or verification need, or a
  model worth exploring further.
- Do not open with the sandbox: novices "could drown"; the Neural Network Playground was reported as
  information overload for a beginner.
- Static and slide outputs end with a recap figure and next steps instead.

## How it works
1. **Stem**: linear sequence; author introduces the visual, teaches how to read it, walks through the
   main observations; the reader only advances.
2. Hand over control one kind at a time: watch-only, then one control, then two linked views, then
   presets.
3. **Bowl**: the same visual stays; all introduced controls become active; marked optional.
4. Never blank: named presets, a random generator, visible validation of invalid input (turn the bad cell
   red rather than failing).
5. Close with numbered takeaways (or recall questions, see
   [self-explanation and recall prompts](self-explanation-and-recall-prompts.md)).

## Exemplars
- Setosa Explained Visually pages end in playgrounds with presets (https://setosa.io/ev/).
- [Nicky Case](../entities/nicky-case.md)'s explorables end in a sandbox after all parts are introduced (https://ncase.me/trust/).
- SoME3 "Matrix Arcade", as described by Sanderson (entry not seen).
- Hans Rosling's talks impose a stem on a fully explorable tool ([Hans Rosling](../entities/hans-rosling.md)).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Distill GP ends with a constrained playground in which checkboxes combine only the
  kernels already introduced ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md),
  https://distill.pub/2019/visual-exploration-gaussian-processes/). samwho load balancing ends with a playground of 8
  sliders and a select, next to a limits disclaimer ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md)). Polygons
  ends with "a big ol' sandbox" and three numbered lessons ([raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)). Setosa's
  playground no longer loads (an `http://` iframe in an `https://` page; inferred from the URL)
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md)), which is a maintenance risk for the bowl. Pudding Pockets
  hands over a filterable 80-card explorer mid-essay, after the guided scroll
  ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)).
- Not used: Ciechanowski's three articles end with a true-scale figure or further reading and a reflective close,
  with no sandbox ([raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md)).

## Evidence
- Segel and Heer 2010 name the martini glass as the most common structure among the interactive examples
  they examined ([martini glass structure](../concepts/martini-glass-structure.md)).
- Sarma and Kay: messaging plus prescribed order raised recall by about 10 points, free exploration by
  about 2 ([explanatory narrative vs exploratory interactivity](../concepts/explanatory-narrative-vs-exploratory-interactivity.md)).
- Learner control and free exploration: equivocal evidence ([learner control and interactivity evidence](../concepts/learner-control-and-interactivity-evidence.md));
  novices need goals ([strand: learning science](../syntheses/strand-learning-science.md)).
- Hohman et al. call the parameter sandbox a stand-out pattern while Case places it last
  ([strand: interactive articles](../syntheses/strand-interactive-articles.md)).
- Handing over control gradually is our generalisation across Setosa, Patel and Case
  ([interaction vocabulary](../concepts/interaction-vocabulary.md)).

## Generating it from text
Decide in the plan whether a bowl is justified (personal look-up, verification, a model with parameters).
If yes: list controls introduced along the path, generate 3-5 named presets from cases in the text, the
validation rules, and the takeaways. If no: end with a recap figure.

## Fits
Interactive HTML: native. Static: recap figure plus "try it" link. Slides: final summary slide; a live demo
if presented.

## Related patterns
[Input-output figure](input-output-figure.md) · [Simulation as argument](simulation-as-argument.md) ·
[One new thing per step](one-new-thing-per-step.md) ·
[Operator-view demonstration](operator-view-demonstration.md) (for tool skills: an in-context overlay guides the first run and is then faded; it prevented errors without raising learning)
