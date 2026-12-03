---
title: Concreteness fade
type: pattern
tags: [strategy, representation, concrete-to-abstract, adept, all-formats]
sources: [raw/learning-science/fyfe-nathan-2018-making-concreteness-fading-concrete.md, raw/learning-science/fyfe-2014-concreteness-fading.md, raw/visual-math-craft/azad-adept-method.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/interactive-articles/setosa-explained-visually.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md]
updated: 2026-12-03
---
# Concreteness fade

Merges "Concreteness fade (concrete - iconic - symbolic morph)", "ADEPT concept sheet" and "Intuition
pass, then mechanics pass".

## Intent
Present one idea in a sequence of representations of rising formality, each visibly the same thing as the
one before: concrete instance, stripped iconic diagram, symbols in the same positions. State the mapping
once, then show a second instance mapping to the same symbols.

## When to use / when not
- Use for any idea that has a formal notation (formula, matrix, rule, code) the reader must eventually use.
- Use the two-pass variant for the hardest idea of a piece: once with one everyday example and no
  arithmetic, then as numbered micro-steps, then in compact notation.
- Skip the concrete stage for readers fluent in the notation (expertise reversal).

## How it works
1. **Concrete**: a realistic instance (three apples and two apples; ants laying trails).
2. **Iconic**: redraw the *same layout* stripped to structure (dots in two groups; circles on a grid).
3. **Symbolic**: swap marks for symbols in the same positions (3 + 2 = 5; the update rule).
4. State the mapping once in words; keep colours fixed across stages.
5. A second, different concrete instance mapped to the same symbols, so the symbols detach from the first
   example's surface.

ADEPT variant (five panels per concept, fixed order): Analogy, Diagram, Example, Plain-English statement,
Technical definition last. Also usable as a gap check on a draft: which of the five is missing?

Two-pass variant: Alammar explains self-attention "at a high level", then "in detail" with vectors, then
in matrix form.

## Exemplars
- The Illustrated Transformer: per-word vectors before matrices; two-pass self-attention
  (https://jalammar.github.io/illustrated-transformer/).
- Setosa Markov chains: diagram first, transition matrix second, with the correspondence stated
  (https://setosa.io/ev/).
- BetterExplained's ADEPT method (https://betterexplained.com/articles/adept-method/).

## Evidence
- Fyfe, McNeil, Son and Goldstone 2014: a systematic review (no pooled size) favours concrete-to-abstract
  fading over either alone (review not opened; abstract-level). Per Fyfe and Nathan 2018 (read): two-stage and
  three-stage fading beat single representations in Goldstone and Son 2005 and McNeil and Fyfe 2012, and
  concrete-first beat the reverse order in Fyfe et al. 2015; but Kaminski et al. 2008 found generic-only
  representations transferred better than a two-stage fading group, and no study compares three stages with two.
  The authors call the theory "underspecified" ([concreteness fading](../concepts/concreteness-fading.md)).
- ADEPT is practitioner method, read at source ([ADEPT method](../concepts/adept-method.md)); it conflicts
  with Sanderson's instance-first opening on whether analogy comes first.
- Two-pass treatment is observed practice ([progressive construction](../concepts/progressive-construction.md)).
- Reverses for experts ([expertise reversal effect](../concepts/expertise-reversal-effect.md)).

## Generating it from text
For each formal object in the input, generate a concrete instance whose layout can be preserved, an iconic
version and the symbolic version, with an explicit element-to-element mapping table. Validate that the
symbolic stage computes the same result as the concrete one. Use the ADEPT list to check that no stage is
missing; the plain-English sentence must be writable, or the model does not understand the idea.

## Fits
Static: three aligned panels. Slides: one stage per slide with morphing layout. Interactive: a toggle or
scrubber that morphs the same figure between stages.

## Related patterns
[Instances before the rule](instances-before-the-rule.md) · [Colour-coded vocabulary](colour-coded-vocabulary.md) ·
[Bounded analogy](bounded-analogy.md) · [Find the representation](find-the-representation.md)
