---
title: JSXGraph home page and Idyll documentation intro
author: JSXGraph team, University of Bayreuth; Matthew Conlen / Idyll contributors
year: 2026
url: https://jsxgraph.org/wp/index.html
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
JSXGraph home page (v1.14.3) and Idyll docs intro (idyll-lang.org). The JSXGraph "AI best practices" page returned only the home page text, so its content is unread. Mafs README (github.com/stevenpetryk/mafs) also checked (GitHub description now "React components for interactive math"; the earlier "opinionated" wording was not re-confirmed); README confirms visual regression tests that screenshot every documentation example.

## Key points
- JSXGraph: standalone JS library, no server-side processing, SVG or canvas; Euclidean/projective geometry, 2D and 3D, curves, vector fields, ODEs, charts; MathJax/KaTeX support; ARIA accessibility; dual LGPL/MIT; has an "Authoring with AI" section (unread) which signals AI-assisted authoring is a design target.
- Idyll: markdown-like language for explorable explanations and data stories; "[ComponentName property:variableValue /]" tags map to React components; reactive variables re-render components; works with D3/P5; standalone pages or embeddable.
- Mafs: React-only; testing practice (screenshot every example) is a model for validating generated output.

## Why it matters for this wiki
JSXGraph covers interactive geometry that D3 makes laborious; Idyll shows how prose plus reactive variables can be a compact LLM output format, close to [reactive-document](../../wiki/concepts/reactive-document.md).
