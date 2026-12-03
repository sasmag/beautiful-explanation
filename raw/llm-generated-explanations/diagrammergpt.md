---
title: "DiagrammerGPT: Generating Open-Domain, Open-Platform Diagrams via LLM Planning"
author: Abhay Zala, Han Lin, Jaemin Cho, Mohit Bansal
year: 2023
url: https://github.com/aszala/DiagrammerGPT ; arXiv 2310.12128
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Two-stage text-to-diagram system, COLM 2024. README fetched; paper not fetchable, so evaluation details come from search summaries.

## Key points
- Stage 1: an LLM (GPT-4 per README) writes a diagram plan: entities, relationships, 2D bounding-box layout; a planner-auditor loop refines it.
- Stage 2: DiagramGLIGEN (trained on the new AI2D-Caption dataset) renders from the plan; text labels are drawn afterwards so they remain legible (image models garble text).
- Same plan can be rendered on other platforms (PowerPoint, Inkscape) - "open-platform".
- Human-in-the-loop plan editing is supported.
- arXiv v1 18 Oct 2023, v2 15 Jul 2024; arXiv comment lists COLM 2024 (search summary). README (re-read 2026-12-02) confirms GPT-4 planner, DiagramGLIGEN as stage 2, PowerPoint and Inkscape examples (food chain, moon phases); its to-do list leaves the AI2D-Caption release and diagram-generation source code unchecked, so release status is unclear.
- Claimed to beat text-to-image models on diagram accuracy (search summary, numbers unchecked).

## Why it matters for this wiki
Canonical example of separating planning (structure, layout) from rendering (pixels, text). The plan is an inspectable intermediate artefact.
