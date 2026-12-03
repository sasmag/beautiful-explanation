---
title: Plan then render
type: concept
tags: [pipeline, planning, intermediate-representation, llm]
sources: [raw/llm-generated-explanations/diagrammergpt.md, raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/learn-your-way-google.md]
updated: 2026-12-02
---
# Plan then render

**Principle.** Do not ask the model to go from text to final pixels or code in one step. Insert an inspectable intermediate artefact - the *plan* - and render from that.

**Instances.**
| System | Plan artefact | Renderer |
|---|---|---|
| [DiagrammerGPT](../entities/diagrammergpt.md) | entities, relations, bounding boxes, audited in a loop | layout-guided image model, labels drawn as text; or PowerPoint/Inkscape |
| [GenUI](../entities/genui-salt-nlp.md) | requirement spec + structured interface representation | HTML/CSS/JS from a code model |
| [Code2Video](../entities/code2video.md) | storyboard with retrieved assets | [Manim](../entities/manim.md) code, then critic |
| [frontend-design skill](../entities/anthropic-skills-for-visual-output.md) | 4-6 named colours, type roles, ASCII wireframe, principles; reviewed for generic parts | code |
| [Learn Your Way](../entities/learn-your-way.md) | personalised text | many representations |

**Why it helps (sources and inference).** The plan is short enough to audit (by a second LLM or a human), separates "what to say" from "how to draw it", and lets the same plan feed several formats (DiagrammerGPT: PowerPoint and Inkscape; Learn Your Way: one text, many representations). Better planning improving output is the shared claim; I found no ablation I could read, so magnitude is unknown (unverified).

**What a plan should contain for an explanation (assumption, synthesised).** The claim or question; the audience and prior knowledge; the chosen form with reason ([format selection by question](format-selection-by-question.md)); the ordered steps ([steps as data](steps-as-data.md)); entities and relations; what is emphasised ([signaling](signaling-and-contiguity.md)); the check question for the learner.
