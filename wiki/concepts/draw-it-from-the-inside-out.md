---
title: Draw it from the inside out (deriving visuals from formulas; diagrams as discovery)
type: concept
tags: [visual-math-craft, visualisation, method, diagrams, sanderson]
sources: [raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2021-some1-announcement.md, raw/visual-math-craft/sanderson-2021-some1-results.md, raw/visual-math-craft/sanderson-2016-essence-of-linear-algebra-preview.md, raw/visual-math-craft/holmer-beauty-of-bezier-curves-secondary.md]
updated: 2026-12-02
---
# Draw it from the inside out

How [Grant Sanderson](../entities/grant-sanderson-3blue1brown.md) gets from a topic to its
visuals, and what he thinks visuals are for. Three parts: a rule, a procedure, and an observation
about where framings come from.

## The rule: every core idea gets a diagram
The premise of 3Blue1Brown is that each statement, "if it makes sense to", is accompanied by a
diagram or animation - explicitly not as production-value decoration. For others he softens this
to a checklist item: *are the core ideas given diagrams?* A pencil sketch qualifies; precision is
not the point (raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md). The rule also acts as a filter on
the text: a sentence such as "the function has a derivative everywhere" does not pass until what
that means in the picture has been shown (there: angles between grid lines are preserved).

Making the diagram a condition of "done" matters because the effort otherwise gets skipped. His
anecdote: [Michael Nielsen](../entities/michael-nielsen.md) drafted text freely and his co-author marked each place that needed a
figure and supplied it - separating the two roles removed the temptation to avoid sections that
would be laborious to illustrate. For a generation pipeline this suggests a separate
"needs-a-diagram" pass over the draft (assumption).

## The procedure: inside out
For a topic that was assigned rather than chosen, with no insight to start from (his case: the
Fourier transform, made on request):

1. Take the central formula.
2. Start at its **innermost** sub-expression. Ask: how would you draw this?
3. Move one level out: how would you draw how these parts relate?
4. Once there is a drawing: how would you interpret it?
5. Pick a parameter: how does the drawing change as it is tweaked?
6. Repeat outward until the whole formula is a picture that responds to its inputs.

The governing constraint is "a strong requirement of having an image in the head for what each
part means". His test question: what would you draw if you had to communicate the idea
"non-linguistically"? He calls the procedure "seemingly brain dead" and says it went further than
expected. It is expensive, so it is reserved for the few formulas the lesson turns on.

Worked instance from the same talk (zeta function): term 1/n^s -> a line segment of length
1/n^(real part) -> the imaginary part of s rotates each segment, further for larger n -> the
partial sums form a spiral -> move the input and watch the spiral's endpoint -> map a whole grid
of inputs to see the function as a transformation of the plane.

## The observation: the picture supplies the framing
The zeta video was not scripted and then illustrated. Playing with the grid transformation
produced an image that stops abruptly at a line, which "is just sort of screaming at you" that
the function wants continuing - and that became the way to introduce analytic continuation. He
had studied the function and did not predict the picture. Consequences he draws:
- visualising deepens the author's own understanding, not only the audience's;
- the same image "raises the ceiling": experts find new questions in it (where exactly is the
  edge, why does it look straight?).

So the order *script, then visuals* is not the only one, and for visual explanation often not
the best: prototype the representation first and let it suggest the narrative. The same order
appears in [Nicky Case](../entities/nicky-case.md)'s and Amit Patel's process notes (see
[explorable narrative structure](explorable-narrative-structure.md),
[one diagram per concept](one-diagram-per-concept.md)).

## What a visual is for
- **Judgement, not computation.** Geometric understanding lets you choose the tool, feel why it
  works and interpret the result; numeric understanding executes
  (raw/visual-math-craft/sanderson-2016-essence-of-linear-algebra-preview.md).
- **Concretisation.** A picture is one layer of abstraction down and can carry the example
  silently ([concrete before abstract](concrete-before-abstract.md)).
- **Not polish.** Judging contest entries he repeatedly separates clean, to-the-point visuals that
  serve the core intuition from smooth graphics, and says tools get used for "flashiness for
  flashiness's sake" (raw/visual-math-craft/sanderson-2021-some1-results.md, raw/visual-math-craft/sanderson-2021-some1-announcement.md).
- **Match the tool to the structure.** Programmatic graphics earn their cost when the picture
  depends on loops, conditions or parameters, so that the code is the mathematics; otherwise
  slideware or hand drawing does as well and may feel friendlier.

[Freya Holmer](../entities/freya-holmer.md)'s Bezier video is the exemplar he picked: everything
grows from one drawable primitive, linear interpolation
(raw/visual-math-craft/holmer-beauty-of-bezier-curves-secondary.md; video not viewed).

## Generating it from text
An LLM can run the inside-out procedure literally: parse the key formula or mechanism into a tree;
for each node, bottom-up, choose a visual encoding (length, angle, position, area, colour) that
composes with its children's; identify one or two parameters to expose; emit either an
interactive figure with those parameters as controls, or a small-multiples strip with three or
four parameter values for static output and slides. Non-mathematical topics need a substitute for
"the formula" - a causal chain or process description can be decomposed the same way
(assumption).

## Limits
- One practitioner's method, strongest for mathematics with geometric content. Sanderson notes it
  may be particular to programmatic animation.
- The procedure produces a faithful picture, not necessarily an illuminating one; the choice of
  encoding at each node is where the craft lies and the sources give no rule for it.

Related: [Linked representations](linked-representations.md),
[Reify hidden representations](reify-hidden-representations.md),
[Pedagogical clarity checklist](pedagogical-clarity-checklist.md).
