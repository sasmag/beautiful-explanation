---
title: "Identification and Validation of Cognitive Design Principles for Automated Generation of Assembly Instructions"
author: Julie Heiser, Doantam Phan, Maneesh Agrawala, Barbara Tversky, Pat Hanrahan
year: 2004
url: https://www.tc.columbia.edu/faculty/bt2158/faculty-profile/files/esforautomatedgenerationofassemblyinstructions.pdf
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
AVI 2004 paper (Proceedings of Advanced Visual Interfaces, pp. 311-319; DOI 10.1145/989863.989917), read
from the PDF on Barbara Tversky's faculty page. Five stages: (1) **production**: 43 undergraduates assemble a
TV stand from a photo, then draw instructions for a novice; (2) **preference**: 21 others rate 39 retyped and
redrawn instruction sets (1-7); (3) **comprehension**: 44 assemble with one of four instruction sets built
from the preferred features; (4) **instantiation** in the Agrawala et al. 2003 system; (5) **usability**: 30
participants assemble with computer-generated, top-rated hand-drawn or factory instructions, without the
product photo.

## Key points
- Stage 1: participants with high spatial ability and experience (SA/E) assembled faster (7.29 vs 12.76
  minutes) and drew more **action diagrams**, more 3-D views, more arrows and guidelines and less text; low
  SA/E drew more structural diagrams and part menus, used more text and produced more ordering errors in their instructions
  (reported as 86% for low vs 12% for high SA/E; the base of the percentages is not spelled out). 98% of participants included diagrams.
- Stage 2: raters agreed strongly (r = .97); no difference between high and low SA/E raters. High-rated
  features, in order: action diagrams; step-by-step diagrams; clear order of steps; views of relevant parts
  and attachments; diagrammatic elements (arrows, guidelines) for actions. Low-rated: no diagrams or parts
  only; omitted steps; unspecified or impossible order; occluded views; lengthy text.
- Stage 3: **no differences in assembly time between the four instruction sets** (participants could still use
  the photo of the finished stand, which the authors say they relied on heavily; the photo was withheld in
  stage 5 for this reason); feedback still informative:
  people found action diagrams easier than text, several never read the text (hands were busy holding the
  stand), and the single exploded view frustrated users because order was not shown and attachment points
  were hidden. Low SA/E looked at the product photo much more (9.13 vs 3.4 times), mainly at step 1 (orienting)
  and step 3 (where a large part goes).
- Seven principles: step-by-step, one diagram per major step, no step omitted; clear explicit order
  (numbering or reading order); parts added in a step visible; mode of attachment visible (not occluded by
  the part being attached); action diagrams rather than structural; arrows and guidelines used consistently;
  avoid changing viewpoints (and if a change is needed, make the transformation easy to follow); show stable,
  physically realisable orientations.
- Stage 5: computer-generated instructions beat both others in time (M = 10.2 min vs 16.04 factory vs 18.9
  hand-drawn) and errors (M = 0.5 vs 0.6 vs 1.6); participants also rated them less confusing. The headline
  "35% time, 50% errors" is the authors' average; how the averages were computed is not shown (the error gap
  to the factory set is 0.5 vs 0.6). Sample is small: 30 participants, 10 per condition, no product photo
  given in any condition; the test was one multivariate ANOVA on log-transformed time and error counts,
  F(2,24) = 3.95, p < .05, then an LSD post hoc test; errors alone F(2,24) = 3.795, p < .05. Checked
  2026-12-03 against the PDF: the time gap to the factory set is 36% and to the hand-drawn set 46%; the
  error gap to the factory set (0.5 vs 0.6) is negligible, so the "50% fewer errors" comes almost entirely
  from the hand-drawn set (1.6). The "hand-drawn" set is described in the text as the top-rated set from
  Experiment 2 and in the Figure 10 caption as from Experiment 1 (inconsistency in the source).
- Related work cited: origami instructions showing each step beat showing only start and end state; Black,
  Carroll and McGuigan (1987) argued that manuals letting users infer steps can deepen understanding, which
  the authors set aside because one-time assembly is a performance goal, not a learning goal.
- The authors speculate that animation may help for assemblies needing non-linear motions (not tested).

## Short quotes (optional, each < 40 words)
- "the computer-generated instructions informed by our cognitive design principles significantly reduce assembly time an average of 35% and error by 50%."

## Why it matters for this wiki
A complete production-preference-comprehension-validation loop for visual instructions, with a measured
win for principle-driven generated output over factory instructions. Also documents that the people who
draw the best instructions are the more skilled performers, that preference ratings agree highly but did
not predict assembly time in stage 3, and that text gets skipped when hands are busy.
