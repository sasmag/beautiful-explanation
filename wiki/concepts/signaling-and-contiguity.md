---
title: Signaling and contiguity (direct the eye, keep words on the picture)
type: concept
tags: [learning-science, signaling, cueing, spatial-contiguity, split-attention, redundancy, layout]
sources: [raw/learning-science/principle-specific-meta-analyses.md, raw/learning-science/mayer-2017-using-multimedia-for-e-learning.md, raw/learning-science/mayer-2021-principle-tables-secondary.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md, raw/learning-science/sweller-2019-cognitive-load-theory.md]
updated: 2026-12-02
---
# Signaling and contiguity

Two of the best-supported and most mechanisable results in the
[multimedia learning](cognitive-theory-of-multimedia-learning.md) literature. Both remove
*search*: the reader should never have to hunt for what to look at, or for what a word refers to.

## Spatial contiguity (the split-attention effect)

**Finding.** Learning is better when words are placed next to the part of the graphic they
describe than when they sit in a separate caption, legend or paragraph.

**Evidence.** Mayer's median d = 0.79; an independent meta-analysis of 58 comparisons
(n = 2,426) gives g = 0.63; temporal/spatial contiguity is among the largest effects in the
overview of 29 reviews (raw/learning-science/principle-specific-meta-analyses.md,
raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md). This is as solid as a
design finding gets.

**Mechanism** ([cognitive load theory](cognitive-load-theory.md)): with separated sources the
reader holds a phrase in memory, searches the figure, matches, and returns - capacity spent on
integration instead of understanding.

**Boundary conditions.** The effect presupposes that text and picture are *both needed and
unintelligible alone*. If the picture explains itself, added text is redundant, not helpful; for
knowledgeable readers integrated explanations become clutter
([expertise reversal](expertise-reversal-effect.md)). (These two conditions are the standard
statement in the CLT literature - unverified against a source read here.)

**Do:**
- Label directly on the object; use leader lines only when crowded. No legends for five or fewer
  categories.
- Put the sentence that explains a step *inside* the figure at the location of the step
  (numbered callouts), not underneath.
- In running text, place the figure immediately beside the paragraph that discusses it; in
  scrollytelling, pin the figure and change the annotation in place
  ([linked representations](linked-representations.md)).
- For equations: annotate each term in place rather than "where x is..." below.

## Temporal contiguity

Corresponding words and pictures should be available at the same moment, not one after the
other (Mayer's median d = 1.30). The studies concern narration and animation; for silent,
self-paced formats the equivalent is: reveal the annotation in the same step as the element it
describes, and never put the explanation of slide n on slide n+1 (the translation to slides is
ours - assumption).

## Signaling (cueing)

**Finding.** Learning is better when cues highlight the essential material and its organisation:
headings, bold key terms, arrows, colour, spotlighting, numbering.

**Evidence.** Mayer's medians range from 0.41 to 0.70 depending on the tally; an independent
meta-analysis gives d = 0.38 with effects varying from small to large; signaling is among the
three largest effects in Noetel et al. Moderate, reliable.

**Boundary conditions.** Signals work by contrast, so they are a scarce resource: highlighting
many things highlights nothing. Benefit is expected to be larger for complex displays and for
low-knowledge readers, who cannot yet tell what matters (stated in the literature generally;
unverified here).

**Do:**
- One visual emphasis per figure state: colour the active element, grey the rest.
- Reserve one accent colour for "look here" across the whole piece; never use it decoratively.
- Use the same colour for the same entity in text and figure (colour-coded prose is both a
  signal and a contiguity device).
- Make the structure visible: headings that state the claim, step numbers, a persistent
  "you are here" in multi-step sequences.

## Redundancy

Mayer's redundancy principle - do not add on-screen text that duplicates narration - has the
least stable numbers (0.87 in one tally, 0.10 with 8 of 12 tests positive in another). It is
about narrated material. For our formats the transferable part is the CLT version: do not make
the reader process the same information twice in two forms when one suffices (e.g. a data table
*and* a chart *and* a paragraph restating both), unless the second form is on demand.

## Design implication for an explanation generator

These rules can be checked mechanically on generated HTML/SVG:

1. Every text label has a target element and is positioned within a small distance of it.
2. No figure relies on a legend or caption to be decoded.
3. Each step of a stepped figure changes exactly one emphasised thing and shows its annotation in
   the same step.
4. The accent colour appears on at most one group of elements per view.
5. Entity-colour mapping is constant across the document.

Related craft pages: [draw it from the inside out](draw-it-from-the-inside-out.md),
[progressive construction](progressive-construction.md),
[one diagram per concept](one-diagram-per-concept.md).
