---
title: Flaw-and-fix path
type: pattern
tags: [strategy, sequencing, rediscovery, motivation, mechanism, all-formats]
sources: [raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2017-essence-of-calculus-ch1.md, raw/visual-math-craft/nielsen-discovery-fiction.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/ciechanowski-articles-secondary.md, raw/interactive-articles/case-faq-accessible-explanations.md, raw/other-traditions-and-critiques/wagenschein-theilmann-2021-genetic-slides.md, raw/explanation-structure/lombrozo-explanation-research.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md]
updated: 2026-12-03
---
# Flaw-and-fix path

Merges "Need-driven assembly", "Flaw-and-fix path (discovery fiction)", "Reason for every idea
(micro-motivation)", "Natural-moves rediscovery", "Phenomenon-first genetic path" and "Need-to-feature
functional mapping".

## Intent
Build the final construct (a mechanism, algorithm, definition, formula, institution) in front of the
reader along a route they could have walked: start with the smallest naive version, show a concrete case
where it fails, add the one part that fixes it, repeat. Every part arrives after the reader has felt its
absence ("first give them the headache, then give them the aspirin").

## When to use / when not
- Use when the final construct looks arbitrary without its history: odd conditions in a definition,
  unexplained steps in an algorithm, a machine with many parts, a rule with exceptions.
- Use the **natural-moves** shape when there is one tangible question and each step is the obvious next
  thing to try (circle area -> rings -> triangle -> integral and derivative, names last).
- Not for reference lookup or readers who need the result now: give the short statement first and offer
  the path as an expandable section ([main line plus details](main-line-plus-details.md)).
- It costs length: Nielsen estimates 2-5 times a conventional explanation.

## How it works
1. List the parts of the end construct.
2. For each part ask what goes wrong without it; that yields the flaws. For designed things, map each
   need to the feature that serves it, with a with/without comparison.
3. Order parts so each is the smallest fix for the flaw just exposed; the first stage must be something
   the target reader would propose.
4. One frame per stage: current attempt, visible failure case, fix. Mark superseded stages (greyed or
   struck). Join stages with "but" and "therefore" ([but/therefore spine](but-therefore-spine.md)).
5. End on the complete construct and a recap strip of the stages; introduce formal names last.
6. Flag that the path is a reconstruction, not history.

## Exemplars
- Ciechanowski, Internal Combustion Engine: a crank, a cannon that pushes it only once, then piston and rod
  (https://ciechanow.ski/internal-combustion-engine/; figures not operated).
- [Distill](../entities/distill-pub.md) momentum: gradient descent fails in badly scaled valleys; momentum is the small fix
  (https://distill.pub/2017/momentum/).
- Sanderson, Essence of Calculus ch. 1: "you could have invented calculus yourself"
  ([raw note](../../raw/visual-math-craft/sanderson-2017-essence-of-calculus-ch1.md)).
- Wagenschein's genetic lessons start from an observed phenomenon and defer formal terms
  ([genetic, Socratic, exemplary teaching](../concepts/genetic-socratic-exemplary-teaching.md)).
- Measured and operated 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): the Engine's toy arc goes crank, cannon (the ball is "long gone" after a
  partial turn), piston and rod, valves, four strokes, then "While functional, the engine we've built is more of a toy
  example" and a realistic rebuild with its own flaws (crankshaft rubbing in the block, then bearings and oil)
  ([raw](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md)). GPS runs measuring tapes, drones, sound with responding
  landmarks ("a fatal flaw" once a second user appears), passive emitters, unknown clock bias, then a fourth emitter,
  "exactly what GPS uses" ([raw](../../raw/exemplar-teardowns/ciechanowski-gps.md)). Watch: each failure motivates the next section
  ([raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md)).

## Evidence
- Documented practice across craft strands: [progressive construction](../concepts/progressive-construction.md)
  (assembly variant), [rediscovery path](../concepts/rediscovery-path.md), micro-motivation templates
  "flawed attempt, then repair" and "desired properties first" ([motivation](../concepts/motivation-macro-and-micro.md)).
- Sanderson's checklist asks "do the derivations feel rediscoverable?"
  ([pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md)).
- No outcome study of narrated discovery against direct exposition was found; the related research
  (productive failure) has the *learner* make the attempts ([attempt before instruction](attempt-before-instruction.md)).
- Mechanistic vs functional explanation (Lombrozo): functional "what is it for" framing suits designed
  things ([explanatory virtues](../concepts/explanatory-virtues-and-mechanistic-vs-functional.md)).

## Generating it from text
Extract the parts and their dependencies; for each part, the problem that exists without it; whether the
source describes a problem history (use this pattern) or a fixed architecture (use
[black-box zoom](black-box-zoom.md)). Every failure case must be real: compute or source it. A fabricated
flaw is worse than no path (assumption). Output a stage list: {attempt, failure case, fix, caption "X
works, but Y; therefore Z", superseded: true/false}.

## Fits
Slides and scrolling pages suit it best (one stage per slide or step). Static single image: a
left-to-right strip of stages with the failure case under each. Interactive: the reader triggers the
failure in each stage.

## Related patterns
[One new thing per step](one-new-thing-per-step.md) · [But/therefore spine](but-therefore-spine.md) ·
[Black-box zoom](black-box-zoom.md) · [Attempt before instruction](attempt-before-instruction.md)
