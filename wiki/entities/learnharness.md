---
title: LearnHarness (Amos Blomqvist)
type: entity
tags: [learning-harness, tutoring, llm, agents, knowledge-graph, practice, open-source]
sources: [raw/learning-harnesses/learnharness-site-videos-and-reception.md, raw/learning-harnesses/blomqvist-learn-teach-skill.md, raw/learning-harnesses/learnharness-readme.md, raw/learning-harnesses/learnharness-teaching-methodology.md, raw/learning-harnesses/learnharness-teaching-prompts.md, raw/learning-harnesses/learnharness-practice-doctrine.md, raw/learning-harnesses/learnharness-artifact-subagents.md, raw/learning-harnesses/learnharness-architecture-and-graph.md, raw/learning-harnesses/learnharness-design-history.md]
updated: 2026-12-04
---
# LearnHarness

Open-source desktop app (AGPL-3.0, version 0.8.0 on 2026-12-04) by Amos Blomqvist, described as "an agent harness for
learning". Repository: <https://github.com/amosblomqvist/learnharness>; site: learnharness.ai. Everything on this page
was read from the repository at commit `3b57d21`; how it is judged against this wiki's sources is on the
[teardown page](../syntheses/learnharness-teardown.md), and the general idea is on
[learning harness](../concepts/learning-harness.md).

## What it does

A session moves one learner from what they currently understand to a goal they name. Four stages
([README note](../../raw/learning-harnesses/learnharness-readme.md)):

1. **Measure.** A "prober" agent clarifies the goal and asks a few questions to find where the learner's
   understanding ends on each idea the goal depends on.
2. **Plan.** A "teacher" agent writes a dependency map from that edge to the goal and shows it; the learner confirms.
3. **Teach.** One reasoning step at a time: a prediction question before the step, the explanation, a check question
   after it. A missed check is repaired before the lesson goes on.
4. **Practice.** Separate sessions pose problems in which the right idea has to come to mind without being named.

Between sessions a knowledge graph keeps what was taught, as propositions and reasoning chains.

## The parts

| Part | What it is | Source |
|---|---|---|
| Theory | Ten sections by the author: knowledge as a graph of propositions; teach by single reasoning steps from what is held; the goal should "feel obviously true"; plan the smallest tree; check after every step. No citations. | [methodology note](../../raw/learning-harnesses/learnharness-teaching-methodology.md) |
| Probe | Binary search on the learner's edge per "strand"; questions for which different mental models give different answers; the learner's reasoning counts more than the pick; the probe does not teach. | [prompts note](../../raw/learning-harnesses/learnharness-teaching-prompts.md) |
| Plan map | A Mermaid graph whose edges mean "requires"; a map of landmarks, not a syllabus; rewritten whenever teaching shows the learner is different from the plan. | prompts note |
| Teaching cycle | Predict → teach → check per step; checks hidden behind a button until the learner has read; Socratic or expository chosen per step. | prompts note |
| Question craft | Distractors made by mutating the correct claim into what a specific misconception would say; explanation written before the answer is committed; one question at a time. | prompts note |
| Learner signals | A free "thinking" field on every question (often dictated), a second one for thoughts while reading, a 0–100 confidence slider, an "I don't know" option. | prompts note, [architecture note](../../raw/learning-harnesses/learnharness-architecture-and-graph.md) |
| Voice | No praise, no softening of wrong answers, no meta-narration of the method. | prompts note |
| Artefacts | Background workers build interactive HTML demos (tested in a headless browser) and exact SVG figures (rendered and looked at), and annotate the learner's own images and PDF figures. Web research returns cited briefs. | [sub-agents note](../../raw/learning-harnesses/learnharness-artifact-subagents.md) |
| Practice | Problems on inactive knowledge; three modes (recall, discrimination, composition); a six-rung hint ladder; committed model solution; retest of every miss in a new surface. | [practice note](../../raw/learning-harnesses/learnharness-practice-doctrine.md) |
| Knowledge graph | True propositions and entailment chains, extracted afterwards from the teacher's prose only; no record of the learner's ability. | architecture note |
| Flashcards | Plugin: several cue cards per proposition, FSRS scheduling per proposition, self-rated. | [history note](../../raw/learning-harnesses/learnharness-design-history.md) |
| Plugins | Coding questions with local tests, drawing pad, chemistry/music/TikZ renderers; extension points for question and problem types. | history note |

## What is enforced and what is only instructed

Code enforces the mechanical parts: valid question schemas, a plan that is an acyclic graph, a plan node on every
teaching question, one open practice problem at a time. The pedagogy (one step per check, what a good check is,
waiting for plan approval, the pause after a problem) is prompt text only. The repository's own prompt README says
that prompt instructions are "not a substitute for structural validation"
([architecture note](../../raw/learning-harnesses/learnharness-architecture-and-graph.md)).

## What the author removed

The design history lists several things taken out after real sessions: building the graph live from the plan, a
stored state of the learner's understanding per node, "correct check means node done", and a gate on plan
acceptance. How to model the learner's understanding is listed as unsolved
([history note](../../raw/learning-harnesses/learnharness-design-history.md)).

## Evidence

The repository contains no study, measurement or user data on learning outcomes. Its development checks state that
they do not test lesson quality. The theory cites no research; the one named influence in the prompts is
[Grant Sanderson](grant-sanderson-3blue1brown.md). Reception and comparable systems are on the
[teardown page](../syntheses/learnharness-teardown.md).

## Reception and origin

- The repository page showed about 15.4k stars and 1.9k forks on 2026-12-04, up from about 1.5k stars on 2026-10-25
  according to dated write-ups. Public discussion is thin: two newsletter or blog write-ups, one user testimonial,
  no Hacker News discussion with comments. One write-up reports users praising the live graph and complaining of
  being tested on new concepts before being taught; no source is given for it
  ([reception note](../../raw/learning-harnesses/learnharness-site-videos-and-reception.md); pages read through a
  summarising tool).
- Predecessor: the author's `learn` repository, in which the same method is one skill file for the pi coding agent
  ([note](../../raw/learning-harnesses/blomqvist-learn-teach-skill.md)).
- The author's reasoning is public in two YouTube videos, known here only through third-party summaries. The GitHub
  profile shows the display name "Eero Alvar" and links a YouTube channel of that name; the site and the package
  name Amos Blomqvist (reception note).

## Project facts

- Stack: Electron, Next.js, React; agent loop on the pi libraries (`@earendil-works/pi-ai`, `pi-agent-core`); data
  as local JSON and JSONL files; models chosen by the user, no defaults.
- Reachable git history: 964 commits between 2026-09-24 and 2026-12-04, 59 author names, most commits by the owner;
  the earliest design document is dated 2026-08-22. Stars, forks and release dates were not available in this
  session ([history note](../../raw/learning-harnesses/learnharness-design-history.md)).
- Largely written by coding agents under one person's design authority (history note).
