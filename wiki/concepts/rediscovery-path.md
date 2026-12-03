---
title: Rediscovery path (invented-it-yourself framing, discovery fiction)
type: concept
tags: [visual-math-craft, narrative, derivation, discovery-fiction, sanderson, nielsen]
sources: [raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2017-essence-of-calculus-ch1.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/sanderson-2023-some3-results.md, raw/visual-math-craft/nielsen-discovery-fiction.md, raw/other-traditions-and-critiques/wagenschein-labudde-2021-constructivism-slides.md, raw/other-traditions-and-critiques/wagenschein-theilmann-2021-genetic-slides.md]
updated: 2026-12-03
---
# Rediscovery path

Present a result along a route the reader could plausibly have walked, so that each step feels
anticipated and the conclusion "validating", instead of asking the reader to verify a finished
monument. [Grant Sanderson](../entities/grant-sanderson-3blue1brown.md) lists "do the proofs feel
rediscoverable?" among his clarity checks; [Michael Nielsen](../entities/michael-nielsen.md)
named the written form **discovery fiction**.

## Two shapes

**A. The natural-moves path.** One tangible question; at each point the next move is the obvious
thing to try. Exemplar: the first chapter of *Essence of Calculus*
(raw/visual-math-craft/sanderson-2017-essence-of-calculus-ch1.md).
1. Question: why is a circle's area pi r^2?
2. Slice into concentric rings (the cut that respects the symmetry).
3. Unroll a ring: nearly a rectangle, 2 pi r long, dr thick.
4. Line the rectangles up: they fill a triangle under a straight line.
5. Notice the method is general: hard problem -> area under a graph.
6. Ask how that area changes when the endpoint moves: the derivative appears as a tool.
7. Only now: the names integral, derivative, fundamental theorem.
Stated aim: "you could have invented calculus yourself".

**B. The flaw-and-fix path (discovery fiction proper).** Start with a naive idea that is wrong or
inadequate; expose the flaw; patch it; expose the next flaw; continue until the real construct
stands. Sanderson: it motivates "very seemingly arbitrary constructs", and through most of the
lesson the object on the table is one that will never be used
(raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md). Nielsen's description (his note, read 2026-12-03): a
plausible path of small ideas, false starts, backtracking and incremental improvement
(raw/visual-math-craft/nielsen-discovery-fiction.md).

## Properties stated by the sources
- **It is fiction.** It need not match the history of the idea and is not how research feels.
  Both Sanderson and Nielsen say so.
- **It is longer.** Nielsen: typically 2-5 times a conventional explanation at similar detail.
  Sanderson: "length isn't necessarily the enemy" provided the text is not verbose.
- **Falsehoods are allowed if flagged.** Intermediate statements may be wrong; the reader must
  always know which ones and why ([flagged simplification](flagged-simplification.md)).
- **Out-of-the-blue objects can be redeemed afterwards**: a contest entry was praised for following
  a surprising counterexample with a suggestion of how one might have come up with it
  (raw/visual-math-craft/sanderson-2023-some3-results.md).

## When to use / when not
Use when the final construct looks arbitrary without its history (a definition with odd
conditions, an algorithm with unexplained steps, a formula with strange constants), and the
reader has the time. Do not use for reference lookup or when the reader needs the result
immediately; put the short statement first and offer the path as an expandable section
(assumption; cf. [details on demand](details-on-demand.md)).

## Relation to other pages
- Micro-motivation template 3 in [Motivation, macro and micro](motivation-macro-and-micro.md).
- [Nicky Case](../entities/nicky-case.md)'s "therefore and but": problem -> therefore solution ->
  but new problem. Same skeleton, stated for any expository text.
- [Progressive construction](progressive-construction.md): the visual counterpart, where a
  diagram or system is built up piece by piece.
- [Problem before instruction](problem-before-instruction.md): there the *reader* makes the failed
  attempts; here the author narrates them. The research cited there tested the former, not the
  latter - whether narrated failure gives a similar benefit is open.
- [Research debt and distillation](research-debt-and-distillation.md).

## Generating it from text
1. Identify the end construct and list its parts.
2. For each part ask: what goes wrong without it? That yields the flaws.
3. Order parts so each is the smallest fix for the flaw just exposed; the first stage must be
   something the target reader would actually propose.
4. Render each stage as one frame: the current attempt, a concrete case where it fails (visible in
   the diagram, not only asserted), the fix. Mark superseded stages visually (greyed, struck).
5. End with the complete construct and a recap strip of the stages.
An LLM must take care that invented "flaws" are real ones; a fabricated failure case is worse than
no path (assumption).

## Fits
Slides (one stage per slide) and scrolling pages suit it best. As a static single image: a
left-to-right strip of stages with the failure case under each.

## Classroom tradition: Wagenschein's genetic method (strand: other traditions)
The German didactic tradition of [Martin Wagenschein](../entities/martin-wagenschein.md) is the classroom ancestor of this pattern. Differences from the written forms above: it starts from an *observed phenomenon* rather than a posed problem; learners' own ideas are collected first and the teacher mostly stays silent; formal language and mathematics are deferred and their need is shown; and "can you say it simply?" is the test of understanding. A critique (Theilmann 2021 slide outline) asks whether a re-enacted discovery with a known endpoint is exploration at all, which parallels the "it is fiction" property above. Details and the step sequence: [genetic, Socratic, exemplary teaching](../concepts/genetic-socratic-exemplary-teaching.md). No learning outcome data were found in the sources read.
