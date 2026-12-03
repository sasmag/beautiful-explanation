---
title: Examples and non-examples (rational sets)
type: concept
tags: [explanation-structure, examples, concept-teaching, definition, grid]
sources: [raw/explanation-structure/tennyson-park-1980-examples-nonexamples.md, raw/explanation-structure/schwartz-bransford-1998-time-for-telling.md]
updated: 2026-12-03
---
# Examples and non-examples

A concept is taught by its boundary as much as by its centre. The instructional-design literature on
concept teaching (Tennyson and colleagues, 1970s-80s) gives a constructive method for choosing the
example set, instead of "add an example or two"
([note](../../raw/explanation-structure/tennyson-park-1980-examples-nonexamples.md)). Read on
2026-12-03: a 1973 design memo (Tennyson & Boutwell) and the 1979 conference version of Park & Tennyson's
experiment; the 1980 review in Review of Educational Research and the 1980 journal article were not
available, so the review's own claims are still snippet-level, and the matched-pair effect itself rests on
1970s experiments that were cited, not read.

## Vocabulary

- **Critical attributes**: what every instance must have.
- **Variable attributes**: what may differ between instances.
- **Close-in non-example** (near miss): lacks exactly one critical attribute, otherwise looks like
  an instance.
- **Matched pair**: an example and a non-example sharing all their irrelevant attributes.
- **Divergent examples**: instances as different from each other as possible in variable
  attributes.
- **Rational set** (attributed to Markle & Tiemann in secondary excerpts; the Tennyson papers read use the term for a set with matched variable and different critical attributes): a set built from the attribute analysis - at minimum one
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
   reader to classify. One experiment on order was read: Park & Tennyson (1979 conference paper, the
   study published in J. Educational Psychology 72(3), 1980) taught four sibling psychology concepts
   (positive/negative reinforcement and punishment) by computer to 132 tenth and eleventh graders.
   Within each rational set, showing next an example of the concept the student had just confused it
   with ("response-sensitive" order) beat a random order: posttest 19.0 vs 16.6 of 24, F(1,126) =
   10.53; 83% vs 64% reached mastery; also fewer examples and less time. Limits: one experiment,
   multiple-choice classification, one topic, 1979 terminals.
7. Label every item with *which* attribute it has or lacks. An unlabelled non-example is a puzzle.

Example for "prime number": critical attributes - whole number greater than 1; exactly two
divisors. Near misses: 1 (fails the first clause), 9 (odd, looks prime, three divisors). Divergent
positives: 2 (the even one), 97. Variable attribute likely mistaken as critical: oddness. (Own
illustration.)

## Rendering

- **Grid**: rows = critical attributes, columns = "has it / lacks it", each cell a matched pair with
  the differing feature highlighted. Works as a static figure and as one slide.
- **Sort it yourself**: interactive version where the reader drags unlabelled items into "is / is
  not" and gets the attribute-level reason as feedback. This approximates response-sensitive ordering (one 1979 experiment supports the gain for sibling concepts, see step 6; no test of this interactive form exists) and is a [retrieval](retrieval-practice-and-desirable-difficulties.md) step.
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
