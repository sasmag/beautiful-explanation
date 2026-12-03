---
title: GenUI - Generative Interfaces for Language Models (SALT-NLP)
type: entity
tags: [generative-ui, pipeline, rubric, research-code]
sources: [raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md]
updated: 2026-12-02
---
# GenUI (SALT-NLP, Stanford)

Research system by Jiaqi Chen, Yanzhe Zhang, Yutong Zhang, Yijia Shao and Diyi Yang (arXiv 2508.19227, v1 26 Aug 2025, v2 7 Oct 2025; Findings of ACL 2026 per the ACL Anthology listing seen in search; PDF affiliations Stanford and Georgia Tech). Open code at https://github.com/SALT-NLP/GenUI, whose README I read.

**Pipeline** (README):
1. *Requirement specification* - query to goal, features, UI components, interaction styles, strategies.
2. *Structured representation* of the interface.
3. *UI generation* from query, requirements, representation, seven predefined components and web-retrieved example pages, emitted as HTML/CSS/JS.
4. *Adaptive reward* - the LLM writes query-specific criteria (e.g. "clarity") with weights and verification rules.
5. *Iterative refinement* - several candidates are scored; the best is fed back until a threshold passes.

**Why it is useful.** It makes the intermediate steps explicit ([plan before render](../concepts/plan-then-render.md)) and shows a cheap form of automatic evaluation that adapts to the query ([evaluating generated explanations](../concepts/evaluating-generated-explanations.md)). Retrieval of example pages and a small component library are the anti-blank-page devices.

**Evidence.** Humans preferred generated interfaces in >70% of cases (v1) / "up to 72% improvement" (v2) - summary-level only (the two abstracts differ in wording; cite the version); the README mentions a 76-participant study on participants' own daily queries. Preference over chat, not learning gain.

**Caveat.** The task domain is general queries (shopping, planning, concepts); only part is explanatory. Compare with [Google generative UI](google-generative-ui.md), which reaches similar conclusions with a different stack.
