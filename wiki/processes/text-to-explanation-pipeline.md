---
title: "Text-to-explanation pipeline (DRAFT proposal)"
type: process
tags: [process, pipeline, llm, generation, proposal, draft, experiment, action-knowledge, knowledge-types]
sources: [raw/llm-generated-explanations/diagrammergpt.md, raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/learn-your-way-google.md, raw/tooling/text2vis-2025.md, raw/tooling/vegachat-2026.md, raw/production-processes/kurzgesagt-our-video-process.md, raw/production-processes/corum-see-think-design-produce-3.md, raw/production-processes/storybench-nyt-graphics-ebola.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/data-storytelling/davis-2020-pitching-a-visual-essay.md, raw/skill-learning-science/de-jong-ferguson-hessler-1996-types-and-qualities-of-knowledge.md, raw/skill-learning-science/anderson-1982-acquisition-of-cognitive-skill.md, raw/procedural-instructions/eiriksdottir-catrambone-2011-procedural-instructions-principles-examples.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md, raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md, raw/how-to-exemplars/wikihow-writers-guide.md, raw/interpersonal-skills/fukkink-trienekens-kramer-2011-video-feedback-meta-analysis.md, raw/motor-tool-and-behaviour/sheeran-listrom-gollwitzer-2024-implementation-intentions-642-tests.md]
updated: 2026-12-03
---
# Text-to-explanation pipeline (DRAFT proposal)

> **Status: proposal, not a documented practice.** No source describes this pipeline. It is this wiki's
> construction (assumption) from the documented human processes ([common shape](common-shape.md)) and the
> generation systems read in the LLM strand ([strand: LLM-generated explanations](../syntheses/strand-llm-generated-explanations.md)).
> It has been run once, on four texts, in the first build-and-test experiment (2026-12-03,
> [experiment README](../../experiments/2026-12-first-four/README.md)); what that run showed is in
> [What the first build showed](#what-the-first-build-showed-2026-12-n--4-pages-simulated-readers-only) below. No
> human reader has seen a generated page yet, so nothing here is validated on readers. Each step names the pages it
> rests on and marks what is assumed. The decisions it needs from the owner are listed in
> [open questions](../syntheses/open-questions.md) and taken ones in [owner decisions](../syntheses/owner-decisions.md).

**Input**: a plain text (article, notes, lecture transcript, policy, paper section) and optionally a stated
reader and output format. **Output**: an interactive HTML page, a static figure set, or a slide deck, plus the
plan, a claims ledger and a critique report.

## Overview

```
 text ─▶ 0 KIND ─▶ 1 ANALYSE ─▶ 2 STRATEGY ─▶ 3 STORYBOARD ─▶ 4 MEDIUM+TOOLS ─▶ 5 RENDER ─▶ 6 CRITIQUE ─▶ 7 REVISE ─┐
                    │ gate: finding?   │ checks written   │ gate: plan review        │              │ screenshots,  │
                    ▼ stop / ask       ▼ first            ▼ (lint + sim. reader)     ▼              │ rubric, quiz  │
                                                                  ▲                                  ▼               │
                                                                  └──── failures routed to the level they came from ◀┘
```

The human analogues: steps 1-3 are the research, script and sketch phases that every documented process
front-loads ([Kurzgesagt](kurzgesagt-video-process.md), [newsroom desks](newsroom-graphics-desk-process.md));
step 6 combines the expert review ([Distill](../entities/distill-pub.md), [Kurzgesagt](../entities/kurzgesagt.md)) with the learner review (Evans, Case) that human teams
do separately ([LLM mirror of human production](../concepts/llm-mirror-of-human-production.md)).

Step 0 (added 2026-12-03) decides the kind of knowledge before anything else: for concepts and mechanisms steps 1-7
run as described; for action knowledge (procedures, judgement, interpersonal, motor and tool skills, habits and
attitudes) the output becomes a kit of show, train, aid, hand-over and check, and steps 1-3 and 6 change as listed
there.

## Step 0. Classify the knowledge type(s) in the input
> **Added 2026-12-03, DRAFT (assumption throughout).** Steps 1-7 were built from sources about explaining concepts
> and mechanisms, and the first build tested them only on texts explained for understanding. When a text teaches someone to *do*
> something, the reader's target is a performance, not an understanding, and a page reaches at most the first,
> declarative stage of it ([knowledge types for explanation](../concepts/knowledge-types-for-explanation.md),
> [declarative-to-procedural shift](../concepts/declarative-to-procedural-shift.md)). So the kind of knowledge is
> decided before anything else; it changes what steps 1-7 produce. Cross-cutting answer:
> [action knowledge](../syntheses/action-knowledge.md).

**Do.**
- **Classify each section and each step** by the rows of the [knowledge-types hub](../concepts/knowledge-types-for-explanation.md):
  1 conceptual or mechanistic; 2a procedure to perform now; 2b procedure to learn for later; 2c verifying known steps
  under pressure; 3a validated conditional rule; 3b judgement under cues; 3c strategies without fixed order;
  4 interpersonal and communication; 5 motor and tool; 6 habits, attitudes and self-efficacy. Use the hub's
  recognition cues (imperatives and expected results for 2; "if ... then" for 3a; "depends", "watch for", "signs
  that" for 3b; quoted speech and "the other person" for 4; hand verbs and UI names for 5; frequency and value words
  for 6). Real texts mix kinds; a text on feedback conversations typically holds rows 1, 2b, 3b, 4 and 6.
- **Make the two cuts** for every non-conceptual step: perform now or learn for later
  ([perform now versus learn for later](../concepts/perform-now-versus-learn-for-later.md)); routine or non-routine
  ([4C/ID](../concepts/four-component-instructional-design.md)).
- **If only row 1 is present**, continue with step 1 unchanged.
- **If any other row is present, the output becomes a kit**, not one page: show, train, aid for the moment of work,
  hand-over and check. Before step 1:
  - Write the **target behaviour** as four to eight observable, tickable behaviours plus two global qualities
    ([observable behaviour checklist](../patterns/behaviour-checklist.md)). This list drives the model, the contrast,
    the practice feedback and the check, the way the check questions drive a concept page.
  - **Look for what the expert author left out**: decisions, cues ("how do I know"), conditions ("when not"), typical
    errors and recovery, the *how* of each action. Experts omit most decision steps when they teach
    ([cognitive task analysis and expert omission](../concepts/cognitive-task-analysis-and-expert-omission.md)). Ask the
    author or trainer CTA-style questions, or flag the gap; never fill it silently
    ([flagged simplification](../concepts/flagged-simplification.md)).
  - **Lint for generic steps**: a step that could appear in a how-to for a different task is not a step
    ([do-see-fix step](../patterns/do-see-fix-step.md);
    [failure modes 7-13](../concepts/generated-explanation-failure-modes.md#action-knowledge-failure-modes)).
- **Gate.** If the text is action knowledge and no observable target behaviour can be written without inventing one,
  stop and ask (the action-knowledge analogue of step 1's "no finding" gate).

**Default patterns and hand-over per kind.** From the [selection guide by kind of knowledge](../patterns/README.md#selection-guide-by-kind-of-knowledge),
which is itself a synthesis (assumption); evidence per row is on the hub and the pattern pages.

| Kind (hub row) | Show | Train | At the moment of work | Hand over to practice | Cheapest check |
|---|---|---|---|---|---|
| 1 Conceptual / mechanistic | steps 1-7 as they stand | [predict, then reveal](../patterns/predict-then-reveal.md), [self-explanation and recall prompts](../patterns/self-explanation-and-recall-prompts.md) | none | retrieval practice later | what-if and sorting questions ([test with questions, not ratings](../patterns/test-with-questions-not-ratings.md)) |
| 2a Procedure, perform now | [do-see-fix step](../patterns/do-see-fix-step.md), [operator-view demonstration](../patterns/operator-view-demonstration.md), [key-frame panels](../patterns/key-frame-panels.md) (action diagrams) | none (one run with the aid) | the aid itself ([lesson plus job aid](../patterns/lesson-plus-job-aid.md), aid only) | none; the aid stays | does a naive user complete the task (time, errors) |
| 2b Procedure, learn for later | [worked example, then faded twin](../patterns/worked-example-then-faded-twin.md), [rules, model, rehearse](../patterns/rules-model-rehearse.md) (Peyton variant) | faded practice, narrate the next step, [mistake gallery](../patterns/mistake-gallery-and-error-framed-practice.md) | job aid from the same source ([lesson plus job aid](../patterns/lesson-plus-job-aid.md)) | varied practice with fading support; [hand-over close](../patterns/hand-over-close.md) | do it from memory on a changed case, later; [behaviour checklist](../patterns/behaviour-checklist.md) |
| 2c Verify known steps | (routine known) | rehearse the pause points once | [pause-point checklist and trigger card](../patterns/pause-point-checklist-and-trigger-card.md) | a social routine: who reads, who confirms, who may stop the work | observed use |
| 3a Validated conditional rule | [if-then decision card](../patterns/if-then-decision-card.md) with a validity line | trace cases through the card | the card | cases to trace | trace a new case to the right exit |
| 3b Judgement under cues | [modelled performance with visible thinking](../patterns/modelled-performance-with-visible-thinking.md), [contrasting cases](../patterns/contrasting-cases.md) (two cases, one principle) | [situation-recognition drill](../patterns/situation-recognition-drill.md), [commit, then compare with the expert](../patterns/commit-then-compare-with-expert.md), [branching scenario](../patterns/branching-scenario.md) | case library or cue card | many varied cases with expert-rationale feedback | "what should you do" items with an expert key ([situational judgement tests](../concepts/situational-judgement-tests.md)) |
| 3c Strategies | narrated expert performance ([modelled performance](../patterns/modelled-performance-with-visible-thinking.md)) | use on real problems | strategy catalogue as job aid ([lesson plus job aid](../patterns/lesson-plus-job-aid.md)) | real problems | pick a fitting move for a new impasse |
| 4 Interpersonal | [phase map and move cards](../patterns/phase-map-and-move-cards.md), [good and weak model pair](../patterns/good-and-weak-model-pair.md), [modelled performance](../patterns/modelled-performance-with-visible-thinking.md) | [rules, model, rehearse](../patterns/rules-model-rehearse.md), [predict, then reveal](../patterns/predict-then-reveal.md) (stop before the turn), branching dialogue | move cards | rehearsal with specific feedback against the checklist; manager support; [hand-over close](../patterns/hand-over-close.md) | several short "what would you say next" tasks scored with the [behaviour checklist](../patterns/behaviour-checklist.md) |
| 5 Motor / tool | [operator-view demonstration](../patterns/operator-view-demonstration.md), [key-frame panels](../patterns/key-frame-panels.md) | practice on a matching start state; enacted errors for software | in-context help, faded ([guided path, then sandbox](../patterns/guided-path-then-sandbox.md)) | unguided attempt on a new file or object | task outcome, not only form |
| 6 Habits, attitudes, self-efficacy | [why, how, you can](../patterns/why-how-you-can.md), coping model | a small first attempt that can succeed | a cue in the environment (card, agenda item) | [hand-over close](../patterns/hand-over-close.md): if-then plan rehearsed aloud, who notices, realistic time line | none cheap and valid (assumption); later behaviour rated by others |

**How the later steps change for a kit** (assumption):
- **Step 1**: the core insight becomes the target behaviour plus the one or two distinctions the learner must make
  (for example "defensive reaction vs factual disagreement"); misconceptions become **typical errors of action**.
- **Step 2**: plan show, train, aid and hand-over per kind; write the check as performance tasks and judgement items,
  not only comprehension questions ([measuring action knowledge](../concepts/measuring-action-knowledge.md)).
- **Step 3**: lesson and job aid are separate storyboards; the model performance and the weak version are written as
  scripts before anything is drawn.
- **Step 6**: add rubric group I ([quality rubric](quality-rubric.md#i-action-knowledge-when-the-input-teaches-a-performance)).

**Artefact.** Classification record (part of the plan): `{sections:[{kind, now_or_later, routine, target_behaviours[],
missing:{decisions[], cues[], conditions[], errors[]}, questions_for_author[], kit:{show, train, aid, hand_over, check}}]}`.

**Rests on.** [Knowledge types for explanation](../concepts/knowledge-types-for-explanation.md),
[pattern catalogue, section 7](../patterns/README.md#7-action-knowledge-procedures-judgement-interpersonal-motor-and-tool-skills-habits-and-attitudes),
[perform now versus learn for later](../concepts/perform-now-versus-learn-for-later.md),
[four-component instructional design](../concepts/four-component-instructional-design.md),
[cognitive task analysis and expert omission](../concepts/cognitive-task-analysis-and-expert-omission.md),
[observable behaviour checklist](../patterns/behaviour-checklist.md), [transfer of training](../concepts/transfer-of-training.md),
[action knowledge](../syntheses/action-knowledge.md).

**Assumptions.** That an LLM classifies sections into these kinds as a human would (untested; the taxonomy itself is
this wiki's merge of four proposals); that a generated model performance or contrast works like the filmed and live
models the evidence comes from (no study found); that a trainer will answer CTA-style questions before generation
(untested). No generated kit has been built or tested yet.

## Step 1. Analyse the text
**Do.**
- Take the kind of knowledge from step 0. Split by reader need (understanding vs how-to vs reference vs tutorial)
  and classify each conceptual section by explanation type: mechanistic, functional, contrastive, conceptual, structural, procedural, narrative, justificatory.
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
- For action-knowledge sections, take the kit from step 0 and pick its patterns from the
  [selection guide by kind of knowledge](../patterns/README.md#selection-guide-by-kind-of-knowledge); the check is
  performance tasks and judgement items scored against the behaviour checklist.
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
4. **Rubric passes**, one prompt per group of the [quality rubric](quality-rubric.md) (group I only when step 0
   found action knowledge), each with output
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

**First build (this project, n = 4).** One review was not enough: a second independent review after the revision
still found real defects on every page, some of them introduced by the first round of fixes. A skim pass (step 6b
below) found problems neither reviewer had named. The model quiz sat at ceiling and could not tell pages apart
([below](#what-the-first-build-showed-2026-12-n--4-pages-simulated-readers-only);
[testing explanations with simulated readers](testing-explanations-with-simulated-readers.md)).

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

**Assumptions.** Iteration cap and stopping rule unknown. Cost and time were measured once, for four pages
(below); per-step cost was not logged.

**First build (this project, n = 4).** The experiment allowed one revision without plan changes. Reviewer fixes that
contradicted the plan were declined and came back in the second review (heat pump: Fig 1's empty 0-30 axis; Kanban:
the bank-branch inset; opportunity cost: Figure 5's extra things). The route back to steps 1-4 has to be cheap, or
plan-level findings recur.

## What the first build showed (2026-12, n = 4 pages, simulated readers only)

> **Status: this project's own observations, DRAFT.** One run of steps 1-7 on four texts of different content types
> (heat pump, German federal legislation, opportunity cost, Kanban WIP limits;
> [experiment README](../../experiments/2026-12-first-four/README.md)), with model reviewers and simulated readers.
> No human has read a page. A count such as "4 of 4 pages" is a count, not a rate, and the defect classes are this
> page's grouping of the reviewers' notes (assumption). Sources: each folder's `critique.md` (first review, revision,
> polish pass, second review, second revision: [heat pump](../../experiments/2026-12-first-four/heat-pump/critique.md),
> [legislation](../../experiments/2026-12-first-four/german-federal-legislation/critique.md), [opportunity cost](../../experiments/2026-12-first-four/opportunity-cost/critique.md),
> [Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md)) and its `results/machine-round.md` and `results/blind-round.md`.

### What happened at each step

- **Steps 1-4 (plan).** One plan per text with claims ledger, misconception list, storyboard and medium. The owner
  reviewed every plan before rendering ([owner decisions](../syntheses/owner-decisions.md#first-experiment-plan-review-2026-12-03)),
  and three research blocks fed the misconceptions and the measurement (RB1-RB3,
  [strand: measuring explanations](../syntheses/strand-measuring-explanations.md#research-block-rb2-2026-12-03-prompts-and-interaction)).
  RB2 narrowed the case for prediction prompts: a small effect at most, concentrated on items close to the prompt.
- **Step 4 (page system).** A shared page system (tokens, embedded Literata, template, inliner) was built once
  before any page ([shared README](../../experiments/2026-12-first-four/shared/README.md)); all four pages were rendered
  from it (see "The page system as an asset" below).
- **Step 5 (render).** All four first renders opened without console errors or network requests. The first renders
  were not kept as files, and the build scripts lived outside the repository (stated for heat pump, opportunity cost
  and Kanban). After the second round the Kanban scripts "no longer reproduce the page"
  ([Kanban critique 5.3](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md)). Later passes edited
  `page.html` directly with scripted string replacements.
- **Step 6 (first independent review).** It produced 14-18 numbered fixes per page (heat pump 14, legislation 18,
  opportunity cost 18, Kanban 15). Fails: legislation 1 (desktop-only "left/right" directions in the prose),
  opportunity cost 3 (colour binding, pipeline jargon, a prediction spoiled by text under its buttons), heat pump 1
  by design (no prompt, owner decision G11), Kanban none. Most effort in the revision went into figures: layouts
  redrawn at two to three widths, phone twins, collision fixes, then a headless re-check at each width.
- **Step 6b (polish for skimmers, added during the run).** The simulated hurried reader of the machine round lost
  one transfer item on each page (T3 each time), because the deciding sentence was second or later in its paragraph,
  or a heading or figure title carried a slogan that was true only with a qualifier left elsewhere
  ([heat-pump machine round, section 4](../../experiments/2026-12-first-four/heat-pump/results/machine-round.md)).
  A pass on every page moved each paragraph's key sentence to the front and made headings, figure titles and
  annotations state the full point. It added no facts and no ledger rows; visible text grew by about 3-5 % per page
  (heat pump about +4 %, legislation +5 %, opportunity cost about +3 %, Kanban prose about +4 %), mostly in headings
  and figure titles.
- **Step 6c (second independent review).** A second, independent reviewer (no items, no results) produced 10-14 fixes
  per page (heat pump 14, legislation 10, opportunity cost 12, Kanban 13) and no fail except heat pump E4 by design.
  It found conceptual defects the first review had passed: heat pump never introduced pressure, so the boiling and
  condensing stations "feel stipulated" (B8 pass in review 1, doubt in review 2); the Kanban page named two different
  columns as the bottleneck; the legislation vote bars did not draw the abstentions the page is about; the
  opportunity-cost title and standfirst stated the rule before the prediction asked for it (B1 pass, then doubt).
- **Step 7 (revise).** Two of the four logs route each fix by level (render, wording, plan). Plan-level fixes were mostly
  declined under the one-revision rule; where a reviewer's request was not sourced, the reviser narrowed the claim
  instead of adding a fact (legislation fig 9: "not sourced, possibly wrong").
- **Measurement (machine round, blind round).** Useful as a skim and defect finder, not as a learning measure: the
  item keys were visible to the first answerer, the first blind run never delivered the questions, and the rerun put
  no-text models at or near the same ceiling as page readers. Details in
  [testing explanations with simulated readers](testing-explanations-with-simulated-readers.md).

### Recurring defect classes

Pages (of four) on which at least one review, the polish pass or the machine round raised the class. Examples are
from the critique files; the grouping is this page's.

| Defect class | Pages | Examples |
|---|---|---|
| Key point lost in a skim: deciding sentence second or later; heading or figure title a slogan | 4 of 4 | heat pump "moved, not made" without "+ work"; legislation "Abstaining counts like voting no" applied to an objection; opportunity cost savings only in a second sentence; Kanban "A full column is a signal" read as "the full column is the bottleneck" |
| Heading, figure title or annotation true only with a qualifier stated elsewhere | 4 of 4 | heat pump "Heat only ever flows downhill"; legislation "only way to change the text"; opportunity cost "The cost of a road is the best road you don't take" (net value missing); Kanban "the SLE is your promise" |
| Same claim stated three or more times (headline, caption, Notice paragraph, description); about 10 % cut requested | 4 of 4 | every first review asked for about 10 %; no revision reached it (legislation -7.5 %, opportunity cost about -4 % net); fixes added text |
| Flags crowd the prose: boxed chips, several per sentence, on the wrong clause, many tab stops | 4 of 4 | 28, 39, 13 and 22 chips in the first renders; a flag on the input clause instead of the added claim (Kanban scene 6); mid-sentence flags (legislation) |
| Colour binding broken in at least one figure (C8 doubt or fail) | 4 of 4 | one hue for two roles (heat pump vermillion for house and machine; opportunity cost vermillion for job, loss, gap and prompt borders); a translucent trace turned peach next to the orange lane (legislation); purple "at limit" on columns below their limit (Kanban) |
| A figure that does not carry its scene's idea, repeats a neighbour or carries two ideas (C2) | 4 of 4 | heat pump Fig 10 "nothing new"; legislation figs 5/6 duplicate tile grid; opportunity cost Fig 5 table; Kanban Fig 3 bottleneck not drawn |
| More than one new thing in a scene (B5 doubt) | 4 of 4 | heat pump scene 9; legislation scene 5; opportunity cost sections 5-6; Kanban scenes 3, 6, 9 |
| Wording that overreaches the source or contradicts the page's own numbers (F1 or C6 doubt) | 4 of 4 | heat pump "adverts" for a factcheck's framing; legislation "which is stricter"; opportunity cost "Four in five" for 78.4 %; Kanban "5 leave per week" against 4 finished, limits 4 + 2 + 5 = 11 presented as 8 |
| Interaction logic or state flaw | 4 of 4 | heat pump reference point hidden in the JS state; legislation click cycle passes through "opposes"; opportunity cost reset did not reset the sliders; Kanban finding label answered the slider goal in advance, PageUp not logged |
| Label collision, clipping or crossing leader lines at some width | 4 of 4 | heat pump Figs 10-11; legislation fig 9 clipped; opportunity cost Fig 1 and phone Fig 7; Kanban Fig 6 |
| A fix from one pass caused a defect found by the next review | 4 of 4 | heat pump Fig 10 accent on grey drained the work term; legislation translucent trace below 3:1; opportunity cost "Four in five" came from an F1 fix; Kanban Fig 10 limits from fix 8, and the polish reversed two refutation orders (also legislation) |
| Figure text under 12 px at 320 px or an intermediate width | 3 of 4 | heat pump, opportunity cost, Kanban at 320 px (legislation not checked there); Kanban 8.8 px at 640 px from the shared breakpoint |
| Long description contradicts the rendered figure | 3 of 4 | heat pump Fig 2 axis range; legislation fig 8 "lower step"; Kanban Fig 3 "narrowest column" |
| Pipeline vocabulary on the page ("the input", "the source text") | 3 of 4 | heat pump, legislation, opportunity cost |
| Prediction spoiled by title, standfirst or text near the buttons | 2 of 2 pages with prompts | Kanban title (review 1); opportunity cost "$10" under the buttons (review 1) and the title (review 2) |
| Desktop-only directions in prose ("on the left") | 1 of 4 | legislation (its only fail) |

Novelty (A4) was a doubt in every review that rated it (7 of 8) and was never fixable on the page: it is set by the plan.

### The skim rule

The polish pass worked to one rule:

1. **Key sentence first.** The first sentence of each paragraph states its point; the example, the source's wording
   and the misconception follow.
2. **Titles that are true without their qualifier.** Every heading, figure title and bold annotation is true as it
   stands, because a skimmer reads it alone ("Heat flows downhill at both coils; the compressor lifts the
   refrigerant", not "Heat only ever flows downhill").
3. **Captions carry the qualifier.** Conditions ("on a mild day", "for this toy team without variability", "the
   motion here is consent") go into the caption or the sentence right after the figure, not into a later paragraph.
4. **Exception, refutations.** Where a paragraph refutes a belief, the heading states the rule and the paragraph keeps
   belief first, correction second. The polish pass had put the rule first in legislation s3 and Kanban scene 3; both
   second reviewers said this weakened the refutation (B6), and both were reverted
   ([legislation critique, section 4](../../experiments/2026-12-first-four/german-federal-legislation/critique.md);
   [wrong model made to fail](../patterns/wrong-model-made-to-fail.md)). A first sentence that voices a misconception
   must mark it as a belief ("It feels as if ..."), or a skimmer takes it as the page's claim (heat pump scene 1).

This is the same property as Alley's headline test for slides and the inverted pyramid for web text
([assertion-evidence slide](../patterns/assertion-evidence-slide.md);
[main line plus details](../patterns/main-line-plus-details.md)). That it helps human readers here is an
(assumption): the only evidence is that simulated hurried readers of the polished pages no longer lost the T3 items,
in runs where no-text models also scored at ceiling, so the change cannot be attributed to the polish.

### The page system as an asset

The shared system ([shared README](../../experiments/2026-12-first-four/shared/README.md);
[page system from tokens](../patterns/page-system-from-tokens.md)) paid off: the reading system (G4) passed in all
eight reviews, text contrast passed in every review, no first review found figure text under 12 px at 390 px, and
no reviewer found the default AI look (G5 passed eight times). Its weak points were also shared: the boxed flag style, the 28 px slider knob (below the plans'
40 px), the 36em switch to phone twins (desktop SVG text at 8.8 px at 640 px), and no rule for 320 px, which three
pages solved separately. Revisers declined page-level fixes to these because a change on one page "would break that
system" (legislation, second revision). Consequence (assumption): fixes of this kind belong in the system, once,
with a version number, and a reviewer should be told which findings are system-level.

### Cost of one run

This project's own measurement, from the workflow runs (not stored in the repository; per-step cost not logged):

- **Four pages with plans, research blocks, render, first review, one revision and the machine round:** about
  7 million subagent tokens and about 3 hours of wall-clock time.
- **The polish pass:** about 3.9 million tokens and about 55 minutes.

Together about 11 million tokens and about 4 hours for four pages (c), roughly 2.7 million tokens per page. Whether
the second review and the blind round fall inside these figures is not recorded here; no human reader time is in
them. The README's per-run log
(`runs.jsonl`) was not started, so no per-step split exists.

### What it changes in the pipeline (proposals, assumption)

- Run **two independent reviews**, the second after the revision and blind to the first critique, and re-run the full
  rubric after every fix pass: fixes introduced defects on 4 of 4 pages.
- Make the **skim pass a named step** between review and second review, with the rule above and a simulated hurried
  reader as its check (quality-rubric criterion B9).
- **Keep build sources and every version** in the repository (v1, v2, screenshots); without them no before-after
  comparison is possible and later edits drift from the generator.
- **Lint descriptions, flags and numbers against the rendered page**, not the plan: three descriptions contradicted
  their figures, and the arithmetic errors were in rendered sentences.
- **Fix system-level findings in the page system**, and test at 1280, 640, 390 and 320 px.
- **Give plan-level findings a route**: either a plan change inside the revision, or an owner decision logged with the
  finding; otherwise the same finding returns.
- **Measure prose with one shared script**: the four critiques counted words three different ways.

### What rests on n = 4 and simulated readers only

Everything in this section. In particular: the defect counts (four pages, one generator family, two model reviewers
per page who saw different page versions, so their agreement is unknown); the claim that the skim rule helps readers (only simulated skimmers, at
ceiling); the claim that a second review is worth its cost (no human check of which findings matter to readers); and
the cost figures (one run). The pilot with five human readers ([pilot guide](../../experiments/2026-12-first-four/pilot-guide.md))
is the first test of any of it.

## Outside the loop: real readers
For any pattern or template that will be reused, run small reader tests: discriminating questions after a delay, and
location-tied feedback categories; store results per pattern so the catalogue's Evidence sections can be updated
([test with questions, not ratings](../patterns/test-with-questions-not-ratings.md), [Julia Evans process](julia-evans-zine-process.md)).

## What this pipeline cannot do (from the sources)
- Expert verification of facts not in the input (Kurzgesagt's 2-3 collaborating experts).
- Real learner testing; simulated readers are a supplement.
- Produce a skill. For action knowledge a page reaches at most the declarative stage; fluency, transfer to the job and
  habits need practice with feedback and a supportive work environment, outside the pipeline
  ([action knowledge](../syntheses/action-knowledge.md), [transfer of training](../concepts/transfer-of-training.md)).
- Guarantee that the chosen representation is the *best* one: the human sources describe that this step is hard and
  sketched, not how it is done ([find the representation](../patterns/find-the-representation.md)).

## Related
[Common shape](common-shape.md) · [Quality rubric](quality-rubric.md) ·
[Testing explanations with simulated readers](testing-explanations-with-simulated-readers.md) ·
[Open questions](../syntheses/open-questions.md) ·
[Plan then render](../concepts/plan-then-render.md) ·
[Knowledge types for explanation](../concepts/knowledge-types-for-explanation.md) ·
[Action knowledge synthesis](../syntheses/action-knowledge.md)
