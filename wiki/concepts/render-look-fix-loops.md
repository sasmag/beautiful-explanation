---
title: Render, look, fix loops (screenshot feedback; render, validate, repair)
type: concept
tags: [feedback-loop, vlm-critic, screenshots, verification, tooling, quality-assurance]
sources: [raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md, raw/llm-generated-explanations/anthropic-artifact-and-canvas-skills.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md, raw/tooling/vegachat-2026.md, raw/tooling/text2vis-2025.md, raw/tooling/automatikz-and-tikzilla.md, raw/tooling/jsxgraph-and-idyll.md, raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md]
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

## Render, validate, repair: the tooling strand's version
(Merged here from the former page "Render, validate, repair loop" during the 2026-12-02 lint.)
Generated visual code should never ship unrendered. Documented practice in the tooling sources:
1. **Schema/syntax validation** ([Vega-Lite](../entities/vega-lite.md) JSON schema; [Mermaid](../entities/mermaid.md) parse). VegaChat adds algorithmic fixes and checks for "empty" charts via Vega's scene graph.
2. **Render and look.** Text2Vis's actor-critic agent critiques answer and code jointly and lifts GPT-4o from 26% to 42% pass rate. TikZilla trains on rendered-image reward because text-only training misses spatial errors.
3. **Visual regression** as in Mafs, which screenshot-tests every documentation example.
4. **Checklist review** against explanation rules: [pedagogical clarity checklist](pedagogical-clarity-checklist.md), [self-explanatory diagram rules](self-explanatory-diagram-rules.md).

Caveats: LLM image-similarity judges correlate only moderately with humans (VegaChat: Pearson 0.65 and 0.71), and CLIP-style metrics correlate poorly for scientific figures and invite reward hacking (TikZilla paper). Beauty and clarity have no validated automatic metric (open question).

### Accessibility pass (accessibility strand)
Add a fifth stage: render in a headless browser, run automated accessibility checks (contrast, names, roles, keyboard
traversal, emulated `prefers-reduced-motion`, 200% zoom), then LLM-judged checks on the description text, terms and static
twin. Full list with thresholds: [accessibility checks for generated explanations](accessibility-checks-for-generated-explanations.md).
Repairs are mostly mechanical (nudge lightness, regenerate description from the spec, swap transitions for cuts). Audit
frameworks such as [Chartability](../entities/chartability.md) report failures and risk, not a pass score; mirror that in the loop's report.

The reusable recipe built from this page is the pattern [render, look, fix loop](../patterns/render-look-fix-loop.md).

See [evaluating generated explanations](evaluating-generated-explanations.md) and [failure modes](generated-explanation-failure-modes.md).
