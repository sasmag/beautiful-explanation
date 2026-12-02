---
title: "Strand overview: learning science"
type: synthesis
tags: [learning-science, strand-overview, evidence, design-principles, open-questions]
sources: [raw/learning-science/mayer-2017-using-multimedia-for-e-learning.md, raw/learning-science/mayer-2021-principle-tables-secondary.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md, raw/learning-science/principle-specific-meta-analyses.md, raw/learning-science/tversky-2002-animation-can-it-facilitate.md, raw/learning-science/animation-meta-analyses-and-learner-control.md, raw/learning-science/chi-wylie-2014-icap-framework.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/kalyuga-expertise-reversal-effect.md, raw/learning-science/sundararajan-adesope-2020-seductive-details.md, raw/learning-science/fyfe-2014-concreteness-fading.md, raw/learning-science/bisra-2018-self-explanation-and-chi-1994.md, raw/learning-science/dunlosky-2013-effective-learning-techniques.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/learning-science/refutation-text-meta-analyses-and-conceptual-change.md, raw/learning-science/barbieri-2023-worked-examples.md, raw/learning-science/clark-paivio-1991-dual-coding.md]
updated: 2026-12-02
---
# Strand overview: learning science

What controlled research on learning says about making explanations, and what an explanation
generator should take from it.

## Read this first: how far to trust this strand

**No primary source could be opened in this session.** The sandbox could reach none of the
publisher, repository or university hosts (among them pmc.ncbi.nlm.nih.gov, link.springer.com,
hci.stanford.edu, chilab.asu.edu, www.unh.edu, www.cambridge.org, core.ac.uk, en.wikipedia.org).
All seventeen raw notes are marked `fetched: search-snippets-only`: they rest on abstracts and
excerpts returned by web search. Consequences:

- Bibliographic data, headline findings and the effect sizes quoted are as shown in those
  excerpts; they are probably right but were not read in context.
- Mechanisms, boundary conditions and definitions are often marked `(unverified)` on the pages -
  that marks standard textbook knowledge the agent recalled but could not check.
- No verbatim quotes are used beyond one abstract fragment.

A re-ingest with network access to the open-access items (Sweller et al. 2019; Tversky et al.
2002; Chi & Wylie 2014; the PMC Mayer review; Schroeder & Kucera 2022; Barbieri et al. 2023)
should be the first follow-up.

## What this strand teaches, in one paragraph

The research does not tell you how to find a beautiful idea for a picture; the craft strands do
that. It tells you three other things. **First**, a small set of presentation rules reliably
prevents damage - put words on the picture, mark what matters, cut what does not, pace in
steps, name the parts first. **Second**, presentation is the smaller half: the larger and
better-evidenced effects come from what the reader is made to *do* - predict, explain, retrieve -
and from confronting what the reader *already wrongly believes*. **Third**, almost every rule
depends on what the reader knows; there is no audience-free best explanation.

## The evidence at a glance

| Finding | Best available number | Confidence | Page |
|---|---|---|---|
| Words + representational graphics beat words alone | d 1.35-1.67 (Mayer); g 0.39 (independent pooling of his studies) | direction high, size uncertain | [CTML](../concepts/cognitive-theory-of-multimedia-learning.md), [dual coding](../concepts/dual-coding-theory.md) |
| Spatial contiguity | g 0.63, 58 comparisons | high | [signaling and contiguity](../concepts/signaling-and-contiguity.md) |
| Signaling | d 0.38-0.70 | high | same |
| Coherence / no seductive details | d 0.70-0.86 (Mayer); negative effect in 58 studies; "small" in a 2026 pooling | direction high | [coherence](../concepts/coherence-and-seductive-details.md) |
| Segmenting (learner-paced steps) | d 0.70-0.82 (Mayer); small-to-medium over 88 comparisons | high | [segmenting and pre-training](../concepts/segmenting-and-pre-training.md) |
| Pre-training | d 0.46-0.78 (Mayer only) | medium | same |
| Modality (narration) | d about 0.43, system-paced only; may reverse self-paced | not applicable to our formats | same |
| Worked examples | g 0.48 (mathematics) | high for procedures | [worked examples](../concepts/worked-examples-and-fading.md) |
| Expertise reversal | medium, 60 studies | high as an interaction | [expertise reversal](../concepts/expertise-reversal-effect.md) |
| Self-explanation prompts | g 0.55 | medium-high | [self-explanation](../concepts/self-explanation.md) |
| Practice testing | g 0.50-0.70 | high | [retrieval practice](../concepts/retrieval-practice-and-desirable-difficulties.md) |
| Refutation of misconceptions | g 0.41; pre-registered replication at meta-analytic level | high | [refutation](../concepts/refutation-text-and-conceptual-change.md) |
| Animation over static | g 0.23-0.37; more when motion is the content | medium | [animation vs static](../concepts/animation-versus-static-graphics.md) |
| Concreteness fading | systematic review, no pooled size | medium | [concreteness fading](../concepts/concreteness-fading.md) |
| ICAP ordering | re-classification of prior studies; one contrary test | medium for C > P, low for A > P | [ICAP](../concepts/icap-framework.md) |
| Free learner control / exploration | equivocal | low | [interactivity evidence](../concepts/learner-control-and-interactivity-evidence.md) |

A calibration that applies to the whole table: independently pooled effects in this field
cluster around g = 0.2-0.6. Anything quoted above 0.8 is a median from a single research
programme.

## Strongest transferable techniques

Ordered by (evidence x ease of mechanising in a generator); the ordering is our judgement.

1. **Labels on the object, never in a legend.** Checkable on generated SVG/HTML.
2. **One emphasis per view.** One accent colour that means "look here"; everything else muted.
3. **Deletion pass.** Remove every sentence, mark and effect that no later step depends on;
   LLM-typical enthusiasm, fun facts and decorative imagery go first.
4. **Cast, then play.** A labelled overview of the parts, then the process as reader-advanced
   steps over the same figure, one change per step.
5. **Stills over motion.** Key-frame panels with the change marked; scrubber only when motion
   is the content.
6. **Concrete, iconic, symbolic - visibly morphing into each other**, then a second instance.
7. **Worked example, then a backward-faded twin.**
8. **Predict before reveal, with misconceptions as the wrong options**; then refute explicitly
   and say why the wrong idea is tempting.
9. **One "why does this follow?" prompt per section**, structured rather than open, with the
   intended answer shown.
10. **Close with recall questions, not a summary**; supply material for a later revisit.
11. **Audience parameter + collapsible support**: novice scaffolding present but skippable;
    when the audience is unknown, err toward support.
12. **Judge interactions by the reader's output** (ICAP): pacing always; commit-and-feedback at
    load-bearing points; bare manipulation only with a goal.

## A two-layer model for the generator

The findings sort into two layers that should be built and evaluated separately (our synthesis -
assumption):

- **Layer 1, presentation hygiene** (Mayer, Sweller, Tversky): contiguity, signaling, coherence,
  segmenting, pre-training, congruence, apprehension. Goal: nothing between the reader and the
  idea. Mostly checkable by rules on the output. Expected gain on self-paced pages: modest, but
  failures here are what make an explanation feel ugly and confusing.
- **Layer 2, cognitive engagement** (Chi, Bjork, the refutation literature): prediction,
  self-explanation, retrieval, refutation, fading. Goal: the reader's own model changes and
  stays changed. Requires knowing the audience and its misconceptions. Expected gain: larger
  and more durable - and it makes the explanation feel *harder*.

"Beautiful" in the owner's sense lives mostly in layer 1 plus the craft strands' choice of
representation. "Works" lives substantially in layer 2. A generator should be able to emit
layer 1 alone (a clean static explainer) and layer 1 + 2 (a lesson).

## Disagreements between sources

1. **Ease versus effort.** Cognitive load theory and Mayer's "reduce extraneous processing" push
   toward minimal effort; desirable difficulties, productive failure
   ([problem before instruction](../concepts/problem-before-instruction.md)) and Muller's
   misconception videos show that the versions rated clearer can teach less. Working
   reconciliation: minimise effort of *decoding*, add effort of *generating* - not stated
   jointly by any source read here.
2. **Example first or problem first.** The worked-example literature (g = 0.48) says show the
   solution to novices; productive failure says let them try first. Possibly different outcomes
   (procedural versus conceptual); unresolved.
3. **Self-explanation prompts inside worked examples.** Positive overall (g = 0.55) and in
   Atkinson et al. 2003; negative as a moderator in Barbieri et al. 2023.
4. **How big are Mayer's effects?** His medians (0.4-1.7) versus g = 0.37 for a pooling of his
   own studies, with decline over time; and his tallies disagree with each other (redundancy
   0.87 versus 0.10).
5. **Animation.** Tversky et al. 2002: no demonstrated benefit once conditions are equivalent.
   Later meta-analyses: small real benefit, larger for learning the specifics of change.
6. **Does control help?** Tversky hypothesises interactivity rescues animation; reviews of
   learner control find equivocal evidence; ICAP ranks mere manipulation low.
7. **Recall versus recognition questions.** Rowland 2014 favours recall; Adesope et al. 2017
   find multiple choice at least as good.
8. **What a misconception is.** Coherent wrong theories and category errors (Chi) versus
   fragmented intuitions (diSessa). Changes whether one refutation suffices.
9. **Coherence versus charm.** The seductive-details literature against the humour, story and
   visual delight that the best practitioners in the other strands use on purpose. The lab
   studies do not measure whether a voluntary reader starts, finishes or shares.
10. **Dual coding as theory.** Robust regularities, contested mechanism; and learner-generated
    imagery rates low in Dunlosky et al.

## How this strand relates to the others

- It *supports with numbers*: [misconceptions first](../concepts/misconceptions-first.md),
  [prediction before reveal](../concepts/prediction-before-reveal.md),
  [concrete before abstract](../concepts/concrete-before-abstract.md),
  [progressive construction](../concepts/progressive-construction.md) (segmenting),
  [static-first visual storytelling](../concepts/static-first-visual-storytelling.md),
  [interaction as a cost](../concepts/interaction-as-a-cost.md).
- It *constrains*: the open-ended sandbox end of
  [explorable explanations](../concepts/explorable-explanation.md) (novices need goals), and
  decorative richness.
- It is *silent on*: how to find the right representation, narrative voice, aesthetics,
  motivation to start reading - the substance of the craft strands.

## Open questions

1. Do the multimedia principles hold, and at what size, for **self-paced interactive web
   articles** read voluntarily? Noetel et al. suggest smaller effects in self-paced settings; no
   study of explorables against equally good static versions was found.
2. What is the **pooled effect of manipulable simulations** for novices, with and without
   guidance? Not retrieved in this session.
3. Can **beauty/visual polish** be separated from seductive detail experimentally - is there
   research on aesthetics and learning ("emotional design")? Not searched; candidate strand.
4. Where exactly should **self-explanation prompts** go, and how many, before they cost more
   than they give?
5. How well can an LLM **predict real misconceptions** for a topic and audience, as opposed to
   plausible-sounding ones? Needs a check against concept inventories.
6. Does a **dialogue with an LLM** about an explanation count as ICAP-interactive, and does it
   show the predicted advantage?
7. How should a generator **estimate reader expertise** cheaply - one diagnostic question,
   self-report, or inferring from the request?
8. The per-principle effect sizes in Noetel et al., the identity and details of the contrary
   ICAP experiment, the pooled seductive-details effect, and the authorship of the Mayer
   meta-analysis are **gaps in our notes** to fill on re-ingest.
9. Not covered in this strand at all: learning from **comparison / contrasting cases and
   analogies** (structure mapping), the evidence on **learner-generated drawing**, sub-goal
   labelling, and Tversky's wider work on diagram semantics.
