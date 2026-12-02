---
title: Interactivity and learner control - what the evidence supports
type: concept
tags: [learning-science, interactivity, learner-control, pacing, evidence, icap]
sources: [raw/learning-science/animation-meta-analyses-and-learner-control.md, raw/learning-science/tversky-2002-animation-can-it-facilitate.md, raw/learning-science/chi-wylie-2014-icap-framework.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md, raw/learning-science/principle-specific-meta-analyses.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/learning-science/kalyuga-expertise-reversal-effect.md]
updated: 2026-12-02
---
# Interactivity and learner control - what the evidence supports

"Interactive" covers at least four different things, and the evidence for them differs sharply.
This page separates them. It complements the practitioner arguments in
[interaction as a cost](interaction-as-a-cost.md) and
[cost of interactivity](cost-of-interactivity.md) and the catalogue in
[interaction vocabulary](interaction-vocabulary.md).

## Four kinds of interactivity, ranked by evidence

| Kind | Example | Evidence | Verdict |
|---|---|---|---|
| **1. Pacing control** | "continue" after each segment; scroll steps | [Segmenting](segmenting-and-pre-training.md): Mayer d about 0.7-0.8; independent meta-analysis small-to-medium over 88 comparisons | Supported. Cheap. Default on. |
| **2. Response with feedback** | predict, answer, explain, then see the result | [Self-explanation](self-explanation.md) g = 0.55; practice testing g = 0.5-0.7; refutation after a wrong prediction | Best supported. This is where interactivity pays. |
| **3. Manipulation / exploration** | sliders, draggable parameters, simulations | No pooled estimate was retrieved in this session. [ICAP](icap-framework.md) classes bare manipulation as merely "active"; Tversky et al. *hypothesise* benefits of control over speed and viewpoint | Unproven as such; depends on whether the reader has a goal. |
| **4. Navigation / selection control** | free order, hypertext, choose-your-path | Reviews describe evidence as equivocal; helps learners with high prior knowledge given orienting support | Conditional. Off by default for novices. |

## Details

**Pacing.** The founding manipulation was minimal - a narrated animation paused until the learner
clicked ([segmenting](segmenting-and-pre-training.md)). A critical review notes that this was a
very rudimentary form of learner control and that research has not produced uniform evidence
for benefits of richer control in animations. In one animation meta-analysis the effect for
system-paced animation was g = 0.309 against 0.226 overall; the learner-paced figure was not
seen, so this is weak evidence either way.

**Why design quality matters less when the reader controls pace.** The overview of 29 reviews
finds multimedia design principles matter more in system-paced than in self-paced environments
(raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md). Self-pacing is itself a
compensation mechanism: readers slow down where the design is poor (assumption). This is an argument *for*
self-paced formats and a reason not to expect large measured gains from further polish.

**Exploration needs a goal.** Free manipulation asks novices to design their own experiments -
the unguided problem solving that [cognitive load theory](cognitive-load-theory.md) warns
against. The practitioner sources reach the same conclusion from experience: guide first, open
up afterwards ([martini glass structure](martini-glass-structure.md),
[explorable narrative structure](explorable-narrative-structure.md)). Evidence that guided
simulation beats unguided is widely cited but was not retrieved here (unverified).

**Navigation freedom** interacts with expertise
([expertise reversal effect](expertise-reversal-effect.md)): the handbook chapter on the learner
control principle says control over pace, sequence and selection helps when prior knowledge is
high and orientation aids are provided, and that there is little evidence for broader claims.

**Confounds in "interactive is better" claims.** Tversky, Morrison & Betrancourt showed that
early pro-animation results were really interactivity or prediction effects. The same caution
applies in reverse: when an interactive article outperforms a static one, check whether the
interactive version also contained questions, feedback or simply more information.

## Evidence gaps

- No controlled comparison of explorable explanations against equally well-made static versions
  was found in this strand (compare the same gap noted in
  [cost of interactivity](cost-of-interactivity.md)).
- Most studies use mandatory lab lessons; voluntary engagement, completion and return visits -
  where interactive pieces may have their real advantage - are not measured (assumption).

## Design implication for an explanation generator

A decision rule for each candidate interactive element:

1. **Is it pacing?** Include it (step/scroll/next).
2. **Does the reader commit to an answer and get feedback?** Include it at load-bearing points
   ([prediction before reveal](prediction-before-reveal.md)).
3. **Is it manipulation?** Include only with an explicit goal or question attached, *and* only
   if the relation being explored has more states than three or four stills can show. Otherwise
   render small multiples.
4. **Is it navigation freedom?** Offer as an escape hatch (table of contents, skip links), not
   as the main path.
5. **Fallback requirement**: the explanation must be complete with every widget left untouched
   ([static-first visual storytelling](static-first-visual-storytelling.md)). Readers who do
   not interact (most of them, according to newsroom reports in the data-storytelling strand;
   not checked here) then still get rule-1 and passive value.
