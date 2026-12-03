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
- Benchmark MMMC from 3Blue1Brown-style tutorials across 13 subjects; metric TeachQuiz (do viewers answer quizzes after the video). Claimed ~40% gain over direct code generation (authors' claim, not replicated per search).
- Follow-ups: SGA (geometric verification plug-in), OmniManim (targets spatial layout failures; "executable correctness does not imply render quality"), ANVIL (repair loop for API hallucinations, syntax errors, inconsistent object references), Manimator (papers -> animations). A human-in-the-loop study reports animation instruction 83% vs 78% post-test (arXiv 2604.05266, p<.001; unverified details).

## Why it matters for this wiki
Strongest example of measuring explanation quality by learner quiz performance (TeachQuiz), and of a code-runs-but-looks-wrong failure class.
