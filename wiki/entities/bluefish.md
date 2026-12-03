---
title: Bluefish
type: entity
tags: [tooling, diagrams, relations, research, mit]
sources: [raw/tooling/bluefish-pollock-2024.md]
updated: 2026-12-02
---
# Bluefish

MIT CSAIL diagramming framework (Pollock, Mei, Huang, Evans, Jackson, Satyanarayan; UIST 2024). Diagrams are built from **relations**: declarative, composable fragments that, unlike UI components, "do not have sole ownership over" their children and need not fully specify layout. The scenegraph is a compound graph with hierarchy and adjacency.

Why it matters: it fills the gap between named chart types (limited range) and low-level toolkits such as D3 or p5.js (expressive but laborious). Example gallery: quantum circuits, topology, Python Tutor-style memory diagrams, parse trees, a pulley diagram, cooking. Diagrams "aid recall, inference, and calculation" (paper's framing, citing Larkin and Simon 1987).

For LLM generation (assumption): relations such as align, stack, enclose and label give a vocabulary close to how an explanation is described in words, avoiding coordinate arithmetic, which is where TikZ-style generation fails (see [LLM output format spectrum](../concepts/llm-output-format-spectrum.md)). No LLM evaluation found in the portions read. Compare [Penrose](penrose.md).
