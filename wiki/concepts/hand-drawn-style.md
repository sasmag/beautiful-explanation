---
title: Hand-drawn style as a signal
type: concept
tags: [tooling, aesthetics, sketch]
sources: [raw/aesthetics/explanation-site-css-survey.md, raw/tooling/rough-js-readme.md, raw/tooling/d2-readme.md]
updated: 2026-12-02
---
# Hand-drawn style as a signal

[Rough.js](../entities/rough-js.md) (hachure, cross-hatch, zigzag fills; `roughness`, `bowing`) and D2's sketch mode (which uses a Go port of Rough.js, per D2's README) give any shape a sketchy outline. Excalidraw's look comes from Rough.js (unverified here).

What it does (assumption, no experiment read): signals "model, not measurement", lowers the bar for the reader to question or redraw, and softens dense technical diagrams. Fits conceptual diagrams and [flagged simplification](flagged-simplification.md); misfits precise data, where [graphical integrity](graphical-integrity-and-proportional-ink.md) wants exact marks. Cheap to apply as a final render pass; keep text legible by not roughening labels. Related: [Nicky Case](../entities/nicky-case.md) style of explorables (visual register only).

## Register choice and consistency (aesthetics strand)
Observed in the CSS survey: Nicky Case's *Evolution of Trust* uses a single handwritten display font with flat character colours (#dd4040, #4089dd, #efc701), while Ciechanowski, [Distill](../entities/distill-pub.md) and [Red Blob Games](../entities/red-blob-games.md) use neutral sans/serif with muted hues ([survey](../../raw/aesthetics/explanation-site-css-survey.md)). The practical rule: one register per page, and consistent stroke, radius and palette within it ([design tokens](explanation-design-tokens.md)). No source read here measures the effect of sketchiness on trust or learning (open).
