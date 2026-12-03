---
title: Penrose
type: entity
tags: [tooling, diagrams, constraint-layout, research]
sources: [raw/tooling/penrose-docs.md]
updated: 2026-12-02
---
# Penrose

CMU research system for turning mathematical notation into diagrams. Three programs: **Domain** (types, predicates, functions of a field), **Substance** (the objects and relations of this diagram; e.g. `Set A, B, C, D, E` then `AutoLabel All`) and **Style** (how things look). Penrose compiles them to an optimization problem solved with symbolic differentiation, so adding an object re-lays out the diagram.

Core claim: graphical specification fixes mathematical content to one visual form (docs wording paraphrased, exact sentence not re-checked); Penrose aims to "separate content from representation". Research paper: Ye et al., ACM TOG 39(4), SIGGRAPH 2020. This is the clearest model of [content-style separation](../concepts/content-style-separation.md).

For LLMs: the model only writes the short Substance program (assumption: easy), while a human-designed Style/Domain carries beauty. Limit: a new domain needs a new Domain and Style, and rendering needs the Penrose runtime. No LLM reliability data read. Compare [Bluefish](bluefish.md).
