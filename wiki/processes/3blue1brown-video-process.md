---
title: 3Blue1Brown video process (Grant Sanderson)
type: process
tags: [process, video, math, manim, solo-production, checklist]
sources: [raw/production-processes/sanderson-dwarkesh-interview-making-videos.md, raw/production-processes/3blue1brown-faq.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2021-some1-announcement.md, raw/visual-math-craft/sanderson-2022-some2-results.md]
updated: 2026-12-02
---
# 3Blue1Brown video process

How [Grant Sanderson](../entities/grant-sanderson-3blue1brown.md) makes a 3Blue1Brown lesson. Unlike
[Kurzgesagt](kurzgesagt-video-process.md), this is a **solo** process in which writing, programmatic animation
([Manim](../entities/manim.md)) and editing are done by one person.

**Source quality: thin.** Assembled from passages of a 2023 podcast transcript (Dwarkesh Patel), the
3Blue1Brown FAQ (partly read; two earlier "quotes" were demoted to paraphrase in a fact-check), and his 2023
lecture on the "pedagogical curse" read via caption transcript. No making-of video was watched. The order of
steps below is reconstructed from these fragments (assumption); it is not a process he wrote down.

## Steps and artefacts (reconstructed)

| # | Step | What happens | Artefact | Source |
|---|---|---|---|---|
| 1 | Topic filter | Make a video only when there is "a cool thing to show", usually a slightly different perspective (his "zeroth law") | the angle | [lecture](../../raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md) |
| 2 | Visual exploration (sometimes) | The Riemann zeta video grew from playing with a visualisation, not from a script: an unexpected image with an abrupt edge became the framing for analytic continuation | a picture that poses the question | lecture |
| 3 | Script | Drafted, then restructured; his first drafts put abstraction before examples "every time" (2021 and 2023); a search summary says he revises the script after seeing animation (unverified) | script | lecture; [SoME1 announcement](../../raw/visual-math-craft/sanderson-2021-some1-announcement.md); [FAQ note](../../raw/production-processes/3blue1brown-faq.md) |
| 4 | Animation clips | Manim is "a tool for making individual clips to be edited together later" (FAQ); code is "one and done", uncommented | clips | FAQ; [Dwarkesh](../../raw/production-processes/sanderson-dwarkesh-interview-making-videos.md) |
| 5 | Timeline, then voice | Lays out all animations on a timeline first, then records the voiceover | rough cut + narration | Dwarkesh |
| 6 | Edit | Final editing about a day in conventional video software; the small cuts are "my way of even thinking about what I want the final piece to be" (paraphrase-level quote) | finished video | Dwarkesh; FAQ |

## Iteration and testing points
- **Restructuring the script** against his own checks: motivating question, concrete before abstract, core
  ideas given diagrams, rediscoverable derivations, flagged simplifications
  ([pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md)). He says outright that the
  rule "examples before abstraction" is not self-enforcing even for him.
- **Judging by eye** during the edit: he attributes the failure of code assistants on his Manim code to the
  fact that output must be judged visually: "you need a multimodal thing that actually understands the look of
  the output."
- **Contest peer review** (SoME) is his public version of a rubric: motivation and clarity weighted highest,
  then novelty and memorability ([Summer of Math Exposition](../entities/summer-of-math-exposition.md)).
- No learner testing documented; he names rarely getting viewers to attempt problems as a self-criticism.

## Hardest part
Remembering what not knowing felt like: he names the [curse of knowledge](../concepts/curse-of-knowledge.md) as
one of two reasons good explanations are scarce; the other is that the best explanation depends on the
individual learner ([audience-specific explanation](../concepts/audience-specific-explanation.md)). He also
refuses to outsource production because "seemingly mundane details" are how he thinks about the piece
(paraphrase).

## Disagreements
- **Script-first or picture-first?** The zeta example puts the picture first; the general account and the
  [Kurzgesagt](../entities/kurzgesagt.md) process put the script first. Recorded on [script-first pipeline](../concepts/script-first-pipeline.md)
  as: scenes are the shared unit; either side may lead.
- **Polish.** The maker most identified with polished animation ranks polish last and warns others not to
  assume they need programmatic animation ([strand: visual math craft](../syntheses/strand-visual-math-craft.md)).

## What transfers to generating explanations (assumption)
- **A binary checklist pass** on the outline, because the author (or model) drifts back to abstract-first
  ([editorial lint pass](../patterns/editorial-lint-pass.md)).
- **Programmatic visuals need visual judgement**: render and look, do not trust that the code ran
  ([render, look, fix loop](../patterns/render-look-fix-loop.md)).
- **Exploring the representation can produce the hook**: a pipeline step that tries several drawings of the core
  object before fixing the script ([find the representation](../patterns/find-the-representation.md)).
- "Every movement should have a purpose that reinforces the narration" (FAQ, paraphrase, unverified) maps onto
  [motion and transition design](../concepts/motion-and-transition-design.md) and
  [key-frame panels](../patterns/key-frame-panels.md) for non-video targets.

## Related
[Common shape](common-shape.md) · [Kurzgesagt video process](kurzgesagt-video-process.md) ·
[Quality rubric](quality-rubric.md)
