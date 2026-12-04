---
title: LearnHarness – README ("An agent harness for learning")
author: Amos Blomqvist (repository owner amosblomqvist)
year: 2026
url: https://github.com/amosblomqvist/learnharness/blob/main/README.md
type: docs
accessed: 2026-12-04
fetched: full
---
Read from a shallow clone at commit `3b57d21` ("release: prepare 0.8.0", 2026-12-04).

## Summary

LearnHarness is an open-source (AGPL-3.0) desktop app in which AI agents plan and teach a lesson "from your current
understanding to your goal". It runs four stages – measure, plan, teach, practice – and keeps a persistent knowledge
graph of what was taught. The learner brings their own model keys; data stays in local plain files.

## Key points

- **Four stages.** (1) *Measure*: before teaching, the agent finds where understanding ends on each part the lesson
  depends on, using answers, confidence and thinking. (2) *Plan*: a dependency map from that starting point to the
  goal, visible to the learner and revised when the learner turns out different. (3) *Teach*: each step builds on
  something already understood; the learner predicts, gets an explanation, and checks understanding; confusions are
  repaired before anything is built on them. (4) *Practice*: separate sessions with varied problems that require the
  right knowledge to come to mind without being named.
- **Think out loud.** Every question has a "thinking field" (typed or dictated). The README presents this as how the
  agent gets a detailed picture of the learner rather than a record of right and wrong answers.
- **Learner files.** PDFs, photos and other files are attached by path; the agent reads them in place. It can crop a
  figure out of a PDF page and annotate it with arrows and labels.
- **Generated artefacts in the lesson.** Background web research, static "visual explanations", annotated learner
  images, and interactive demonstrations.
- **Knowledge graph.** What was taught accumulates as propositions and reasoning chains (claims and the premises that
  lead to them), linked back to source sessions. Later teaching sessions read the graph; practice sessions draw
  material from it. Notes can be imported. The README states that the graph stores ideas and their connections, "not
  ratings of your ability".
- **Models.** Provider API keys, subscription connections in the desktop app, an installed Claude Code CLI, or a
  custom OpenAI-compatible endpoint including a local model server. Web search through Tavily, Brave, Exa, Firecrawl
  or Ollama keys.
- **Inspectable behaviour.** System prompts are visible and editable in the app.
- **Distribution.** macOS (Apple Silicon), Windows x64, Linux x64; in-app updates. Site: learnharness.ai.
- **No outcome evidence is offered.** The README contains no study, test result or user data on learning outcomes.

## Short quotes

- "Instead of just giving you an explanation, it uses your answers and thinking to decide what you need next."
- "The aim is for the goal to feel obviously true, not merely familiar."
- "It stores the ideas and their connections, not ratings of your ability."

## Why it matters for this wiki

The wiki's finding for action knowledge was that a page reaches only the declarative stage and the output must be a
kit. LearnHarness is a worked design of the next step beyond a page or kit: an agent loop that measures the reader
first, plans a path, explains one step at a time with a question after each, and practises separately. It is the
nearest existing system to "explanation generated ad hoc for one reader", and it generates figures and interactive
demos inside that loop with render-and-check sub-agents.
