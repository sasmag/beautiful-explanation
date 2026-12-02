---
title: Expertise reversal effect (why no explanation fits everyone)
type: concept
tags: [learning-science, expertise-reversal, prior-knowledge, audience, adaptivity, cognitive-load]
sources: [raw/learning-science/kalyuga-expertise-reversal-effect.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/animation-meta-analyses-and-learner-control.md, raw/learning-science/barbieri-2023-worked-examples.md]
updated: 2026-12-02
---
# Expertise reversal effect

**Finding.** Instructional techniques that are highly effective for novices can lose their
effect, and can even harm learning, for more knowledgeable learners (Kalyuga, Ayres, Chandler &
Sweller 2003; Kalyuga 2007).

**Mechanism** ([cognitive load theory](cognitive-load-theory.md)): guidance stands in for
schemas the novice lacks. A learner who has the schemas must still read the guidance and
reconcile it with what they know - pure extraneous load.

## Evidence

A 2025 meta-analysis (Tetzlaff, Simonsmeier, Peters & Brod; 60 studies, 176 effect sizes, about
6,000 participants) finds the effect robust across contexts and of medium size, stronger in
higher education, weaker in language and humanities content. Important asymmetry: **the benefit
of giving novices support is larger than the benefit of withholding it from experts.** Known here
only through blog summaries (raw/learning-science/kalyuga-expertise-reversal-effect.md).

Strength: well replicated as an interaction; the size for any one technique is less certain.

## What reverses

| Helps novices | For experts becomes | Status in this wiki |
|---|---|---|
| Worked examples instead of problems | slower than just solving | [worked examples](worked-examples-and-fading.md); specifics unverified |
| Explanatory text integrated into the diagram | redundant clutter | [signaling and contiguity](signaling-and-contiguity.md); unverified |
| Step-by-step segmentation, pre-taught vocabulary | tedious | assumption |
| Fixed linear path | constraint; experts profit from control over pace, order, selection | learner-control chapter, see [interactivity evidence](learner-control-and-interactivity-evidence.md) |
| Concrete instances before the general statement | detour | assumption |

"Expert" here means *relative to this content*: a physicist is a novice for a page on immunology.

## Boundary conditions

- It is an interaction with prior knowledge of the specific content, not with general ability or
  with claimed "learning styles".
- The reversal needs the support to be *unavoidable*. Optional support costs an expert almost
  nothing (assumption, but it follows from the mechanism).

## Design implication for an explanation generator

1. **Audience is a required input.** A generator that takes only a text and no reader model can
   at best produce a novice version. Ask, or infer from the request, what the reader already
   knows ([audience-specific explanation](audience-specific-explanation.md)).
2. **When unknown, err toward support** - the asymmetry above says under-supporting a novice
   costs more than over-supporting an expert.
3. **Make support collapsible rather than absent.** Novice-layer material (definitions, the
   worked first example, step annotations) goes into skippable units: "skip if you know X"
   links, collapsed prerequisites, [details on demand](details-on-demand.md). This is the cheap
   substitute for true adaptivity.
4. **Offer a fast path**: a one-paragraph statement plus the key figure at the top, for readers
   who only need the delta.
5. **A one-question diagnostic** at the start ("which of these would you predict?") can route
   readers, and doubles as a [prediction prompt](prediction-before-reveal.md) (assumption: not
   tested in the sources).
6. **Evaluation consequence**: test generated explanations on readers of the intended level. An
   expert reviewer's judgement of clarity is biased in both directions - they fill gaps a novice
   cannot, and are annoyed by scaffolding a novice needs.

## Relation to practitioner knowledge

This is the experimental form of the "curse of knowledge" discussed under
[concrete before abstract](concrete-before-abstract.md), and the justification for multi-level
explanations (the same idea at several difficulty levels).
