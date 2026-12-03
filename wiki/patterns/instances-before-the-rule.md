---
title: Instances before the rule
type: pattern
tags: [strategy, sequencing, concrete-before-abstract, all-formats]
sources: [raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2021-some1-announcement.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/learning-science/fyfe-2014-concreteness-fading.md, raw/other-traditions-and-critiques/maus-bpb-saldecki-2015.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md]
updated: 2026-12-03
---
# Instances before the rule

Merges "One layer down first" and "Show, then tell (PEA)".

## Intent
Before any general statement or definition, show two to four instances from the layer of abstraction
directly below it (numbers before algebra, a picture of quantities before numbers, a specific case
before a category), sequenced so that the pattern becomes suspicious. The rule then names what the
reader has already noticed.

## When to use / when not
- Use whenever the input states a rule, definition, formula or classification first, which expert-written
  text usually does.
- Do not use for readers who already command the abstraction and want reference: instances then slow them
  down (expertise reversal); offer them a fast path ([main line plus details](main-line-plus-details.md)).
- Do not keep dragging the concrete picture along once the abstraction is established; the point of the
  abstraction is not having to.

## How it works
1. Locate the target idea on a stack of layers that fits the topic (quantities, numerals, algebra,
   functions, ...).
2. Step one layer down and produce several instances that share the pattern; include one that looks hard
   until the pattern is seen.
3. If a further layer down can be drawn, show the same pattern as a picture.
4. State the rule as the name for what was seen, then say what it buys.
5. Picture, example or analogy before every definition ("show, then tell"); concrete then abstract,
   familiar then unfamiliar.

## Exemplars
- Sanderson's difference-of-squares lesson: factor 35, 143, then 3,599; notice 36 - 1 and 144 - 1; a 6 x 6
  grid with a corner removed rearranged into 5 x 7; only then (x + y)(x - y)
  ([raw note](../../raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md)).
- [Nicky Case](../entities/nicky-case.md)'s talk "How to explain things real good": "Concrete, then abstract. Familiar, then
  unfamiliar." (https://ncase.me/StanfordTalk/transcript.html).
- Die Sendung mit der Maus: pictures of an everyday object before words
  ([Sendung mit der Maus](../entities/sendung-mit-der-maus.md)).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Pudding Wiki death shows one living celebrity (Beyoncé), then one death (Prince), then
  all 84 ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md)). Polygons shows the rule as three labelled cases before any
  run ([raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)). Counter-case: Seeing Theory chapter 1 gives the definition and
  formula before the experiment ([raw](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md)).

## Evidence
- Practitioner testimony: [concrete before abstract](../concepts/concrete-before-abstract.md). Sanderson
  says his own first drafts lead with the abstraction every time, so the rule needs an enforced check
  ([pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md)). He expects the benefit in
  long-term retention, not on an immediate test, and cites no study for this specific claim.
- Research form: [concreteness fading](../concepts/concreteness-fading.md) (systematic review, no pooled
  size) adds that an unfaded concrete example can bind the idea to surface features, so the instances must
  be followed by the explicit general form.
- Contrasting-case studies (cases before telling) support a related manipulation
  ([contrasting cases](../concepts/contrasting-cases.md)).
- Reverses for experts: [expertise reversal effect](../concepts/expertise-reversal-effect.md).

## Generating it from text
For each general statement in the input: identify what the statement quantifies over; generate 2-4
specific, drawable or computable instances one layer down (verify each instance actually satisfies the
rule); reorder so the instances come first and the original sentence becomes the conclusion. Check that
instances are genuinely one layer down, not paraphrases at the same level. This is mostly a reordering job
plus supplying instances the source omits.

## Fits
Interactive HTML: let the reader generate further instances. Static: a row of instances (small multiples)
above the statement. Slides: one instance per slide, a pattern slide, then the rule slide.

## Related patterns
[Minimal running example](minimal-running-example.md) · [Concreteness fade](concreteness-fade.md) ·
[Contrasting cases](contrasting-cases.md) · [Slider becomes axis](slider-becomes-axis.md)
