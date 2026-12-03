---
title: Failure modes of LLM-generated visual explanations
type: concept
tags: [failure-modes, quality, hallucination, layout]
sources: [raw/llm-generated-explanations/google-generative-ui.md, raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/diagrammergpt.md, raw/llm-generated-explanations/napkin-and-gamma-tools.md, raw/llm-generated-explanations/anthropic-frontend-design-blog.md]
updated: 2026-12-02
---
# Failure modes of LLM-generated visual explanations

A checklist assembled from the sources, grouped by where the failure arises. Items marked (assumption) are my inference.

**1. Does not run / does not render**
- API hallucination, syntax errors, inconsistent object references in generated [Manim](../entities/manim.md) (attribution of this list to ANVIL is unverified; Code2Video's Coder has auto-fix for it) ([Code2Video lineage](../../raw/llm-generated-explanations/code2video-manim-lineage.md)).
- Invalid renders must be scored zero or the critic is gamed ([ReLook](../../raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md)).

**2. Runs but looks wrong**
- Layout drift, overlap, misalignment; "executable correctness does not imply render quality" (OmniManim).
- Garbled text in image-model diagrams, the reason [DiagrammerGPT](../entities/diagrammergpt.md) draws labels separately.
- Missing responsive/focus/reduced-motion basics (the frontend-design quality floor).

**3. Works but behaves wrong**
- Interaction breakage - controls that do nothing or leave dead states ([ReLook](../../raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md)); the FSM view in [EE-Eval](evaluating-generated-explanations.md) targets this.

**4. Wrong content**
- Occasional inaccuracies in Google's generated UI (blog caveat). Visual polish can raise unearned trust (assumption); compare [illusion of explanatory depth](illusion-of-explanatory-depth.md).
- Hallucinated numbers in charts: Text2Vis scores answer correctness and chart accuracy separately for this reason ([benchmarks](../../raw/llm-generated-explanations/text2vis-chart-benchmarks.md)).

**5. Right content, wrong form**
- Generic "AI look" ([convergence](distributional-convergence-and-the-ai-look.md)); decoration without information.
- Dense paragraph in, confused visual out ([Napkin](../entities/napkin-ai-and-gamma.md) reviews, low-quality source).
- Too much interactivity or flourish for the idea (assumption; see [cost of interactivity](cost-of-interactivity.md)).

**6. Process failures**
- Speed: a minute or more per generation.
- Over-trusting a VLM judge, which only moderately matches human design preference.
- Skipping verification for speed (web-artifacts-builder says not to test upfront).

**Mitigations**: [plan-then-render](plan-then-render.md), [render-look-fix loops](render-look-fix-loops.md), per-query rubrics, human edit of the plan.
