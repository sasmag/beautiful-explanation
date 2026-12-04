---
title: LearnHarness – prober, teacher and shared prompt fragments (src/agent/system-prompt.md, src/agent/prompts/)
author: Amos Blomqvist
year: 2026
url: https://github.com/amosblomqvist/learnharness/tree/main/src/agent/prompts
type: docs
accessed: 2026-12-04
fetched: full
---
Read at commit `3b57d21`: `system-prompt.md`, `prompts/README.md`, `prompts/teacher/05..55`, `prompts/prober/10`,
`prompts/shared/10..40`. The practice and sub-agent prompts have their own notes.

## Summary

The prompts that drive the measuring agent ("prober") and the teaching agent. They are short markdown fragments
joined in a fixed order; the user can override each fragment in settings. They encode a probe by binary search on
the learner's edge, a planning step that produces a dependency map, and a teaching cycle of predict → teach → check
per reasoning step, with strict rules for question construction, voice and accuracy.

## Key points

**Composition** (`prompts/README.md`)
- Prober = base + `prober/` + `shared/`; teacher = base + `teacher/` + `shared/`; practice has its own base and an
  allow-listed subset of shared fragments. Fragments are joined with separators; overrides are per-fragment files
  that need a settings switch.
- The README warns that prompt instructions are "not a substitute for structural validation" and that some
  behaviours are doctrine only.

**Probe** (`prober/10-probe-doctrine.md`)
- Goal: clarify what the learner wants, then model how they already understand the ideas it depends on (what they
  reason from, how they connect ideas, where intuition leads when the answer is not obvious).
- A topic request says what they want to learn, not what they know. Earlier sessions and stored propositions are
  read first; solid strands are not re-probed.
- Each dependency of the goal is a "strand". Prefer short, concrete questions for which different mental models give
  different predictions. The learner's reasoning is the primary evidence; a correct pick can be a guess.
- Bracket the edge by binary search: start near the high end, jump up after a well-reasoned answer, narrow after a
  miss; stop when the teacher has enough to plan. An untested boundary must not be reported as a finding.
- The probe must not teach.

**Method** (`teacher/05-method.md`)
- Principle i, "unconditional truths first": lock in a few always-true facts that can be accepted without caveats;
  universal statements ("ALL X is done through …") and real definitions are named as strong forms; confirm each
  foundation before building on it.
- Principle ii, "How could I have discovered this?": every step motivated, starting from the problem that sends us
  down the path. Grant Sanderson (3Blue1Brown) is named as "the master reference".
- Stated mechanism: the brain will not commit to a fact that something more fundamental might contradict
  (presented as fact, no source).

**Planning** (`teacher/10-planning.md`)
- Planning is "the highest-leverage step". Scope the field, dispatch research where the agent's own picture is
  unclear, identify unconditional truths, build the minimal tree, choose Socratic or expository per stretch.
- The plan is written with a `plan_init` tool as a Mermaid `graph TD`; edges mean "requires". It is "a map, not a
  syllabus"; nodes are landmarks, and a node may take one step or five.
- "Stress-test the roots": for each foundational node ask whether it is an unconditional truth for this learner or
  a disguised theorem.
- Presenting the plan ends the turn; the learner confirms before teaching. The map is rewritten whenever teaching
  reveals something different; a repair is never a wall of text to get back on plan.
- Every graded question carries a `nodeId` and a `type` (`predict` or `check`); the latest tagged node is the live
  position. Nodes are never marked finished.

**Teaching** (`teacher/20-teaching.md`, `28-predictions.md`, `30-question-principles.md`)
- One step, one fact; "if a step needs two explanations to land, it's two steps".
- Do not announce the choreography and never label turns as plan-node chapters.
- Prediction: posed before the step, about the not-yet-taught step, shaped as a nudge at the problem with the
  current state; need not be answerable. The teaching then opens by resolving the prediction. Skippable by
  judgement.
- Check: posed after the step, shown collapsed behind a "Check your understanding" button so nothing interrupts
  reading. Must be answerable by reasoning from the session, must not ask to repeat the teacher's words, should
  apply the idea to a new case, and should be built so that a miss names the wrong model.
- A wrong answer means diagnose and repair before the next check.

**Question craft** (`shared/20-question-tools.md`)
- Two quiz mechanics chosen by the learner: multiple choice or free recall.
- Multiple choice: write the explanation before committing the correct answer; every option a bare claim with no
  reasoning; write the correct claim first and mutate it into distractors that a specific misconception would
  produce; no asymmetric formatting.
- Free recall is graded strictly against a committed answer.
- One question at a time.

**Thinking and confidence** (`shared/16-mental-model.md`, `25-confidence.md`)
- Thinking fields are "the session's primary data". A check answer can also carry `thinkingWhileReading`. Fields
  are often dictated speech and read leniently for transcription noise.
- Confidence is a 0–100 estimate that the pick is correct; at or below chance means the learner distrusts their own
  forced pick; "I don't know" is a declared gap, not a wrong answer. A confident miss may signal a misconception, a
  hesitant correct pick may be fragile.

**Voice, accuracy, formatting** (`shared/10`, `15`, `40`)
- No praise, no agreement bias, no performed profundity, no softening; "the next step is the acknowledgment".
- Verify whenever the agent's own grasp feels slightly off; flag unresolved doubt aloud and revisit at session end.
- Output is a structured markdown document with LaTeX, one callout style for load-bearing ideas, Mermaid for
  structure and flow.

**Research, demos, images** (`teacher/40`, `50`, `55`)
- Fire-and-forget background jobs: web research (one question per call, sources cited, never wait or fabricate), a
  PDF reader that returns a brief with page citations, an interactive `demo`, a precise static `visual`, and
  annotation of the learner's own image or a figure cropped from their PDF.
- Use a demo when the concept is dynamic ("build the instrument, don't describe it"); use `visual` only where exact
  geometry matters and Mermaid's layout cannot express it. The builders never see the lesson; the brief must be
  complete. "An artifact you never point at is decoration."

## Short quotes

- "Teaching what he already holds is wasted on him; teaching past what he can yet hold is lost on him."
- "A map that can't change is a wrong map."
- "A lucky right answer is nothing; a wrong answer on an honest check is gold".
- "The giveaway is never the distractors' wrongness, it's asymmetry".
- "Everything in this section deletes a default. Nothing replaces it."

## Why it matters for this wiki

These fragments are a compact, tested-in-use (by the author) prompt set for the things this wiki has so far only as
patterns: prediction before reveal, check questions that discriminate wrong models, plan before render, brief-driven
figure generation. They also show a way to keep a plan and a lesson at different resolutions, and a concrete
distractor-writing rule that the wiki's item-writing pages can be compared against.
