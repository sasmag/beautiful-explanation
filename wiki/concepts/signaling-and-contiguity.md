---
title: Signaling and contiguity (direct the eye, keep words on the picture)
type: concept
tags: [learning-science, signaling, cueing, spatial-contiguity, split-attention, redundancy, layout]
sources: [raw/learning-science/mayer-2023-research-based-principles-handout.md, raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/principle-specific-meta-analyses.md, raw/learning-science/mayer-2017-using-multimedia-for-e-learning.md, raw/learning-science/mayer-2021-principle-tables-secondary.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md, raw/learning-science/sweller-2019-cognitive-load-theory.md]
updated: 2026-12-03
---
# Signaling and contiguity

Two of the best-supported and most mechanisable results in the
[multimedia learning](cognitive-theory-of-multimedia-learning.md) literature. Both remove
*search*: the reader should never have to hunt for what to look at, or for what a word refers to.

## Spatial contiguity (the split-attention effect)

**Finding.** Learning is better when words are placed next to the part of the graphic they
describe than when they sit in a separate caption, legend or paragraph.

**Evidence.** Mayer's 2021 median d = 0.82 over 9 of 9 positive tests (2023 chapter; the 0.79 of
his 2017 review is snippet-level). Independent pooling: g = 0.63 [0.55, 0.71] over 58 comparisons
(Schroeder & Cenkci 2018; n = 2,426 per an abstract) and g = 0.74 [0.67, 0.82] over 46 for
contiguity in general (Ginns 2006), both as quoted in Noetel et al. 2022
(raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md). Eye-tracking reviews
cited there agree (Alemdag & Cagiltay 2018). Among the best-supported design findings.

**Mechanism** ([cognitive load theory](cognitive-load-theory.md)): with separated sources the
reader holds a phrase in memory, searches the figure, matches, and returns - capacity spent on
integration instead of understanding.

**Boundary conditions.** Mayer (2023) reports only "preliminary evidence" that the effect is
strongest for low prior-knowledge learners, for non-redundant text and pictures, for complex
lessons and for interactive formats. The wiki's earlier reading - the effect presupposes that text
and picture are both needed and unintelligible alone, and that for knowledgeable readers integrated
explanations become clutter ([expertise reversal](expertise-reversal-effect.md)) - is the standard
CLT statement; Kalyuga (2007) documents the reversal for integrated formats after training
(raw/learning-science/kalyuga-2007-expertise-reversal-effect-review.md) but a pooled prior-knowledge
moderator was not significant in Noetel et al. 2022.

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
other (Mayer 2021 median d = 1.31 over 8 of 8 tests; independent g = 0.78 [0.64, 0.92], k = 13,
Ginns 2006). Mayer says it applies most strongly to long, system-paced lessons. The studies
concern narration and animation; for silent,
self-paced formats the equivalent is: reveal the annotation in the same step as the element it
describes, and never put the explanation of slide n on slide n+1 (the translation to slides is
ours - assumption).

## Signaling (cueing)

**Finding.** Learning is better when cues highlight the essential material and its organisation:
headings, bold key terms, arrows, colour, spotlighting, numbering.

**Evidence.** Mayer's 2021 median is d = 0.70 (26 of 28 tests; verbal cues 0.69, visual cues 0.71);
the snippet-level 0.41 (24 of 28) and 0.46 figures could not be confirmed. The largest independent
pooling gives g = 0.43 [0.35, 0.50] over 209 effects (Schneider et al. 2018), with a smaller
cognitive-load benefit (g = 0.25, k = 27) and more learning-relevant fixations (g = 0.39, k = 14);
five reviews exist and "most" found similar results (Noetel et al. 2022). The d = 0.38 given in an
earlier version of this page is Alpizar et al. 2020, listed but not quoted by Noetel. Moderate,
reliable.

**Boundary conditions.** Signals work by contrast, so they are a scarce resource: highlighting
many things highlights nothing. Mayer (2023) says the principle applies most strongly for
low-knowledge learners, for complex rather than simple material, and when visual and verbal
signals are "used sparingly". Noetel et al. note that for prior knowledge the signaling reviews
disagree (Schneider/Richter found different directions), so the novice-only reading is not settled.

**Do:**
- One visual emphasis per figure state: colour the active element, grey the rest.
- Reserve one accent colour for "look here" across the whole piece; never use it decoratively.
- Use the same colour for the same entity in text and figure (colour-coded prose is both a
  signal and a contiguity device).
- Make the structure visible: headings that state the claim, step numbers, a persistent
  "you are here" in multi-step sequences.

## Redundancy

Mayer's redundancy principle - do not add on-screen text that duplicates narration - has the
least stable numbers (0.87 in a 2017 snippet, unverified; 0.10 with 8 of 12 tests positive in
Mayer's 2021 table). An independent pooling finds g = 0.15 overall, +0.29 when text is added to
audio and -0.04 when audio is added to text (Adesope & Nesbit 2012, via Noetel et al. 2022);
Mayer says the effect shrinks or reverses for slow-paced or learner-controlled lessons, short or
reworded text, second-language learners, and material without graphics. It is about narrated
material. For our formats the transferable part is the CLT version: do not make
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
