---
title: Coherence principle and the seductive details effect
type: concept
tags: [learning-science, coherence, seductive-details, decoration, editing, mayer]
sources: [raw/learning-science/sundararajan-adesope-2020-seductive-details.md, raw/learning-science/mayer-2017-using-multimedia-for-e-learning.md, raw/learning-science/mayer-2021-principle-tables-secondary.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md, raw/learning-science/animation-meta-analyses-and-learner-control.md]
updated: 2026-12-02
---
# Coherence principle and the seductive details effect

**Finding.** People learn more from an explanation when interesting but irrelevant material is
left out. "Seductive details" are the things that fail this test: the amusing anecdote, the
striking photo, the fun fact, background music, the decorative illustration.

## Evidence

- Mayer's coherence principle: median d = 0.70 (2017 review) or 0.86 with 23 of 23 (or 18 of 19)
  tests positive in later tallies
  (raw/learning-science/mayer-2021-principle-tables-secondary.md).
- Independent meta-analysis (Sundararajan & Adesope 2020): 58 studies, more than 7,500 learners -
  those given seductive details scored lower. The pooled effect size could not be read in this
  session. A 2026 meta-analysis over 50 studies (about 20,900 students; Educational Psychology Review, per a EurekAlert release and a conference abstract, not the paper) reports a significant but small negative effect, Hedges g = -0.16, with extraneous load as the main mediator.
- Coherence / removal of seductive details is among the robust principles in the overview of 29
  reviews (Noetel et al.).
- Parallel result for pictures in motion: animation helped when it was *representational*
  (d = 0.40) rather than decorational (Hoffler & Leutner 2007).

Strength: direction well established; size contested (large in Mayer's lab studies, small in the
broadest pooling).

## Boundary conditions

From the press summary of the 2020 meta-analysis
(raw/learning-science/sundararajan-adesope-2020-seductive-details.md):

- Worse on paper than on screen.
- Worse when the detail is placed next to a relevant, informative diagram.
- Worse when the detail is static and constantly present (an image or joke that stays on the
  page) than when it passes.
- Varies by subject; prior knowledge is an open moderator.

Mechanisms on offer: the detail diverts attention; or, placed early, it primes the wrong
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
