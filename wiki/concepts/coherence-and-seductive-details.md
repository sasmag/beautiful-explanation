---
title: Coherence principle and the seductive details effect
type: concept
tags: [learning-science, coherence, seductive-details, decoration, editing, mayer]
sources: [raw/learning-science/mayer-2023-research-based-principles-handout.md, raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/sundararajan-adesope-2020-seductive-details.md, raw/learning-science/mayer-2017-using-multimedia-for-e-learning.md, raw/learning-science/mayer-2021-principle-tables-secondary.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md, raw/learning-science/animation-meta-analyses-and-learner-control.md]
updated: 2026-12-03
---
# Coherence principle and the seductive details effect

**Finding.** People learn more from an explanation when interesting but irrelevant material is
left out. "Seductive details" are the things that fail this test: the amusing anecdote, the
striking photo, the fun fact, background music, the decorative illustration.

## Evidence

- Mayer's coherence principle: median d = 0.86 with 18 of 19 tests positive (Mayer 2021 as
  printed in his 2023 chapter; raw/learning-science/mayer-2023-research-based-principles-handout.md).
  The 2017 review's 0.70 and the "23 of 23" Handbook figure are snippet-level.
- Independent meta-analysis (Sundararajan & Adesope 2020): 58 studies, more than 7,500 learners per
  its abstract/press release - those given seductive details scored lower. The pooled effect, as
  quoted in Noetel et al. 2022 (read in full): removing seductive details g = 0.33 [0.18, 0.48],
  k = 68; the paper itself was not obtained. Noetel's overview groups the older Rey (2012)
  meta-analysis with it. A 2026 meta-analysis over 50 studies (about 20,900 students; Educational Psychology Review, per a EurekAlert release and a conference abstract, not the paper) reports a significant but small negative effect, Hedges g = -0.16, with extraneous load as the main mediator.
- Coherence / removal of seductive details is among the robust principles in the overview of 29
  reviews (Noetel et al. 2022), with an effect comparable to signaling and segmenting
  (the authors note that strategies directing attention all showed "similar effect sizes").
- A 2023 primary study (Kienitz, Krebs, Eitel; introduction read) describes the aggregated effect
  as "small to moderate" and finds the harm comes from diversion (details that readers consider
  relevant lengthen processing and hurt learning) rather than from disruption.
- Parallel result for pictures in motion: animation helped when it was *representational*
  (g = 0.40, k = 59) and not when it was decorational (g = -0.05, k = 17) (Hoffler & Leutner 2007,
  via Noetel et al. 2022).

Strength: direction well established; size contested (large in Mayer's lab studies, small in the
broadest pooling).

## Boundary conditions

Confirmed in a read source:
- Worse when the detail is persistent on screen (g = 0.43, k = 47) than when it is transient
  (g = 0.12, 95% CI -0.33 to 0.57, k = 18; not significant) (Noetel et al. 2022 quoting Sundararajan
  & Adesope).
- Mayer (2023): strongest for learners with low working-memory capacity, in system-paced lessons,
  and when the extraneous material is highly interesting rather than neutral.
- The meta-analysis is listed among reviews where low-prior-knowledge learners gained more, but the
  pooled prior-knowledge moderator across reviews was not significant.

From the press summary of the 2020 meta-analysis only (not confirmed in a read source;
raw/learning-science/sundararajan-adesope-2020-seductive-details.md):
- Worse on paper than on screen.
- Worse when the detail is placed next to a relevant, informative diagram.
- Varies by subject.

Mechanisms on offer: the detail diverts attention (supported by the 2023 Kienitz et al. study and
by eye-tracking work cited in Noetel et al. 2022); or, placed early, it primes the wrong
organising idea for what follows (the second is recalled from Harp & Mayer 1998 - unverified).
Either way the *position* matters: an irrelevant hook at the top or beside the core figure is the
worst case.

## What counts as irrelevant

The principle is easy to over-apply. A test that follows from the mechanism (ours - assumption):
a piece of content is coherent if removing it would make some later step harder to follow or to
care about *for a reason tied to the content*. So:

- A motivating question the explanation then answers: keep
  ([motivation, macro and micro](motivation-macro-and-micro.md)).
- A concrete example that the abstract statement is then built from: keep
  ([concreteness fading](concreteness-fading.md)).
- A historical aside, a pun, a stock photo of a brain, a "did you know": cut or move to an
  optional [details-on-demand](details-on-demand.md) element at the end.
- Extra precision, caveats and edge cases are *also* coherence violations for a novice, even
  though they are relevant to the topic - see
  [flagged simplification](flagged-simplification.md).

## Design implication for an explanation generator

LLMs add seductive details by default: enthusiastic openers, emoji, analogies that are not carried
through, "interesting fact" boxes, decorative hero images, gradients and icons with no referent.
A generator should:

1. Run a **deletion pass**: for each sentence, figure element and visual effect, name the later
   step it supports; delete what supports none.
2. Enforce **one job per figure** ([one diagram per concept](one-diagram-per-concept.md)): every
   mark encodes something, and nothing unrelated shares the figure's frame.
3. Put anything kept for interest **after** the core explanation and away from the main figure.
4. Treat visual polish that changes no meaning (texture, 3-D, illustration style) as neutral at
   best; never let it compete with the signal ([signaling](signaling-and-contiguity.md)).

## Disagreement to keep in view

Explainers admired in this wiki ([Kurzgesagt](../entities/kurzgesagt.md),
[Vi Hart](../entities/vi-hart.md), [Nicky Case](../entities/nicky-case.md)) use humour, character
and visual charm heavily. The experiments measure learning from short mandatory lessons; they do
not measure whether anyone would choose to start or finish the explanation. For voluntary,
self-paced reading, attention capture has a value the studies do not price (assumption). The
defensible rule is not "no charm" but "no charm that competes with the core figure for the same
glance".
