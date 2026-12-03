---
title: JSXGraph, Mafs and Idyll
type: entity
tags: [tooling, math, interactive, explorable]
sources: [raw/tooling/jsxgraph-and-idyll.md]
updated: 2026-12-02
---
# JSXGraph, Mafs and Idyll

- **JSXGraph**: standalone JS library for interactive geometry, function plots, vector fields, ODEs, 2D/3D, SVG or canvas; MathJax/KaTeX support; ARIA hooks; LGPL/MIT. Its site has an "Authoring with AI" section (content unread), which suggests the maintainers expect LLM authoring. Good for draggable-point demonstrations ([explorable explanation](../concepts/explorable-explanation.md)).
- **Mafs**: React components for math visualization; its repo screenshot-tests every doc example, a model for checking generated output.
- **Idyll**: markdown-like language where `[Component prop:value /]` tags map to React components and reactive variables re-render them; works with D3 and p5; standalone pages. Conceptually a typed form of the [reactive document](../concepts/reactive-document.md).

Fit: JSXGraph is the pragmatic one-file choice for interactive math; Mafs/Idyll need a React or build toolchain.
