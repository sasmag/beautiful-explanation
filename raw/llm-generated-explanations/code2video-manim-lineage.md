---
title: "Code2Video and the LLM-to-Manim lineage (SGA, OmniManim, ANVIL, Manimator)"
author: Chen, Lin, Shou (NUS Show Lab) and others
year: 2025-2026
url: https://arxiv.org/abs/2510.01174 ; https://github.com/showlab/Code2Video (official repo per search; fetch of ZJU-REAL path returned 404)
type: paper
accessed: 2026-12-02
fetched: search-snippets-only
---
## Summary
Code2Video generates educational videos by writing Manim code. Video is not a target format here, but the architecture and failure analysis transfer to code-rendered diagrams. arxiv.org and opencv.org not fetchable; all from search summaries.

## Key points
- Three agents: Planner (topic -> storyboard + asset retrieval), Coder (Manim with auto-debug), Critic (VLM with "visual anchor prompts" to fix layout).
- Benchmark MMMC from 3Blue1Brown-style tutorials across 13 subjects (description from a third-party page, not the paper). TeachQuiz, per search summaries of the abstract: a VLM first "unlearns" a concept, then is tested on how well it recovers the knowledge by watching the generated video - i.e. a VLM proxy for learners, not human viewers (human studies are reported separately). Claimed ~40% gain over direct code generation (authors' claim, not replicated). The arXiv preprint adds a 30% TeachQuiz gain of direct code-centric generation over pixel-based video models; wording garbled in the snippet (unverified). Accepted at ICML 2026 under the retitled "Code2Video: A Code-centric Paradigm for Educational Video Creation".
- Follow-ups (re-checked by search 2026-12-02): SGA = "Plug&Play Geometric Verification for Educational Video Synthesis" (arXiv 2607.18116; spatial layout the weakest component). OmniManim = "See Before You Code: Learning Visual Priors for Spatially Aware Educational Animation Generation" (arXiv 2605.15585; says executable correctness does not imply render quality; Vision Agent plans layout, CV-based render feedback). ANVIL = "ANVIL: Analogies and Videos for Lecturers" (arXiv 2605.16295, AIED 2026): concept -> analogy -> visual screenplay -> Manim code, with an automated repair step; the specific failure classes earlier attributed to it (API hallucinations, syntax errors, inconsistent object references) were NOT confirmed (unverified). Manimator (arXiv 2507.14306, ICML 2025): papers/prompts -> Manim via two LLM steps; admits overlapping elements.
- arXiv 2604.05266 is LLM2Manim (Joshi et al.): semi-automated human-in-the-loop pipeline, counterbalanced within-subject study with 100 undergraduates, animations vs PowerPoint; abstract says students finished faster and preferred animation. The "83% vs 78% post-test, p<.001" figures could not be confirmed (unverified).

## Why it matters for this wiki
Strongest example of measuring explanation quality by learner quiz performance (TeachQuiz), and of a code-runs-but-looks-wrong failure class.
