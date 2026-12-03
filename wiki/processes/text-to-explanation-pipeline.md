---
title: "Text-to-explanation pipeline (DRAFT proposal)"
type: process
tags: [process, pipeline, llm, generation, proposal, draft]
sources: [raw/llm-generated-explanations/diagrammergpt.md, raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/learn-your-way-google.md, raw/tooling/text2vis-2025.md, raw/tooling/vegachat-2026.md, raw/production-processes/kurzgesagt-our-video-process.md, raw/production-processes/corum-see-think-design-produce-3.md, raw/production-processes/storybench-nyt-graphics-ebola.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/data-storytelling/davis-2020-pitching-a-visual-essay.md]
updated: 2026-12-02
---
# Text-to-explanation pipeline (DRAFT proposal)

> **Status: proposal, not a documented practice.** No source describes this pipeline. It is this wiki's
> construction (assumption) from the documented human processes ([common shape](common-shape.md)) and the
> generation systems read in the LLM strand ([strand: LLM-generated explanations](../syntheses/strand-llm-generated-explanations.md)).
> Nothing here has been built or tested. Each step names the pages it rests on and marks what is assumed.
> The decisions it needs from the owner are listed in [open questions](../syntheses/open-questions.md).

**Input**: a plain text (article, notes, lecture transcript, policy, paper section) and optionally a stated
reader and output format. **Output**: an interactive HTML page, a static figure set, or a slide deck, plus the
plan, a claims ledger and a critique report.

## Overview

```
 text ─▶ 1 ANALYSE ─▶ 2 STRATEGY ─▶ 3 STORYBOARD ─▶ 4 MEDIUM+TOOLS ─▶ 5 RENDER ─▶ 6 CRITIQUE ─▶ 7 REVISE ─┐
          │ gate: finding?   │ checks written   │ gate: plan review        │              │ screenshots,  │
          ▼ stop / ask       ▼ first            ▼ (lint + sim. reader)     ▼              │ rubric, quiz  │
                                                        ▲                                  ▼               │
                                                        └──── failures routed to the level they came from ◀┘
```

The human analogues: steps 1-3 are the research, script and sketch phases that every documented process
front-loads ([Kurzgesagt](kurzgesagt-video-process.md), [newsroom desks](newsroom-graphics-desk-process.md));
step 6 combines the expert review ([Distill](../entities/distill-pub.md), [Kurzgesagt](../entities/kurzgesagt.md)) with the learner review (Evans, Case) that human teams
do separately ([LLM mirror of human production](../concepts/llm-mirror-of-human-production.md)).

## Step 1. Analyse the text
**Do.**
- Split by reader need (understanding vs how-to vs reference vs tutorial) and classify each section by explanation
  type: mechanistic, functional, contrastive, conceptual, structural, procedural, narrative, justificatory.
- State the **core insight** as one sentence with a verb and the question it answers. **Gate**: if the text has no
  finding, stop or ask (the Pudding's "stronger narrative coming out of the data").
- Name the **reader**: prior knowledge, start and target level, purpose, time available.
- **Unpack** what the expert author left implicit: chunked terms, abbreviations, skipped steps.
- List likely **misconceptions** of this reader about this content.
- Build the **claims ledger**: every factual claim tied to a source passage; numbers extracted verbatim.
- If the content is a system with rules: extract the **cause → effect chain** and the model (formulas, rules); if
  none can be extracted without inventing one, mark the content as non-simulatable.
- Run an **opportunity scan**: trends, locations, processes, comparisons, mechanisms that need a figure.

**Artefact.** Analysis record (part of the plan): `{sections:[{type, need}], finding, question, reader, unpacked_terms, misconceptions, claims:[claim→passage], model|null, opportunities}`.

**Rests on.** [Explanation types and strategy selection](../concepts/explanation-types-and-strategy-selection.md),
[finding before form](../concepts/finding-before-form.md), [question-first story planning](../concepts/question-first-story-planning.md),
[curse of knowledge](../concepts/curse-of-knowledge.md), [misconceptions first](../concepts/misconceptions-first.md),
[levels of explanation](../concepts/levels-of-explanation.md), [source sheets and method sections](../concepts/source-sheets-and-method-sections.md),
[explaining without a simulatable model](../concepts/explaining-without-a-simulatable-model.md), [The Pudding process](the-pudding-visual-essay-process.md),
[Nicky Case process](nicky-case-explorable-process.md) (cause → effect).

**Assumptions.** That an LLM classifies paragraph types reliably (untested); that it predicts *real* rather than
plausible misconceptions (untested; needs concept inventories); that it can recover a model from text without
inventing one (open).

## Step 2. Choose the explanatory strategy and patterns
**Do.**
- Per section, pick the lead strategy, sequence, visual form and (for HTML) interaction from the selection guide in
  the [pattern catalogue](../patterns/README.md); apply the cross-cutting rules (known misconception → wrong model
  made to fail; question-arriving reader → answer first; interaction only where it buys thinking).
- Always add the system-level patterns: plan, annotate, accent on grey, colour-coded vocabulary, main line plus details,
  flagged sources, lint, render loop.
- **Write the check questions now** (backward design): questions that separate the target model from the
  misconception. Keep them out of the generator's later context.

**Artefact.** Strategy record: chosen patterns per section with one-line reasons and rejected alternatives; check questions.

**Rests on.** [Pattern catalogue](../patterns/README.md), [backward-designed lesson](../patterns/backward-designed-lesson.md),
[test with questions, not ratings](../patterns/test-with-questions-not-ratings.md), [form from the question](../patterns/form-from-the-question.md),
[expertise reversal effect](../concepts/expertise-reversal-effect.md).

**Assumptions.** The selection guide is itself a synthesis (assumption) and contested pairs are unresolved:
answer-first vs tension-first, analogy-first vs instance-first, worked example vs attempt-first.

## Step 3. Storyboard (scene list) and plan review
**Do.**
- Write the ordered scene/step list: `{claim, visual idea, new element, emphasis, connective (but/therefore), alt}`,
  plus entities with colours and pictures, hook and scope line.
- For each figure, a low-fidelity sketch description: the one clear thought and the smallest data or example that
  shows it.
- **Gate: review the plan as text** before anything is drawn: the [editorial lint pass](../patterns/editorial-lint-pass.md)
  checks that apply to outlines (motivating question, concrete before abstract, one new thing per step, no "and then",
  each figure one idea), and a simulated naive reader narrating per scene (Evans categories: learned / confused /
  question). For slides: read the headline sequence alone.
- Optionally produce two or three alternative storyboards or forms and let a judge or human pick.

**Artefact.** The plan (steps as data), editable by a human.

**Rests on.** [Plan before render](../patterns/plan-before-render.md), [script-first pipeline](../concepts/script-first-pipeline.md),
[sketch before build](../concepts/sketch-before-build.md), [steps as data](../concepts/steps-as-data.md),
[one step list, many renders](../patterns/one-step-list-many-renders.md), [but/therefore spine](../patterns/but-therefore-spine.md),
[assertion-evidence slide making](assertion-evidence-slide-making.md), [learner feedback loops](../concepts/learner-feedback-loops.md),
Case's outline-stage tests ([Nicky Case process](nicky-case-explorable-process.md)), Distill's lesson that late critique comes
too late ([Distill process](distill-article-and-review-process.md)).

**Assumptions.** That plan review catches most problems more cheaply than render review (inferred from human practice;
no ablation of planning was read); that a simulated reader finds the confusions real readers find (untested; Evans
warns people are poor at simulating others' confusion).

## Step 4. Choose medium and tooling
**Do.**
- **Medium** from the reader's context and the content: static stack by default; stepper or scroller when change over
  steps is the point; interactive figure only for a prediction, goal, personal look-up or simulation; slides when the
  output is presented; video is out of scope.
- **Tooling** by the format spectrum: declarative where possible ([Vega-Lite](../entities/vega-lite.md) or [Observable Plot](../entities/observable-plot.md) for charts; [Mermaid](../entities/mermaid.md)/D2 or
  relation-first layout for box-and-arrow diagrams; KaTeX for maths), plain HTML+SVG+JS with sliders for bespoke
  interactive figures, Marp/reveal.js/Quarto for decks; one self-contained HTML file where possible.
- **Page system**: emit a few design tokens once (measure, type scale, palette with roles, figure widths) and a
  banned-defaults list; one register, one deliberate variation axis.

**Artefact.** Render spec: format, library per figure, tokens, ban list.

**Rests on.** [LLM output format spectrum](../concepts/llm-output-format-spectrum.md), [strand: tooling](../syntheses/strand-tooling.md),
[single-file portability](../concepts/single-file-portability.md), [content-style separation](../concepts/content-style-separation.md),
[page system from tokens](../patterns/page-system-from-tokens.md), [explanation design tokens](../concepts/explanation-design-tokens.md),
[static-first visual storytelling](../concepts/static-first-visual-storytelling.md), [scroller vs stepper](../concepts/scroller-vs-stepper.md),
[cost of interactivity](../concepts/cost-of-interactivity.md), [distributional convergence and the AI look](../concepts/distributional-convergence-and-the-ai-look.md),
[Red Blob Games process](red-blob-games-interactive-tutorial-process.md) (documents, not apps; sliders first).

**Assumptions.** The tool reliability ratings are mostly estimates; no head-to-head benchmark of SVG vs Plot vs Vega-Lite
for the same prompt was found. Whether a distinctive look improves learning, not only perceived quality, is untested.

## Step 5. Render
**Do.**
- Generate per step from the plan; charts as channel mappings, diagrams as relations, not coordinates.
- Annotations, labels and headlines as real text drawn in code (never inside an image model).
- Generate figure descriptions from the spec (short alt, long description, data table), the claims ledger as a
  sources section, and flags at each simplification.
- Interactive figures: controls → input → algorithm → output → view, redraw on change; untouched default shows the finding.

**Artefact.** Page/deck source plus validated specs.

**Rests on.** [Render, validate, repair loop](../concepts/render-look-fix-loops.md), [annotate the finding](../patterns/annotate-the-finding.md),
[layered figure description](../patterns/layered-figure-description.md), [flagged simplifications and sources](../patterns/flagged-simplifications-and-sources.md),
[input-output figure](../patterns/input-output-figure.md), [DiagrammerGPT](../entities/diagrammergpt.md) (labels drawn as text).

## Step 6. Critique against the rubric (with screenshot review)
**Do.**
1. **Validate**: schema/compile checks; render headless in a browser; console errors; invalid render scores zero.
2. **Automatic checks** at phone and desktop widths, with and without reduced motion: overlap and clipping, contrast,
   keyboard reachability, reflow, number of bound colours, number match between figures and claims ledger.
3. **Screenshot review**: a vision model looks at each step's screenshot (and the default state of each interactive
   figure) with the plan beside it; critiques are anchored to element IDs or regions.
4. **Rubric passes**, one prompt per group of the [quality rubric](quality-rubric.md), each with output
   `{location, criterion, pass/fail, fix}`; per-input criteria derived from the plan (does the default state show the
   finding? is the accent on the concept of this step?).
5. **Simulated reader**, then a **model quiz** with the held-out check questions (TeachQuiz-style proxy).

**Artefact.** Critique report: failures with location, rule and level of origin.

**Rests on.** [Render, look, fix loop](../patterns/render-look-fix-loop.md), [render, look, fix loops](../concepts/render-look-fix-loops.md),
[accessibility checks for generated explanations](../concepts/accessibility-checks-for-generated-explanations.md),
[evaluating generated explanations](../concepts/evaluating-generated-explanations.md), [generated explanation failure modes](../concepts/generated-explanation-failure-modes.md),
[editorial lint pass](../patterns/editorial-lint-pass.md), [3Blue1Brown process](3blue1brown-video-process.md) (output must be judged by eye).

**Assumptions.** VLM judges align only moderately with human design judgement (reported Pearson about 0.65-0.71 in
one tooling paper); screenshots miss interaction sequences; a model quiz is a proxy for learning, not a measure.

## Step 7. Revise
**Do.**
- **Route each failure to the level where it arose**: a wrong finding or wrong strategy goes back to steps 1-2, a
  confusing sequence to step 3, a wrong form to 4, overlap or contrast to 5. Higher-level errors cannot be repaired
  lower down.
- Targeted repair prompts quoting the failing element and the rule; keep the best version so far; cap iterations.
- Hand to a human: the list of simplifications for sign-off, any claim not traceable to the input, and every claim
  added from outside the input text.

**Artefact.** Final output plus plan, claims ledger and critique log.

**Rests on.** [Nested model of visualization design](../concepts/nested-model-of-visualization-design.md),
[render, look, fix loop](../patterns/render-look-fix-loop.md), [Kurzgesagt process](kurzgesagt-video-process.md) (expert loop on simplifications).

**Assumptions.** Iteration cap and stopping rule unknown; latency and cost per explanation unmeasured.

## Outside the loop: real readers
For any pattern or template that will be reused, run small reader tests: discriminating questions after a delay, and
location-tied feedback categories; store results per pattern so the catalogue's Evidence sections can be updated
([test with questions, not ratings](../patterns/test-with-questions-not-ratings.md), [Julia Evans process](julia-evans-zine-process.md)).

## What this pipeline cannot do (from the sources)
- Expert verification of facts not in the input (Kurzgesagt's 2-3 collaborating experts).
- Real learner testing; simulated readers are a supplement.
- Guarantee that the chosen representation is the *best* one: the human sources describe that this step is hard and
  sketched, not how it is done ([find the representation](../patterns/find-the-representation.md)).

## Related
[Common shape](common-shape.md) · [Quality rubric](quality-rubric.md) · [Open questions](../syntheses/open-questions.md) ·
[Plan then render](../concepts/plan-then-render.md)
