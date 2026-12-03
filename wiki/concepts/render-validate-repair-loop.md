---
title: Render, validate, repair loop
type: concept
tags: [tooling, llm-generation, quality-assurance]
sources: [raw/tooling/vegachat-2026.md, raw/tooling/text2vis-2025.md, raw/tooling/automatikz-and-tikzilla.md, raw/tooling/jsxgraph-and-idyll.md, raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md]
updated: 2026-12-02
---
# Render, validate, repair loop

Generated visual code should never ship unrendered. Documented practice:
1. **Schema/syntax validation** (Vega-Lite JSON schema; Mermaid parse). VegaChat adds algorithmic fixes and checks for "empty" charts via Vega's scene graph.
2. **Render and look.** Text2Vis's actor-critic agent critiques answer and code jointly and lifts GPT-4o from 26% to 42% pass rate. TikZilla trains on rendered-image reward because text-only training misses spatial errors.
3. **Visual regression** as in Mafs, which screenshot-tests every documentation example.
4. **Checklist review** against explanation rules: [pedagogical clarity checklist](pedagogical-clarity-checklist.md), [self-explanatory diagram rules](self-explanatory-diagram-rules.md).

Caveats: LLM image-similarity judges correlate only moderately with humans (VegaChat: Pearson 0.65 and 0.71), and CLIP-style metrics correlate poorly for scientific figures and invite reward hacking (TikZilla paper). Beauty and clarity have no validated automatic metric (open question).

## Accessibility pass (accessibility strand)
Add a fifth stage: render in a headless browser, run automated accessibility checks (contrast, names, roles, keyboard
traversal, emulated `prefers-reduced-motion`, 200% zoom), then LLM-judged checks on the description text, terms and static
twin. Full list with thresholds: [accessibility checks for generated explanations](../concepts/accessibility-checks-for-generated-explanations.md).
Repairs are mostly mechanical (nudge lightness, regenerate description from the spec, swap transitions for cuts). Audit
frameworks such as [Chartability](../entities/chartability.md) report failures and risk, not a pass score; mirror that in the loop's report.
