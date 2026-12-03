---
title: Slide tools from markdown (Marp, Quarto, Slidev, reveal.js)
type: entity
tags: [tooling, slides, markdown]
sources: [raw/tooling/slide-tools-readmes.md]
updated: 2026-12-02
---
# Markdown-to-slides tools

- **Marp**: plain Markdown, `---` splits slides, directives, math, auto-scaling, themes (default, gaia, uncover), CSS theming.
- **Quarto**: slides from `##` headings; revealjs is, per its docs, "by far" the most capable format; also PowerPoint and Beamer; revealjs prints to PDF.
- **Slidev**: Markdown plus Vue components for developers; theme gallery.
- **reveal.js**: the HTML engine under Quarto's revealjs (README only; details unverified).
- Typst (typesetting, math, scripting; slides via packages, unverified) is the static/PDF option.

For LLMs: a deck is one text file with a trivial split rule, so structural correctness is nearly guaranteed (assumption); quality depends on one-idea-per-slide discipline ([assertion-evidence slide](../concepts/assertion-evidence-slide.md), [slidedocs and deck audiences](../concepts/slidedocs-and-deck-audience-types.md)) and on embedding figures made with the tools above (SVG inline). Marp and reveal-based output can be a single HTML file (assumption, partially verified).
