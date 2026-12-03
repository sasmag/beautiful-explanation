---
title: Contrasting cases
type: pattern
tags: [strategy, comparison, concept-teaching, contrastive, all-formats]
sources: [raw/explanation-structure/schwartz-bransford-1998-time-for-telling.md, raw/explanation-structure/tennyson-park-1980-examples-nonexamples.md, raw/explanation-structure/miller-2019-explanation-social-sciences.md, raw/explanation-structure/gentner-1983-structure-mapping.md, raw/non-stem-and-professional-explanation/spiro-1988-cognitive-flexibility-theory.md, raw/other-traditions-and-critiques/gapminder-dollar-street.md, raw/explanation-structure/schwartz-et-al-2011-practicing-vs-inventing.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md]
updated: 2026-12-03
---
# Contrasting cases

Merges "Contrast-first panels", "Examples and non-examples grid", "Question-and-foil framing",
"Cross-coded mini-case comparison" and "Same-object, many-incomes photo comparison".

## Intent
Show two or more matched cases that differ in exactly the respect the principle is about, ask what
differs, and only then state the principle. For definitions, show examples, near-miss non-examples and a
boundary case. For "why" questions, make the unspoken foil explicit: why P rather than Q.

## When to use / when not
- Use for principles, categories, definitions and any "why" question.
- Use cross-coded mini-cases for ill-structured domains (law, medicine, management) where no single schema
  covers all cases.
- Not useful when the cases cannot be drawn in the same form; misaligned cases hide the difference.

## How it works
1. Decide the one feature of interest; hold everything else constant. Two features: a 2 x 2 grid.
2. Draw the cases identically (same scale, layout, colours) and side by side.
3. Include the case that breaks the tempting naive rule.
4. Prompt: "What is different? What rule would sort these?"
5. Then tell: the principle names what was seen.

Variants:
- **Examples and non-examples grid**: list critical attributes; make one near miss per attribute (copy the
  prototype, remove only that attribute); add divergent positives that vary incidental features; label
  each item with which attribute it has or lacks.
- **Question and foil**: write the question as "why P rather than Q"; select the one or two causes that
  distinguish P from Q; push common causes to a second level; draw "what you would expect / what happens".
- **Same object, many drivers**: hold the object type constant and vary the driver (income, era), so that
  comparison replaces stereotype.
- **Cross-coded mini-cases**: short cases tagged by theme, compared along one theme at a time, with
  commentary.

## Exemplars
- Gapminder Dollar Street: the same household object photographed across incomes
  (https://www.gapminder.org/dollar-street).
- Evolution of Trust tournaments compare strategies under identical rules (https://ncase.me/trust/).
- Bansho boards place several solutions side by side ([zukai and bansho](../concepts/zukai-and-bansho.md)).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Red Blob A* compares algorithms as half-width pairs and triples with title labels
  above (Breadth First Search / Dijkstra's Algorithm; Dijkstra / Greedy Best-First / A*)
  ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md)). samwho Hashing carries a good-bad pair (murmur3 vs stringSum) through
  every figure ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md)). Setosa: coin flips vs a sticky chain
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md)). Pudding: living-celebrity events as the comparison set for
  deaths, and women's vs men's pockets superimposed ([Wiki death](../../raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md),
  [Pockets](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)).

## Evidence
- Schwartz and Bransford 1998 ("a time for telling", full paper read): analysing contrasting cases before
  a lecture or text beat summarising-then-lecture on a prediction task one to two weeks later; analysing the
  cases twice with no telling also did worse. Samples of 18-36 college students; interaction statistics
  only, no effect sizes. Schwartz et al. 2011: eighth-graders, inventing from cases before being told gave
  d about .3 on deep-structure recall and transfer, none on word problems. Alfieri et al. 2013
  meta-analysis: comparing cases about d = .50, with heterogeneity; abstract-level only
  ([contrasting cases](../concepts/contrasting-cases.md)).
- Example/non-example sets prevent under- and over-generalisation (Tennyson and Park review, seen through
  later papers) ([examples and non-examples](../concepts/examples-and-non-examples.md)).
- Miller's survey: human explanations are contrastive and selected
  ([contrastive question-driven explanation](../concepts/contrastive-question-driven-explanation.md)).
- Alignment highlights differences ([structure mapping and analogy](../concepts/structure-mapping-and-analogy.md)).
- Cognitive flexibility theory recommends criss-crossing cases in ill-structured domains
  ([cognitive flexibility](../concepts/cognitive-flexibility-and-ill-structured-domains.md)).
- The Schwartz papers and Park & Tennyson (conference version) were read in full or in large part on
  2026-12-03; the Alfieri meta-analysis, the Tennyson & Park review and Miller 2019 here are still abstract or
  snippet level.

## Generating it from text
Extract the principle and the variable it turns on; generate or select 2-6 cases that differ only in that
variable (verify each); add the near miss or naive-rule breaker; write the prompt question; place the
principle sentence after the panel. For definitions, derive critical attributes from the definition first.
For "why" text, write the foil explicitly before deciding which causes to keep.

## Fits
All. Static: small-multiple panel with identical encodings. Slides: the panel, a prompt build, then the
rule. Interactive: reader sorts or classifies the cases before the rule appears.

## Related patterns
[Small multiples with shared scale](small-multiples-shared-scale.md) · [Wrong model made to fail](wrong-model-made-to-fail.md) ·
[Instances before the rule](instances-before-the-rule.md) · [Attempt before instruction](attempt-before-instruction.md)
