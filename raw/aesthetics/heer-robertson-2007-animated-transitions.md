---
title: Animated Transitions in Statistical Data Graphics
author: Jeffrey Heer, George Robertson
year: 2007
url: https://idl.cs.washington.edu/files/2007-AnimatedTransitions-InfoVis.pdf
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Second pass (2026-12-02): downloaded the PDF and re-read the introduction, section 2-3 (principles), parts of 6 (results/discussion). Read the abstract, design principles (section 3), DynaVis system description and parts of experiments 1-2 and discussion from the PDF text (about 69k characters extracted; related-work and some results tables skimmed). Proposes a taxonomy of transition types and design guidelines, and tests animated vs static transitions in two controlled experiments.

## Key points
- Taxonomy: view transformation (pan/zoom), substrate transformation (axis rescale, log), filtering, ordering, timestep, visualization change (bar to donut etc.), data schema change.
- Built on Tversky et al.'s **Congruence** (animation's structure should match the content) and **Apprehension** (it must be accurately perceived and understood).
- Congruence guidelines: keep intermediate frames valid data graphics; consistent mapping of operator to transition; respect semantic correspondence (do not reuse a mark for a different data point; remove/add marks instead); avoid ambiguity.
- Apprehension guidelines: group similar transitions (common fate); minimise occlusion; maximise predictability (slow-in slow-out); use simple transitions (translation and expand/contract easier than rotation); use staging for complex transitions; make transitions as long as needed but no longer (about 1 second per Robertson et al.).
- Example fix: bar to donut uses counter-clockwise ordering to avoid occlusion; stacked to grouped bars interpolates x and width first, then y and height.
- Results: animation significantly better than static across conditions for change estimation; simple staged animation generally had lowest error and was significantly preferred; heavily staged transitions (stacked bars, donut timesteps) increased error. Authors recommend about a full second per stage rather than half a second. Experiment 1 used 1.25 s animated transitions and a 3 s dwell before the transition; experiment 2 lengthened animations to 2 s to fit multi-stage transitions. 24 participants (stated in the conclusion). Authors recommend each stage around a full second, specifically for staged scatter plots; the "about 1 second" total figure is from Robertson et al.'s earlier polyarchy studies, which the paper cites.
- Background: Zongker and Salesin (Slithy) endorse anticipation and staging but reject squash-and-stretch and exaggeration; Lasseter is the source of the Disney principles in this paper (not Johnston and Thomas directly). Tversky et al. found no benefit of animation for complex systems except for transitions.
- Affiliations in the PDF: Heer at UC Berkeley, Robertson at Microsoft Research; manuscript received 31 March 2007.
- Trade-off recorded: staging can increase object-tracking error for value changes in scatter plots (more chances to lose targets).

## Short quotes (optional, each < 40 words)
- "animated transitions can significantly improve graphical perception" (abstract)

## Why it matters for this wiki
The only controlled evidence in this strand that motion design improves comprehension, and it gives usable rules (~1 s, ease in/out, stage only when needed). Related: [animation-versus-static-graphics](../../wiki/concepts/animation-versus-static-graphics.md).
