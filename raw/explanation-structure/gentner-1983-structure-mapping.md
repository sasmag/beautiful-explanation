---
title: "Structure-Mapping: A Theoretical Framework for Analogy"
author: Dedre Gentner
year: 1983
url: https://groups.psych.northwestern.edu/gentner/papers/Gentner83.2b.pdf
type: paper
accessed: 2026-12-02
fetched: search-snippets-only
---
## Summary
Cognitive Science 7, 155-170 (1983; pages confirmed in a search excerpt of the paper PDF). The url above is the Gentner-lab copy that appeared in search results; it was not fetched (the previous url, matt.colorado.edu, was not re-checked). The paper itself could not be fetched; this note rests on
search-result excerpts of the paper, of the Wikipedia article "Structure-mapping theory"
(https://en.wikipedia.org/wiki/Structure-mapping_theory), of a third-party summary
(http://www.jimdavies.org/summaries/gentner1983.html) and of Gentner & Forbus's 2025 retrospective on
the Structure-Mapping Engine. The theory: an analogy is a mapping of knowledge from a *base* domain
onto a *target* domain that carries over the base's system of relations and drops its object
attributes.

## Key points
- Base (the familiar domain) and target (the domain being explained). Knowledge is represented as
  objects, attributes of objects (one-place predicates: round, hot, yellow) and relations between
  objects (revolves-around, attracts, more-massive-than).
- Mapping rules: discard object attributes; try to preserve relations between objects.
- **Systematicity principle**: people prefer to map connected systems of relations governed by
  higher-order relations (cause, implies) over isolated predicates. A relation is carried over
  because it belongs to such a system.
- Worked example (Rutherford): "the atom is like the solar system". Mapped: revolves-around,
  attracts, more-massive-than - all part of the central-force system. Not mapped: the sun is hot and
  yellow; the temperature difference between sun and planet (an isolated relation, outside the
  causal system).
- Kinds of comparison, by what is shared (as tabulated in the Wikipedia article): literal similarity
  (many attributes and many relations: "that planetary system is like ours"); analogy (few
  attributes, many relations: atom / solar system); abstraction (base is an abstract relational
  structure with few attributes: "the atom is a central-force system"); anomaly (few of either:
  "coffee is like the solar system").
- "Mere appearance" matches (attributes shared, relations not) appear in Gentner's work (search excerpts
  from later Gentner papers describe them as matches driven by object attributes), but whether the
  1983 paper itself has this category was not confirmed (unverified).
- "Analogical shift conjecture" (per the third-party summary): learning in a domain moves from
  literal similarity, to analogy, to abstraction of general principles.
- Differences in attributes do not weaken an analogy; they are irrelevant to it.
- Later work in the same line (Clement & Gentner 1991): which facts get carried over as inferences
  depends on whether they are connected to the shared causal structure. Comparison also makes
  "alignable differences" - differences that occupy the same role in the two structures - stand out.
- The Structure-Mapping Engine (SME, 1986) is the computational implementation and was still in use
  in 2025 (Gentner & Forbus 2025).

## Short quotes (optional, each < 40 words)
None recorded: wording could not be checked against the paper.

## Why it matters for this wiki
Gives a checkable definition of a good explanatory analogy: it is a table of object correspondences
plus a system of shared relations, with a causal relation at the top. An LLM can be asked to produce
exactly that table, to list which base relations do *not* transfer, and to discard candidate
analogies that only share surface attributes.
