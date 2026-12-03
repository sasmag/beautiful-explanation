---
title: Structure-mapping and explanatory analogy
type: concept
tags: [explanation-structure, analogy, structure-mapping, gentner, side-by-side]
sources: [raw/explanation-structure/gentner-1983-structure-mapping.md, raw/explanation-structure/glynn-twa-and-richland-2007-analogy-supports.md, raw/explanation-structure/schwartz-bransford-1998-time-for-telling.md]
updated: 2026-12-03
---
# Structure-mapping and explanatory analogy

[Dedre Gentner](../entities/dedre-gentner.md)'s structure-mapping theory says what an analogy *is*,
precisely enough to build and test one. An analogy maps a familiar **base** domain onto the
**target** being explained; what is carried over is the base's **system of relations**, not the
properties of its objects ([note](../../raw/explanation-structure/gentner-1983-structure-mapping.md)).
The 1983 paper was read in full on 2026-12-03 (scan, read page by page); Glynn and Richland et al. are still excerpt level.
The paper is a theory paper with informal observations, not a test of whether analogies built this way teach better.

## The theory in four statements

1. Describe each domain as objects, **attributes** of single objects (hot, round, yellow) and
   **relations** between objects (attracts, revolves around, is more massive than).
2. In an analogy, attributes are dropped and relations are kept. "The atom is like the solar system"
   does not claim the nucleus is hot or yellow.
3. **Systematicity**: relations are carried over when they belong to a connected system held
   together by a higher-order relation, typically *cause*. The sun's greater mass and its attraction
   of the planet *cause* the planet to revolve; that whole system maps. The temperature difference
   between sun and planet is a true relation too, but it hangs loose, so nobody maps it.
4. Differences in attributes cost nothing. An analogy is not weakened because the two domains look
   unlike each other.

## Four kinds of comparison

| Kind | Attributes shared | Relations shared | Example | Use in explanation |
|---|---|---|---|---|
| Literal similarity | many | many | "that planetary system is like ours" | an *instance* or well-known relative; nothing to map |
| Analogy | few | many | "the atom is like the solar system" | bring a known causal system to a new domain |
| Abstraction | (base has few) | many | "the atom is a central-force system" | the principle itself; where the explanation should end |
| Anomaly | few | few | "coffee is like the solar system" | none |

Gentner's paper also names a fifth case, **mere appearance** - attributes shared, relations not ("a
sunflower looks like the sun"; "the symbol for infinity is a sidewise 8"). Such matches can be
appealing and locally useful but their explanatory power is "sharply limited" (confirmed in the 1983
text, Table 1 and p. 161). It is the dangerous one for visual explanation, because a picture that
*looks* like the target invites the reader to transfer behaviour that is not there. The paper also says
the contrast between analogy and literal similarity is "a continuum, not a dichotomy".

The "analogical shift" conjecture (an informal observation in the paper, not a tested result; water
flowing through a pipe: hose, then train, then colliding balls, then Bernoulli) orders these as a learning
path: similar instance -> analogy -> abstraction. That is the same direction as [concrete before abstract](concrete-before-abstract.md)
and [concreteness fading](concreteness-fading.md).

## Building an analogy that passes the test

1. Write the target's relational system first: objects, relations, and the causal relation that
   ties them together. If this cannot be written, the problem is not the analogy
   (see [illusion of explanatory depth](illusion-of-explanatory-depth.md)).
2. Find a base the *reader* knows well in which the same system holds. Familiarity is a property of
   the audience ([audience-specific explanation](audience-specific-explanation.md)).
3. Write the **correspondence table**: base object -> target object, one row each; then the list of
   shared relations in the same words for both domains.
4. Write the **non-transfer list**: salient base relations and attributes that do *not* hold in the
   target. Electrons do not have orbits like planets; say so.
5. Reject the candidate if what is shared is mostly attributes (mere appearance), or if fewer than
   two connected relations transfer.
6. Finish with the abstraction: state the shared system without either domain.

Steps 3, 4 and 6 are the middle of Glynn's Teaching-With-Analogies sequence: introduce target, recall
analog, identify features, **map similarities, say where it breaks down**, draw conclusions. A
textbook survey associated with the model reported that only about 6% of analogies said where they
stop working (unverified; not found in a later re-check, though other textbook analyses also report that limits are rarely stated)
([note](../../raw/explanation-structure/glynn-twa-and-richland-2007-analogy-supports.md)).

## Showing it

Richland, Zur and Holyoak coded mathematics lessons from the TIMSS 1999 video study. Teachers in the
US, Hong Kong and Japan used analogies about equally often; what differed was the support. Less
often in the US: the source kept visible while the target was discussed, spatial layouts that line up
corresponding parts, imagery, and gestures linking the two
([note](../../raw/explanation-structure/glynn-twa-and-richland-2007-analogy-supports.md)).

For a page or slide this gives a layout (assumption, derived from those supports):

- base and target **side by side, both visible at once**, never on consecutive screens;
- corresponding parts in corresponding positions, **same colour for the same role**;
- the shared relations drawn as the same arrows with the same verbs in both panels;
- a visually separate "where this breaks" note;
- in interactive form: hovering a part highlights its counterpart
  ([linked representations](linked-representations.md)).

## Analogy and comparison are the same mechanism

Comparing two cases aligns their structures and makes "alignable differences" - different values in
the same role - stand out (the alignable-difference claim is from later work, not the 1983 paper, and was not rechecked). That is why [contrasting cases](contrasting-cases.md) and
[examples and non-examples](examples-and-non-examples.md) work, and why the case-comparison
literature reports sizeable effects (about d = 0.5 in Alfieri et al. 2013, 57 experiments, abstract-level only;
[note](../../raw/explanation-structure/schwartz-bransford-1998-time-for-telling.md)).

## Tension with other pages

[Limited analogy and visual metaphor](limited-analogy-and-visual-metaphor.md) advises keeping an
analogy to a single idea and leaving it quickly; structure-mapping values *rich* systems of shared
relations. The two agree on the test - same mechanism, not same look - and differ on dose. A
workable reading (assumption): the more connected relations genuinely transfer, the longer an
analogy may run; a comparison that shares one relation gets one sentence.
[ADEPT](adept-method.md) puts analogy first; this page supplies its quality check.

## Generating it from text

Extract the target's objects and relations; propose three candidate bases; for each, emit the
correspondence table and non-transfer list; score by number of connected relations shared and by
audience familiarity; render the winner side by side.
