---
title: ADEPT method (Analogy, Diagram, Example, Plain English, Technical)
type: concept
tags: [visual-math-craft, template, sequencing, analogy, betterexplained]
sources: [raw/visual-math-craft/azad-adept-method.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md]
updated: 2026-12-03
---
# ADEPT method

[Kalid Azad](../entities/kalid-azad-betterexplained.md)'s five-part template for explaining (and
for learning) a hard idea, from his site BetterExplained.

**Sourcing.** The article (https://betterexplained.com/articles/adept-method/) was read in full on
2026-12-03 (raw/visual-math-craft/azad-adept-method.md); the acronym, order, step glosses and worked
cases below are checked against it. It shows no publication date.

## The five parts, in order

| Step | Question it answers | Output type |
|---|---|---|
| **A**nalogy | What else is it like? | a familiar situation with the same structure |
| **D**iagram | What does it look like? (article: "engage that half of your brain") | a picture |
| **E**xample | What happens when I try it? (article: "let me experience the idea") | a concrete case the reader can follow or run |
| **P**lain English | How would I say it in everyday words? ("use your own words") | one or two jargon-free sentences |
| **T**echnical definition | What is the precise statement? | notation, formal conditions |

The order is the point: the technical description comes "and then", last. Azad's stated contrast
is with lessons that deliver low-level details in a linear, logical-looking sequence; he wants the
big picture - the "Aha! moment" - first and specifics after. In the article he calls this the "blurry-to-sharp approach": start with a rough analogy and sharpen
it until the technical details are covered. He adds that one can also work backwards from a technical
description to the analogy, and that steps "might merge, but shouldn't be skipped without a good
reason".

## Worked case (from the article)
Imaginary numbers: instead of "i is the square root of -1" with no context, relate them to the
number line - besides left and right, numbers can go up and down, i.e. rotate. Example questions:
what happens after 4 turns, after 2 turns. The article's appendix table also summarises Euler's
formula (analogy: imaginary numbers spin exponential growth into a circle; example: the value of
3^i), the Fourier transform (filtering a smoothie into ingredients) and distributed version control
(a shared shopping list).

## How it relates to the other sequencing rules
- [Concrete before abstract](concrete-before-abstract.md) (Sanderson) and "show, then tell" with
  its PEA mnemonic - pictures, examples, analogy - ([Nicky Case](../entities/nicky-case.md)) agree
  on the direction: formal statement last.
- **Difference in what comes first.** ADEPT leads with an *analogy* from another domain. Sanderson
  leads with *instances of the thing itself*, one layer of abstraction down (35 = 5 x 7, not "it
  is like..."), and with a motivating question, which ADEPT has no slot for. Case allows any of
  the three. The sources do not argue this out; see the
  [strand synthesis](../syntheses/strand-visual-math-craft.md).
- Analogies bring a known risk: they import properties that do not transfer. The article
  itself calls analogies "fuzzy, not 100% accurate" and compares them to a raft to leave behind. Pair each analogy with a statement of
  where it breaks ([flagged simplification](flagged-simplification.md)) (assumption: our rule).

## Use as a gap check
ADEPT also works backwards: for a concept in a draft, tick which of the five representations are
present. Reference texts typically have only T; popular texts often have A and P without E or T.
A missing D or E is the most common gap in text-only sources (assumption).

## Generating it from text
ADEPT is the easiest pattern in this strand to mechanise, because it is a fixed schema:
1. Extract T from the source (it is usually there).
2. Derive P by restating T without its terms of art.
3. Construct E: the smallest instance with actual values.
4. Design D from E (draw the example, not the generality).
5. Propose A last and test it: list which relations in T the analogy preserves and which it
   violates; discard it if a central relation is violated.
6. *Present* in the order A, D, E, P, T - the reverse of the order of derivation (assumption: our
   pipeline; the source prescribes only the presentation order).

## Fits
A natural five-panel layout: card set, a five-slide sequence per concept, or a single static
"concept sheet". Interactive: make E manipulable and keep T behind a disclosure
([details on demand](details-on-demand.md)).

## Evidence
None beyond the author's practice (the article offers no study; the "forget 95% of what we learn"
remark in it is unsourced there).
