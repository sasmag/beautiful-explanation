---
title: Google generative UI (dynamic view, visual layout, PAGEN)
type: entity
tags: [generative-ui, gemini, html, evaluation]
sources: [raw/llm-generated-explanations/google-generative-ui.md]
updated: 2026-12-02
---
# Google generative UI

**What it is.** Google Research's system that answers a prompt with a bespoke interactive HTML/CSS/JS interface rather than markdown. It ships as "dynamic view" and "visual layout" experiments in the Gemini app and as generative UI in AI Mode ([raw note](../../raw/llm-generated-explanations/google-generative-ui.md)). Fetch of the primary pages failed (checked again 2026-12-02: research.google and arxiv.org still do not resolve); this page rests on search summaries of the blog (November 2025) and the paper (arXiv 2604.09577, first author Yaniv Leviathan plus 11 co-authors, Google Research). The abstract's claims (preference over markdown, "comparable in 50% of cases", PAGEN release, minute-plus latency, occasional inaccuracies) were re-confirmed in search summaries. The paper's date is inconsistent: the arXiv listing is reported as February 2026 while the ID implies April 2026 (unverified which).

**Recipe worth copying.** The model alone is not the product. The reported implementation adds three things: tool access (image generation, web search), long and detailed system instructions, and post-processing that fixes common errors. This is the same shape as [Anthropic's skills approach](anthropic-skills-for-visual-output.md) and the [GenUI pipeline](genui-salt-nlp.md).

**Evidence.** Raters strongly preferred generated interfaces to markdown (speed ignored); against the PAGEN set of pages built by contracted expert web developers, generated UI was worse on average but "at least comparable in 50% of cases". Preference is not learning: no comprehension outcome is reported in what I could read (assumption that none exists in the full paper is unchecked).

**Limits.** Generation can take a minute or more; occasional inaccuracies; results scale with the underlying model. See [failure modes](../concepts/generated-explanation-failure-modes.md).

**Takeaway for generation from text.** Budget for a slow, tool-using, post-processed pipeline, not a single completion. See [render-look-fix loops](../concepts/render-look-fix-loops.md) and [evaluating generated explanations](../concepts/evaluating-generated-explanations.md).
