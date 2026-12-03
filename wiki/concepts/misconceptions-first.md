---
title: Misconceptions first (state and refute the wrong idea)
type: concept
tags: [visual-math-craft, learning-science, misconceptions, evaluation, veritasium]
sources: [raw/visual-math-craft/muller-2008-misconceptions-in-multimedia.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/strogatz-2015-physics-today-qa.md, raw/learning-science/refutation-text-meta-analyses-and-conceptual-change.md]
updated: 2026-12-03
---
# Misconceptions first

Where the audience is likely to hold a wrong model of the topic, a clear statement of the right
model is not enough: voice the wrong model, show where it fails, then give the right one. The
research behind this is [Derek Muller](../entities/derek-muller-veritasium.md)'s doctoral work on
physics video (University of Sydney, 2008).

**Sourcing.** Fact-check 2026-12-03: the JCAL abstract (via a PER blog) and Muller's own summary of
his 2011 video were read; the papers' full texts and the video were not opened
(raw/visual-math-craft/muller-2008-misconceptions-in-multimedia.md). The 2011 video's numbers remain
unverified. Read the papers before relying on further details.

## What the studies reportedly did
In the study published as "Saying the wrong thing: improving learning with multimedia by
including misconceptions" (Journal of Computer Assisted Learning 24(2), 144-155, 2008), 364
first-year physics students (corrected from an earlier "678") were randomly assigned to one of four
online treatments on Newton's First and Second Laws:

| Treatment | Content |
|---|---|
| Exposition | concise, correct explanation |
| Extended exposition | the same plus additional correct material |
| Refutation | common misconceptions stated, then refuted |
| Dialogue | two people talk; one voices the misconceptions, they work through them |

## What was reportedly found
- The misconception treatments (refutation, dialogue) produced the largest learning gains; per the
  abstract, effect sizes of 0.79 (refutation) and 0.83 (dialogue) relative to the plain exposition,
  measured with mechanics concept-inventory questions. Low-prior-knowledge students gained most;
  high-prior-knowledge students were not disadvantaged.
- After the concise exposition, students' answers barely moved - write-ups of Muller's 2011 video
  on the topic give about 6 of 26 before and 6.3 of 26 after (unverified) - while their
  confidence rose. They had heard their own prior belief in the correct explanation.
- Students rated the expository video as clear and the misconception video as confusing, and the
  misconception viewers reported more mental effort - yet learned more. The mental-effort result is
  attributed to a companion paper, "Raising cognitive load with linear multimedia to promote
  conceptual change" (Science Education, 2008).
- Mechanism proposed: naming the misconception activates the learner's prior knowledge so the new
  material is processed against it instead of being assimilated to it.

## Consequences for making explanations
1. **Find the wrong model before writing.** For each key claim ask what a reasonable newcomer
   believes instead. Sources: concept inventories, teacher forums, FAQ lists, or eliciting answers
   from the reader.
2. **Give the wrong model a fair voice** - as a quoted answer, a character, or the reader's own
   prediction - not as a strawman.
3. **Make it fail visibly**: a case, measurement or picture in which the wrong model predicts the
   wrong thing.
4. **Then the correct model**, tied explicitly to the point of failure.
5. **Do not evaluate by "was this clear?"** Perceived clarity can rise while understanding stays
   flat. Test with questions that separate the two models.

Visual forms (assumption, our derivation): two panels "what most people draw" vs "what happens",
with the discrepancy marked; a prediction input followed by the measured result
([prediction before reveal](prediction-before-reveal.md)); a dialogue rendered as alternating
speech blocks next to one evolving diagram.

## Agreement elsewhere in this strand
- Sanderson's first hook example is exactly this shape: the falling pitch of an approaching plane
  is commonly put down to the Doppler effect, which cannot be right
  ([Motivation, macro and micro](motivation-macro-and-micro.md)).
- Strogatz: students' misunderstandings must surface before they can move on, and students hide
  them (raw/visual-math-craft/strogatz-2015-physics-today-qa.md; excerpt only).

## Agreement in the learning-science strand
Two meta-analyses of *refutation texts* (state the misconception, say it is wrong, explain the
correct idea) support the rule independently of Muller: g = 0.41 over 44 comparisons (Schroeder &
Kucera 2022), and a pre-registered analysis of 76 studies with a consistent advantage and no
significant moderators (Danielson et al. 2024). Chi (2008) adds that misconceptions differ in
kind - false beliefs, flawed mental models, category mistakes - and only the first yields to
simple refutation. See
[refutation text and conceptual change](refutation-text-and-conceptual-change.md).

## Tensions
- **Versus low-friction clarity.** Much design advice in this wiki aims to reduce effort
  ([interaction as a cost](interaction-as-a-cost.md), Sanderson's clarity criterion). Muller's
  result says some effort and confusion is the point. A reconciliation: remove effort that is
  incidental to the idea (decoding notation, hunting for the referent) and keep the effort of
  confronting one's own model (assumption; this is the germane/extraneous distinction of
  cognitive load theory, which the excerpts mention but which we have not read here).
- **Scope.** The studies concern introductory physics, where robust everyday misconceptions exist
  (force and motion). For topics on which the reader has no prior model - most of abstract
  mathematics - there may be nothing to refute, and inventing a strawman wastes attention
  (assumption).
- **Risk of teaching the error.** Whether stating a misconception can strengthen it for some
  readers is not addressed in what we read (open question).

## Generating it from text
The source text rarely contains the misconception. The generator has to supply it: produce
candidate wrong beliefs for the target audience, keep only those that are documented or that the
author confirms, and build the refuting case. Mark generated misconceptions as hypotheses when
they are not sourced.

Related: [Problem before instruction](problem-before-instruction.md).
Documented misconceptions (and where the evidence is only a hypothesis) for four topics: [heat and heat pumps](heat-and-heat-pump-misconceptions.md),
[the Bundesrat](bundesrat-and-second-chamber-misconceptions.md), [opportunity cost](opportunity-cost-misconceptions.md),
[Kanban, WIP limits and Little's law](kanban-and-flow-misconceptions.md) (with [stock-flow failure](stock-flow-failure.md)).
How to write items against such misconceptions: [two-tier and multi-tier items](two-tier-and-multi-tier-items.md).
