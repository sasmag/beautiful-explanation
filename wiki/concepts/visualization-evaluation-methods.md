---
title: Visualization evaluation methods (seven scenarios, memorability, think-aloud, insight-based)
type: concept
tags: [evaluation, visualization, user-study, think-aloud, measuring-explanations]
sources: [raw/measuring-explanations/lam-2012-seven-scenarios.md, raw/measuring-explanations/borkin-2013-2016-memorability.md, raw/measuring-explanations/saraiya-2005-insight-based-evaluation.md, raw/production-processes/nngroup-thinking-aloud.md, raw/measuring-explanations/nielsen-2000-five-users.md]
updated: 2026-12-03
---
# Visualization evaluation methods

The visualization research community has its own catalogue of evaluation methods. This page maps it onto testing
generated explanations.

## Seven scenarios (Lam et al. 2012)

From 361 evaluation papers in four venues, Lam et al. derive seven evaluation scenarios
([note](../../raw/measuring-explanations/lam-2012-seven-scenarios.md)). Three of them matter here:

- **Communication through visualization (CTV).** Is the message delivered and taken in? Measured by learning
  rate, retention and accuracy in controlled experiments, often paired with observation and interviews. This is what
  the comprehension score measures ([comprehension test design](comprehension-test-design.md)).
- **User experience (UE).** Subjective reactions (perceived effectiveness, satisfaction, trust, features liked)
  that inform the design, usually specific to one design problem. This is the liking score
  ([measuring liking and aesthetics](measuring-liking-and-aesthetics.md)).
- **User performance (UP).** Time and accuracy on defined tasks, aimed at generalizable results. Relevant if an
  interactive element is tested as a tool.

Placing each measure in its scenario keeps the questions apart: a CTV result does not answer a UE question, and the
reverse.

## Memorability is not comprehension

Borkin et al. collected memorability scores for hundreds of 2,070 real-world charts on Mechanical Turk. Observers
agreed on which were memorable; colour and human-recognizable objects helped, and unusual chart types beat common
ones ([note](../../raw/measuring-explanations/borkin-2013-2016-memorability.md); abstracts only). The 2016 follow-up
moved to recognition and *recall*: participants wrote descriptions of what a chart showed, and their eye movements
were tracked. It found that titles and supporting text carrying the message, and redundancy, improved what people
recalled, and that charts memorable at a glance also conveyed their message. For explanations, a free-recall
description scored against the intended message is a cheap complement to closed items. Memorability alone rewards
novelty (assumption: the 2013 finding that unique types are more memorable is the mechanism).

## Think-aloud

Representative readers, representative tasks, talking while they read. It reveals where and why misunderstandings
arise; a handful of readers is enough for discovery
([learner feedback loops](learner-feedback-loops.md);
[note](../../raw/production-processes/nngroup-thinking-aloud.md)). Nielsen's problem-discovery model, in which one
user reveals about 31% of problems, gives about 85% of problems found with five users. His advice is to spend 15
users as three rounds of five, fixing between rounds
([note](../../raw/measuring-explanations/nielsen-2000-five-users.md)). The model counts problems found, not effects
measured.

## Insight-based evaluation (Saraiya, North & Duca 2005)

No fixed tasks. Users explore and think aloud, and every insight ("an individual observation about the data by the
participant, a unit of discovery") is coded afterwards for time, domain value (1-5, by an expert), whether it
produced a hypothesis, whether it was directed or unexpected, correctness, and breadth or depth
([note](../../raw/measuring-explanations/saraiya-2005-insight-based-evaluation.md)).

**Adaptation for explanations (assumption).** After reading, ask "Write down the three most important things you
learned." Code each statement against the plan's claims ledger as correct key claim, correct minor claim, wrong
(a misconception), or not in the explanation. The count of wrong statements is the most useful diagnostic number.
Coding can be done by an LLM checked against a human coder on a sample
([simulated readers and LLM judges](simulated-readers-and-llm-judges.md)). Free text from crowd readers may be
LLM-written ([cheap reader studies](cheap-reader-studies.md)).

## Related

[Evaluating generated explanations](evaluating-generated-explanations.md) ·
[Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
