---
title: Penrose documentation overview
author: Penrose contributors (CMU: Keenan Crane, Jonathan Aldrich, Ryan Kavanagh, Katherine Ye et al.; authors list unverified)
year: 2026
url: https://penrose.cs.cmu.edu/docs/ref
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Overview page of Penrose docs.

## Key points
- Argument: graphical specification "ties mathematical content to one specific visual representation"; Penrose "separate[s] content from representation".
- Three programs: Domain (types, predicates, functions of a field), Substance (objects and relations, often very short, e.g. `Set A, B, C, D, E` + `AutoLabel All`), Style (how to draw them).
- Penrose "converts the three programs into an optimization problem that it solves using symbolic differentiation": layout by constraints/objectives, so adding a shape re-solves the diagram.
- Ships ready Domain/Style libraries (sets, linear algebra, etc.); gallery. MIT license.

## Short quotes (optional, each < 40 words)
- "separate content from representation"

## Why it matters for this wiki
The cleanest statement of content/style separation for diagrams, which matches an LLM pipeline (LLM writes Substance; designer-authored Style carries beauty). Needs a runtime and a pre-written domain; LLM reliability unmeasured here.
