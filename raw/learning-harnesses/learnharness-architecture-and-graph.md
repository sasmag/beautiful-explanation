---
title: LearnHarness – runtime architecture, knowledge graph and tool schemas (docs/architecture.md, src/core, src/agent)
author: Amos Blomqvist and contributors
year: 2026
url: https://github.com/amosblomqvist/learnharness/blob/main/docs/architecture.md
type: docs
accessed: 2026-12-04
fetched: partial
---
Read at commit `3b57d21` by a delegated reader (docs/architecture.md, docs/compaction-accounting.md,
docs/getting-started.md, skills/learnharness/, src/core/contracts/{graph,plan,probe}.ts, src/core/question-core.ts,
src/core/graph.ts, src/core/coverage.ts, src/agent/tools.ts, src/agent/tools/{probe,plan,practice,graph}.ts,
src/agent/subagents/extraction.ts). The quotes below were re-checked against the files; other details were not
re-checked line by line.

## Summary

Three agents with separate prompts and tool sets share one saved message history: prober, teacher, practitioner.
Each turn builds a fresh agent from the stored record. Questions are tool calls that stop the turn; the learner's
answer becomes the tool result. The knowledge graph is built after the fact from the teacher's prose only, by an
extractor, an auditor and a deterministic merger, and stores true propositions and entailment chains, nothing about
the learner.

## Key points

**Agents and tools**
- Prober: `probe` (multiple choice) or `recall` (free text), `ask_user_question`, `probe_done`, file tools,
  research and PDF jobs, graph readers that return proposition names only.
- Teacher: `quiz` or `explain`, `ask_user_question`, `plan_init`, file tools, research/PDF/demo/visual jobs,
  `show_image`. The teacher has no graph-reader tools.
- Practitioner: `problem`, `conclude`, file tools, research and PDF jobs, graph readers.
- Multiple choice versus free recall is a settings switch; only one quizzing tool is available at a time.

**Hand-off and plan**
- `probe_done` carries an assessment per "strand" plus an optional summary, is refused while a question is open,
  and switches later turns to the teacher. Both agents see the same history; nothing is summarised at the seam.
- `plan_init` takes one Mermaid string, validated as a directed acyclic graph (duplicate ids, missing endpoints,
  self-loops, cycles), and can be called again to replace the whole map. The stored tree has nodes and edges and no
  progress fields. The current position is derived from the `nodeId` of the latest graded question; answers do not
  mark nodes done.
- A teach-phase question is rejected unless its `nodeId` exists in the plan, so no teaching question is possible
  before a plan exists.

**Questions**
- Multiple-choice schema order: question, options, explanation, correct answer. A code comment gives the reason:
  models emit tool arguments in schema order, so the reasoning is written before the answer is chosen. The correct
  answer must match an option. An "I don't know" option is added automatically; options are shuffled and graded in
  the browser.
- The learner's answer record holds: selection or text, `thinking`, `readingThinking` (thoughts while reading the
  teaching), `confidence` (0–100, slider stops 0/30/50/70/90/100, default 50), `dontKnow`, `correct`.
- A `check` renders collapsed behind a button; a `predict` never does.
- Free recall is graded by the model against the answer it committed in the call; the client does not grade it.
- Practice `conclude` records outcome (solved, solvedWithHints, movedOn, surrendered, dismissed), verdict, hint
  rung R0–R5, miss class and a retest flag.

**Enforced by code versus by prompt only**
- Enforced: schema validity, plan as an acyclic graph, `nodeId` exists, one active practice problem, `probe_done`
  once and only with no open question.
- Prompt only: waiting for the learner to accept the plan, the pause after `conclude`, what makes a good prediction
  or check, option craft, one reasoning step per check. (For the last item no validator was found; this is the
  reader's inference.)

**Side chats and background jobs**
- The learner can open a side thread on any explanation or question. It is a tool-less helper that sees a text
  reconstruction of the lesson with the answer keys of open questions removed. Its exchanges are appended to the
  teacher's context at the next call.
- Research, PDF, demo and visual jobs are persisted, acknowledged at once and run by independent workers; results
  arrive as later messages. A global gate limits concurrent worker model requests (default 8).

**Knowledge graph**
- Proposition: id, short name, statement (the identity anchor), aliases, creation time, provenance (chat and
  message). Chain: id, premises (jointly sufficient), conclusion, provenance. Edges are not stored; they are rebuilt
  from chains on read. Files are append-only JSONL.
- Learner evidence (correctness, confidence, thinking, practice outcomes) lives only in session files. The bundled
  skill describes the graph as a map of domain knowledge, "not a stored mastery assessment".
- Extraction: the extractor sees only teacher prose with message ids; learner text, thinking, quizzes and tool
  results are invisible to it. Rules: a chain exists only for entailment; narrative or historical connection earns
  no chain; a misconception is stored as its true correction; examples, notation glosses and restatements that no
  argument needs are left out; each idea must stand alone for someone who never saw the source.
- Auditor: gets ranked candidates per new finding and decides only whether it is the same knowledge point as an
  existing node; it never sees the source and never rejects findings. Merger: deterministic; a link adds an alias
  and provenance; chains merge on identical premises and conclusion; redundant chains are simplified.
- Extraction runs automatically once enough uncovered teacher text has accumulated; ordinary practice sessions are
  not extracted. Imported notes use the same pipeline with looser rules.

**Long sessions, cost, models**
- Older context is summarised for later requests; originals stay stored. Costs are estimates for priced API routes
  only.
- There are no default or recommended models. The user fills three slots (Strong, Cheap, Vision); a missing
  configuration is refused rather than silently replaced.

## Short quotes

- "Each chain is premises that JOINTLY entail a conclusion. Entailment is the only link that earns a" chain.
  (extraction.ts; the sentence continues onto the next source line)
- "The graph holds TRUE ideas about the world, nothing else — never anything about the learner" (extraction.ts)
- "Shared subject matter alone is not a match." (extraction.ts, auditor)
- "There are no factory model selections." (docs/getting-started.md)

## Why it matters for this wiki

It shows where a working harness puts structure and where it relies on prompts. The split matters for anything this
project builds: the parts the author found models unreliable at (tagging, field order, answer matching) were moved
into schemas and validators; the pedagogy itself stays prompt doctrine and is untested by code. The graph design
(propositions plus entailment chains extracted from the explanation, not from the plan) is a candidate
representation for the "what does this text assert" step of the wiki's pipeline.
