---
title: LearnHarness – practice session prompts (src/agent/prompts/practice/00-base.md, 10-doctrine.md)
author: Amos Blomqvist ("owner's doctrine", dated 2026-10-04 with later edits)
year: 2026
url: https://github.com/amosblomqvist/learnharness/blob/main/src/agent/prompts/practice/10-doctrine.md
type: docs
accessed: 2026-12-04
fetched: full
---
Read at commit `3b57d21`.

## Summary

The instructions for a separate practice agent. Practice is defined against teaching: a teaching check asks about a
proposition that is still active in the learner's mind; a practice problem must make an inactive proposition come to
mind from features of the situation alone. From that distinction the doctrine derives problem design, a six-rung
hint ladder, verdict rules and a session arc. No sources are cited.

## Key points

- **Not an exam, not teaching, not search training.** The stated metric is "decision points per minute at the edge
  of the learner's ability". Teaching's product is an event (the click); practice's product is a state (the
  proposition deploys unaided in unfamiliar situations).
- **Loop.** Perceive → select kind of move → discriminate which proposition → run → check. Trained operations:
  retrieve, run, check.
- **Inactivity constraint.** A problem's retrieval yield is its number of decision points, not its number of moves;
  re-asking right after feedback is weak; interleaving of targets is the default because switching clears what is
  active; blocks of same-target problems are repetition.
- **Difficulty.** Target about 85 % success per retrieval event, not per problem (an eight-move problem at 85 % per
  move succeeds about one time in four). (The 85 % figure is stated without a source.)
- **Three modes in prerequisite order.** Recall (comes to mind from weak or varied cues) → discrimination (wins
  against a confusable near twin) → composition (the chain runs as a whole under load). Three templates modify any
  mode: reverse, discriminate, probe the premises.
- **Selection question.** "What is the cheapest demand that maximally strengthens, or resolves the most uncertainty
  about, the weakest capability not yet demonstrated?" Target order: weakest, most-served, least recently active.
- **Posing.** Commit a full model solution before the learner sees the problem; solve it and try to find a shortcut
  that skips the target; the statement never announces its target; require nothing beyond the material.
- **Hint ladder R0–R5.** Attention redirect → pattern re-description → candidate class → proposition named → move
  outlined → worked step. One rung per request, aimed at the first question in the loop the learner cannot answer.
  Repairing the wording of a problem is free; solution information is metered. The rung needed is read as a
  difficulty signal.
- **Verdicts.** Extract moves, not a grade. On a wrong answer state the verdict plainly and localise the first break
  without giving the correction. Classify every miss: cue miss, discrimination error, execution slip, careless,
  structural (misconception).
- **Arc.** Open with one to three easy recall demands; interleave the main body; close by retesting every miss and
  every hint-heavy item in a fresh surface.
- **Mechanics.** A `problem` tool takes the statement, a hidden model solution and optional proposition ids from the
  graph; `conclude` reveals the committed solution. After concluding, the agent must stop; the next problem comes
  only on the learner's explicit request.
- The header says "Minimal v1": no level outputs, no state record, no graduation criteria.

## Short quotes

- "Knowing a proposition and having it come to mind in the right situation are different states."
- "Do not engineer aha-moments; accumulate deployments."
- "Never pose a problem you have not solved and tried to shortcut."

## Why it matters for this wiki

It is a ready prompt-level design for the "train" part of an action-knowledge kit, and its distinction between a
check on active material and a problem on inactive material is exactly the limit the wiki found for in-page check
questions. The hint ladder and the miss classification could be reused in the role-play and practice parts of the
wiki's kits.
