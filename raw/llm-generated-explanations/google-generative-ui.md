---
title: "Generative UI: LLMs are Effective UI Generators (paper) and Google Research blog post"
author: Yaniv Leviathan and 11 co-authors, Google Research (per search summary of arXiv listing)
year: 2025-2026
url: https://research.google/blog/generative-ui-a-rich-custom-visual-interactive-user-experience-for-any-prompt/ ; arXiv 2604.09577 (https://arxiv.org/abs/2604.09577)
type: paper
accessed: 2026-12-02
fetched: search-snippets-only
---
## Summary
Google Research reports that a modern LLM, given tool access, detailed system instructions and post-processing, can emit a custom HTML/CSS/JS interface for almost any prompt instead of markdown. The work powers "dynamic view" and "visual layout" experiments in the Gemini app and generative UI in AI Mode. Fetching research.google and arxiv.org failed (host not resolvable from this session); everything below comes from search-result summaries of those pages.

## Key points
- Blog post dated November 2025 (exact day 2025-11-18 not re-confirmed). Re-checked 2026-12-02 by search: the arXiv listing shows a February 2026 submission date; the ID 2604.09577 would normally imply April 2026, so the date inconsistency remains unresolved (unverified).
- Implementation = Gemini 3 Pro + tools (image generation, web search) + long system instructions + post-processors for common errors.
- Human raters overwhelmingly preferred generated UI over standard LLM markdown output when generation speed was ignored; below human-expert-built sites, but "at least comparable in 50% of cases" (quoted in search summary).
- PAGEN: a released dataset of expert-crafted sites (made by contracted independent web developers) used as the reference for comparison.
- Stated limits: generation can take a minute or more; occasional inaccuracies remain an open research area; quality depends strongly on the underlying model.

## Re-check 2026-12-02
Search results restated the abstract: humans strongly preferred generated UI over standard markdown when speed is ignored; worse than expert-crafted, but comparable in 50% of cases; PAGEN released as dataset of expert-crafted results; blog notes generation can take a minute or more and occasional inaccuracies. research.google and arxiv.org still did not resolve from the fetch tool, so fetched stays search-snippets-only.

## Short quotes (optional)
- "at least comparable in 50% of cases" (search summary of the abstract)

## Why it matters for this wiki
Best available evidence that "generate the whole interface" beats text for general prompts, and a template for the system architecture (tools + instructions + post-processing). Note the preference is for the UI versus markdown, not a learning-outcome result.
