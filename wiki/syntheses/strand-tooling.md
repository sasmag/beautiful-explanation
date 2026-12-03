---
title: "Strand overview: tooling for LLM-generated visual explanations"
type: synthesis
tags: [tooling, strand-overview, comparison]
sources: [raw/tooling/observable-plot-docs.md, raw/tooling/vega-lite-docs.md, raw/tooling/mermaid-intro.md, raw/tooling/d2-readme.md, raw/tooling/rough-js-readme.md, raw/tooling/penrose-docs.md, raw/tooling/bluefish-pollock-2024.md, raw/tooling/wang-2024-visualization-generation-llm-evaluation.md, raw/tooling/vegachat-2026.md, raw/tooling/text2vis-2025.md, raw/tooling/automatikz-and-tikzilla.md, raw/tooling/tufte-css.md, raw/tooling/manim-ce-readme.md, raw/tooling/slide-tools-readmes.md, raw/tooling/jsxgraph-and-idyll.md]
updated: 2026-12-02
---
# Strand overview: tooling

Sources were mostly official docs/READMEs (15 notes, many only partly read) plus four papers on LLM generation. Hard evidence on LLM reliability is thin; most rows below are (assumption).

## What the strand teaches
1. **Tools only decide the floor and the ceiling; the explanation decides the rest.** Every tool here draws; none chooses what to show. Pair a tool with the wiki's structure and form rules ([visual form decision rules](../concepts/visual-form-decision-rules.md)).
2. **Higher-level, declarative formats are safer for LLMs**, coordinate-level ones riskier ([format spectrum](../concepts/llm-output-format-spectrum.md)).
3. **Validate by rendering** ([loop](../concepts/render-validate-repair-loop.md)); running code is not correct code (87% executed vs 26% passed in Text2Vis).
4. **Separate content from style** so a human-made theme carries beauty ([content-style separation](../concepts/content-style-separation.md)).
5. **Portability matters**: prefer CDN-loadable libraries; compile the heavy ones offline ([single-file portability](../concepts/single-file-portability.md)).

## Strongest transferable techniques
- Write charts as channel mappings (Plot/Vega-Lite), fix problems by swapping marks, get small multiples via a facet channel.
- Emit relations, not coordinates (Bluefish/Penrose idea), even if the renderer is plain SVG: ask the model for a layout plan (rows, groups, alignments) before drawing (assumption).
- Editorial default: [Tufte CSS](../entities/tufte-css.md) layout with sidenotes, then inline SVG.
- Sketch pass for conceptual diagrams ([hand-drawn style](../concepts/hand-drawn-style.md)).
- Borrow Manim's attention vocabulary (indicate, circumscribe, transform) as CSS transitions.
- Slides: markdown split rule + theme ([slide tools](../entities/slide-markdown-tools.md)).

## Comparison table
Reliability: H/M/L are my estimates (assumption) unless a source is cited. Portability: single HTML file feasible? Ceiling: how polished the output can look with effort.

| Tool | Good at | LLM reliability | Single file | Aesthetic ceiling |
|---|---|---|---|---|
| Plain SVG+CSS+JS | anything, full control | M for simple, L for spatial (TikZ evidence by analogy) | yes | very high |
| D3 | bespoke data graphics ([Bostock](../entities/mike-bostock.md)) | M-H familiarity, many steps (assumption) | yes (CDN) | very high |
| [Observable Plot](../entities/observable-plot.md) | quick tidy charts | H (assumption) | yes | medium-high |
| Observable Framework | data apps/reports | M | no (build) | high |
| [Vega-Lite](../entities/vega-lite.md) | validated, interactive charts | H, cited (VegaChat, Wang 2024) | yes | medium |
| [Mermaid](../entities/mermaid.md) | flow, sequence, timeline | H (assumption) | yes | low-medium |
| Graphviz | graphs/trees | H (assumption) | no (compile to SVG) | low-medium |
| [D2](../entities/d2.md) | nicer diagrams, sketch mode | M | no | medium |
| [Rough.js](../entities/rough-js.md) / Excalidraw | hand-drawn look | M | yes | medium (style-bound) |
| tldraw | whiteboard canvas (unread) | L-M (assumption) | no | medium |
| p5.js / Canvas / Three.js | generative, 3D, simulations | M (assumption) | yes | high, high cost |
| [Idyll](../entities/jsxgraph-and-idyll.md) | prose + reactive components | M (assumption) | partly | medium-high |
| Svelte scrollytelling + [scrollama](../entities/scrollama.md) | scroll stories ([scrollytelling](../concepts/scrollytelling.md)) | M | no (build); scrollama alone yes | high |
| GSAP / Motion | sequenced motion (GSAP now free per its site) | M-H | yes | high |
| KaTeX / MathJax | equations | H (assumption) | yes | high (TeX quality) |
| [JSXGraph](../entities/jsxgraph-and-idyll.md) | interactive geometry | M (assumption) | yes | medium |
| Mafs | React math plots | M | no | medium-high |
| [Manim](../entities/manim.md) | math animation (video) | M (assumption) | no | very high (video) |
| Motion Canvas | TS animation (unread) | unknown | no | high |
| Reveal.js / Slidev / Marp | HTML slides | H (markdown) | yes / partly | medium-high with theme |
| Typst / Quarto | print docs, PDF, slides | M-H | no (outputs PDF/HTML) | high |
| [Tufte CSS](../entities/tufte-css.md) | editorial article layout | H | partly (fonts) | high |
| [Penrose](../entities/penrose.md) | math diagrams from relations | unknown | no | high in covered domains |
| [Bluefish](../entities/bluefish.md) | relational diagrams | unknown | no | medium-high |
| TikZ | print-quality figures | L-M; models improve with image feedback (TikZilla) | no (PDF/SVG) | very high |

D3, Graphviz, tldraw, Excalidraw internals, p5, Three.js, GSAP, Motion Canvas, Typst slides were only touched via READMEs or home pages; their rows are mostly background knowledge.

## Disagreements and tensions
- **Declarative vs code.** VegaChat and the NL2VIS line favor Vega-Lite for validation; Text2Vis chose Python code because grammars restrict flexibility (paraphrase). Both are right for different goals: reliability vs expressiveness.
- **Layout automation vs authorial control.** Mermaid/D2/Penrose solve layout for you; explanation craft often wants deliberate placement (see [draw it from the inside out](../concepts/draw-it-from-the-inside-out.md)).
- **Tufte's caveat**: the Tufte CSS authors say it is a sketch, not a design goal.

## Open questions
- Which of SVG, Plot and Vega-Lite does a current model get right first time for the same prompt? No head-to-head benchmark found.
- Is there any metric for "beautiful" or "clear" beyond judge models with Pearson ~0.7?
- Does a hand-drawn style change trust or learning? No evidence read.
- JSXGraph's "AI best practices" page, the Manim still-image workflow, Typst/Quarto internals, and Mermaid/D2 error rates remain unchecked.
