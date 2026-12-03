---
title: Common shape of explainer production processes
type: process
tags: [process, synthesis, comparison, production, testing, script-first]
sources: [raw/production-processes/kurzgesagt-our-video-process.md, raw/production-processes/kurzgesagt-1200-hours-video.md, raw/production-processes/pudding-how-to-make-dope-shit-part-3.md, raw/data-storytelling/davis-2020-pitching-a-visual-essay.md, raw/production-processes/sanderson-dwarkesh-interview-making-videos.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/production-processes/distill-review-process-and-worksheet.md, raw/interactive-articles/distill-2021-hiatus.md, raw/production-processes/corum-see-think-design-produce-3.md, raw/production-processes/storybench-nyt-graphics-ebola.md, raw/production-processes/guardian-homan-square-how-we-made.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/static-visual-formats/evans-2020-how-i-write-useful-programming-comics.md, raw/process-layer/alley-craftscicom-ae-tutorial.md]
updated: 2026-12-02
---
# Common shape of explainer production processes

What the documented processes in this folder share, and where they differ. The comparison is this wiki's
synthesis (assumption) over the individual process pages, each of which carries its own sources:
[Kurzgesagt](kurzgesagt-video-process.md), [3Blue1Brown](3blue1brown-video-process.md),
[The Pudding](the-pudding-visual-essay-process.md), [newsroom graphics desks](newsroom-graphics-desk-process.md)
(NYT, Guardian), [Nicky Case](nicky-case-explorable-process.md), [Red Blob Games](red-blob-games-interactive-tutorial-process.md),
[Distill](distill-article-and-review-process.md), [Julia Evans](julia-evans-zine-process.md),
[assertion-evidence slides](assertion-evidence-slide-making.md). Earlier summary:
[strand: production processes](../syntheses/strand-production-processes.md).

## The shared spine

1. **Gate on a point worth making.** A finding (Pudding pitch), a "cool thing to show" (Sanderson), a clear
   thought (Corum), a question the reader will love (Case), a surprising fact (Evans), a message sentence (Alley).
   Nobody starts building from a topic alone.
2. **Fix the argument as text, in units.** Script with about a dozen drafts ([Kurzgesagt](../entities/kurzgesagt.md)), script of scenes
   (Guardian), message sentences (Alley), outline of beats (Case), step list (Patel, Pudding stepper).
3. **Draft the visual cheaply, per unit.** Sketches per scene (Kurzgesagt, NYT), static drafts in Keynote
   (Pudding), slider before drag handle (Patel), paper-and-scan drafts (Evans), sketched "bones" (Guardian).
4. **Build.** Illustrate and animate; code the diagram as controls → algorithm → view; lay out pages.
5. **Review and cut.** Team reviews every few days, restraint rituals, cut 10%, separate scored criteria.
6. **Revise after publication** in some cases (Patel's year-later redesign; Kurzgesagt's withdrawn videos).

## Comparison

| Process | Entry gate | Central text artefact | Cheap visual draft | Who checks, and for what | Named hardest part | Effort (self-reported) |
|---|---|---|---|---|---|---|
| Kurzgesagt | exciting topic; research changes the view | script, ~12 drafts; sourcesheet | sketch per scene | experts: correctness and simplification; team reviews | writing ("the bottleneck") | ≥1200 h |
| 3Blue1Brown | "cool thing to show" | script, restructured | sometimes the picture comes first | himself, against a checklist; SoME peers | curse of knowledge | not stated |
| [The Pudding](../entities/the-pudding.md) | finding "no matter the results" | pitch with finding (≥4 drafts); message list | Keynote static drafts | editors at pitch | a hard conclusion | days to months; one year in one case |
| Newsroom desks | visual potential of the story | reporter's draft; script of scenes | ugly sketches, browser sketches | graphics director; team restraint | the clear thought | 2-4 weeks per package |
| [Nicky Case](../entities/nicky-case.md) | cause → effect idea; the question | outline of BUT/THEREFORE beats | prototypes (9 months discarded in one case) | friends at outline stage; playtesters | not named; backtracking | months |
| [Red Blob Games](../entities/red-blob-games.md) | topic used in real projects | text and diagram in either order | slider version first | himself, often much later | diagram design | not stated |
| [Distill](../entities/distill-pub.md) | "outstanding communication" as a criterion | full article | not documented | editors and reviewers with a 1-5 worksheet; public issues | effort plus rare skill mix | "100+ hours" (unverified); 50+ h editor mentoring |
| [Julia Evans](../entities/julia-evans.md) | topic she knows well; surprising fact | short list of facts | hand-drawn pages | 10-20 learner beta readers with fixed categories | writing short | not stated |
| Assertion-evidence | message sentences | headline sequence | not documented | rehearsal | not stated | not stated |

## Where they differ

- **Who the tester is.** Experts (Kurzgesagt, Distill, NYT editors) check correctness and simplification;
  learners (Evans, Case's friends and playtesters) check confusion. Only Evans and Case document learner testing,
  and Evans explicitly wants learners rather than experts as testers (paraphrase). No process measures learning outcomes.
- **Text first or picture first.** Script-first is the norm (Kurzgesagt, Guardian, Alley); Sanderson's zeta video and
  Patel's "sometimes diagram first" are counter-examples; the Guardian's story changed while the format stayed fixed.
  The stable unit is the scene/step, not the frozen text ([script-first pipeline](../concepts/script-first-pipeline.md)).
- **Question first or data first.** Blinderman: start from a question; Davis and the Pudding editors: explore data,
  but do not build before a finding ([finding before form](../concepts/finding-before-form.md)).
- **When the format is chosen.** Early and fixed (Guardian: scroll with re-arranging objects), by iteration cost
  (Pudding: stacked, scroller, stepper), or by the content's mechanism (Patel: reader controls the algorithm's inputs).
- **Team versus solo.** Studio and newsroom pipelines hand artefacts between specialists; Sanderson, Patel and
  Evans keep the loop in one head and say the detail work is where the thinking happens.
- **Explicit rubric versus taste.** Distill and SoME write criteria down; newsrooms rely on a director's judgement
  and team restraint ("allow taste to triumph over possibility").
- **Where polish sits.** Kurzgesagt spends most hours on illustration and animation; Sanderson ranks polish last;
  Evans's best-loved comics were phone photos of a notebook.

## What none of them does (gaps)
- Measure learning with a held-out question set ([test with questions, not ratings](../patterns/test-with-questions-not-ratings.md)).
- Write down how the visual metaphor or representation is chosen; all describe *that* it is sketched, not *how*
  it is found ([find the representation](../patterns/find-the-representation.md) is the nearest).
- Document Ciechanowski's, Quanta's or a course-design team's process (no first-person source found).

## Implications for a generator (assumption)
- Put the review gates on the cheap artefacts: finding, scene list, sketch; not only on the render
  ([plan before render](../patterns/plan-before-render.md), [sketch before build](../concepts/sketch-before-build.md)).
- The hardest named steps (finding the point, writing, unpacking for a newcomer) are the ones to spend model
  effort on; rendering is the cheaper half ([where effort goes](../concepts/where-effort-goes.md)).
- Mirror both kinds of tester, expert and learner, and do not let either stand in for the other
  ([LLM mirror of human production](../concepts/llm-mirror-of-human-production.md),
  [learner feedback loops](../concepts/learner-feedback-loops.md)).
- Draft proposal: [text-to-explanation pipeline](text-to-explanation-pipeline.md); judging criteria:
  [quality rubric](quality-rubric.md).
