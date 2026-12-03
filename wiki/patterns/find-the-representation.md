---
title: Find the representation
type: pattern
tags: [strategy, representation, diagram-choice, math, all-formats]
sources: [raw/explorable-explanations/nielsen-thought-as-a-technology.md, raw/explorable-explanations/victor-magic-ink.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/holmer-beauty-of-bezier-curves-secondary.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md]
updated: 2026-12-02
---
# Find the representation

Merges "Expert's hidden picture" and "Inside-out formula drawing".

## Intent
Before deciding layout or interaction, decide *what picture* the subject should be explained with: the
representation practitioners privately think with and the subject's central principle made visible, not
the textbook notation. Where no insight exists yet, build the picture mechanically by drawing the key
formula from its innermost part outward.

## When to use / when not
- Use for the one to three ideas a piece turns on; both procedures are expensive.
- Use when the input's own notation hides the key fact (equations that leave position and velocity
  implicit; node equations instead of how an engineer reads a circuit).
- Not "visual is better" by default: Nielsen warns against visualisation for its own sake; a better
  notation can be the right representation.

## How it works
**A. Expert's picture.** Ask how practitioners picture it and which minimal canonical example they reason
with (a 2-D sketch standing for n dimensions). Distortion is allowed if it encodes the key fact (Milman's
spiky convex bodies: almost all volume near the surface). Ask what objects and operations the deep
principle suggests and what relationship it asserts; make that relationship visible (conservation of
energy as a particle moving over an energy surface).

**B. Inside out.** Take the central formula; draw its innermost sub-expression; move outward, drawing how
the parts relate; interpret the drawing; expose one parameter and show how the drawing responds; repeat
until the whole formula is a picture that responds to its inputs. Test question: what would you draw to
communicate this non-linguistically?

**C. Diagram-needed pass.** Separately mark every core idea in the draft that lacks a figure.

## Exemplars
- Sanderson's zeta-function walk: term 1/n^s as a segment, rotation by the imaginary part, the partial sums
  as a spiral, then a grid of inputs ([draw it from the inside out](../concepts/draw-it-from-the-inside-out.md)).
- Nielsen's examples of expert imagery (Thurston, Gleason, Sussman, Milman) in "Thought as a Technology"
  (http://cognitivemedium.com/tat/index.html).

## Evidence
- Testimony and documented practice, no experiments: [reify hidden representations](../concepts/reify-hidden-representations.md),
  [draw it from the inside out](../concepts/draw-it-from-the-inside-out.md).
- Sanderson's checklist item "are the core ideas given diagrams?" and his anecdote of Nielsen's co-author
  marking places that needed figures ([pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md)).
- Representation choice precedes idiom choice in Munzner's nested model
  ([nested model](../concepts/nested-model-of-visualization-design.md)).
- Evans's confusing patterns include "missing key idea" ([Julia Evans](../entities/julia-evans.md)).

## Generating it from text
This is the step an LLM most often skips (assumption). Force it in the plan: for each key idea, name the
representation, why it is the one practitioners use, and what fact it makes visible. For formulas, emit the
inside-out decomposition as a list of sub-expressions with a drawing for each. Where the model cannot name
an expert representation, say so rather than inventing one.

## Fits
All. The chosen representation then feeds the figure patterns ([one new thing per step](one-new-thing-per-step.md),
[input-output figure](input-output-figure.md)).

## Related patterns
[Concreteness fade](concreteness-fade.md) · [Slider becomes axis](slider-becomes-axis.md) ·
[Plan before render](plan-before-render.md)
