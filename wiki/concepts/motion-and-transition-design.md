---
title: Motion and transition design for explanations
type: concept
tags: [animation, transitions, easing, object-constancy, accessibility, aesthetics]
sources: [raw/aesthetics/heer-robertson-2007-animated-transitions.md, raw/aesthetics/disney-principles-wikipedia.md, raw/aesthetics/webdev-prefers-reduced-motion.md]
updated: 2026-12-02
---
# Motion and transition design

**Core finding.** When one chart state turns into another, a well-designed animated transition improves viewers' estimation of change compared with a hard cut, and *simple staged* animation tends to do best. Heer and Robertson (2007) tested this in two controlled experiments ([raw](../../raw/aesthetics/heer-robertson-2007-animated-transitions.md); paper read partially). Animation is not a target format of this wiki, but UI transitions inside interactive pages and scroll steps are.

## Rules derived from the paper
Congruence (motion must mean what the data means):
1. Every intermediate frame should still be a valid chart.
2. Same operation, same transition, everywhere (consistency).
3. Object constancy: a mark keeps its identity across the change; if the data point is different, remove/add rather than morph.
4. Avoid ambiguous motion: filtering and value change should look different.
Apprehension (motion must be perceivable):
5. Group similar changes so they move together (common fate).
6. Avoid occlusion (they use counter-clockwise ordering for radial graphs to fix it; stacked-to-grouped bars move x/width first, then y/height).
7. Ease in and out for predictability.
8. Prefer translation and expand/contract to rotation.
9. Stage complex changes into simple steps, but not too many: heavy staging raised error in stacked bars and donuts.
10. Duration: as long as needed, no longer. The paper cites Robertson et al. for transitions around 1 second in total; after their own experiments they recommend timing each stage around a full second rather than half a second for staged scatter plots. Experiment 1 used 1.25 s transitions, experiment 2 used 2 s to fit multi-stage ones; 24 participants.

## Borrowed craft (Disney principles)
*Staging* (direct attention to what matters) and *slow in / slow out* are the Disney principles the paper adopts; it takes them from Lasseter's 1987 adaptation, not directly from Johnston and Thomas's 1981 book ([Wikipedia summary](../../raw/aesthetics/disney-principles-wikipedia.md); secondary). The paper also reports that Zongker and Salesin endorse anticipation and staging but reject squash-and-stretch and exaggeration for presentations. None of these is tested for data graphics beyond the paper's own staging and easing; treat the rest as taste (assumption).

## Implementation tokens (assumption: sensible defaults consistent with the above)
`--dur-step: 1000ms` for chart state changes, 150-250ms for hover/colour micro-feedback (Ciechanowski uses 0.15s link transitions), ease-in-out for position, no bounce, stagger only to separate operations.

## Accessibility and the static twin
Parallax and zoom effects can cause motion sickness; honour `prefers-reduced-motion` and swap the transition for a cut or cross-fade ([raw](../../raw/aesthetics/webdev-prefers-reduced-motion.md)). Every animated step should also be understood from a static before/after pair (see [animation versus static graphics](animation-versus-static-graphics.md), [small multiples](small-multiples.md) as the static equivalent).

## Generating it from text
Tag each step with its operation type (filter, re-sort, value change, re-encode, zoom). Pick the transition per operation from a fixed table; never invent per-step motion. Use [scrollytelling](scrollytelling.md) steps only where the change is the point.
