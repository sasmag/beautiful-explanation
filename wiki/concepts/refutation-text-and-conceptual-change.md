---
title: Refutation text and conceptual change (prior knowledge that is wrong)
type: concept
tags: [learning-science, misconceptions, refutation, conceptual-change, prior-knowledge, chi]
sources: [raw/learning-science/schroeder-kucera-2022-refutation-text-meta-analysis.md, raw/learning-science/refutation-text-meta-analyses-and-conceptual-change.md, raw/visual-math-craft/muller-2008-misconceptions-in-multimedia.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/learning-science/bisra-2018-self-explanation-and-chi-1994.md]
updated: 2026-12-03
---
# Refutation text and conceptual change

Most of the principles in this strand treat the reader as lacking knowledge. Often the reader
instead *has* knowledge that is wrong, and a clear correct explanation slides off it. This page
gives the research base for the practitioner rule
[misconceptions first](misconceptions-first.md).

## Refutation text

**Form.** Three parts, in order:
1. State the common misconception ("Many people think seasons happen because Earth is closer to
   the Sun in summer").
2. Say explicitly that it is wrong.
3. Give the correct explanation - ideally one that also accounts for why the wrong idea is
   tempting.

(The example is ours.)

**Evidence.**
- Meta-analysis (Schroeder & Kucera 2022, read in full): 44 comparisons from 33 studies, n = 3,869,
  g = 0.41 [0.30, 0.51] over other conditions (expository, narrative and others did not differ),
  heterogeneity I2 about 61%. **Correcting for possible publication bias (trim and fill) lowers it
  to g = 0.28 [0.16, 0.39]**; the authors judge bias not a substantial concern, but the lower figure
  is the safer planning number. The studies are mostly science topics read as text with university
  students; no moderator was significant (domain, age, length, reading level, test timing, media,
  prior knowledge - rarely reported), and **adding images made no detectable difference** (the
  authors expected one from the multimedia principle). Only two studies tested after more than a
  month; both still found an advantage.
- Pre-registered meta-analysis (Danielson et al. 2024): 76 studies, 294 effect sizes including
  unpublished ones; a consistent significant advantage; none of the tested moderators changed it.
- Muller's video experiments (other strand): videos that voiced and refuted misconceptions
  produced more learning *and* were rated more confusing than clean expositions, whose viewers
  became more confident without improving (second-hand; see that raw note).

Strength: good and unusually uniform at the level of one read meta-analysis plus a second
(pre-registered; snippet-level) one. Caveats from the read paper: moderate heterogeneity, small
bias-adjusted size, text-only and science-heavy base, little evidence on delayed retention.
Refutation texts differ from "conceptual change texts" only in that the latter open with a question
(a prediction); no test here separates the two.

**Why it works** (proposed): the wrong and the right idea must be active in mind together for
the conflict to be noticed; a correct-only text lets the reader assimilate the new words to the
old model. The same logic explains why [predicting](retrieval-practice-and-desirable-difficulties.md)
before a surprising answer helps, and why Chi's high self-explainers repaired their mental
models ([self-explanation](self-explanation.md)).

## Not all wrong knowledge is the same (Chi 2008)

| What is wrong | Repair | Example (ours) | Difficulty |
|---|---|---|---|
| A single **false belief** | belief revision - contradict it and replace it | "The heart oxygenates blood" | low: refutation suffices |
| A coherent but **flawed mental model** | model transformation - enough revised beliefs to tip the whole model | single-loop model of circulation | medium |
| A **category mistake** - the concept is filed under the wrong kind of thing | categorical shift - the reader must first have, or be given, the right category | heat or electric current thought of as a substance rather than a process | high: refuting single beliefs does not help |

A competing view (diSessa, "knowledge in pieces") holds that novices do not have coherent wrong
theories at all, but many small intuitions activated by context; on that view there is no single
misconception to refute, and instruction should recruit and re-organise the useful intuitions.
The two views are not reconciled in the sources read here. Practical upshot of the
disagreement: address several specific wrong expectations in their contexts, and do not assume
that one refutation box settles a topic.

## Boundary conditions

- Only useful where a misconception is actually common in the audience. Introducing a wrong
  idea nobody held is a [coherence](coherence-and-seductive-details.md) cost, and the worry that
  it might plant the idea is often raised (not assessed here - unverified).
- The refutation must be explicit. Juxtaposing correct information without naming the error is
  the comparison condition that loses.
- Readers rate refutational explanations as less clear or more effortful (Muller). Do not
  evaluate them by perceived clarity.
- Category-level errors need more than text structure: build the new category with examples
  before using it (Chi; our paraphrase).

## Design implication for an explanation generator

1. **Extract or generate the misconceptions.** For the topic and audience, list the two to four
   most common wrong ideas with the reasoning that makes each attractive. This is a separate
   generation step with its own verification, since a model may invent misconceptions that are
   not in fact common (assumption).
2. **Elicit before refuting**, where the format allows: a prediction question whose wrong
   options are the misconceptions; then show what actually happens; then explain
   ([prediction before reveal](prediction-before-reveal.md)).
3. **Draw the wrong model.** For visual explanations: render the misconception as a figure in
   the same visual language as the correct one, clearly marked as wrong (struck through, muted,
   labelled), then show where it breaks - e.g. the prediction it makes that fails. Two aligned
   panels "what people expect / what happens" is the static form.
4. **Explain the attraction**: one sentence on why the wrong idea is reasonable.
5. **For category errors**, spend a section establishing the right kind of thing with familiar
   examples before touching the target concept.
6. **Re-test later** with a question on which the misconception would give the wrong answer
   ([retrieval practice](retrieval-practice-and-desirable-difficulties.md)); misconceptions are
   known to return (unverified).
