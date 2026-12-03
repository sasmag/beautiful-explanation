---
title: Kurzgesagt video production process
type: process
tags: [process, video, script-first, sourcesheet, expert-review, studio]
sources: [raw/production-processes/kurzgesagt-our-video-process.md, raw/production-processes/kurzgesagt-1200-hours-video.md, raw/visual-math-craft/kurzgesagt-process.md, raw/other-traditions-and-critiques/kurzgesagt-can-you-trust-video.md]
updated: 2026-12-02
---
# Kurzgesagt video production process

How the Munich studio [Kurzgesagt](../entities/kurzgesagt.md) makes an animated science video, as described
on its own website, in its 2020 behind-the-scenes video (read via a third-party caption transcript) and in a
2024 Forbes interview with founder Philipp Dettmer. Video is not a target format of this wiki, but the
upstream half of the process (research, script, sketch per scene) is the clearest documented
**script-first** pipeline we have.

**Source quality.** The official process page was read in full; the 1200-hours video only through an
auto-generated transcript (crew sizes, weeks and panel counts are (unverified)); the Forbes interview in part.
Nothing was found on how Kurzgesagt structures a script or designs its metaphors.

## Steps and artefacts

| # | Step | What happens | Artefact handed on | Source |
|---|---|---|---|---|
| 1 | Topic | Pick from a long topic list, "whatever we find exciting at the time" | topic | [1200h](../../raw/production-processes/kurzgesagt-1200-hours-video.md) |
| 2 | Research | Books and primary sources; field experts consulted; the team "often has to change our view" | research notes; **sourcesheet** per video, published, "to prove our claims and make our process transparent" | [official page](../../raw/production-processes/kurzgesagt-our-video-process.md) |
| 3 | Script | Rough first draft after a few weeks of research; "about a dozen drafts" to cut unnecessary bits; experts review | script ("the backbone of our videos") | official page; [Forbes / What we do](../../raw/visual-math-craft/kurzgesagt-process.md) |
| 4 | Expert loop | On complex topics several experts are contacted and two or three end up collaborating; script goes out, notes come back, revisions repeat; Dettmer describes "a fine line between over-simplifying and making things overly-complicated" | corrected script | [Forbes note](../../raw/visual-math-craft/kurzgesagt-process.md) |
| 5 | Sketching | Visual metaphors and ideas per scene, transitions between ideas, which scenes need the most attention | sketches / scene plan | official page; 1200h |
| 6 | Illustration | Vector and pixel illustration, infographics; recurring characters; about 200 panels by 2-3 illustrators over 8-12 weeks (unverified); "find the right image for the words" | illustrated scenes | 1200h |
| 7 | Voiceover | One narrator, recorded after illustration; "the voiceover provides the timing for the animation team" | timed narration | official page |
| 8 | Animation | Scenes taken apart and moved by hand in After Effects; 2-3 animators, 8-10 weeks (unverified) | animated cut | 1200h |
| 9 | Music and sound | Original score composed to the finished video | final video | official page |

Total effort: "at least 1200 hours" per video (self-reported; see [where effort goes](../concepts/where-effort-goes.md)).

## Iteration and testing points
- **Script drafts** (about twelve) are the main loop; the stated goal of the cutting is a new perspective
  delivered "without them really noticing".
- **Expert fact-check** is a negotiation about *simplification*, not only correctness: both sides revise
  until each "can live with" the result (Forbes, paraphrase).
- **Team reviews** every few days; 2-4 videos are in different stages at once; "countless revisions"
  (1200h transcript).
- **After publication**: the studio has publicly withdrawn two 2015 videos that no longer met its standards
  (secondary summaries of the 2019 video "Can You Trust Kurzgesagt Videos?"; video not watched).
- No reader or learner testing is documented. Quality control is expert-facing, not learner-facing.

## Hardest part
The team says so directly: "Writing is the bottleneck for our videos and very hard to speed up." Illustration
and animation take the most hours, but the intellectual bottleneck is the script
([where effort goes](../concepts/where-effort-goes.md)).

## What transfers to generating explanations (assumption)
- **Script before pictures, sketch per scene**: the argument is fixed as text, and visual ideas are chosen per
  scene in a separate step ([script-first pipeline](../concepts/script-first-pipeline.md),
  [sketch before build](../concepts/sketch-before-build.md)).
- **Sourcesheet** becomes a claims ledger beside the output
  ([source sheets and method sections](../concepts/source-sheets-and-method-sections.md),
  [flagged simplifications and sources](../patterns/flagged-simplifications-and-sources.md)).
- **Expert review of simplifications** is the step an LLM cannot mirror from the input text alone; a pipeline
  can at most list every simplification it made for a human to sign off
  ([LLM mirror of human production](../concepts/llm-mirror-of-human-production.md)).
- Voiceover-timed animation and the score are out of scope for HTML, static and slide outputs.

## Related
[Common shape of explainer production](common-shape.md) ·
[3Blue1Brown video process](3blue1brown-video-process.md) ·
[Text-to-explanation pipeline (draft)](text-to-explanation-pipeline.md) ·
[Cast and scene](../patterns/cast-and-scene.md) (recurring characters)
