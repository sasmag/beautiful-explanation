---
title: "Bluefish: Composing Diagrams with Declarative Relations"
author: Josh Pollock, Catherine Mei, Grace Huang, Elliot Evans, Daniel Jackson, Arvind Satyanarayan
year: 2024
url: https://arxiv.org/abs/2307.00146
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
UIST 2024 paper. Read abstract, introduction and scattered passages of the HTML version, not the full evaluation.

## Key points
- Problem: frameworks sit on a spectrum, expressive but low-level (D3, p5.js) versus high-level typologies with limited range (named chart/diagram types).
- Idea: diagrams from "relations": declarative, composable, extensible fragments that, unlike UI components, do not solely own their children or fully specify layout. Scenegraph becomes a compound graph with hierarchy plus adjacency.
- Gallery spans math, physics (pulley), CS (Python Tutor-style frames, parse trees), quantum circuits, topology and cooking.
- Intro motivates diagrams as externalized structure "aiding recall, inference, and calculation" (cites Larkin and Simon 1987; Suwa and Tversky).
- Mentions LLM generation as a recent driver for diagram DSLs; I found no LLM benchmark in the portions read.
- Search snippet (unverified in full text): layout time scales linearly with scenegraph size; compared with Penrose and Basalt.
- Open source (JS/TypeScript).

## Why it matters for this wiki
Names the missing middle between chart typologies and raw SVG: a vocabulary of semantic relations (align, stack, enclose, annotate) that an LLM can emit without computing coordinates.
