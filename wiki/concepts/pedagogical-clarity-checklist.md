---
title: Pedagogical clarity checklist (a "done" test for explanations)
type: concept
tags: [visual-math-craft, quality-criteria, review, sanderson, checklist]
sources: [raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/sanderson-2021-some1-announcement.md, raw/visual-math-craft/sanderson-2023-some3-results.md]
updated: 2026-12-02
---
# Pedagogical clarity checklist

[Grant Sanderson](../entities/grant-sanderson-3blue1brown.md)'s proposal: give explanation quality
the same kind of binary completion test that rigour has, so that a piece is not called finished
merely because it is correct.

## The problem it answers
A mathematical text can be checked like code by a compiler: every term defined before use, every
claim justified. Passing that check feels like completion. Clarity is "messier" and has no point
at which it flips from not-done to done, so authors stop at correct. Sanderson's example is an
elegant textbook proof of the Poisson summation formula that never says what the formula means,
why one would expect it, or how one might have found the proof
(raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md). The same trap exists for any generator that can
verify facts more easily than it can verify understanding (assumption).

## The checks
Collected from the lecture and its Q&A; each is phrased so it can be answered yes or no per unit
of content.

| # | Check | Where it comes from | Wiki page |
|---|---|---|---|
| 0 | Is there a specific thing worth showing - usually a slightly different perspective? | Q&A, "the zeroth law" | [Audience-specific explanation](audience-specific-explanation.md) |
| 1 | Does the lesson start with a motivating question? | main talk | [Motivation, macro and micro](motivation-macro-and-micro.md), [Problem before instruction](problem-before-instruction.md) |
| 2 | Is every abstraction preceded by concrete examples? | main talk | [Concrete before abstract](concrete-before-abstract.md) |
| 3 | Does each definition have a motivating example before it, not after the theorem? | brainstorm list | same |
| 4 | Are the core ideas given diagrams? | main talk | [Draw it from the inside out](draw-it-from-the-inside-out.md) |
| 5 | Do the derivations feel rediscoverable? | brainstorm list | [Rediscovery path](rediscovery-path.md) |
| 6 | Does it feel personal - a person speaking, with some emotion? | brainstorm list | - |
| 7 | Is there a compelling reason to believe this audience cares? | Q&A | [Audience-specific explanation](audience-specific-explanation.md) |
| 8 | Are simplifications flagged where they occur; are "obviously" and "clearly" absent? | Q&A | [Flagged simplification](flagged-simplification.md) |

Sanderson says outright that no complete checklist for pedagogy exists; the value is in having
*some* list that makes "not done yet" a definite state.

## The contest rubric as a second checklist
For the [Summer of Math Exposition](../entities/summer-of-math-exposition.md) he judged on four
criteria, the first two weighted highest (raw/visual-math-craft/sanderson-2022-some2-results.md):

- **Motivation** - macro: is the reader hooked into the whole lesson? micro: does each new idea
  have a reason to be there?
- **Clarity** - determines how fast the reader's attention is used up. Marks: one or two concrete
  examples kept in front throughout; rules after examples; nothing decorative competing for
  attention (he names background music; for pages, read: ornament and gratuitous motion - assumption).
- **Novelty** - mostly of substance: would this be hard to find elsewhere, by topic or by
  perspective? Style is the lesser half.
- **Memorability** - a question fun enough, or an aha satisfying enough, to stay. He calls this
  subjective.

A fifth, from the SoME3 video: quality is relative to a target audience, so the rubric has to be
applied *for a named reader* (raw/visual-math-craft/sanderson-2023-some3-results.md).

## Known failure of intention
Sanderson reports that his own first drafts violate check 2 every time, in 2021 and again in 2023
(raw/visual-math-craft/sanderson-2021-some1-announcement.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md). The rule
is not self-enforcing even for its author; it needs a separate review pass.

## Using it for generated explanations
Run the checks as a second pass over a draft outline, per section: list every definition, formula
and general statement; for each, point to the example, question and picture that precede it; a
missing pointer is a defect to fix before rendering (assumption: this is our operationalisation,
not something the sources describe). Checks 6 and "memorability" resist mechanical testing and
need a human or a reader test - compare [Nicky Case](../entities/nicky-case.md)'s "do real tests".

## Limits and disagreement
- All of this is one practitioner's judgement plus contest experience; none of the checks was
  evaluated experimentally in the sources read.
- The [misconceptions-first](misconceptions-first.md) findings warn that "clarity" as *perceived*
  by the audience is a poor proxy for learning; Sanderson's clarity criterion is not about
  perceived ease, but a rubric applied by viewers (as in SoME peer review) may drift toward it
  (assumption).

Related: [Research debt and distillation](research-debt-and-distillation.md),
[Explorable narrative structure](explorable-narrative-structure.md).
