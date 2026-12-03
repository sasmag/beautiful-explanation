---
title: Render, look, fix loops (screenshot feedback)
type: concept
tags: [feedback-loop, vlm-critic, screenshots, verification]
sources: [raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md, raw/llm-generated-explanations/anthropic-artifact-and-canvas-skills.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md]
updated: 2026-12-02
---
# Render, look, fix loops

**Mechanism.** Generate code, run it in a real browser, capture screenshot (and DOM, console), let a vision model critique, regenerate. Sources:
- *ReLook* (ACL 2026): multimodal critic scores screenshots and proposes fixes; zero reward for invalid renders; names layout drift, interaction breakage and aesthetic inconsistency as what text-only models miss.
- *WebGen-Agent*: per-step screenshot description and appearance score, with backtracking to the best step.
- *Vision-Guided Iterative Refinement*: critic loop beats a single pass; a figure of about a quarter of the gain recovered by fine-tuning could not be confirmed (unverified); the paper reports a 17.8% increase over three cycles and says LoRA distillation internalises a significant portion of the gain.
- *Code2Video* Critic uses "visual anchor prompts" to tie feedback to layout positions; a separate paper ties critiques to bounding boxes.
- *Skills*: [webapp-testing](../entities/anthropic-skills-for-visual-output.md) gives the Playwright recipe (wait for networkidle, screenshot, DOM dump, console); frontend-design asks for screenshot review and a "remove one accessory" pass.

**Design rules distilled.**
1. Render in the real target (browser) - not a mock.
2. Score invalid output as failure, never as neutral.
3. Anchor critique to regions or elements so fixes are targeted.
4. Use two checks: automatic (overlap, contrast, console errors - assumption) and VLM aesthetic.
5. Keep best-so-far and allow backtracking.
6. Cap iterations; critic loops cost latency and tokens.

**Limits.** VLM judges align only moderately with human design preference ([DesignPref and others](../../raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md)), and screenshots show one viewport and one state, not interaction. Disagreement: web-artifacts-builder tells the model not to test before delivery, to keep latency low - a trade-off, not a refutation.

See [evaluating generated explanations](evaluating-generated-explanations.md) and [failure modes](generated-explanation-failure-modes.md).
