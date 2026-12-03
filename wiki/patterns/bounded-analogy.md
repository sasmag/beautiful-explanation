---
title: Bounded analogy
type: pattern
tags: [strategy, analogy, metaphor, all-formats]
sources: [raw/explanation-structure/gentner-1983-structure-mapping.md, raw/explanation-structure/glynn-twa-and-richland-2007-analogy-supports.md, raw/explanation-structure/lakoff-johnson-1980-metaphors-we-live-by.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md, raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md, raw/visual-math-craft/azad-adept-method.md, raw/accessible-and-inclusive-explanations/w3c-coga-making-content-usable.md]
updated: 2026-12-03
---
# Bounded analogy

Merges "Relation-table analogy", "One-property visual metaphor" and the metaphor half of "Gloss the
coined term and the metaphor".

## Intent
Use an analogy or visual metaphor for exactly the relations it shares with the target, say which
relations do not transfer, and leave it behind once its one point is made.

## When to use / when not
- Use when the target is unfamiliar and a familiar domain has the same *mechanism* (not merely the same
  look): batching is like doing laundry in loads because adding one more item costs almost nothing.
- Use a visual metaphor to give a layout and one insight (funnel = fewer at each stage).
- Not as an extended allegory: Evans lists the strained analogy among confusing patterns.
- For easy-read audiences, metaphors may be banned outright by the rulebook
  ([plain language and easy read](../concepts/plain-language-and-easy-read.md)); gloss or drop them.

## How it works
1. Write a relation table: base object -> target object; shared relations (causes, contains, flows to);
   relations that do not transfer. Reject analogies that share only attributes (colour, size).
2. Name the single property borrowed (narrowing, hidden bulk, layering, cycle).
3. Draw only that property; label in the target domain (the picture is a funnel; the labels are the real
   stages and numbers).
4. State where it breaks, next to it.
5. Drop the metaphor and continue literally.
6. Gloss each coined term and metaphor adjacent to its first use, one fixed word per concept.

## Exemplars
- Evans's laundry/batching example and her Mississippi parody of a strained analogy
  (https://jvns.ca/blog/confusing-explanations/).
- ADEPT puts the analogy first among five representations (https://betterexplained.com/articles/adept-method/).

## Evidence
- Structure-mapping theory (Gentner 1983, full paper read 2026-12-03): analogy maps relations, not object
  attributes, and prefers connected systems of relations governed by higher-order relations such as cause;
  attribute-only matches are "mere appearance" with sharply limited explanatory power. It is a theory
  paper with informal observations and no learning experiment. That teaching analogies work better with
  explicit mapping supports (Glynn's teaching-with-analogies; Richland et al. 2007) is still snippet-level
  ([structure mapping and analogy](../concepts/structure-mapping-and-analogy.md)).
- Metaphors carry entailments the author did not intend ([conceptual metaphor](../concepts/conceptual-metaphor.md)).
- Practitioner rules: [limited analogy and visual metaphor](../concepts/limited-analogy-and-visual-metaphor.md);
  Lengler and Eppler's "dual function" of visual metaphors.
- Disagreement: ADEPT opens with analogy, Sanderson opens with instances of the thing itself and never
  lists analogy among his checks; unresolved ([strand: visual math craft](../syntheses/strand-visual-math-craft.md)).

## Generating it from text
Do not let the model reach for its default analogy. Require the relation table in the plan, with at least
two shared relations and at least one stated non-transferring relation; reject candidates that fail.
Prefer implicit metaphors already in the domain vocabulary ("events flow"). Keep the analogy to one
paragraph or one figure.

## Fits
All. Static and slides: one-property metaphor figure with target-domain labels. Interactive: hover on the
metaphor highlights the real counterpart ([linked dual view](linked-dual-view.md)).

## Related patterns
[Concreteness fade](concreteness-fade.md) · [Cast and scene](cast-and-scene.md) ·
[Colour-coded vocabulary](colour-coded-vocabulary.md)
