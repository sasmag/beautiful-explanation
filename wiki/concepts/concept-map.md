---
title: Concept map (Novak) - propositions as a diagram
type: concept
tags: [static-visual-formats, diagram, concept-map, novak, structure, grammar]
sources: [raw/static-visual-formats/novak-canas-2008-theory-underlying-concept-maps.md, raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md]
updated: 2026-12-02
---
# Concept map

A concept map is a node-link diagram in which every link is labelled, so that node - label - node
reads as a sentence. The format comes from Joseph Novak's research group; the reference description
is Novak and Cañas's technical report
([note](../../raw/static-visual-formats/novak-canas-2008-theory-underlying-concept-maps.md)).

## What it explains well

The *structure* of a body of knowledge: which ideas there are and how each relates to the others. It
answers "how do these things hang together?" It is weak for sequence and for quantity. Lengler and
Eppler file it under concept visualization, structure-type
([note](../../raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md)).

## Grammar

- **Concept**: a labelled regularity in objects or events. One or a few words, in a box or oval.
- **Linking phrase**: words on the line that state the relationship ("is made of", "requires",
  "leads to").
- **Proposition**: concept + linking phrase + concept. It must read as a meaningful, checkable
  statement.
- **Hierarchy**: most general concepts at the top, specific ones below. Read top-down.
- **Cross-link**: a link between concepts in different branches. Novak and Cañas treat cross-links
  as where insight shows.
- **Focus question**: the question the map answers. It fixes the context and therefore what counts as
  general or specific.

A concept map differs from a mind map in exactly these points: labelled links, several possible hubs,
and cross-links, where a mind map is an unlabelled tree around one centre
(https://en.wikipedia.org/wiki/Concept_map, read in part).

## How to build one (the report's procedure)

1. Write the focus question.
2. List 15 to 25 key concepts and rank them from general to specific. This list is the "parking lot".
3. Build a first map with movable nodes.
4. Search for cross-links; add only the informative ones, since everything is related somehow.
5. Revise. The report says good maps usually take three or more revisions.

For hard topics the report suggests an **expert skeleton map**: an expert fixes a handful of key
concepts and their links, and the learner extends it. This matches
[pre-training](segmenting-and-pre-training.md) of key terms before detail.

## Failure modes

- **Unlabelled or vague links** ("relates to", "has"). The report's diagnosis: if you cannot find
  the linking words you do not yet understand the relationship. The label is the content.
- **Sentences in boxes**: a node that contains a whole clause hides a sub-map.
- **String map**: one long chain. It is a sentence written vertically, with no structure shown.
- **No focus question**: the map covers the domain and answers nothing.
- **Too many concepts**: beyond the 15-25 budget the map becomes a wall. Split by sub-question.
- A reader-side limit (assumption): a finished map shows everything at once and gives no entry point;
  it benefits from [progressive construction](progressive-construction.md) or a marked reading path.

## Generating one from text

The format is the closest thing in this strand to a parse of prose:

1. Derive the focus question from the text's title or stated purpose.
2. Extract candidate concepts (recurring noun phrases); keep at most about 20, ranked by generality.
3. Extract propositions as (concept, verb phrase, concept) triples. Keep the verb phrase specific.
4. Lay out by generality rank; mark links that cross branches.
5. Verify: read every triple aloud as a sentence. Each must be true according to the source text.
   Any link whose label is generic is a flag that the source did not state the relation - go back to
   the text or drop the link.

Step 5 is a faithfulness check that few other visual formats allow.

## Related

- [Causal loop diagram](causal-loop-diagram.md): same node-link skeleton, but nodes are variables and
  links carry a sign.
- [Self-explanatory diagram rules](self-explanatory-diagram-rules.md): the C4 rule "label every
  arrow with its intent" is the same demand.
- [Format selection by question](format-selection-by-question.md).
