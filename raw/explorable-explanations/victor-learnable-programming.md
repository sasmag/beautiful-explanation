---
title: "Learnable Programming: Designing a programming system for understanding programs"
author: Bret Victor
year: 2012
url: https://worrydream.com/LearnableProgramming/
type: article
accessed: 2026-12-02
fetched: partial
---
## Summary
Essay (September 2012) on what a programming environment and language must do so that learners can
understand programs. Primary NOT fetched (host blocked). "partial" here means: read through the
detailed secondary reading notes in the Future of Coding archive
(github.com/futureofcoding/futureofcoding.org, notes/bret-victor/learnable-programming.md, attributed
to Steve Krouse), which reproduce the essay's section headings and many verbatim excerpts; the five
environment principles were cross-checked against search results (Maggie Appleton's summary). The
essay's interactive demos were not seen.

## Key points
- Framing: a programming system has two parts - the environment (installed on the computer) and the
  language (installed in the programmer's head). "The features are not the point": what matters is
  how features together support understanding.
- Environment principles (section headings as reproduced in the notes):
  - **Read the vocabulary** - make meaning transparent; labels/explanations appear on hover over
    each token. Analogy: a microwave with unlabeled buttons.
  - **Follow the flow** - "Make flow visible" (visualise the pattern of execution), "Make time
    tangible" (let the learner scrub forward and backward at their own pace), "Make time visible"
    (show the path of an object over time all at once); represent time at meaningful granularities.
  - **See the state** - "Show the data", "Show comparisons" (lay out values across iterations as a
    table, then turn the table into a plot for thousands of iterations), "Eliminate hidden state"
    (either remove it or show it; rule recorded in the notes as "All state must be eliminated or shown").
  - **Create by reacting** - "Get something on the screen as soon as possible"; "Dump the parts
    bucket onto the floor" (show the available vocabulary so the learner can react to it).
  - **Create by abstracting** - "Start constant, then vary"; "Start with one, then make many".
- Language principles (headings): identity and metaphor (Logo's turtle, Smalltalk's message),
  decomposition, recomposition, readability.
- Closing: the principles "can be used as a checklist to evaluate a programming system for learning";
  they are not training wheels.

## Short quotes (optional, each < 40 words)
All as excerpted in the secondary notes, not checked against the primary:
- "People understand things that they can see and touch."
- "Modularity is the human mind's lever against complexity."
- "The environment can make flow tangible, by enabling the programmer to explore forward and backward
  at her own pace."

## Why it matters for this wiki
Although written about programming, the headings are a general checklist for explaining any process:
label every term where it is used, make the sequence of steps visible and scrubbable, show the
intermediate state at each step, show state across steps as a table/plot, begin with one concrete
constant case and then vary it. "Start constant, then vary / start with one, then make many" is a
directly usable sequencing rule for generated explanations.
