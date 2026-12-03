---
title: Mermaid
type: entity
tags: [tooling, diagrams, text-to-diagram, single-file]
sources: [raw/tooling/mermaid-intro.md]
updated: 2026-12-02
---
# Mermaid

JS tool that turns "Markdown-inspired text definitions" into diagrams. Purpose stated by the project: "to help documentation catch up with development".

## Coverage
Flowchart, sequence, class, ER (experimental), Gantt, git graph, user journey, quadrant chart, XY chart (beta), use case (beta) and more on the intro page.

## Strengths
- Token-cheap, regular syntax: `graph TD; A-->B;`. A model can emit a process, a sequence of actors or a timeline in a few lines.
- Runs in-browser from a CDN, renders SVG, and is supported in many markdown hosts (integrations list), so the diagram is portable.
- Declarative, so the model never computes coordinates.

## Limits
- Layout is automatic; you cannot place things to make a point, and the default look is documentation-grade, not editorial (assumption from the design; not tested).
- Edge-routing quirks and newer diagram types in beta (assumption).
- No evidence read on LLM error rates; likely high familiarity from training data (assumption). Use the [render-validate-repair loop](../concepts/render-validate-repair-loop.md): Mermaid fails loudly on syntax errors, which makes repair easy.

Compare [D2](d2.md), [Penrose](penrose.md) and [Bluefish](bluefish.md). Maps to [concept map](../concepts/concept-map.md) and [causal loop diagram](../concepts/causal-loop-diagram.md) only for simple cases (assumption).
