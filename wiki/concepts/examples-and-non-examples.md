---
title: Examples and non-examples (rational sets)
type: concept
tags: [explanation-structure, examples, concept-teaching, definition, grid]
sources: [raw/explanation-structure/tennyson-park-1980-examples-nonexamples.md, raw/explanation-structure/schwartz-bransford-1998-time-for-telling.md]
updated: 2026-12-02
---
# Examples and non-examples

A concept is taught by its boundary as much as by its centre. The instructional-design literature on
concept teaching (reviewed by Tennyson & Park 1980) gives a constructive method for choosing the
example set, instead of "add an example or two"
([note](../../raw/explanation-structure/tennyson-park-1980-examples-nonexamples.md); seen through
later papers only).

## Vocabulary

- **Critical attributes**: what every instance must have.
- **Variable attributes**: what may differ between instances.
- **Close-in non-example** (near miss): lacks exactly one critical attribute, otherwise looks like
  an instance.
- **Matched pair**: an example and a non-example sharing all their irrelevant attributes.
- **Divergent examples**: instances as different from each other as possible in variable
  attributes.
- **Rational set** (Markle & Tiemann): a set built from the attribute analysis - at minimum one
  close-in non-example per critical attribute, and examples spanning the variable attributes.

## Two errors the set prevents

| Error | Reader's concept is | Caused by | Prevented by |
|---|---|---|---|
| under-generalisation | too narrow | all examples share an incidental feature (every triangle shown is equilateral and upright) | divergent examples |
| over-generalisation | too wide | no boundary shown | close-in non-examples in matched pairs |

A single prototypical example invites both.

## Recipe

1. Write the definition as a list of critical attributes (2-4 is typical).
2. List the variable attributes readers are likely to mistake for critical.
3. Pick a clear prototype.
4. For each critical attribute, make a near miss: copy the prototype and remove only that attribute.
   Pair it with the prototype or another matched positive.
5. Add two or three positives that differ strongly from the prototype in the variable attributes.
6. Order: prototype -> matched pairs -> divergent positives -> (optional) unlabelled items for the
   reader to classify. Order affects what is noticed; Park & Tennyson (1980) studied adaptive selection of the number and
   order of examples, and a later paper (1986) tested response-sensitive sequencing - that choosing the next item from the learner's last error beats a fixed order is unverified here.
7. Label every item with *which* attribute it has or lacks. An unlabelled non-example is a puzzle.

Example for "prime number": critical attributes - whole number greater than 1; exactly two
divisors. Near misses: 1 (fails the first clause), 9 (odd, looks prime, three divisors). Divergent
positives: 2 (the even one), 97. Variable attribute likely mistaken as critical: oddness. (Own
illustration.)

## Rendering

- **Grid**: rows = critical attributes, columns = "has it / lacks it", each cell a matched pair with
  the differing feature highlighted. Works as a static figure and as one slide.
- **Sort it yourself**: interactive version where the reader drags unlabelled items into "is / is
  not" and gets the attribute-level reason as feedback. This approximates response-sensitive ordering (unverified as an evidence-backed gain) and is a [retrieval](retrieval-practice-and-desirable-difficulties.md) step.
- Draw pairs identically apart from the critical feature ([small multiples](small-multiples.md),
  [contrasting cases](contrasting-cases.md)).

## Fit

Best for *conceptual* content - definitions, categories, "what counts as X"
([explanation types](explanation-types-and-strategy-selection.md)). For mechanisms the analogue is
the counterfactual ("remove this part and what happens?"); for procedures, the worked example and
the common wrong step ([worked examples and fading](worked-examples-and-fading.md)).

## Generating it from text

The input usually contains a definition and at most one example. The LLM must *construct* the rest:
attribute list, near misses, divergent positives. Risk: generated non-examples that are wrong or
that violate several attributes at once; verify each item against the attribute list mechanically
(one row per item, one column per attribute).
