---
title: Perform now versus learn for later (the usability-learnability trade-off in instructions)
type: concept
tags: [action-knowledge, procedures, instructions, tutorials, how-to, job-aids, diataxis, transfer]
sources: [raw/procedural-instructions/eiriksdottir-catrambone-2011-procedural-instructions-principles-examples.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md, raw/procedural-instructions/atd-design-considerations-for-job-aids.md, raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md, raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md, raw/how-to-exemplars/google-developer-style-guide-procedures.md, raw/how-to-exemplars/lopez-alt-2020-mindscape-cooking-as-and-with-science.md, raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md, raw/skill-learning-science/neck-leuders-reinhold-2025-4cid-professional-development.md]
updated: 2026-12-03
---
# Perform now versus learn for later

The first decision for any text about how to do something: will the reader **do it now**, with the text open, or
must they **learn it** so that they can do it later, without the text and in variants? The answer changes the
format, the amount of explanation, the number of alternatives and the success measure. It is one of the two cuts
on the [knowledge-types hub](knowledge-types-for-explanation.md).

## Three independent sources, one split

| Source | Perform now | Learn for later |
|---|---|---|
| Eiriksdottir & Catrambone 2011 (review, abstract only) | specific procedural instructions and examples that closely resemble the task give the best **initial performance** | more general instructions that require problem solving give better **learning and transfer**; fading and combining instruction types can serve both ([note](../../raw/procedural-instructions/eiriksdottir-catrambone-2011-procedural-instructions-principles-examples.md)) |
| Diataxis | **how-to guide**: user at work, competent, titled by goal, conditional imperatives ("If you want x, do y"), may include "thinking and judgement" | **tutorial**: user at study, one reliable path, visible result at every step, a "narrative of the expected", alternatives ignored ([note](../../raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md)) |
| Job-aid practice (ATD) | job aid or checklist: a reminder of a task already learned, at the point of work | training ([note](../../raw/procedural-instructions/atd-design-considerations-for-job-aids.md)) |

The review's wording: "The results suggest a trade-off between usability and learnability." It also notes that
learners typically opt for low effort, following steps without building a model
([note](../../raw/procedural-instructions/eiriksdottir-catrambone-2011-procedural-instructions-principles-examples.md)).
Diataxis calls the tutorial/how-to conflation the most common one in software documentation.

Supporting cases from other strands:

- **Heiser et al. 2004** set aside the argument that letting users infer steps deepens understanding, because a
  one-time assembly is a performance goal; their principle "no step omitted" is a perform-now rule
  ([note](../../raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md)).
- **Stencils** (in-application overlay tutorial) let users finish 26% faster (p = .057, short of significance) and
  skip fewer steps, but they learned the same as paper users and felt slightly less able to work alone (p = .051;
  22 girls aged 12-16, one application) ([Kelleher & Pausch 2005](../../raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md)).
  Perform-now support is not learning support.
- **4C/ID** separates procedural information (just in time, faded) from supportive information (before practice,
  kept available) at course level ([4C/ID](four-component-instructional-design.md)).
- **Quick reference handbooks** tier the same knowledge by time pressure: memory items, immediate items, reference
  items and a quick reference card ([Burian 2014](../../raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md)).

## What changes with the mode

| Decision | Perform now | Learn for later |
|---|---|---|
| Artefact | job aid, how-to, checklist, quick reference card | lesson, tutorial, course unit |
| Steps | every distinct step shown; repeats collapsed after a few full showings | steps plus the principle behind them; some steps left for the learner to infer or complete |
| Explanation | one clause of "why" or a link | mental model and expert approach, before practice ([cognitive apprenticeship](cognitive-apprenticeship.md)) |
| Alternatives | "give only the best way" (Google style guide, [note](../../raw/how-to-exemplars/google-developer-style-guide-procedures.md)) | the variables that change the outcome, so the learner can adapt ("route plus map", López-Alt, [note](../../raw/how-to-exemplars/lopez-alt-2020-mindscape-cooking-as-and-with-science.md)) |
| Support | stays | fades ([worked examples and fading](worked-examples-and-fading.md), [expertise reversal](expertise-reversal-effect.md)) |
| Success measure | task completed now: time, errors | performance later on a changed case without the aid ([measuring action knowledge](measuring-action-knowledge.md)) |

## Contradiction recorded

Google's style guide says to give only the best way because alternatives confuse readers; López-Alt gives a route
plus the whole map so readers can adapt; wikiHow keeps alternatives as separate Methods. The proposed resolution
by mode (one way for perform-now, the map for learn-for-later) is an assumption; no source tests it
([how-to exemplars strand](../syntheses/strand-how-to-exemplars.md)).

## What it means for generating

- Ask, or infer from the text, which mode the reader is in; if the text serves both, emit **two artefacts** (a lesson
  and a job aid) rather than one compromise page (assumption, derived from the three sources above).
- In a lesson, fade the job aid over successive tasks; in a job aid, do not teach.
- Do not judge a learn-for-later artefact by how smoothly readers follow it the first time
  ([practice schedules](retrieval-practice-and-desirable-difficulties.md#skill-practice-schedules-performance-versus-learning)).

Related: [Diataxis](../entities/diataxis.md), [checklists and job aids](checklists-and-job-aids.md),
[minimalism](minimalism-in-instruction-design.md), [swimlane and step list](../patterns/swimlane-and-step-list.md),
[procedural strand](../syntheses/strand-procedural-instructions.md).
