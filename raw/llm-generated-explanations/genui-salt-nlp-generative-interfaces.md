---
title: Generative Interfaces for Language Models (SALT-NLP GenUI)
author: Jiaqi Chen, Yanzhe Zhang, Yutong Zhang, Yijia Shao, Diyi Yang
year: 2025
url: https://github.com/SALT-NLP/GenUI ; arXiv 2508.19227 (https://arxiv.org/abs/2508.19227)
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Paper proposes that LLMs answer queries by generating task-specific UIs rather than chat text. The GitHub README was read in full (via fetch); the arXiv paper itself could not be fetched, so results come from search summaries.

## Key points
- Pipeline (README): (1) requirement specification parses the query into goal, features, UI components, interaction styles, strategies; (2) a structured, interface-specific representation; (3) UI generation from query + requirements + representation + seven predefined components + web-retrieved examples, emitting HTML/CSS/JS; (4) adaptive reward: the LLM writes query-specific criteria (e.g. "clarity") with weights and verification rules; (5) iterative refinement: several candidates are scored, the best is fed back until a threshold is met.
- Evaluation: framework comparing generative vs chat interfaces on functional, interactive and emotional aspects. v1 reported humans preferred generative interfaces in over 70% of cases; v2 reports up to a 72% improvement in human preference (search summary; treat v2 as current). README mentions a 76-participant user study (2025-10-07) with participants' own daily queries.
- Versions: v1 submitted 26 Aug 2025, v2 revised 7 Oct 2025 (search summary of arXiv listing). Venue: Findings of ACL 2026, pp. 1499-1519 (ACL Anthology listing seen via search; README names no venue). Affiliations on the PDF: Stanford and Georgia Tech.
- Monorepo: `apps/web` frontend + LangGraph agent server. Re-read README 2026-12-02: it names LangGraph and "7 predefined components" but not Next.js (earlier "Next.js" claim unverified).

## Why it matters for this wiki
Concrete, open-source recipe for requirement -> representation -> code -> per-query rubric -> refine. The per-query rubric ("adaptive reward") is a transferable evaluation idea.
