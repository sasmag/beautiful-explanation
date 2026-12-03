---
title: ICAP framework (interactive > constructive > active > passive)
type: concept
tags: [learning-science, icap, engagement, interactivity, chi, generative-learning]
sources: [raw/learning-science/chi-wylie-2014-icap-framework.md, raw/learning-science/bisra-2018-self-explanation-and-chi-1994.md, raw/learning-science/animation-meta-analyses-and-learner-control.md, raw/learning-science/dunlosky-2013-effective-learning-techniques.md]
updated: 2026-12-02
---
# ICAP framework

[Michelene Chi](../entities/michelene-chi.md) and Ruth Wylie's (2014) classification of what a
learner overtly *does* with learning material, with a prediction attached: the more the activity
makes the learner generate, the more is learned.

Sourcing: abstract and secondary tables only
(raw/learning-science/chi-wylie-2014-icap-framework.md).

## The four modes

| Mode | Observable behaviour | Knowledge change | With an explanation page |
|---|---|---|---|
| **Passive** | attends, produces nothing | stores | reads, watches |
| **Active** | manipulates the material without adding to it | integrates | scrolls step by step, clicks "next", drags a slider, highlights, replays |
| **Constructive** | produces something not contained in the material | infers (label from a Chi et al. 2018 excerpt; not checked in the 2014 text) | predicts an outcome, explains a step, sketches, sets up a case to test an idea |
| **Interactive** | two people build on each other's constructive contributions | co-infers (confirmed in a secondary summary table; not checked in the 2014 text) | discusses a prompt with a peer; possibly a dialogue with a tutor that responds to the learner's own ideas |

The page-specific column is our mapping (assumption), except "pausing a video = active", which
secondary summaries give.

**ICAP hypothesis:** learning increases I > C > A > P.

## Evidence and criticism

- The 2014 paper supports the ordering by re-reading a large number of prior studies through the
  four categories; this is a re-classification of existing evidence rather than one decisive
  experiment (characterisation unverified).
- The best-quantified rung is constructive versus passive:
  [self-explanation](self-explanation.md) g = 0.55; practice testing g = 0.5-0.7
  ([retrieval practice](retrieval-practice-and-desirable-difficulties.md)).
- The weakest rung for our purposes is **active versus passive**: the animation and
  learner-control literature finds small, inconsistent gains from merely operating controls
  ([interactivity evidence](learner-control-and-interactivity-evidence.md)).
- Counter-findings: at least one experimental test reported the reverse ordering, with passive
  learners doing best; its authors suggest task complexity and learner preparedness as boundary
  conditions.
- Conceptual critique: the classification uses overt behaviour, but a silent reader may be
  explaining to themselves, and a busy clicker may be thinking about nothing.

Strength: a useful, plausible ordering with good support for its middle step; not a law.

## Why it matters here: it sorts interactions

Practitioner pages in this wiki argue about whether interactivity is worth its cost
([interaction as a cost](interaction-as-a-cost.md),
[cost of interactivity](cost-of-interactivity.md)). ICAP supplies the missing criterion: **what
does the interaction make the reader produce?**

- A slider that the reader wiggles to watch a curve move is *active*. Expect little beyond what
  a good set of stills gives.
- The same slider preceded by "where must you set it so that the system stops oscillating?
  commit, then check" is *constructive*.
- A step-through is *active*; a step-through that withholds the next state until the reader has
  chosen what it will be is *constructive*.

So the upgrade path from active to constructive is usually **a question plus a commitment**, not
more code.

## Design implication for an explanation generator

1. Default every explanation to a clean passive/active core (well-designed figures, reader-paced
   steps) - cheap, and robust for all readers.
2. Add a small number of constructive moments at load-bearing points, choosing from: predict,
   explain a step, generate an example, find the error, set the parameters to reach a goal.
3. For every interactive element the generator proposes, require it to state the reader's
   *output*. If the output is only "has moved the control", either add a goal or replace the
   widget with small multiples.
4. For slides and course material, the *interactive* mode is available for free: turn a
   constructive prompt into a pair task.
5. Do not count interactions as a quality measure; count constructive prompts that were
   answered.

Open question: whether a conversation with an LLM about the explanation reaches the
*interactive* mode in Chi's sense is not addressed by the sources read here.
