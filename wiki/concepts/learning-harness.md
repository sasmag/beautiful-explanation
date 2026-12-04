---
title: Learning harness (an agent loop around one learner)
type: concept
tags: [learning-harness, tutoring, adaptivity, learner-model, agents, llm, practice]
sources: [raw/learning-harnesses/learnharness-readme.md, raw/learning-harnesses/learnharness-teaching-methodology.md, raw/learning-harnesses/learnharness-teaching-prompts.md, raw/learning-harnesses/learnharness-practice-doctrine.md, raw/learning-harnesses/learnharness-architecture-and-graph.md, raw/learning-harnesses/learnharness-design-history.md, raw/learning-harnesses/blomqvist-learn-teach-skill.md, raw/learning-harnesses/jane-street-socratic-tutor-skill.md, raw/learning-harnesses/comparable-tutoring-systems.md, raw/learning-harnesses/tutoring-and-harness-evidence.md]
updated: 2026-12-04
---
# Learning harness

A learning harness is software that wraps a language model in a fixed loop around one learner: find out what this
person already understands, plan a path to their goal, explain in small steps with a question at each, practise
afterwards, and keep a record between sessions. The term is from
[LearnHarness](../entities/learnharness.md) ("an agent harness for learning"); the definition here is this wiki's
generalisation from that system and its neighbours (assumption).

It differs from the two outputs this wiki has worked with so far:

| | Page | Kit | Harness |
|---|---|---|---|
| Written for | an assumed reader | an assumed learner and a trainer | one measured learner |
| Order of content | fixed by the author | fixed, in parts (show, train, aid, hand over, check) | planned per learner, revised during the session |
| Reader's answers | optional prompts, not read by anyone | read by a trainer or scored by a key | read by the model at every step; they decide what comes next |
| When it is made | before reading | before use | while it is used |
| Can be reviewed before use | yes | yes | only its prompts and rules, not the lesson |

Page: [text-to-explanation pipeline](../processes/text-to-explanation-pipeline.md). Kit:
[knowledge types hub](knowledge-types-for-explanation.md).

## The parts a harness needs

Seven parts recur in LearnHarness and in the comparable systems
([comparison note](../../raw/learning-harnesses/comparable-tutoring-systems.md)):

1. **A goal.** What the learner wants to be able to understand or do, made concrete by asking.
2. **A diagnosis.** A few questions before teaching that locate the edge of what the learner holds. LearnHarness
   brackets the edge by binary search and treats the learner's spoken reasoning as the main evidence
   ([prompts note](../../raw/learning-harnesses/learnharness-teaching-prompts.md)); Jane Street's tutor skill asks
   three to five diagnostic questions ([note](../../raw/learning-harnesses/jane-street-socratic-tutor-skill.md)).
3. **A dependency structure.** What has to be understood before what. Either authored once by experts (Math
   Academy, ALEKS) or generated per learner and goal (LearnHarness, Jane Street).
4. **A teaching cycle.** In LearnHarness: predict, explain one step, check, repair.
5. **Signals from the learner.** Answers, free reasoning, confidence, "I don't know".
6. **Practice separate from teaching.** Problems in which the idea must come to mind unprompted
   ([practice note](../../raw/learning-harnesses/learnharness-practice-doctrine.md)); spaced review.
7. **A record across sessions.** Here the designs split (next section).

## The two decisions

**Who writes the dependency structure.** An expert-authored graph can be checked once and reused; it exists only for
subjects someone has mapped. A generated graph works for any topic and any goal, and nobody checks it before the
learner meets it. LearnHarness asks the model to "stress-test the roots" and shows the map to the learner for
approval, which presupposes that the learner can judge a map of something they do not yet understand (assumption:
this limit is this wiki's reading; the sources do not discuss it).

**Whether to store what the learner can do.** Math Academy and ALEKS keep a mastery estimate per topic; Jane Street's
skill keeps a level from 0 to 5 per subskill; an MIT thesis weights each node from -8 to 8
([comparison note](../../raw/learning-harnesses/comparable-tutoring-systems.md)). LearnHarness stores only what was
taught. Its history shows that this was a retreat, not a starting position: a per-node state of understanding and
"correct check means done" were built and removed, and the learner model is listed as unsolved
([history note](../../raw/learning-harnesses/learnharness-design-history.md)). Search excerpts of recent studies
report that language models are unreliable at tracking a learner's knowledge over time and under-detect
misconceptions when the final answer is right
([evidence note](../../raw/learning-harnesses/tutoring-and-harness-evidence.md), section g; unverified).

## Evidence for the loop as a whole

- One controlled trial of an AI tutor in a Harvard physics course reports higher post-test scores than in-class
  active learning, in less time; one course, short-term test (Kestin et al. 2025; unverified, search excerpt).
- One field experiment reports that unrestricted chat access raised practice scores and lowered later unassisted
  exam scores, while a guard-railed tutor avoided the harm and showed no gain (Bastani et al. 2025; unverified,
  search excerpt).
- A meta-analysis reports ALEKS, the oldest system with a formal prerequisite model, about on par with ordinary
  instruction (Fang et al. 2019; unverified, search excerpt).
- No outcome data exists for LearnHarness itself
  ([reception note](../../raw/learning-harnesses/learnharness-site-videos-and-reception.md)).

All three are in the [evidence note](../../raw/learning-harnesses/tutoring-and-harness-evidence.md) and none has
been read in full. Taken at face value they say: a tutor loop can work, guard rails mainly prevent harm, and a
prerequisite model alone is not enough. Evidence for the single mechanisms is on the
[teardown page](../syntheses/learnharness-teardown.md).

## What a harness cannot reuse from a page

A page is reviewed before anyone reads it; this wiki's [quality rubric](../processes/quality-rubric.md) and
[render, look, fix loop](../patterns/render-look-fix-loop.md) assume that. In a harness the lesson does not exist
until the learner is in it. What can be reviewed is the prompt set, the rules enforced by code, and recorded
sessions. LearnHarness's own checks say they do not cover lesson quality
([history note](../../raw/learning-harnesses/learnharness-design-history.md)). Testing a harness therefore means
running it against simulated or real learners and judging transcripts, with the limits this wiki found for
[simulated readers](../processes/testing-explanations-with-simulated-readers.md).

## Related

- [LearnHarness](../entities/learnharness.md), [teardown](../syntheses/learnharness-teardown.md)
- [Expertise reversal effect](expertise-reversal-effect.md) (why one explanation does not fit every reader)
- [Audience-specific explanation](audience-specific-explanation.md)
- [Learn Your Way](../entities/learn-your-way.md) (personalises a source text; no diagnosis, no path)
