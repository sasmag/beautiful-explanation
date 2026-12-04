---
title: LearnHarness – design history, flashcards and plugin documents (docs/archive/, docs/flashcards-vision.md, plugins/, AGENTS.md, CONTRIBUTING.md)
author: Amos Blomqvist and contributors
year: 2026
url: https://github.com/amosblomqvist/learnharness/tree/main/docs/archive
type: docs
accessed: 2026-12-04
fetched: partial
---
Read at commit `3b57d21` by a delegated reader: docs/archive/{README,vision,plan,probe-teach-split,pi-engine-swap,
release-0.3,architecture-2026-09-08}.md, docs/flashcards-vision.md, docs/flashcards-implementation-plan.md,
plugins/*/README.md and manifests, docs/plugin-examples.md, examples/plugins/teaching-extension, AGENTS.md,
CONTRIBUTING.md, package.json, docs/development.md, and `git log` after a bounded fetch. Not read:
docs/archive/plugin-implementation-history.md. The quotes were re-checked against the files. The GitHub API was not
available in this session, so stars, forks, issue counts and the release list are unknown.

## Summary

The archive records how the design changed between 2026-08-22 and the 0.3 release planning of 2026-10-06. The
recurring pattern is: formalise something, run real sessions, then remove what did not hold. No document cites
learning research, and none reports learning outcomes.

## Key points

**Status.** The archive README says its records "may contradict each other and the current implementation".

**Original vision (2026-08-22 and amendments)**
- One persistent cross-domain graph as the home page; every node a true proposition; no misconception nodes.
- A session is "not a generic chat": the dependency tree is a visible, agent-editable object.
- Teaching-phase checks start collapsed because a question appearing mid-lesson pressures the learner to answer
  before reading.
- Demos are single-file HTML in a sandboxed iframe with an error-to-fix loop; server-side Python was rejected.
- Sub-agents run asynchronously and must verify their output.
- Dictation is called a requirement: the note field is where the learner reasons out loud.
- Gamification (XP, streaks, confetti) is explicitly avoided.
- UI references named: textbook marginalia, Hypothesis/Genius annotations, Observable notebooks, Obsidian's graph
  view. A first "margins" layout for learner comments was replaced the same day by one chronological transcript.
- Prior art named: a private design note of 2025-08-20 and a proof of concept with about 15 sessions.

**Tried and removed or reversed**
- Building the graph live from the plan tree → replaced (2026-09-02) by after-the-fact extraction that does not see
  the plan, because what the teacher formalises is relative to one session.
- A five-class node state for the learner's understanding → removed (2026-09-08); the state model is "pending
  ideation".
- "Correct check = node done" and a gate on plan acceptance → removed (2026-09-11, 2026-09-26).
- Full-sentence node labels → dropped after real data gave illegible labels.
- Structured tree-editing tools with Mermaid rejected as source of truth (vision) → the current code takes one
  Mermaid string in `plan_init` (see the architecture note). The archive does not explain this reversal in the parts
  read.
- Injecting graph context into session prompts → shipped, shelved (2026-09-11), later a variant by semantic
  retrieval is mentioned; the documents disagree and the current state was not established.
- A problem-set generation and grading pipeline → retired in favour of the conversational practice agent; no reason
  found.

**Why prober and teacher were split (2026-09-11)**
- A user-testing round (sessions on Nietzsche and Lacan with a low-effort model) found that the teacher never
  tagged plan nodes, the phase logic could not leave "plan", and result-derived completion would falsely finish
  nodes.
- Separate prompts and tool sets were adopted to get better adherence; the prober's question schema has no
  `nodeId` so the model is never shown a field it must not use.

**Engine.** The agent loop moved from the Vercel AI SDK to the pi libraries (`@earendil-works/pi-ai`,
`pi-agent-core`) on 2026-09-12, citing repeated cost from SDK ambiguity.

**Evidence that it works**
- Functional gates only: live sessions on the chain rule passed three gates on 2026-08-22, with recorded failures
  (visual maker on a text-only model, a quiz whose correct answer matched no option, a Mermaid syntax error).
- docs/development.md states that offline checks prove contracts, "not live entitlements or model-authored lesson
  quality".

**Stated open problems**
- How to model the learner's understanding at all.
- Which part of the graph to give a new session: "pedagogical relevance ≠ semantic closeness".
- Grain mismatch between propositions, thin real graphs, aggregation of understanding.

**Flashcards plugin**
- Rationale: understanding a proposition and having it available when useful are different achievements.
- Model: deck → proposition (a graph node) → several cue cards. The generator is told to look for different reasons
  the proposition would need to come to mind, not different wordings; zero new cards is a valid result.
- The learner selects propositions explicitly; nothing is generated automatically at session end. The generator
  sees propositions, their immediate chains and existing cards, not transcripts.
- Scheduling: FSRS-6 ported from ts-fsrs, default parameters, 90 % desired retention, one state per proposition
  rather than per cue; the document warns that FSRS predictions are not a guarantee for this adapted setup.
- Reviews are self-rated; results are never written into the core graph.
- The only named conceptual sources are two essays by the author, "How I Learn Difficult Things With AI" and "The
  learning harness — canonical articulation" (2026-10-05); neither is in the repository.

**Plugins.** Trusted local code, not sandboxed. Core plugins: coding questions (editor, agent-written tests run
locally), drawing pad (ink attached to the learner's next answer), rich code blocks (chemistry SMILES, ABC music
notation, TikZ rendered to SVG), flashcards. Extension points: question types, practice-problem types, session
extensions with extra agent tools and transcript cards, views, background workers.

**Stack and development**
- Version 0.8.0, AGPL-3.0-only. Electron, Next.js, React; pi agent libraries; KaTeX, Shiki, Mermaid-style rendering,
  pdf.js, puppeteer-core. Data as JSON and JSONL files, no database.
- Tests run without paid models, using scripted engines and fixtures (about 500 test files by count).
- Largely agent-written under one human's design authority: the plan document assigns implementation to model
  workers, AGENTS.md forbids agents to guess design decisions, commit trailers name coding agents.
- Git history reachable after a bounded fetch: 964 commits from 2026-09-24 to 2026-12-04; 59 author names; the
  repository owner has 737 of them; highest pull-request number seen #1122. The true first commit was not reached.

## Short quotes

- "Sub-agents verify; they never one-shot." (docs/archive/vision.md)
- "Explicitly avoided: gamification (XP, streaks, confetti). The structure is epistemic, not Skinnerian."
  (docs/archive/vision.md)
- "It is a position signal, never a completion signal." (docs/archive/probe-teach-split.md, on `nodeId`)
- "Search for different reasons the proposition would need to come to mind—not merely different ways to ask for
  it." (docs/flashcards-vision.md)
- "All design authority belongs to the human." (AGENTS.md)

## Why it matters for this wiki

The removed features are as informative as the kept ones. Every attempt to store or infer a state of the learner's
understanding was taken out, and the author lists the learner model as unsolved. Completion signals derived from
quiz results were also removed. A harness built on this wiki should expect the same two problems. The history also
shows the method by which the design was tested: the author's own sessions, with no outcome measurement.
