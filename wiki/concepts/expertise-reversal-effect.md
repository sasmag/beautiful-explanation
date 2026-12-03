---
title: Expertise reversal effect (why no explanation fits everyone)
type: concept
tags: [learning-science, expertise-reversal, prior-knowledge, audience, adaptivity, cognitive-load]
sources: [raw/learning-science/kalyuga-2007-expertise-reversal-effect-review.md, raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/kalyuga-expertise-reversal-effect.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/animation-meta-analyses-and-learner-control.md, raw/learning-science/barbieri-2023-worked-examples.md, raw/decision-and-tacit-knowledge/van-gog-paas-van-merrienboer-process-oriented-worked-examples.md, raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md]
updated: 2026-12-03
---
# Expertise reversal effect

**Finding.** Instructional techniques that are highly effective for novices can lose their
effect, and can even harm learning, for more knowledgeable learners (Kalyuga, Ayres, Chandler &
Sweller 2003; Kalyuga 2007).

**Mechanism** ([cognitive load theory](cognitive-load-theory.md)): guidance stands in for
schemas the novice lacks. A learner who has the schemas must still read the guidance and
reconcile it with what they know - pure extraneous load.

## Evidence

Read in full or in part on 2026-12-03:

- **Kalyuga 2007** (narrative review, not a meta-analysis): the effect is framed as redundancy -
  information that is essential for novices becomes redundant for people with the schemas.
  Longitudinal studies that trained the *same* learners from novice to expert show the reversals
  directly: the advantage of integrated or diagram-plus-narration formats disappeared and reversed;
  worked examples beat problem solving early and lost to it later (for more complex circuits);
  exploratory learning eventually overtook worked examples. Added pictures helped low-knowledge
  learners and were redundant for high-knowledge ones, but only for material with manageable
  intrinsic load (two parameters at a time). For static versus animated pictures, lower-prerequisite
  learners did better with static pictures on questions needing mental simulation; high-prerequisite
  learners were equal.
- **Pooled evidence for multimedia-design principles is mixed** (Noetel et al. 2022, overview of
  29 reviews): some reviews found larger benefits for low-prior-knowledge learners
  (Sundararajan & Adesope 2020; Kaushal & Panda 2019), others the reverse (Rey et al. 2019; Richter
  et al. 2016); the pooled prior-knowledge moderator was not significant (30 pooled effects,
  p = 0.14). The authors say the narrative reviews' expertise reversal "was not robust across
  meta-analyses" and warn of type-I error from many moderator tests.
- **Sequencing studies**: He, Fiorella & Lemons (2025) found problem-first better for *lower*
  prior-knowledge biology students and instruction-first better for higher-knowledge biochemistry
  students on near transfer, the opposite of the simple expertise-reversal prediction, with small
  effects and population confounded with prior knowledge
  (raw/learning-science/he-fiorella-lemons-2025-instruction-first-or-problem-first.md).

Not read: the 2025 meta-analysis below. (Tetzlaff, Simonsmeier, Peters & Brod; 60 studies, 176 effect sizes, about
6,000 participants) finds the effect robust across contexts and of medium size, stronger in
higher education, weaker in language and humanities content. Important asymmetry: **the benefit
of giving novices support is larger than the benefit of withholding it from experts.** Known here
only through blog summaries (raw/learning-science/kalyuga-expertise-reversal-effect.md); not
confirmed in a primary text.

Strength: well replicated as an interaction; the size for any one technique is less certain.

## What reverses

| Helps novices | For experts becomes | Status in this wiki |
|---|---|---|
| Worked examples instead of problems | slower than just solving | [worked examples](worked-examples-and-fading.md); confirmed in Kalyuga 2007 (longitudinal studies, electrical-circuit tasks) |
| Explanatory text integrated into the diagram | redundant clutter | [signaling and contiguity](signaling-and-contiguity.md); confirmed in Kalyuga 2007 for integrated diagram-plus-text formats after training |
| Step-by-step segmentation, pre-taught vocabulary | tedious | assumption |
| Fixed linear path | constraint; experts profit from control over pace, order, selection | learner-control chapter, see [interactivity evidence](learner-control-and-interactivity-evidence.md) |
| Concrete instances before the general statement | detour | partly confirmed: added iconic pictures redundant for high-knowledge learners (Kalyuga 2007); the specific "concrete before general" case is assumption |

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
   readers, and doubles as a [prediction prompt](prediction-before-reveal.md). Precedent: Kalyuga
   (2007) describes a rapid diagnostic in which a learner sees a task briefly and indicates the
   first solution step, correlating with traditional knowledge tests; the use as a router on an
   explanation page is untested (assumption).
6. **Evaluation consequence**: test generated explanations on readers of the intended level. An
   expert reviewer's judgement of clarity is biased in both directions - they fill gaps a novice
   cannot, and are annoyed by scaffolding a novice needs.

## Relation to practitioner knowledge

This is the experimental form of the "curse of knowledge" discussed under
[concrete before abstract](concrete-before-abstract.md), and the justification for multi-level
explanations (the same idea at several difficulty levels).

## Reversal in action knowledge

Added 2026-12-03 from the action-knowledge strands. The same pattern appears where the target is doing, not
understanding:

- **Process information** (the "why" and strategy behind each step of an example) helped early in troubleshooting
  training and became redundant later, hampering efficiency; start process-oriented, switch to product-oriented
  ([van Gog, Paas & van Merrienboer](../../raw/decision-and-tacit-knowledge/van-gog-paas-van-merrienboer-process-oriented-worked-examples.md);
  [process-oriented worked examples](worked-examples-and-fading.md#process-oriented-worked-examples)).
- **Models and examples**: correct plus incorrect solutions helped far transfer for learners with higher prior knowledge,
  correct-only was better for low prior knowledge (Grosse & Renkl); weak learners learned more from weak models, better
  learners from good ones (Braaksma et al.); mentally rehearsing a procedure helps learners with prior knowledge and
  harms those without - all as reviewed by [van Gog & Rummel 2010](../../raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md).
- **Errors in training**: error management training helped more on adaptive than on analogical transfer; the wiki's
  [error management](error-management-and-learning-from-errors.md) page records that novices may need guidance first
  (assumption about sequencing).
- **Support fading** is built into [4C/ID](four-component-instructional-design.md): worked-out solution, completion task,
  whole task within each task class; procedural information is reduced on later tasks.
- **Perform now vs learn for later**: experts need a checklist or reference, novices a tutorial
  ([perform now vs learn for later](perform-now-versus-learn-for-later.md)).
