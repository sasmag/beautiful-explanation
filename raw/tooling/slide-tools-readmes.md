---
title: Slide tools - Quarto presentations, Marp, Slidev, reveal.js READMEs
author: Posit (Quarto); Marp team; Anthony Fu (Slidev); Hakim El Hattab (reveal.js)
year: 2026
url: https://quarto.org/docs/presentations/
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Quarto presentations page, Marp README and marp.app, first lines of Slidev and reveal.js READMEs. Read intros only.

## Key points
- Quarto: slides from markdown, delimited by `##` headings (or `---`); formats include revealjs (the page says "by far" the most capable, so recommended), PowerPoint, Beamer. Revealjs decks can be printed to PDF.
- Marp: "write your presentation with plain Markdown"; slides split by `---`; directives, math typesetting, auto-scaling, built-in themes (default, gaia, uncover) and CSS theming; CLI converts to HTML/PDF/PPTX (last item unverified).
- Slidev: "Presentation slides for developers"; markdown + Vue components, themes gallery (README only).
- reveal.js: HTML presentation framework (README only, 1.8 kB; details unverified).
- All four: one text file in, many slides out, so the text-to-slides step is a split plus layout choice; styling comes from themes.

## Why it matters for this wiki
Slides are the easiest target for LLMs (markdown). Aesthetic ceiling depends on theme + discipline (one idea per slide) rather than the tool.
