---
title: Concrete before abstract (one layer down first)
type: concept
tags: [visual-math-craft, sequencing, abstraction, examples, sanderson, adept]
sources: [raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2021-some1-announcement.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/sanderson-2023-some3-results.md, raw/visual-math-craft/azad-adept-method.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/learning-science/fyfe-2014-concreteness-fading.md]
updated: 2026-12-02
---
# Concrete before abstract

Before stating a general idea, give the reader several instances from **one layer of abstraction
below it**, chosen so that they share the pattern the general idea names. The statement then
"articulates a pattern that already existed" in the reader's mind instead of arriving alone.

## The canonical example
[Grant Sanderson](../entities/grant-sanderson-3blue1brown.md)'s two lessons on the difference of
squares (raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md):

- **Class A.** Factor 35. Factor 143. Factor 3,599 - absurd by trial division. Notice: 35 = 36 - 1
  and its factors are 5 and 7; 143 = 144 - 1 with factors 11 and 13; so guess 59 x 61. Draw a 6 x 6
  grid, remove a corner square, rearrange into a 5 x 7 rectangle. Remove a y-by-y corner instead
  and the same move gives (x + y)(x - y). Only now the formula.
- **Class B.** "Today we study the difference of squares formula", statement, verification by
  expanding, one substitution, a worksheet.

Both reach the same formula and would probably score the same on an immediate worksheet test. The
difference he claims is what the formula rests on afterwards: in A it summarises a set of mental
arithmetic tricks and a picture; in B it is a single unsupported fact.

## Why experts get it backwards
The abstraction is the quickest thing to verify and the way the expert now thinks - "from the
abstraction down". So the natural first draft leads with it. Sanderson says this of every first
draft he writes and of the textbook authors he reads (raw/visual-math-craft/sanderson-2021-some1-announcement.md).
Image: building "from the top floor down".

## Procedure
1. **Name the layers** for the topic. His sample stack: quantities -> numerals -> algebra ->
   functions -> vector spaces -> ... (not universal; draw the stack that fits).
2. Locate the target idea on the stack and **step one layer down** (algebra -> numbers; numbers ->
   countable things; abstract vector spaces -> a specific playful space such as 3x3 magic squares,
   asking "what is its dimension, what is a basis?").
3. Give **several** instances, sequenced so the pattern becomes suspicious (35, 143, 3,599).
4. If a second layer down is available as a **picture**, show the same pattern there (the grid).
5. State the abstraction as the name for what was just seen, and say what it buys (speed, reach).
6. Do not keep dragging the concrete picture along afterwards; the point of abstraction is not
   having to.

## Variants and reinforcements in the sources
- Keep **one or two examples** in front for the whole piece and "play" with them, pushing to edge
  cases, before rules (raw/visual-math-craft/sanderson-2022-some2-results.md).
- Start from **the simplest non-trivial example** and work it completely
  (raw/visual-math-craft/sanderson-2023-some3-results.md).
- In a visual medium the picture on screen can silently *be* the example while the words make the
  general point (raw/visual-math-craft/sanderson-2022-some2-results.md) - an argument for never showing a generic
  schematic where a specific instance could be drawn.
- [ADEPT](adept-method.md) puts the technical definition last of five representations.
- [Nicky Case](../entities/nicky-case.md): "Show, then tell" - picture, example or analogy before
  the definition.
- [Ladder of abstraction](ladder-of-abstraction.md) ([Bret Victor](../entities/bret-victor.md)) is the interactive form: start
  with one concrete instance and climb by turning what varies into a view of all values.

## Evidence
Practitioner testimony in the sources above. Sanderson's own caveat: an immediate test may show no
difference; he expects it in long-term retention but cites no study for this specific claim. The
study he does cite ([Problem before instruction](problem-before-instruction.md)) concerns order of
problem solving and teaching, which is related but not the same manipulation.

**Added from the learning-science strand.** The research form of this rule is
[concreteness fading](concreteness-fading.md) (Fyfe, McNeil, Son & Goldstone 2014): begin
concrete, then *explicitly and gradually* fade to the abstract form; a systematic review, no
pooled effect size. It adds two things the practitioner rule lacks: an intermediate iconic stage,
and the warning that an unfaded concrete example can bind the idea to its surface features. The
rule reverses for readers who already command the abstraction
([expertise reversal effect](expertise-reversal-effect.md)).

## Generating it from text
Input text usually states the general claim first. For each general statement: (a) identify what
kind of object it quantifies over; (b) produce 2-4 specific instances, ideally numeric or
drawable, including one that looks hard until the pattern is seen; (c) reorder so the instances
come first and the original sentence becomes the conclusion; (d) check that the instances come
from one layer down, not from the same layer in different words.

## Fits
Slides: one instance per slide, pattern slide, then formula slide. Static page: small multiples of
the instances above the statement. Interactive: let the reader generate further instances.
