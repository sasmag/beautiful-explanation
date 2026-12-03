---
title: Limited analogy and visual metaphor
type: concept
tags: [static-visual-formats, metaphor, analogy, illustration, failure-modes]
sources: [raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md, raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md, raw/static-visual-formats/munroe-what-if-and-thing-explainer.md, raw/static-visual-formats/wang-2020-cheat-sheets-for-data-visualization-techniques.md]
updated: 2026-12-03
---
# Limited analogy and visual metaphor

A visual metaphor draws the subject as something else: a funnel, an iceberg, a metro map, a river.
It is the most tempting device in illustrated explanation and the one the sources warn about most.

## What a metaphor adds

Lengler and Eppler describe a "dual function": a visual metaphor first *positions* information
(gives it a layout) and second *conveys an insight* through the properties of the thing borrowed
([note](../../raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md)).
A funnel says "fewer at each stage" before any label is read. They suggest pairing a metaphor (how
and why) with a data graphic (how much).

The dual function is also the risk: the borrowed object has many properties, and the reader cannot
know which ones the author intends.

## The strained analogy

[Julia Evans](../entities/julia-evans.md)'s pattern 3
([note](../../raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md)): an
extended comparison - her parody maps an event system onto the Mississippi, with fish, dams and
people living along the river - makes the reader spend effort working out where the comparison holds instead of learning
the facts. Her remedy:

- **Keep an analogy to a single idea.** State it in a sentence or two, make the one point, "and then
  leave the analogy behind."
- **Prefer implicit metaphors** already in the vocabulary: events "flow" from producer to consumer.
- **A limited analogy works when the mechanism is the same.** Batching is like doing laundry in loads
  because in both cases adding one more item costs almost nothing.

## Rules for the visual case (derived, assumption)

1. **One property.** Name the single property being borrowed before drawing ("narrowing",
   "hidden bulk", "branching"). If two unrelated properties are needed, use two pictures.
2. **Same mechanism, not same look.** The laundry test: does the source domain behave that way *for
   the same reason*?
3. **Draw only the borrowed property.** An iceberg needs a waterline and two masses; penguins invite
   mapping questions.
4. **Label in the target domain.** The picture is a funnel; the labels are the real stages and
   numbers.
5. **Leave it behind.** After the point is made, continue with a literal diagram. Do not extend the
   metaphor across a whole page.
6. **State where it breaks**, if readers are likely to over-extend it
   ([flagged simplification](flagged-simplification.md)).

## Related devices that are safer

- **Well-known relative**: tie the new thing to a familiar thing *of the same kind* (a new chart type
  to a known one), as in the cheat-sheet slot of that name
  ([note](../../raw/static-visual-formats/wang-2020-cheat-sheets-for-data-visualization-techniques.md)).
- **Named distinction**: [Tim Urban](../entities/tim-urban-wait-but-why.md)'s "cook versus chef"
  gives a pattern two memorable names and one sentence each, then applies it to many cases
  ([note](../../raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md)).
- **Vivid real case**: [Randall Munroe](../entities/randall-munroe-xkcd.md) does not say what a
  rolling-ball problem is *like*; he poses the same physics as the Indiana Jones boulder
  ([note](../../raw/static-visual-formats/munroe-what-if-and-thing-explainer.md)). It is an
  instance, not an analogy, so nothing needs mapping.
- **Function names**: Thing Explainer's "sky boat pushers" describe what a part does in plain words.
- **Personification**: a constrained metaphor (component as agent); see
  [personification and staged scenes](personification-and-staged-scenes.md).

## Generating from text

- If the source text already uses a metaphor, keep it and draw only its one property.
- If it does not, try the safer devices first: instance, well-known relative, function name.
- Propose a new visual metaphor only when a single structural property (containment, narrowing,
  balance, layering, cycle, branching) summarises the point, and run rule 2 before using it.

## Related

- [ADEPT method](adept-method.md), which starts from analogy; this page is the brake on that step.
- [Explanatory versus decorative illustration](explanatory-versus-decorative-illustration.md).
- [Concrete before abstract](concrete-before-abstract.md).
