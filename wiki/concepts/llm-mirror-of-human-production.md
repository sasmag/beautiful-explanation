---
title: Which human production steps an LLM pipeline can mirror
type: concept
tags: [process, llm, pipeline, generation]
sources: [raw/production-processes/kurzgesagt-our-video-process.md, raw/production-processes/kurzgesagt-1200-hours-video.md, raw/production-processes/corum-see-think-design-produce-3.md, raw/production-processes/storybench-nyt-graphics-ebola.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/production-processes/sanderson-dwarkesh-interview-making-videos.md, raw/production-processes/redblobgames-making-of.md, raw/production-processes/pudding-how-to-make-dope-shit-part-3.md]
updated: 2026-12-02
---
# Which human steps an LLM pipeline can mirror

The mapping below is this wiki's own analysis (assumption) on top of the documented steps.

| Human step (source) | Artefact | LLM analogue | Confidence |
|---|---|---|---|
| Assess story and "visual potential" (NYT desk) | opportunity list | scan the input text for claims that need a diagram: trends, locations, processes, comparisons | high |
| Choose question and finding (Pudding) | one-line question + answer | extract question, thesis, audience from the text; stop if no finding | high |
| Research with sourcesheet ([Kurzgesagt](../entities/kurzgesagt.md)) | sourcesheet | claims ledger tied to input passages | high for provided text; low for new facts (needs experts) |
| Script in about 12 drafts (Kurzgesagt) | script | outline then compress/rewrite passes | medium |
| Scene list / sketching (Kurzgesagt, Corum) | scenes with visual idea | structured scene plan reviewed before render | high |
| Pick shape and format by cost (Pudding) | format decision | rule-based chooser | medium |
| Build diagram: controls, algorithm, output, view (Red Blob) | state model + view | emit state/derive/draw code; default to redraw-everything | high |
| Judge the look (Sanderson: needs a multimodal view) | screenshot critique | render, screenshot, critique, fix | medium; see [render-look-fix-loops](render-look-fix-loops.md) |
| Beta readers: learned / confused / question (Evans) | categorised comments | simulated learner reports per scene | medium, simulated confusion is unreliable (assumption) |
| Expert fact-check (Kurzgesagt) | corrections | retrieval and cross-check; human sign-off for high stakes | low |
| Music, narration, handmade animation | assets | out of scope for static/HTML targets | n/a |

## Observations
- Sources place the hardest work in thought-extraction and script, which an LLM can attempt
  ([where-effort-goes](where-effort-goes.md)).
- Sanderson reports LLMs failing on his animation code because the output must be judged by eye
  ([note](../../raw/production-processes/sanderson-dwarkesh-interview-making-videos.md)); loops with
  rendering are therefore essential.
- Human teams iterate on cheap artefacts first; a pipeline should have review gates after plan and
  scene list, not only after final render ([sketch-before-build](sketch-before-build.md)).

Related: [plan-then-render](plan-then-render.md), [render-validate-repair-loop](render-look-fix-loops.md),
[learner-feedback-loops](learner-feedback-loops.md), [source-sheets-and-method-sections](source-sheets-and-method-sections.md).
