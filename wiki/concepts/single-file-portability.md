---
title: Single-file portability of visualization tools
type: concept
tags: [tooling, html, deployment]
sources: [raw/tooling/observable-plot-docs.md, raw/tooling/rough-js-readme.md, raw/tooling/mermaid-intro.md, raw/tooling/tufte-css.md, raw/tooling/jsxgraph-and-idyll.md, raw/tooling/manim-ce-readme.md, raw/tooling/d2-readme.md]
updated: 2026-12-02
---
# Single-file portability

A generated explanation is easiest to share, archive and verify as one `.html` file.

- **Yes (CDN script or ESM import)**: [Plot](../entities/observable-plot.md) (documented ESM/UMD snippets), [Rough.js](../entities/rough-js.md), [Mermaid](../entities/mermaid.md), [JSXGraph](../entities/jsxgraph-and-idyll.md) (standalone, no server), KaTeX (self-contained, can pre-render server-side), [Vega-Lite](../entities/vega-lite.md) via vega-embed (unverified), plain SVG+CSS+JS (assumption).
- **Partly**: [Tufte CSS](../entities/tufte-css.md) (fonts are extra files; embed or fall back), Marp/reveal.js decks (exported HTML, assumption).
- **No (build or runtime needed)**: Observable Framework, Idyll/Mafs (React toolchain), [D2](../entities/d2.md) (compile step), [Manim](../entities/manim.md) (Python, LaTeX, video), [Penrose](../entities/penrose.md)/Bluefish (own runtime), Typst/TikZ (compile to PDF/SVG; embed the output).

Tactic: compile heavy tools offline and inline their SVG output; keep interactivity to a few dozen lines of vanilla JS. CDN dependence breaks offline use; vendoring costs size (assumption). See [cost of interactivity](cost-of-interactivity.md).
