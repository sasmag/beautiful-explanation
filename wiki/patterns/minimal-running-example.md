---
title: Minimal running example
type: pattern
tags: [strategy, example, anchor, all-formats]
sources: [raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/seeing-theory.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/sanderson-2023-some3-results.md, raw/data-storytelling/rosling-presentation-technique-secondary.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md]
updated: 2026-12-03
---
# Minimal running example

Merges "Minimal running example", "Persistent anchor example", "Simplest non-trivial example" and
"Zoom to one case".

## Intent
Pick the smallest instance that still shows the whole behaviour, work it completely, and keep that same
instance on screen through the whole piece so every general statement is made over something specific.

## When to use / when not
- Use for any mechanism, algorithm, model or aggregate pattern. In data graphics: follow one concrete case
  (one country, one person) through the chart, labelled and highlighted, the rest grey.
- When the minimal case hides an important behaviour that only appears at scale, add a second, realistic
  worked example later rather than replacing the anchor.
- Do not switch examples between steps; nothing then accumulates.

## How it works
1. Choose the instance: two states rather than n, two words rather than a sentence, a coin rather than a
   distribution, a convex quadratic rather than a neural network.
2. Work it with no steps skipped before any generalisation.
3. Reuse it in every figure (same layout, same colours) so the eye finds only the difference.
4. Push it to edge cases and parameter tweaks to show the boundaries.
5. Later, at most one realistic example to show transfer.

## Exemplars
- [Distill](../entities/distill-pub.md) momentum article: the convex quadratic, "rich enough ... yet simple enough to be understood in
  closed form" (https://distill.pub/2017/momentum/).
- The Illustrated Transformer: a two-word input sentence (https://jalammar.github.io/illustrated-transformer/).
- Setosa Markov chains: a two-state chain (https://setosa.io/ev/).
- [Seeing Theory](../entities/seeing-theory.md): a coin and a die (https://seeing-theory.brown.edu/).
- Rosling-style data talks follow single countries across the chart
  ([Hans Rosling](../entities/hans-rosling.md); secondary source).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Ciechanowski's GPS keeps one small landscape with a figurine and three landmarks for
  about 25 figures ([raw](../../raw/exemplar-teardowns/ciechanowski-gps.md)). samwho Hashing reuses three datasets and two functions in every
  figure ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md)). Momentum alternates theory with "Example:" sections on the
  convex quadratic ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md)). Alammar keeps "Thinking Machines" through the
  attention walk-through ([raw](../../raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md)).

## Evidence
- Every interactive-article exemplar read uses this device
  ([anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)); documented practice.
- Sanderson's clarity criterion names "one or two concrete examples kept in front throughout" and "the
  simplest non-trivial example" ([concrete before abstract](../concepts/concrete-before-abstract.md),
  [pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md)).
- Keeping the scene constant is a rule of [progressive construction](../concepts/progressive-construction.md).
- No controlled study of the anchor example as such was found (open).

## Generating it from text
Ask: what is the smallest input for which the described behaviour occurs at all? Generate it, compute the
whole worked case (ideally in code, not by the model's arithmetic), and store it as an object in the plan
that every later figure must reference. For data: pick the case the text names or the most typical one and
add a highlight rule. Reject an anchor that requires a concept not yet introduced.

## Fits
All three. Interactive: the anchor is the default state of every figure. Static and slides: the anchor
appears in each figure with a fixed colour.

## Related patterns
[Instances before the rule](instances-before-the-rule.md) · [One new thing per step](one-new-thing-per-step.md) ·
[Accent on grey](accent-on-grey.md) · [Slider becomes axis](slider-becomes-axis.md)
