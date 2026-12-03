---
title: Cognitive accessibility for explanations (COGA, dyslexia, density, curb-cut evidence)
type: concept
tags: [accessibility, cognitive, dyslexia, coga, evidence, density]
sources: [raw/accessible-and-inclusive-explanations/w3c-coga-making-content-usable.md, raw/accessible-and-inclusive-explanations/wery-diliberto-2017-opendyslexic.md, raw/accessible-and-inclusive-explanations/gernsbacher-2015-captions-and-curb-cut.md, raw/accessible-and-inclusive-explanations/netzwerk-leichte-sprache-regelwerk.md, raw/accessible-and-inclusive-explanations/chartability-workbook.md]
updated: 2026-12-02
---
# Cognitive accessibility for explanations

**Principle.** W3C's COGA note (2021) organises the field in eight objectives: understand what things are and how to use
them; find what you need; clear content; avoid and correct mistakes; help users focus; do not rely on memory; provide help;
support adaptation. Most patterns coincide with explanation craft already in this wiki.

## Where COGA agrees with the learning-science pages
| COGA pattern | Wiki page |
|---|---|
| Aim first in each chunk; one topic per paragraph | [answer-first](answer-first-structures.md) |
| Chunk media; short labelled pieces | [segmenting](segmenting-and-pre-training.md) |
| Concrete terms; explain implied content | [concrete before abstract](concrete-before-abstract.md) |
| White space around chunks | [signaling and contiguity](signaling-and-contiguity.md), [layering](layering-and-separation.md) |
| Help users focus; do not move content unasked | [coherence](coherence-and-seductive-details.md), [cost of interactivity](cost-of-interactivity.md) |
| Alternative content for complex information: summaries, charts, symbols, in one action, clearly supplementary, with "guided interpretation" | [describing figures](describing-explanatory-figures.md), [details on demand](details-on-demand.md) |

## Where it pulls against them
- **Metaphor and analogy.** COGA: no metaphors without explanation. Explanations lean on them. Rule: state the mapping
  explicitly beside the figure ([limited analogy](limited-analogy-and-visual-metaphor.md)).
- **Coined terms.** COGA: do not invent words or give words new meanings. Explanations name new things. Rule: define at first
  use, one click away, and keep the name constant.
- **Density.** [Chartability](../entities/chartability.md) has "data density inappropriate" as a critical failure and "numbers not human-readable". The
  cognitive-load literature agrees on removing extraneous material ([coherence](coherence-and-seductive-details.md)); but
  for experts, segmenting and scaffolds can become a cost ([expertise reversal](expertise-reversal-effect.md)). Therefore
  offer density as a user control (detail level) rather than one fixed setting (assumption).
- **Segmenting vs. fragmentation.** More chunks means more navigation; COGA wants chunks *addressable* (own URI) so people
  can return.

## Dyslexia and typography: what evidence says
Wery and Diliberto (2017; 12 children, small single-subject study): OpenDyslexic gave no gain over Arial or Times New
Roman, nobody preferred it, comprehension unmeasured. Secondary summaries point the same way, one thesis reports a
possible benefit (mixed). The usable rules are plain: a plain sans-serif face, 14 pt+ for easy-read, line spacing 1.5,
left-aligned, no justification, no all caps or long italics (Leichte G1-G4, G11; Microsoft slides guidance). Do not ship a
special "dyslexia font" as an accessibility feature; honour user style overrides and text-spacing changes (Chartability
critical test "user style changes not respected"). British Dyslexia Association guidance could not be fetched here
(open question). See [typography for long-form reading](typography-for-long-form-reading.md).

## Does accessible design help everyone? (curb-cut evidence)
Honest status: the claim is plausible and often repeated, but only partially evidenced. Gernsbacher (2015) argues that
captions help all viewers (comprehension, attention, memory) citing "more than 100" studies; a critic notes the studies are
mostly non-native, non-neurotypical or college samples and finds no objective same-language K-12 data (secondary, paper
unread). For visible long descriptions, plain language or text-figure duality in explanatory graphics, **no direct study was
found**. The most defensible mechanism is redundancy across modalities, which fits [dual coding](dual-coding-theory.md) and
the [multimedia principles](cognitive-theory-of-multimedia-learning.md), but the redundancy principle can also *hurt* when
identical text is read aloud over text (not tested here). Cost side: more text on screen, a second rendering path, and
authoring time (see [cost of interactivity](cost-of-interactivity.md)). Treat curb-cut as a hypothesis for A/B testing
(assumption).

## Generating it from text
Add to the plan: level of the reader's prior knowledge; glossary of coined terms; a "what this means" sentence next to every
figure; detail-level switch; no motion without a control. Verify with [accessibility checks](accessibility-checks-for-generated-explanations.md).
