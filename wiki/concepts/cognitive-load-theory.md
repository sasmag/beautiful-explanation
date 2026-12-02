---
title: Cognitive load theory (working memory as the budget of an explanation)
type: concept
tags: [learning-science, cognitive-load, sweller, working-memory, element-interactivity]
sources: [raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/kalyuga-expertise-reversal-effect.md, raw/learning-science/barbieri-2023-worked-examples.md, raw/learning-science/principle-specific-meta-analyses.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md]
updated: 2026-12-02
---
# Cognitive load theory (CLT)

[John Sweller](../entities/john-sweller.md)'s theory, developed from the late 1980s: learning is
hampered when a task demands more working memory than the learner has, so instruction should be
built around that limit. Where [Mayer's theory](cognitive-theory-of-multimedia-learning.md) is
about words and pictures, CLT is about *how much must be held in mind at once*.

Sourcing: abstract-level only (raw/learning-science/sweller-2019-cognitive-load-theory.md).

## The moving parts

- **Working memory** is small and short-lived for *new* information; **long-term memory** is
  effectively unlimited, and what is stored there as a schema enters working memory as a single
  chunk. Expertise is therefore the main variable: the same diagram is twelve things to a novice
  and one thing to an expert.
- **Intrinsic load** - set by *element interactivity*: the number of elements that must be
  processed simultaneously because they only make sense in relation to one another. A vocabulary
  list is low (each item stands alone); a feedback loop is high (no part is intelligible without
  the others).
- **Extraneous load** - caused by presentation: searching for the referent of a label, mentally
  merging a text with a distant figure, reading the same thing twice.
- **Germane load** - effort that actually builds schemas. The theory's own 2011 revision folds
  this into intrinsic load, leaving two sources.
- The loads add up. Extraneous load is harmless when intrinsic load is low and decisive when it
  is high - which is why sloppy design "works fine" for easy topics and fails on hard ones.

## Effects with a direct design reading

| Effect | Finding | What to do |
|---|---|---|
| Worked example | Novices learn more from studying solved steps than from solving | [Worked examples and fading](worked-examples-and-fading.md) |
| Split attention | Mentally integrating separated text and picture costs capacity; g = 0.63 for integrating them | [Signaling and contiguity](signaling-and-contiguity.md) |
| Redundancy | Material that repeats what the learner can already get elsewhere must still be processed | Do not caption the obvious; do not restate a self-explanatory figure |
| Expertise reversal | Support that helps novices becomes redundancy for experts | [Expertise reversal effect](expertise-reversal-effect.md) |
| Isolated elements / pre-training | Teach interacting elements one by one first, then together | [Segmenting and pre-training](segmenting-and-pre-training.md) |
| Transient information | Information that disappears (speech, animation) must be held in memory | Keep earlier steps visible; see [animation versus static graphics](animation-versus-static-graphics.md) |

The effect names and one-line findings other than split attention (which has the cited
meta-analysis) and worked examples are the theory's standard catalogue, not re-checked against
the 2019 review (unverified).

## Strength of evidence and criticism

- The individual effects are among the most replicated in instructional research; several have
  their own meta-analyses (worked examples g = 0.48 in mathematics; spatial split attention
  g = 0.63; expertise reversal confirmed over 60 studies).
- The *theory* is harder to test than its effects: load is usually inferred from the outcome or
  from self-rated effort, and the three-way split was revised by its authors. Treat the load
  types as a design vocabulary, not as measured quantities (assumption: our reading).
- **Conflict with desirable difficulties.** CLT says remove effort; the
  [desirable-difficulties](retrieval-practice-and-desirable-difficulties.md) literature says some
  effort is the learning. The usual reconciliation: cut effort spent *decoding the presentation*,
  keep or add effort spent *retrieving and generating the content*, and add it only once the
  learner can hold the basic model (assumption - the sources in this wiki do not state this
  jointly). Related evidence in this wiki:
  [problem before instruction](problem-before-instruction.md).

## Design implication for an explanation generator

A concrete procedure derived from the theory (ours - assumption):

1. **List the elements** a step introduces (terms, quantities, parts, relations).
2. **Count how many must be held together** to follow the step. If more than about three or four
   are new to the stated audience, split the step or pre-teach some elements.
3. **Collapse known elements** into a single named chunk and say so ("the loop from before").
4. **Remove decoding work**: labels on the object, one consistent colour per entity across all
   figures, no forward references.
5. **Keep state visible**: in a stepped figure, grey out rather than remove what came before.
6. Spend the freed capacity on one generative prompt per section
   ([self-explanation](self-explanation.md)).

The "three or four" figure is a commonly cited working-memory estimate, not taken from a source in
this session (unverified).
