---
title: Code2Video and LLM-to-Manim systems
type: entity
tags: [manim, agents, critic, teachquiz]
sources: [raw/llm-generated-explanations/code2video-manim-lineage.md]
updated: 2026-12-02
---
# Code2Video and the LLM-to-Manim lineage

Video is not a target format here, but the architecture is general for code-rendered visuals.

**Code2Video** (Chen, Lin, Shou, NUS Show Lab, arXiv 2510.01174): Planner (storyboard, asset retrieval) -> Coder (Manim, auto-debug) -> Critic (VLM with visual-anchor prompts for layout). Benchmarked on MMMC (3Blue1Brown-style tutorials, 13 subjects) with **TeachQuiz**: measure whether a viewer can answer questions after the video. Claimed ~40% gain over direct generation (authors' claim; no independent replication found).

**Follow-ups and their diagnoses.** OmniManim: code that executes is not code that renders well; spatial layout is the failure. ANVIL: repair loop for hallucinated API calls and inconsistent object references. SGA: geometric verification plug-in. Manimator: paper to animation.

**Transferable.** (1) [plan-then-render](../concepts/plan-then-render.md); (2) critic that looks at pixels ([render-look-fix](../concepts/render-look-fix-loops.md)); (3) learning-outcome metric rather than aesthetic score ([evaluation](../concepts/evaluating-generated-explanations.md)). Compare [animation vs static graphics](../concepts/animation-versus-static-graphics.md).
