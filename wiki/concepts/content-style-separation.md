---
title: Content-style separation
type: concept
tags: [tooling, architecture, design-system, llm-generation]
sources: [raw/tooling/penrose-docs.md, raw/tooling/bluefish-pollock-2024.md, raw/tooling/tufte-css.md, raw/tooling/slide-tools-readmes.md]
updated: 2026-12-02
---
# Content-style separation

Keep what is said (objects, relations, claims, steps) apart from how it looks (layout, color, type). [Penrose](../entities/penrose.md) makes it explicit: Substance holds objects and relations, Style holds drawing rules, and a solver bridges them; its docs argue that graphical specification fixes mathematical content to one visual form. Marp and Quarto do the same for slides (markdown plus theme); [Tufte CSS](../entities/tufte-css.md) does it for articles (semantic HTML plus one stylesheet).

## Why it fits LLM generation
- The model writes the cheap, checkable part (structure); a human-designed theme carries aesthetic quality and consistency (assumption: this is the main way to lift the aesthetic floor).
- Restyling or retargeting (HTML vs slides vs print) does not need regeneration.
- Echoes [layering and separation](layering-and-separation.md) and [design knowledge as constraints](design-knowledge-as-constraints.md).

## Cost
A new domain needs a new style written by someone with taste; constraint solvers can produce layouts nobody would draw (assumption). Related: [steps as data](steps-as-data.md).
