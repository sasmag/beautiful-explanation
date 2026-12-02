---
title: Segmenting and pre-training (pace it in pieces, name the parts first)
type: concept
tags: [learning-science, segmenting, pre-training, pacing, modality, sequencing, mayer]
sources: [raw/learning-science/mayer-2017-using-multimedia-for-e-learning.md, raw/learning-science/mayer-2021-principle-tables-secondary.md, raw/learning-science/principle-specific-meta-analyses.md, raw/learning-science/animation-meta-analyses-and-learner-control.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md]
updated: 2026-12-02
---
# Segmenting and pre-training

Mayer's two principles for material that is hard *in itself* (high intrinsic load, see
[cognitive load theory](cognitive-load-theory.md)): you cannot remove the difficulty, so you
spread it out in time. The third principle in the group, modality, is covered at the end because
it mostly does not apply to our formats.

## Segmenting

**Finding.** People learn better when a lesson is presented in learner-paced segments than as one
continuous unit.

**Evidence.** Mayer's medians: d = 0.70 (2017), 0.82 over nine experiments in another chapter. An
independent meta-analysis (56 investigations, 88 comparisons) finds a significant small-to-medium
effect on both retention and transfer. Segmentation is on the robust list in the overview of 29
reviews.

**What the manipulation actually was.** In the founding study (Mayer & Chandler 2001) a narrated
animation stopped after each segment and the learner clicked "continue"
(raw/learning-science/animation-meta-analyses-and-learner-control.md). That is the whole
intervention: a pause the learner ends. It is the form of interactivity with the firmest
experimental support, and it is the cheapest.

**Why it works** (two candidate mechanisms; the literature separates them, we could not check
how - unverified): the pause gives time to finish processing one step before the next arrives;
and the boundaries reveal the structure of the content.

**Boundary conditions.** Largest when material is complex and would otherwise be system-paced.
Text on a page is already self-paced, so on a static page segmenting contributes mainly its
second mechanism: visible structure. Readers with high prior knowledge need it less
([expertise reversal](expertise-reversal-effect.md)).

**Do:**
- Cut a process into steps where *one thing changes* per step; give each step its own state of the
  figure ([progressive construction](progressive-construction.md)).
- Let the reader advance (scroll step, "next" button, slide click). Do not auto-play.
- Make boundaries meaningful: a segment ends when a sub-result is established, not after N words.
- Slides: one segment per slide build; the build order is the explanation.
- Static graphics: small multiples or numbered panels are the segmented form of an animation
  ([animation versus static graphics](animation-versus-static-graphics.md)).

## Pre-training

**Finding.** People learn a complex process better when they already know the names and
characteristics of its main components.

**Evidence.** Median d = 0.46 (Mayer 2017) or 0.78 with 10 of 10 tests positive (2021-era
handout). No independent meta-analysis was found in this session, so this rests on Mayer's
tallies alone.

**Why it works.** Learning what the parts *are* and learning how they *interact* compete for the
same capacity; doing the first beforehand leaves room for the second (the CLT "isolated elements"
idea).

**Do:**
- Before explaining a mechanism, show the cast: a labelled still of the system with each part
  named and given one property ("the valve: opens one way only").
- Introduce notation separately from the argument that uses it.
- Keep the cast list reachable later (hover or tap on a term re-shows its definition:
  [details on demand](details-on-demand.md)).

**Tension.** Pre-training front-loads definitions; craft sources in this wiki insist on
[concrete before abstract](concrete-before-abstract.md) and on motivation before machinery.
They are compatible if the pre-training is itself concrete - a picture of the parts, not a
glossary - and follows a motivating question (assumption: our reconciliation).

## Modality (why we mostly ignore it)

Mayer's modality principle - graphics with spoken words beat graphics with printed words,
d = 0.72 - is the standard argument for narrated video. A meta-analysis of 91 studies finds the
effect mainly under system-paced presentation (d about 0.43-0.44) and moderated by pacing,
picture dynamism and lesson length; some self-paced studies find the reverse
(raw/learning-science/principle-specific-meta-analyses.md). For interactive pages, static
graphics and self-read slides, on-screen text is the right default. The principle returns only
for *presented* slides: there the speaker is the narration, and the slide should carry the
graphic and little text.

## Design implication for an explanation generator

From the input text extract (a) the entities that take part in the process and (b) the ordered
state changes. Render (a) as a labelled overview first, then (b) as reader-advanced steps over
the *same* figure, one change per step, with the annotation attached to the changed element
([signaling and contiguity](signaling-and-contiguity.md)). This single template implements
pre-training, segmenting, contiguity and signaling at once.
