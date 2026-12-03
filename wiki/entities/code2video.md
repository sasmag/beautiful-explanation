---
title: Code2Video and LLM-to-Manim systems
type: entity
tags: [manim, agents, critic, teachquiz]
sources: [raw/llm-generated-explanations/code2video-manim-lineage.md]
updated: 2026-12-02
---
# Code2Video and the LLM-to-Manim lineage

Video is not a target format here, but the architecture is general for code-rendered visuals.

**Code2Video** (Chen, Lin, Shou, NUS Show Lab, arXiv 2510.01174): Planner (storyboard, asset retrieval) -> Coder ([Manim](manim.md), auto-debug) -> Critic (VLM with visual-anchor prompts for layout). Benchmarked on MMMC (3Blue1Brown-style tutorials, 13 subjects) with **TeachQuiz**: a VLM first "unlearns" a concept, then is scored on how well it recovers the knowledge by watching the generated video - a model proxy for a learner, with human studies reported separately (per search summaries of the abstract). Claimed ~40% gain over direct generation (authors' claim; no independent replication found). Accepted at ICML 2026 under the retitled "Code2Video: A Code-centric Paradigm for Educational Video Creation".

**Follow-ups and their diagnoses.** OmniManim ("See Before You Code", arXiv 2605.15585): code that executes is not code that renders well; spatial layout is the failure. ANVIL ("Analogies and Videos for Lecturers", arXiv 2605.16295): concept to analogy to screenplay to Manim with an automated repair step; the earlier-stated focus on hallucinated API calls and inconsistent object references is unverified. SGA (arXiv 2607.18116): plug-and-play geometric verification. Manimator (arXiv 2507.14306): paper to animation.

**Transferable.** (1) [plan-then-render](../concepts/plan-then-render.md); (2) critic that looks at pixels ([render-look-fix](../concepts/render-look-fix-loops.md)); (3) learning-outcome metric rather than aesthetic score ([evaluation](../concepts/evaluating-generated-explanations.md)). Compare [animation vs static graphics](../concepts/animation-versus-static-graphics.md).
