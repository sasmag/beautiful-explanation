---
title: Attempt before instruction
type: pattern
tags: [strategy, productive-failure, bansho, lesson, interactive, slides]
sources: [raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/kapur-2014-productive-failure.md, raw/other-traditions-and-critiques/bansho-takahashi-kamoda-slides.md, raw/other-traditions-and-critiques/bansho-oct-professionally-speaking-2010.md, raw/explanation-structure/schwartz-bransford-1998-time-for-telling.md, raw/learning-science/barbieri-2023-worked-examples.md]
updated: 2026-12-02
---
# Attempt before instruction

Merges "Attempt before method" and "Bansho board".

## Intent
Give a small, open design task that can be attempted with prior knowledge before teaching the canonical
method; then display the attempts (the reader's or typical ones) ordered from simple to rich and present
the method as the repair of those naive attempts.

## When to use / when not
- Use when the target is conceptual understanding or transfer of a method with a design choice inside it
  (a measure of spread, a sorting rule, a fair allocation).
- Use in lessons and interactive pages where the reader can actually attempt something; video and passive
  reading make it hard.
- Not for pure procedures for novices, where worked examples are better supported
  ([worked example, then faded twin](worked-example-then-faded-twin.md)); the two literatures disagree
  and may measure different outcomes.
- A search excerpt of a 2021 meta-analysis reports a reversed trend for young children (unverified).

## How it works
1. Choose a task that is attemptable with current knowledge, admits many approaches with none obviously
   right, and whose attempts are imperfect versions of the canonical idea ("who of two players is more
   consistent?").
2. Collect attempts: free input, choice among typical approaches, or (static) a set of typical attempts
   written out.
3. Lay them out bansho-style: problem band; attempts side by side, ordered from least to most rich, similar
   ones stacked; then one summary band.
4. Teach the method as the improvement on the attempts, naming which flaw each repair fixes.

## Exemplars
- Kapur's standard-deviation consistency task, as retold by Sanderson (details disputed; see Evidence)
  ([problem before instruction](../concepts/problem-before-instruction.md)).
- Japanese structured problem-solving lessons with a planned board: problem, students' ideas, arrangement,
  summary ([zukai and bansho](../concepts/zukai-and-bansho.md); Takahashi and Kamoda slides,
  https://www.criced.tsukuba.ac.jp/math/apec/apec2006/pdf/takahashi_ppt_1.pdf).

## Evidence
- Productive failure: Sanderson's recollection of Kapur's study (equal procedural, better conceptual and
  transfer for problem-first) is unverified and conflicts in details with Kapur's own 2015 review; the basic
  design and direction agree ([problem before instruction](../concepts/problem-before-instruction.md)).
- Schwartz and Bransford 1998: analyse cases, then lecture, beat summary-then-lecture and cases without
  lecture; the telling is still needed ([contrasting cases](../concepts/contrasting-cases.md)).
- Tension with worked-example research (g = 0.48 for mathematics) and cognitive load theory
  ([worked examples and fading](../concepts/worked-examples-and-fading.md),
  [cognitive load theory](../concepts/cognitive-load-theory.md)); recorded as unresolved in
  [strand: learning science](../syntheses/strand-learning-science.md).
- Bansho ordering rule is practitioner documentation without comparative data.

## Generating it from text
Find the method in the input and the design decision inside it. Write the task question in everyday terms,
3-5 plausible naive approaches (one per typical flaw), and for each the case where it misleads (computed).
Render: task card, attempt cards ordered by richness, method card linking each fix to an attempt.

## Fits
Interactive HTML: input box and attempt gallery. Static: bansho board on one page. Slides: one slide per
stage, ending on the composed board. Lessons: an in-class activity before the explanation slides.

## Related patterns
[Contrasting cases](contrasting-cases.md) · [Flaw-and-fix path](flaw-and-fix-path.md) ·
[Predict, then reveal](predict-then-reveal.md) · [Backward-designed lesson](backward-designed-lesson.md)
