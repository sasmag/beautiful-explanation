---
title: Cognitive Theory of Multimedia Learning (Mayer's principles, with effect sizes)
type: concept
tags: [learning-science, multimedia, mayer, design-principles, effect-sizes, checklist]
sources: [raw/learning-science/mayer-2017-using-multimedia-for-e-learning.md, raw/learning-science/mayer-2021-principle-tables-secondary.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md, raw/learning-science/principle-specific-meta-analyses.md, raw/learning-science/clark-paivio-1991-dual-coding.md, raw/learning-science/sweller-2019-cognitive-load-theory.md]
updated: 2026-12-02
---
# Cognitive Theory of Multimedia Learning (CTML)

[Richard Mayer](../entities/richard-mayer.md)'s theory of how people learn from words and
pictures together, and the list of design principles he derived from roughly three decades of
controlled experiments. It is the closest thing the field has to a tested rule set for visual
explanations.

**Sourcing warning.** No primary text could be opened in this session; every number on this page
comes from abstracts and table excerpts shown in search results. The numbers disagree between
Mayer's own tallies; the disagreement is shown, not resolved.

## The theory in five lines

1. **Dual channels** - separate channels process visual/pictorial and auditory/verbal material
   (the link to [dual coding](dual-coding-theory.md)).
2. **Limited capacity** - each channel can hold only a little at once (the link to
   [cognitive load theory](cognitive-load-theory.md)).
3. **Active processing** - learning requires the learner to *select* relevant words and images,
   *organise* each into a coherent model, and *integrate* the two with each other and with prior
   knowledge.

(These three assumptions and the select-organise-integrate sequence are the standard statement of
the theory; they were not re-read from a primary source in this session - unverified.)

Design then has three jobs, which is how Mayer groups his principles
(raw/learning-science/mayer-2017-using-multimedia-for-e-learning.md):

- **Reduce extraneous processing** - processing that does not serve the instructional goal.
- **Manage essential processing** - the processing needed to represent the material at all.
- **Foster generative processing** - the processing aimed at making sense of it.

## The principles and their numbers

Median Cohen's d from Mayer's 2017 review, next to other figures found. "k/n" means k positive
results in n experimental tests.

| Principle | What to do | Mayer 2017 | Other Mayer tallies | Independent meta-analyses |
|---|---|---|---|---|
| Multimedia | Words + graphics, not words alone | 1.67 (5 tests) | 1.35 (13/13); 1.39 (11 tests, 2009) | g = 0.39 in a meta-analysis of Mayer's own studies |
| Coherence | Remove interesting-but-irrelevant words, pictures, sounds | 0.70 | 0.86 (23/23, or 18/19) | negative effect of seductive details across 58 studies |
| Signaling | Highlight the essential material and its organisation | 0.46 (unverified; a re-check of the 2017 abstract found 0.46 only for pre-training) | 0.41 (24/28); 0.70 (26/28) | d = 0.38 (Alpizar et al. 2020) |
| Redundancy | Do not duplicate narration as on-screen text | 0.87 (unverified) | 0.10 (8/12) | "verbal redundancy" robust in Noetel et al. |
| Spatial contiguity | Put words next to the part of the picture they describe | 0.79 (unverified) | - | g = 0.63 (58 comparisons; Schroeder & Cenkci 2018, confirmed) |
| Temporal contiguity | Present corresponding words and pictures at the same time | 1.30 | - | among the largest in Noetel et al. |
| Segmenting | Break the lesson into learner-paced parts | 0.70 | 0.82 (9 tests) | small-to-medium (88 comparisons) |
| Pre-training | Teach names and properties of key components first | 0.46 | 0.78 (10/10) | - |
| Modality | Spoken rather than printed words with graphics | 0.72 | - | d about 0.43, system-paced only |
| Personalization | Conversational style ("you", "your") | 0.79 | - | robust in Noetel et al. |
| Voice | Human rather than machine voice | 0.74 | 0.78 | - |
| Embodiment | On-screen agent uses human-like gesture | 0.36 | - | - |

Sources for the last two columns: raw/learning-science/mayer-2021-principle-tables-secondary.md,
raw/learning-science/principle-specific-meta-analyses.md,
raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md,
raw/learning-science/sundararajan-adesope-2020-seductive-details.md.

Detail pages: [coherence and seductive details](coherence-and-seductive-details.md),
[signaling and contiguity](signaling-and-contiguity.md),
[segmenting and pre-training](segmenting-and-pre-training.md).

## How strong is this evidence?

- **Direction: strong.** Nearly every principle is positive in the large majority of Mayer's
  tests, and an overview of 29 reviews (1,189 studies) finds 11 design principles with significant
  positive pooled effects.
- **Magnitude: about half of what the medians suggest.** A meta-analysis restricted to studies
  with Mayer as an author (92 articles, 181 studies, 1990-2022) finds an overall g = 0.37, with a
  small decline per publication year, and every moderator tested significant. Mayer's medians are
  vote-count medians over selected experiments, typically short lessons with immediate tests
  (the last clause is an assumption about the study base).
- **Internal inconsistency.** Redundancy moves from 0.87 to 0.10 and pre-training from 0.46 to
  0.78 between Mayer's own tallies. Quote a range or the independent figure, never one number.

## Boundary conditions that matter for our formats

- **Self-paced reduces everything.** Good multimedia design mattered more in system-paced settings
  (lectures, video) than in self-paced ones (web pages) and more for complex material (Noetel et
  al.). An interactive HTML page is self-paced: expect the principles to prevent damage rather
  than produce large gains.
- **Modality does not transfer.** The advantage of narration over on-screen text appears mainly
  under system pacing and can reverse when readers control the pace
  (raw/learning-science/principle-specific-meta-analyses.md). For silent pages and static
  graphics, printed text is fine - the principles that then carry the weight are spatial
  contiguity and signaling.
- **Prior knowledge reverses several principles** - see the
  [expertise reversal effect](expertise-reversal-effect.md).
- **Voice, embodiment, temporal contiguity** concern narration and on-screen agents and are out of
  scope for our target formats, except on presented slides.

## Design implication for an explanation generator

Use the principles as a **lint pass on a draft**, in this order of payoff for self-paced visual
output (ordering is our judgement - assumption):

1. Is there a graphic at all for each idea that has spatial, structural or process content?
   (multimedia)
2. Does every label sit on or beside what it names - no legend, no "see figure 3"? (spatial
   contiguity)
3. Is anything on the page there only because it is interesting? Cut it. (coherence)
4. Is the one thing to look at in each figure visually marked, and the structure of the page
   visible in headings? (signaling)
5. Is the content cut into steps the reader advances through, each small enough to hold in mind?
   (segmenting)
6. Are the names of the parts introduced before the process that uses them? (pre-training)
7. Is the prose addressed to "you"? (personalization)

Then apply the things CTML is weakest on - making the reader *do* something
([ICAP](icap-framework.md), [self-explanation](self-explanation.md),
[retrieval practice](retrieval-practice-and-desirable-difficulties.md)) and handling wrong prior
ideas ([refutation](refutation-text-and-conceptual-change.md)).

## Tension with practitioner craft

Craft sources in this wiki value hooks, humour and story
([motivation, macro and micro](motivation-macro-and-micro.md)); the coherence principle counts
such material as a cost. The reconciliation used on the
[coherence page](coherence-and-seductive-details.md) - keep only motivating material that is *on
the causal path* of the explanation - is ours, not the literature's (assumption).
