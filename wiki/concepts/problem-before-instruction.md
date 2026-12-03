---
title: Problem before instruction (productive failure, pause and ponder)
type: concept
tags: [visual-math-craft, learning-science, productive-failure, sequencing, sanderson]
sources: [raw/learning-science/he-fiorella-lemons-2025-instruction-first-or-problem-first.md, raw/visual-math-craft/kapur-2014-productive-failure.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2016-essence-of-linear-algebra-preview.md, raw/visual-math-craft/strogatz-2015-physics-today-qa.md]
updated: 2026-12-03
---
# Problem before instruction

Let the learner seriously attempt a well-chosen problem *before* being shown the method that
solves it. The attempt usually fails; the later instruction lands better because it answers a
question the learner now owns.

## The study Sanderson builds on
[Grant Sanderson](../entities/grant-sanderson-3blue1brown.md) describes Manu Kapur's "Productive
Failure in Learning Math" (Cognitive Science 38(5), 2014) as follows
(raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md): two groups get the same two hours on standard
deviation, one hour of instruction and one of problem solving, with only the order swapped. The
problem: given season scoring data for two basketball players, design as many measures as you can
to decide who is more consistent. Reported outcome: no real difference on procedural questions;
on conceptual understanding the problem-first group was "like two standard deviations higher",
on transfer "like one"; the problem-first students found the instruction harder work and had
produced a wider variety of measures.

**These figures are Sanderson's spoken recollection and were not checked against the paper
(unverified).** A fact-check on 2026-12-03 found a discrepancy: Kapur's own 2015 review
("Learning from productive failure", Learning: Research and Practice 1(1)) describes the
standard-deviation study as 133 ninth-grade students in Singapore, four 50-minute periods, with a
task about the yearly goals of three *soccer* players - not basketball, middle schoolers or two
hours. Sanderson may be conflating or recalling loosely; the 2014 Cognitive Science paper itself
was not opened. The basic design (problem solving first versus instruction first, on standard
deviation, with a consistency task) and the pattern (equal procedural fluency, better conceptual
understanding and transfer for problem-first) are consistent between the two accounts. He himself adds that education studies with small samples deserve a grain of salt.
A search excerpt of a 2021 meta-analysis reports a moderate average advantage for
problem-solving-first (Hedges' g 0.36, larger after bias correction; not confirmed on 2026-12-03, only the meta-analysis's existence and size, 53 studies, were) and a *reversed* trend for
second-to-fifth graders and for domain-general skills (raw/visual-math-craft/kapur-2014-productive-failure.md;
unverified).

## Newer controlled test: prior knowledge did not behave as predicted (2026-12-03)

He, Fiorella & Lemons (2025, Educational Psychology Review 37:18; read) ran the same biochemistry
lesson in two courses. With lower-knowledge introductory biology students (n = 367) problem-first
beat instruction-first on near transfer (means 6.34 vs 5.07, small effect, partial eta-squared
.019) although they had performed worse and generated fewer ideas while solving. With
higher-knowledge biochemistry students (n = 138) instruction-first won (10.72 vs 9.47). Neither
experiment found a far-transfer difference. This is the opposite of the simple cognitive-load
prediction by prior knowledge, and it also fails productive failure's claim of an advantage at both
levels; the authors say the picture is "not as straightforward as existing theories suggest", and
the groups differ in course as well as knowledge (confound). They cite Sinha & Kapur (2021) only
as support for problem-first helping conceptual understanding, and Ashman et al. (2020) for
instruction-first winning on high element-interactivity material
(raw/learning-science/he-fiorella-lemons-2025-instruction-first-or-problem-first.md). Sinha & Kapur's
own pooled figures remain unverified here.

## What makes the prompt work
Sanderson stresses that this cannot be done with any problem. Features of the basketball task
(our reading of his description - assumption):
- it can be attempted with knowledge the learner already has (add, subtract, compare);
- many different approaches are possible, none obviously right;
- the learner's attempts are imperfect versions of the canonical idea, so the instruction can be
  presented as the improvement on them;
- the question matters in its own terms ("who gets the award?").

## The medium problem
Video viewers mostly do not pause; Sanderson calls this technique hard in video and better suited
to classrooms and to writing. What explainers do instead:
- "Pause and ponder" requests - his standing advice since 2016, on the grounds that the thinking
  done on one's own time is where the learning happens
  (raw/visual-math-craft/sanderson-2016-essence-of-linear-algebra-preview.md).
- A textbook can put the right question before each section and tell the reader, sternly, to
  close the book for five minutes.
- Interactive pages can *require* the attempt before continuing - see
  [prediction before reveal](prediction-before-reveal.md) and the gating discussion in
  [explorable narrative structure](explorable-narrative-structure.md). This is the one place where
  the target formats of this wiki have a real advantage over video (assumption).

## Related but distinct
- [Rediscovery path](rediscovery-path.md): the author narrates failed attempts; the reader does
  not make them. Whether that carries the benefit is not established by anything read here.
- [Misconceptions first](misconceptions-first.md): confronts an existing wrong belief; this page
  is about generating a need where there is no belief yet.
- [Motivation, macro and micro](motivation-macro-and-micro.md): an opening question that nobody
  attempts is a hook, not a productive-failure task.

## When to use / when not
Use for a central concept worth several minutes of the reader's effort, with a reader who chose to
learn. Not for reference material, not for readers in a hurry, and with caution for young
children (per the meta-analysis excerpt). Always offer a way forward for the reader who is stuck
or unwilling (assumption).

## Generating it from text
From the source, pick the one concept the piece exists to teach. Construct a concrete decision
task that the concept resolves, with real-looking data small enough to inspect (two series of
about ten to twenty numbers in the basketball case - assumption). Render: task and data; an input
or a "think first" break; a reveal that shows two or three typical naive measures and where each
breaks; then the canonical method as the repair.

## Fits
Interactive HTML: strong (input, then compare). Slides in a live session: strong (pose, give
time, collect answers). Static page: weak but possible with a visual break and an explicit
instruction to stop.
