---
title: Linked dual view
type: pattern
tags: [interaction, linked-representations, details-on-demand, hover, interactive]
sources: [raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/interactive-articles/olah-carter-2017-research-debt.md, raw/interactive-articles/seeing-theory.md, raw/explorable-explanations/victor-learnable-programming.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md]
updated: 2026-12-03
---
# Linked dual view

Merges "Hover-linked dual view" and "Inspect the computation".

## Intent
Show two representations side by side (diagram and matrix, picture and numbers, formula and words) and let
pointing at an element in one highlight its counterpart in the other; for computations, let the reader point
at any output element and see exactly which inputs and operations produced it.

## When to use / when not
- Use when the reader must learn to read a dense notation (matrix, equation, code, table) through a familiar
  one, or verify a computation without wading through arithmetic.
- Introduce each representation alone first, then link them.
- Hover alone is not enough on touch screens and for keyboard users; provide tap and focus equivalents, and
  never put essential content only behind hover.

## How it works
1. Show representation A alone; then B alone; then side by side.
2. State the mapping in words once ("the cells do the same job that the arrows do").
3. Shared highlight keyed by entity ID: hover, tap or focus on A highlights B and vice versa.
4. For computations: pointing at an output cell shows its inputs, the operation and the result (the nine
   products and their sum for an image kernel).
5. Optional: shared live state, so editing either side updates both.
6. Fixed colours per entity throughout ([colour-coded vocabulary](colour-coded-vocabulary.md)).

## Exemplars
- Setosa Markov chains: matrix cell lights its arrow; Setosa Image Kernels: hover a pixel to see the nine
  products and the sum (https://setosa.io/ev/).
- [Seeing Theory](../entities/seeing-theory.md): counts, formula value and picture update together (https://seeing-theory.brown.edu/).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Ciechanowski's GPS pairs a 3D scene with a 2D map in 25 figures at full column width
  (704 px); on a phone the pair shrinks to 352x211 px and the map gets small ([raw](../../raw/exemplar-teardowns/ciechanowski-gps.md)). The
  Engine pairs a cylinder cross-section with a plot in eight 700 px figures
  ([raw](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md)). Setosa: hovering a matrix cell fades the other arrows
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md)). Seeing Theory: theory (blue) and observation (green) on one axis
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md)). Width: a dual view needs the column or wider; on a phone stack it
  rather than shrink it (assumption from the GPS measurement).

## Evidence
- Multiple linked representations are a common device in interactive articles, with the multimedia
  principle as the cited basis ([linked representations](../concepts/linked-representations.md)).
- Notation as "the user interface of research" (Olah and Carter) ([research debt and distillation](../concepts/research-debt-and-distillation.md)).
- Details on demand as the main interactive means of reducing load (Hohman et al.)
  ([details on demand](../concepts/details-on-demand.md)).
- Victor: show state and data flow, hide nothing that matters ([learnable programming principles](../concepts/learnable-programming-principles.md)).
- No controlled study of hover-linking specifically was found (open).

## Generating it from text
Build the entity table (entity, colour, where it appears in prose, formula, figure, code); give every rendered
element a data attribute with its entity ID; one shared highlight handler. For computations, render the
calculation trace per output element from the same code that computes it.

## Fits
Interactive HTML: native. Static and slides: side-by-side panels with shared colours and a few drawn leader
lines; one highlighted correspondence per build.

## Related patterns
[Colour-coded vocabulary](colour-coded-vocabulary.md) · [Concreteness fade](concreteness-fade.md) ·
[Main line plus details](main-line-plus-details.md) · [Reactive sentence](reactive-sentence.md)
