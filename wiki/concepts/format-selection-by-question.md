---
title: Format selection by question (what kind of picture does this content want?)
type: concept
tags: [static-visual-formats, taxonomy, format-choice, diagrams, roam, lengler-eppler]
sources: [raw/static-visual-formats/roam-back-of-the-napkin-secondary.md, raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md, raw/static-visual-formats/richards-engelhardt-framework-secondary.md, raw/static-visual-formats/systems-thinker-causal-loop-diagrams.md, raw/static-visual-formats/novak-canas-2008-theory-underlying-concept-maps.md]
updated: 2026-12-02
---
# Format selection by question

Chart choosers ([chart choice by relationship](chart-choice-by-relationship.md),
[visual form decision rules](visual-form-decision-rules.md)) cover quantitative data. Most
explanations are not about quantities. This page collects the schemes found for choosing a
*non-chart* format, and reduces them to features that can be read off a text.

## Scheme 1: Roam's six questions

Dan Roam's "The Back of the Napkin" pairs six questions with six kinds of picture (as reported in a
review; the book was not read -
[note](../../raw/static-visual-formats/roam-back-of-the-napkin-secondary.md)):

| The passage answers | Draw a | Typical static form |
|---|---|---|
| Who / what | portrait | labelled drawing, cast of characters, anatomy/cutaway |
| How much | chart | bar, unit chart ([Isotype](../entities/isotype.md)) |
| Where | map | spatial layout, architecture or context diagram, Venn/overlap |
| When | timeline | sequence of states, Gantt, step strip |
| How | flowchart | process flow, swimlanes, causal chain |
| Why | multiple-variable plot | two or more factors against each other, quadrant |

The third column is this wiki's extension (assumption), not Roam's.

The same content can then be tuned with five switches, the **SQVID**: Simple or elaborate; Quality
or quantity; Vision or execution; Individual or comparison; Delta (change) or as-is. Each switch is a
decision an author usually makes without noticing. Asking them explicitly yields variants of one
picture: "the system as it is" versus "what changes", "one case" versus "side by side".

Status of the underlying claim: Roam holds that these pictures follow from how vision works and need
no training. The reviewer who reports this doubts the universality and suspects cultural
conditioning. No evidence either way was found in this strand.

## Scheme 2: Lengler and Eppler's five dimensions

The "Periodic Table of Visualization Methods" sorts 100 methods by five properties
([note](../../raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md)).
Stripped of the periodic-table costume, the properties are a useful tag set:

- **Content area**: data, information, concept, metaphor, strategy, compound.
- **Structure or process**: is the content a set of relations that hold at once (hierarchy, network),
  or something that unfolds in time (steps, cycle)?
- **Overview, detail, or both**.
- **Convergent or divergent**: does the picture narrow down to an answer or open up options?
- **Complexity**: how many rules must the reader know to read it?

Their practical advice is to *combine* complementary methods instead of hunting for the single right
one: divergent then convergent (mind map, then plan), overview then detail, structure plus process,
and a data graphic ("how much") next to a visual metaphor ("how and why").

Caveat stated by the authors themselves: the periodic arrangement is "a functional, metaphoric
homage"; rows were filled so that no cell stays empty. The layout is memorable but encodes less than
it appears to. That makes the table a small case study for
[explanatory versus decorative illustration](explanatory-versus-decorative-illustration.md).

## Scheme 3: relations, then visual means (Richards and Engelhardt)

A third approach does not pick a named diagram type at all. It asks which *relations* the content
has - grouping, ordering, linking, scaling - and assigns each relation one visual means (grouping by
colour or by enclosure; ordering by position; linking by arrow)
([note](../../raw/static-visual-formats/richards-engelhardt-framework-secondary.md); primary source
not read). Named diagram types are then just frequent combinations. This is the most general scheme
and the one that best supports checking a finished diagram; see
[self-explanatory diagram rules](self-explanatory-diagram-rules.md).

## A text-to-format router (derived, assumption)

Reading the three schemes together, these are the features to extract from a passage before choosing
a static format:

1. **Dominant question** (who/what, how much, where, when, how, why).
2. **Relation types present**: part-of, kind-of, precedes, causes/influences, exchanges-with,
   compared-with.
3. **Time**: static structure, one-way sequence, or cycle/feedback.
4. **Actors**: are there distinguishable agents or roles? If yes, swimlanes or a
   [cast and scene](personification-and-staged-scenes.md) become available.
5. **Level**: one level of abstraction, or nested levels that need separate pictures
   (see the [C4 model](../entities/c4-model.md)).

| Feature pattern | Format |
|---|---|
| nouns linked by many different verbs, no time | [concept map](concept-map.md) |
| quantities that push each other up and down, loops | [causal loop diagram](causal-loop-diagram.md) |
| ordered steps, one actor | numbered step strip / flowchart |
| ordered steps, several actors with hand-offs | swimlane diagram |
| containment at several zoom levels | context diagram, then one diagram per level |
| one thing with named parts | labelled anatomy / cutaway |
| few items of one kind, each with a short note | curated list ([one-page formats](one-page-explainer-formats.md)) |
| counts to compare, lay audience | unit chart ([Isotype](../entities/isotype.md)) |
| a situation with agents and a surprising outcome | comic strip ([comics grammar](comics-grammar-closure-and-transitions.md)) |

## Disagreement to keep in view

[Giorgia Lupi](../entities/giorgia-lupi.md)'s Data Humanism argues for moving "beyond standards":
design a bespoke visual vocabulary for the subject and teach it with a legend. Routers like the one
above produce legible defaults fast; they will not produce a Dear Data postcard. Both positions are
recorded; neither source tests comprehension.

## Related

- [Chart choice by relationship](chart-choice-by-relationship.md) for the "how much" row.
- [Visual information-seeking mantra](visual-information-seeking-mantra.md) for overview versus detail.
- [Finding before form](finding-before-form.md): the router runs only after the message is known.

## Addendum: non-quantitative professional content

Which diagram for procedures, roles, arguments, history and norms (swimlane, blueprint, journey map,
argument map, Wardley map, chronograph) is tabulated in the
[strand overview](../syntheses/strand-non-stem-and-professional-explanation.md) and
[process and procedure diagrams](process-and-procedure-diagrams.md). Measured support: Passera's
diagram guide (roles -> swimlane, consequences -> flowchart, endings -> timeline).
