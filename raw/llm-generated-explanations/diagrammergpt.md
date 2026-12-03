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
- Claimed to beat text-to-image models on diagram accuracy (search summary, numbers unchecked).

## Why it matters for this wiki
Canonical example of separating planning (structure, layout) from rendering (pixels, text). The plan is an inspectable intermediate artefact.
