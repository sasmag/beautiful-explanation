---
title: Retrieval practice and desirable difficulties
type: concept
tags: [learning-science, retrieval-practice, testing-effect, spacing, desirable-difficulties, prediction, bjork]
sources: [raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/learning-science/dunlosky-2013-effective-learning-techniques.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/bisra-2018-self-explanation-and-chi-1994.md, raw/skill-learning-science/schmidt-bjork-1992-new-conceptualizations-of-practice.md]
updated: 2026-12-03
---
# Retrieval practice and desirable difficulties

**Core claim.** What makes an explanation feel easy while reading is not what makes it stick.
Conditions that slow the learner down in the right way - having to recall, to generate, to come
back later - reduce performance now and increase learning later (Bjork & Bjork).

## The model: storage strength versus retrieval strength

- *Retrieval strength*: how accessible something is right now. This is what a reader senses as
  "I get it".
- *Storage strength*: how well it is anchored. This is what is still there next week.
- Gains in storage strength are largest when retrieval strength is *low* - when recalling takes
  effort. Re-reading something that is still fresh adds almost nothing.
- Consequence: fluency during learning systematically misleads both the learner and anyone
  evaluating the explanation by asking "was that clear?" - the same warning that
  [misconceptions first](misconceptions-first.md) derives from Muller's experiments.

A difficulty is **desirable** only if the learner can overcome it and it triggers retrieval or
encoding of the content. Illegible labels and a confusing layout are difficulties too - of the
undesirable kind ([cognitive load theory](cognitive-load-theory.md)).

## The findings, by strength

| Technique | Evidence | Utility (Dunlosky et al. 2013) |
|---|---|---|
| **Practice testing / retrieval practice** | g = 0.50 versus restudy (Rowland 2014); g = 0.70 reported for Adesope et al. 2017 | high |
| **Distributed (spaced) practice** | not quantified in this session | high |
| **Interleaving** | not quantified here | moderate |
| **Self-explanation** | g = 0.55 ([page](self-explanation.md)) | moderate |
| **Elaborative interrogation** ("why is this true?") | not quantified here | moderate |
| **Predicting before the answer** | theory review, simple facts only (Brod 2021) | not rated |
| Rereading, highlighting, summarising, imagery for text | - | low |

Details:
- Retrieval works even without feedback in some analyses, but feedback is what repairs errors;
  always give it (design judgement).
- Format: one meta-analysis finds recall tests beat recognition tests; another finds
  multiple-choice at least as good as recall. Unresolved - so cheap multiple-choice questions
  are defensible.
- Predicting: committing to a prediction raises surprise at an unexpected answer, which draws
  attention to the correct answer; memory is boosted most for highly unexpected outcomes
  (U-shaped relation). This is the mechanism behind
  [prediction before reveal](prediction-before-reveal.md).

## Boundary conditions

- The benefits are measured on **delayed** tests; on immediate tests re-reading can look as
  good or better (standard finding; unverified here).
- Too hard is undesirable: a question the reader cannot possibly answer yields guessing, not
  retrieval. Brod distinguishes predicting (drawing on prior knowledge) from guessing.
- The strongest evidence is for facts and concepts stated in the material; evidence for transfer
  to complex understanding is thinner (assumption).
- **Conflict with CLT-style minimal effort**: see the reconciliation attempt under
  [cognitive load theory](cognitive-load-theory.md) - remove presentation effort, add content
  effort.

## Design implication for an explanation generator

A beautiful explanation that is only read once produces the *feeling* of understanding. To
convert it into learning, the generator should attach, by default:

1. **A question before each reveal** where the outcome is predictable from prior knowledge but
   commonly mis-predicted (best case: a known misconception -
   [refutation](refutation-text-and-conceptual-change.md)).
2. **Two or three recall questions at the end of each section** that require producing the key
   idea, not recognising a sentence - with the figure hidden. On slides: a "without looking
   back..." slide. In print: questions on the following page.
3. **A cumulative check at the end** that mixes questions from all sections (interleaving).
4. **Something to come back to**: an end-of-page set of cards or a short quiz link intended for
   a later day. The page cannot schedule the reader, but it can supply the material
   ([mnemonic medium](mnemonic-medium.md) is the worked-out version of this idea).
5. **No "key takeaways to reread" box as the only closing device** - rereading is the
   low-utility option; turn each takeaway into a question whose answer is the takeaway.

Question generation from text is a task LLMs do well; the constraint the research adds is
*what to ask* (the load-bearing idea, in the reader's words) and *when* (before reveals, and
after a delay).

## Skill practice schedules: performance versus learning

Added 2026-12-03 from the skill-learning strand. The same storage/retrieval logic was found first in motor learning
([Schmidt & Bjork 1992](../../raw/skill-learning-science/schmidt-bjork-1992-new-conceptualizations-of-practice.md),
full text), which separates **performance** during practice from **learning**, visible only on delayed retention or
transfer tests:

| Manipulation | During practice | On delayed retention / transfer | Study cited |
|---|---|---|---|
| **Random vs blocked** order of three movement tasks (contextual interference) | random worse | random better 10 days later | Shea & Morgan 1979 |
| **Feedback** summarised over 1, 5 or 15 trials | every-trial best | every-trial worst, 15-trial summary best | Schmidt et al. 1989 |
| Feedback on 50% of trials, **faded** | equal to 100% | better, more so at longer intervals | Winstein & Schmidt 1990 |
| **Variable** practice (four speeds; 2 ft and 4 ft throws) | less accurate | more accurate on novel speeds; better on the 3 ft test | Catalano & Kleiner 1984; Kerr & Booth 1978 |

Common principle: added difficulty helps when it demands processing the later test also needs (retrieval, evaluating
one's own feedback, relating task variants); interpolated unrelated tasks hurt both. Learners and trainers misjudge
learning from practice performance ([perceived versus actual learning](perceived-versus-actual-learning.md)).

For generated practice material (our synthesis, assumption where not cited): **mix** the situations a skill is practised
in rather than blocking them; **vary** surfaces (another counterpart, another tool state); **fade** feedback within a
practice set; and judge a training design only on a delayed test with new cases
([measuring action knowledge](measuring-action-knowledge.md)). Tension: [deliberate practice](deliberate-practice-and-its-critiques.md)
asks for immediate feedback on each attempt, and [feedback interventions](feedback-interventions.md) records the
unresolved question of frequency. The effects come from simple motor and verbal tasks; for complex skills, 4C/ID
recommends variability across whole tasks ([four-component instructional design](four-component-instructional-design.md)).
