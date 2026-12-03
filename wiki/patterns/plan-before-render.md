---
title: Plan before render
type: pattern
tags: [system, generation, planning, scene-list, sketch, process]
sources: [raw/llm-generated-explanations/diagrammergpt.md, raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/napkin-and-gamma-tools.md, raw/production-processes/kurzgesagt-our-video-process.md, raw/production-processes/corum-see-think-design-produce-3.md, raw/production-processes/storybench-nyt-graphics-ebola.md, raw/production-processes/pudding-pitching-gendered-descriptions.md, raw/data-storytelling/davis-2020-pitching-a-visual-essay.md, raw/information-design/munzner-nested-model-and-vad.md, raw/information-design/draco-soft-constraints.md, raw/tooling/bluefish-pollock-2024.md, raw/tooling/penrose-docs.md, raw/tooling/vega-lite-docs.md, raw/explanation-structure/pinker-2014-curse-of-knowledge.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md]
updated: 2026-12-02
---
# Plan before render

Merges "Plan-then-render generation", "Scene list as shared currency", "Sketch the clear thought first",
"So-what gate", "Opportunity scan of the draft", "Unpack-then-explain", "Spec-then-lint generation",
"Channel-mapping chart spec", "Relations, not coordinates", "Candidate visuals from the same text" and the
audience half of "Start-and-target level specification".

## Intent
Never go from text to pixels in one step. First produce a short, inspectable plan: the finding, the named
reader, the form with its reason, the ordered scenes or steps with one claim and one visual idea each, the
entities and their colours, what is emphasised, and the check questions; review it as text; then render from it
with declarative specs.

## When to use / when not
- Always for generated explanations; the plan is also the shared currency between human and model.
- The plan stays editable after rendering; scenes are the stable unit, wording can change.

## How it works
1. **So-what gate**: state the question, the finding as one sentence with a verb, and why the reader should
   care. If the finding is "not much", stop or reframe.
2. **Reader**: prior knowledge and target (start and target level on a 1-10 scale), purpose, time.
3. **Unpack the source**: list chunked terms, abbreviations, role labels and skipped steps the expert author
   left implicit; restore them (curse of knowledge).
4. **Opportunity scan**: mark trends, locations, processes, comparisons and mechanisms that need a figure.
5. **Classify each section** by explanation type (mechanistic, functional, contrastive, conceptual, structural,
   procedural, narrative, justificatory) and pick moves from the [selection guide](README.md).
6. **Scene list**: ordered scenes, each {claim, visual idea, new element, emphasis, transition word}.
7. **Sketch**: a cheap, ugly low-fidelity version of the one clear thought per graphic with the smallest data
   that shows it; critique before building.
8. **Specs, not coordinates**: charts as channel mappings ([Vega-Lite](../entities/vega-lite.md), [Observable Plot](../entities/observable-plot.md)); diagrams as semantic
   relations (align, group, enclose, label) for a layout engine; lint the spec against hard and soft rules.
9. **Candidates**: optionally render two or three forms from the same plan and let a judge or human pick.

## Exemplars
- [DiagrammerGPT](../entities/diagrammergpt.md): entities, relations and boxes audited in a loop before rendering (https://github.com/aszala/DiagrammerGPT).
- [GenUI](../entities/genui-salt-nlp.md): requirement spec and structured interface representation before code (https://github.com/SALT-NLP/GenUI).
- NYT graphics desk reads a draft "looking for opportunities" ([raw note](../../raw/production-processes/storybench-nyt-graphics-ebola.md)).
- [Jonathan Corum](../entities/jonathan-corum.md), "See, think, design, produce" (https://style.org/stdp3/).

## Evidence
- Every serious generation system plans first; no ablation of planning alone was read
  ([plan then render](../concepts/plan-then-render.md), [strand: LLM-generated explanations](../syntheses/strand-llm-generated-explanations.md)).
- Human production converges on script or scene list before drawing ([script-first pipeline](../concepts/script-first-pipeline.md),
  [sketch before build](../concepts/sketch-before-build.md), [where effort goes](../concepts/where-effort-goes.md)).
- Editorial gate: [finding before form](../concepts/finding-before-form.md), [question-first story planning](../concepts/question-first-story-planning.md).
- Munzner: errors at a higher level of the nested model cannot be repaired lower down
  ([nested model](../concepts/nested-model-of-visualization-design.md)); [Draco](../entities/draco.md)'s constraints
  ([design knowledge as constraints](../concepts/design-knowledge-as-constraints.md)).
- Declarative formats are safer for LLMs ([LLM output format spectrum](../concepts/llm-output-format-spectrum.md));
  relations-first renderers: [Bluefish](../entities/bluefish.md), [Penrose](../entities/penrose.md).
- Curse of knowledge and unpacking: [curse of knowledge](../concepts/curse-of-knowledge.md); strategy by type:
  [explanation types and strategy selection](../concepts/explanation-types-and-strategy-selection.md).
- Mirror of human production in an LLM pipeline is an assumption ([LLM mirror of human production](../concepts/llm-mirror-of-human-production.md)).

## Generating it from text
Proposed plan schema (assumption): `{finding, reader:{start,target,purpose}, scope, hook, form:{type,reason,
rejected}, entities:[{name,colour,picture}], steps:[{claim,visual,new,emphasis,connective,alt}],
misconceptions:[], checks:[questions], sources:[claim->passage]}`. Steps feed
[one step list, many renders](one-step-list-many-renders.md); checks feed
[test with questions, not ratings](test-with-questions-not-ratings.md).

## Fits
All; it is upstream of every format.

## Related patterns
[Render, look, fix loop](render-look-fix-loop.md) · [Editorial lint pass](editorial-lint-pass.md) ·
[Form from the question](form-from-the-question.md) · [Find the representation](find-the-representation.md)
