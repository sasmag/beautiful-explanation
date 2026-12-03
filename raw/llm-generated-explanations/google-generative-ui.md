---
title: "Generative UI: LLMs are Effective UI Generators (paper) and Google Research blog post"
author: Google Research (paper authors not checked); blog post Google Research
year: 2025-2026
url: https://research.google/blog/generative-ui-a-rich-custom-visual-interactive-user-experience-for-any-prompt/ ; arXiv 2604.09577 (https://arxiv.org/abs/2604.09577)
type: paper
accessed: 2026-12-02
fetched: search-snippets-only
---
## Summary
Google Research reports that a modern LLM, given tool access, detailed system instructions and post-processing, can emit a custom HTML/CSS/JS interface for almost any prompt instead of markdown. The work powers "dynamic view" and "visual layout" experiments in the Gemini app and generative UI in AI Mode. Fetching research.google and arxiv.org failed (host not resolvable from this session); everything below comes from search-result summaries of those pages.

## Key points
- Blog post dated 2025-11-18 per search summary; arXiv listing says first submitted 2026-02-24 (the arXiv ID and date look inconsistent with the blog date; unverified which is correct).
- Implementation = Gemini 3 Pro + tools (image generation, web search) + long system instructions + post-processors for common errors.
- Human raters overwhelmingly preferred generated UI over standard LLM markdown output when generation speed was ignored; below human-expert-built sites, but "at least comparable in 50% of cases" (quoted in search summary).
- PAGEN: a released dataset of expert-crafted sites (made by contracted independent web developers) used as the reference for comparison.
- Stated limits: generation can take a minute or more; occasional inaccuracies remain an open research area; quality depends strongly on the underlying model.

## Short quotes (optional)
- "at least comparable in 50% of cases" (search summary of the abstract)

## Why it matters for this wiki
Best available evidence that "generate the whole interface" beats text for general prompts, and a template for the system architecture (tools + instructions + post-processing). Note the preference is for the UI versus markdown, not a learning-outcome result.
