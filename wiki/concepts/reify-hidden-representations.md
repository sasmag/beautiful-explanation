---
title: Reify hidden representations
type: concept
tags: [representation, tools-for-thought, expertise, visualisation-choice]
sources: [raw/explorable-explanations/nielsen-thought-as-a-technology.md, raw/explorable-explanations/victor-magic-ink.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md]
updated: 2026-12-02
---
# Reify hidden representations

Two heuristics from [Michael Nielsen](../entities/michael-nielsen.md)'s "Thought as a Technology"
(2016) for choosing *what an explanation should show*. They address the step before any layout or
interaction decision: which representation of the subject is worth putting in front of the reader.

## Heuristic 1: show how experts actually picture it
Experts rarely think in the notation they teach. Nielsen's evidence is testimony:
- William Thurston on the gap between how mathematicians think and what they say; Andy Gleason's
  private image of a group's elements "breaking into a formation organized into circular groups" -
  something "'we' never would say ... to the students".
- Gerald Sussman: what a good engineer does with a circuit is "quite different" from the node
  equations students are told to write.
- Vitali Milman draws high-dimensional convex bodies as *spiky* shapes - geometrically false, but it
  encodes the fact that matters: almost all the volume is near the surface.

These representations stay private because static media handle them badly or because they do not
look like an "acceptable" argument. An explanation that surfaces them hands the novice the expert's
working picture directly.

**Minimal canonical examples.** Experts "possess a stock of concrete examples that they use to
reason in a way that generalizes" - a 2-D sketch standing for n dimensions - plus rough heuristics
for reasoning with them. These are the ideal seed for the concrete rung of the
[ladder of abstraction](ladder-of-abstraction.md).

## Heuristic 2: build the deep principle into the picture
"Any deep principle is an opportunity to create powerful interface ideas." For a theorem or law,
ask: what objects and operations does it suggest? What surprising relationship between them does it
assert? Can a representation make that relationship visible, ideally in a way specific to this
subject? Nielsen's example: conservation of energy written as an equation leaves position, velocity
and potential implicit; drawn as an energy surface over which a particle moves, the same law becomes
something one can see and manipulate.

Test of success: **mastering the representation coincides with mastering the subject.** Photoshop's
layers and stamps embody image-manipulation principles, so learning the tool teaches the craft;
a word processor embodies little about writing.

## Guard rails
- Not "visual is better": "there is no a priori reason a visual approach is superior. Rather, one
  must understand both the benefits and deficits of any specific approach." A new notation or a
  program can be the right representation.
- Representations are subject-specific. One- and two-dimensional motion look alike algebraically but
  call for entirely different pictures; no template transfers automatically.
- Harry Beck's Underground map is the model of a representation that is *less faithful and more
  useful*: it drops geography to show connectivity. Deliberate distortion in service of the key
  fact is legitimate (Milman's spikes).

## Relation to the rest of the strand
[Bret Victor](../entities/bret-victor.md) says "show the data" (via *Magic Ink* excerpts); Nielsen
asks which data in which form. Hohman et al. note that interactive articles often present one idea in
several linked representations (algebraic and geometric), each prompting a different way of thinking.

## For generation from text
Two questions to put to the source (or to background knowledge, flagged as such): *How do
practitioners sketch this when they explain it to each other?* and *What is the one principle that,
once seen, makes the rest follow - and what would make it visible?* A generator that only
illustrates the textbook notation skips this step. Evidence status: argument from expert testimony
and two prototypes; no empirical evaluation in the source.
