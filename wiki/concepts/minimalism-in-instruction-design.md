---
title: Minimalism in instruction design (Carroll's action-first manuals)
type: concept
tags: [action-knowledge, procedures, minimalism, documentation, error-recovery, software, carroll]
sources: [raw/procedural-instructions/van-der-meij-lazonder-1994-minimal-manuals.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md, raw/motor-tool-and-behaviour/grossman-fitzmaurice-2010-toolclips.md, raw/motor-tool-and-behaviour/van-der-meij-2013-eight-guidelines-software-video.md, raw/how-to-exemplars/wikihow-writers-guide.md, raw/procedural-instructions/atd-design-considerations-for-job-aids.md]
updated: 2026-12-03
---
# Minimalism in instruction design

John Carroll's approach to software manuals (*The Nurnberg Funnel*, not read), known here through a 1994 Dutch
summary by van der Meij and Lazonder, read in full ([note](../../raw/procedural-instructions/van-der-meij-lazonder-1994-minimal-manuals.md)).
Starting point: software users want to work quickly, in their own way, on meaningful tasks, and seldom want to
understand the program's structure for its own sake.

## Four principles

1. **Action first.** Let users do something quickly; support exploration; respect the integrity of the user's actions.
2. **Anchor in the user's real tasks.** Choose or design realistic tasks; the structure of the manual mirrors the
   structure of the task.
3. **Support error recognition and recovery.** Prevent errors where possible; give error information where actions
   are error-prone and correction is hard; support detection, diagnosis and correction; give it immediately.
4. **Support reading to study, to do and to locate.** Be brief, do not explain everything; make each chapter
   self-contained.

A minimal manual has four information types: background, action, error and coordinating information; action steps
are numbered and error information is set in italics so it is recognisable at a glance. Leaving things out is
treated as a hypothesis to test: too little information gives inflexible behaviour (no mental model), too much makes
users skip sections. Formative testing with 5-8 users per round is reported as enough to see the main strengths and
weaknesses. Exception named in the source: safety-critical equipment (a welding robot) keeps warnings and does not
encourage exploration.

## Reported effects (relayed, one study each)

| Finding | Number | Status |
|---|---|---|
| Minimal manual vs state-of-the-art manual (Carroll et al. 1987) | 40% less learning time, 58% more tasks correct | "in one study"; relayed, not checked at source |
| Error information frequency (Lazonder & van der Meij) | one note per 3 actions effective; one per 5 "just" not significant | only two rates reported; the lowest known to work, not a tested optimum |
| With error information | 33% faster error recognition in training; 28% better diagnosis and 73% more successful correction afterwards | relayed |
| Time users spend on errors (Carroll) | 30-50% | relayed, unverified at source |

## Echoes in later sources

- **Operative, not descriptive help.** Short contextual video clips beat function-oriented online help (70% vs 10%
  completion), but not significantly operative static help; the authors caution that operative content may be the
  active ingredient ([ToolClips](../../raw/motor-tool-and-behaviour/grossman-fitzmaurice-2010-toolclips.md)). van der
  Meij's video guideline 5: "procedural rather than conceptual information"
  ([note](../../raw/motor-tool-and-behaviour/van-der-meij-2013-eight-guidelines-software-video.md)).
- **Diataxis**: tutorials minimise explanation and link to it; how-to guides are "action and only action"
  ([note](../../raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md)).
- **wikiHow** turns stories into instructions and bans generic steps
  ([note](../../raw/how-to-exemplars/wikihow-writers-guide.md)).

## Contradictions recorded

- **Brevity vs completeness.** Minimalism: be brief, let users discover details. Heiser et al.: omit no step in
  assembly instructions. Agrawala et al.: collapse repeats after a few full showings. Likely resolved by mode: show
  every distinct step for one-time performance, omit to provoke inference only in a lesson
  ([perform now vs learn for later](perform-now-versus-learn-for-later.md); assumption).
- **Verbs or nouns.** ATD advises job aids to "favor nouns over verbs" and keywords; minimalism and Diataxis are
  action-first with imperatives ([note](../../raw/procedural-instructions/atd-design-considerations-for-job-aids.md)).
  Possibly labels on a reference aid versus step text (assumption).
- **Exploration vs errorless guidance**: see [error management](error-management-and-learning-from-errors.md).

## What it means for generating

Write each step as one action with its visible result; at error-prone steps add the likely error, how to notice
it and how to fix it; give "why" in one clause or a link; keep sections self-contained so a reader can enter at
any task; test with a handful of real users doing the task. Whether the error-note findings from 1990s software
manuals transfer to conversational or managerial procedures is open.

Related: [event segmentation and step structure](event-segmentation-and-step-structure.md),
[checklists and job aids](checklists-and-job-aids.md), [steps as data](steps-as-data.md),
[swimlane and step list](../patterns/swimlane-and-step-list.md), [knowledge-types hub](knowledge-types-for-explanation.md).
