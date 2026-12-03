---
title: Penrose documentation overview
author: Penrose contributors; research paper (Ye, Ni, Krieger, Ma'ayan, Wise, Aldrich, Sunshine, Crane; ACM TOG 39(4), SIGGRAPH 2020, per penrose.cs.cmu.edu/siggraph20 search result)
year: 2026
url: https://penrose.cs.cmu.edu/docs/ref
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Overview page of Penrose docs.

## Key points
- Argument: graphical specification fixes mathematical content to a single visual form (exact wording of the docs sentence not re-confirmed; the docs say Penrose provides the abstraction needed to separate content from representation).
- Three programs: Domain (types, predicates, functions of a field), Substance (objects and relations, often very short, e.g. `Set A, B, C, D, E` + `AutoLabel All`), Style (how to draw them).
- Penrose converts the three programs into an optimization problem solved with symbolic differentiation (wording from an older docs mirror per a 2026-12-03 search; absent from the current docs page, and not on the GitHub README): layout by constraints/objectives, so adding a shape re-solves the diagram.
- Ships ready Domain/Style libraries (sets, linear algebra, etc.); gallery. MIT license (GitHub README, confirmed 2026-12-03). Fact-check 2026-12-03: docs host itself unreachable from the checking session; verified via search results and GitHub.

## Short quotes (optional, each < 40 words)
- "separate content from representation"

## Why it matters for this wiki
The cleanest statement of content/style separation for diagrams, which matches an LLM pipeline (LLM writes Substance; designer-authored Style carries beauty). Needs a runtime and a pre-written domain; LLM reliability unmeasured here.
