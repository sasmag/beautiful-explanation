---
title: DiagrammerGPT
type: entity
tags: [diagrams, planning, layout, text-to-diagram]
sources: [raw/llm-generated-explanations/diagrammergpt.md]
updated: 2026-12-02
---
# DiagrammerGPT

Zala, Lin, Cho and Bansal (UNC), arXiv 2310.12128, COLM 2024; code https://github.com/aszala/DiagrammerGPT (README read).

**Mechanism.** Stage 1: an LLM writes a *diagram plan* - entities, relationships, 2D bounding boxes - and a planner-auditor loop refines it. Stage 2: a layout-conditioned image generator (DiagramGLIGEN, trained on AI2D-Caption) draws the diagram; labels are rendered separately in text so they stay legible. The same plan can be drawn natively in PowerPoint or Inkscape, and a human can edit the plan.

**Why it matters.** It is the clearest published case of [plan-then-render](../concepts/plan-then-render.md): the plan is the explanation's skeleton, small enough to inspect, audit and correct. It also shows why pure text-to-image fails on diagrams: no fine-grained layout control and unreliable text.

**Caveat.** 2023-era models; the learned renderer is largely superseded by code/SVG output from current LLMs (assumption). Quantitative gains were seen only as summaries.
