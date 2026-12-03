---
title: About Mermaid (intro page)
author: Mermaid contributors (Knut Sveidqvist originator)
year: 2026
url: https://mermaid.js.org/intro/
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Intro page with live examples of every diagram type.

## Key points
- JS tool that renders "Markdown-inspired text definitions" to diagrams; stated purpose: "to help documentation catch up with development" (fighting doc-rot).
- Diagram types listed on the page: flowchart, sequence, use case (beta), Gantt, class, git graph, ER (experimental), user journey, plus (seen in example code) quadrant chart, XY chart (beta), and more such as pie, mindmap, timeline (page lists; only partly read).
- Syntax is short and regular (`graph TD; A-->B;`), so it is cheap in tokens; layout is automatic and not controllable at pixel level (assumption from design, not tested).
- Runs in browser via script tag/CDN; renders to SVG; ships in GitHub/GitLab markdown (community integrations list).

## Short quotes (optional, each < 40 words)
- "The main purpose of Mermaid is to help documentation catch up with development."

## Why it matters for this wiki
Cheapest route to correct structural diagrams (process, sequence, timeline) from text. Aesthetic ceiling is "documentation-grade"; no evidence read on LLM syntax error rates (assumption: high familiarity from training data).
