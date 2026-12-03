---
title: Self-explanatory diagram rules (title, key, typed boxes, labelled arrows, one level)
type: concept
tags: [static-visual-formats, diagram-design, box-and-arrow, checklist, c4, consistency]
sources: [raw/static-visual-formats/brown-c4-model.md, raw/static-visual-formats/richards-engelhardt-framework-secondary.md, raw/static-visual-formats/roam-back-of-the-napkin-secondary.md, raw/static-visual-formats/novak-canas-2008-theory-underlying-concept-maps.md, raw/static-visual-formats/lupi-data-humanism-secondary.md]
updated: 2026-12-03
---
# Self-explanatory diagram rules

Box-and-arrow diagrams are the default static form for systems, architectures and processes, and the
form that fails most quietly: every author knows what their own arrows mean. A reviewer of Roam's
book puts the problem sharply - free-form graphics "have no inherent grammar", so a failed graphic
"fails utterly" ([note](../../raw/static-visual-formats/roam-back-of-the-napkin-secondary.md)). The
rules below give an ad hoc diagram enough grammar to be read without its author. They are taken from
the [C4 model](../entities/c4-model.md)'s notation guidance and review checklist
([note](../../raw/static-visual-formats/brown-c4-model.md)), generalised beyond software (the
generalisation is this wiki's (assumption)).

## The test

> Can the diagram stand alone and be (mostly) understood without a narrative?

## The rules

**Diagram level**
1. A title that states the *type* of diagram and its *scope* ("System context diagram for X").
2. A key/legend for every visual variable in use: shape, colour, border style, line style, arrow
   head, size, icon.
3. Acronyms and abbreviations explained or avoided.
4. One level of abstraction per diagram. Mixed levels are on the C4 list of common faults.

**Boxes**
5. Every element has a name, a stated *type* (person, system, component, ...) and a one-line
   description of what it does.
6. No generic labels such as "business logic".

**Arrows**
7. Every line is one-directional.
8. Every line is labelled with the *intent* of the relationship, as specifically as possible; avoid
   bare "uses". The label must agree with the arrow's direction.
9. Decide and state what arrows mean in this diagram (dependency? data flow? sequence?).

**Sets of diagrams**
10. Same notation and same names across all diagrams.
11. A clear reading order and a clear transition between diagrams: each one zooms into a box of the
    previous one.
12. When one diagram gets crowded, split it into several, each with one focus.

## One visual means, one meaning

A study that applied the Richards-Engelhardt framework to published research diagrams found the
recurring defects that rule 2 is meant to catch
([note](../../raw/static-visual-formats/richards-engelhardt-framework-secondary.md)):

- a colour gradient or a size difference that *looks* like an encoding but means nothing;
- the same grouping expressed five ways at once (enclosure, colour, proximity, alignment, label);
- the same concept drawn differently in different places - nine graphical forms for "a vector"
  across papers;
- a symbol whose caption meaning does not match its use in the figure (found in one diagram, not a
  recurring pattern).

Operational form: list the relations the diagram shows (grouping, ordering, linking, scaling) and the
visual means used for each. Each means should carry exactly one relation, and anything that varies
visually without carrying a relation should be made uniform. This is the diagram counterpart of the
"would it change if the data changed?" test in [data-ink and chartjunk](data-ink-and-chartjunk.md)
and of [layering and separation](layering-and-separation.md).

## Actors and hand-offs: swimlanes

When a process has several responsible parties, a swimlane (cross-functional) flowchart puts each
party in its own band and the steps inside the band of whoever performs them. Wikipedia's article
(https://en.wikipedia.org/wiki/Swimlane, read in full) notes that the layout shows not only who does
what but where "delays, mistakes or cheating are most likely to occur" - at the crossings between
lanes. It traces the form to multi-column process charts of the 1940s and the name to Rummler and
Brache (1990). Horizontal lanes read left to right and suit wide screens. For an explainer the
grammar is: lane = actor, box = step, lane crossing = hand-off, and the hand-offs are usually the
point.

## Checklist for a generated diagram

Run after rendering; every "no" is a defect.

- Title names type and scope?
- Legend covers every shape, colour, line style in use? Nothing in the legend unused?
- Every box: name + type + what-it-does?
- Every arrow: one direction + verb-phrase label that reads correctly from tail to head?
- Any two boxes at visibly different levels of abstraction?
- Any visual difference (size, colour, border) that encodes nothing?
- Same term for the same thing everywhere, including the surrounding text?
- More than roughly a dozen boxes? Then split (the threshold is this wiki's (assumption); C4 only
  says to split complex diagrams).

## Tension

These rules optimise for a diagram that needs no explanation. [Giorgia Lupi](../entities/giorgia-lupi.md)'s
practice goes the other way: invent a notation per piece and ship a long legend with it
([note](../../raw/static-visual-formats/lupi-data-humanism-secondary.md)). Both agree on one thing:
the legend is not optional.

## Related

- [Concept map](concept-map.md): the labelled-link rule in its strictest form.
- [One diagram per concept](one-diagram-per-concept.md).
- [Signaling and contiguity](signaling-and-contiguity.md): labels on the thing, not in a distant key,
  where space allows.
- [Format selection by question](format-selection-by-question.md).
