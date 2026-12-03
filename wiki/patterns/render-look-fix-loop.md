---
title: Render, look, fix loop
type: pattern
tags: [system, generation, validation, critic, accessibility, process]
sources: [raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/anthropic-artifact-and-canvas-skills.md, raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/tooling/text2vis-2025.md, raw/tooling/automatikz-and-tikzilla.md, raw/tooling/vegachat-2026.md, raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/aesthetics/wcag-contrast-minimum.md]
updated: 2026-12-02
---
# Render, look, fix loop

Merges "Render-look-repair loop", "Render-look-fix loop", "Accessibility render-validate-repair pass",
"Per-input adaptive rubric", "Contrast gate" and the review half of "Banned-defaults list with forced plan
review".

## Intent
Validate the spec, render it in the real target (a browser), inspect screenshot, DOM and console against
automatic checks and a per-input rubric, and repair before shipping; score broken renders as failure and keep
the best version so far.

## When to use / when not
- Use for every generated figure and page.
- Cap iterations: critic loops cost latency and tokens; one artifact skill even tells the model not to test
  upfront, a trade-off rather than a refutation.

## How it works
1. **Validate the spec** (schema validity for [Vega-Lite](../entities/vega-lite.md); compile for D2 or TikZ).
2. **Render** headless in a browser at several widths and with `prefers-reduced-motion`.
3. **Automatic checks**: console errors, label overlap and clipping, contrast (4.5:1 text, 3:1 marks), keyboard
   reachability of controls, zoom/reflow, reduced-motion path, number of bound colours.
4. **Rubric**: generate input-specific criteria with weights from the plan (does the default state show the
   finding? is the accent on the concept? does each step add one thing?), plus the
   [editorial lint pass](editorial-lint-pass.md).
5. **VLM critique** anchored to elements or regions so fixes are targeted.
6. **Ban list**: check for the model's convergent defaults (fonts, gradients, uniform cards, fade-in on
   everything) and force a deliberate replacement; rotate the list.
7. Repair; zero score for invalid renders; keep best-so-far; stop at the cap.

## Exemplars
- Anthropic webapp-testing recipe (Playwright: wait for network idle, screenshot, DOM dump, console) and
  frontend-design's screenshot review and "remove one accessory" pass (https://github.com/anthropics/skills).
- [Chartability](../entities/chartability.md) heuristics as an accessibility checklist (https://chartability.fizz.studio/).

## Evidence
- Screenshot-feedback systems (ReLook, WebGen-Agent, vision-guided refinement) report gains over single passes;
  VLM judges align only moderately with human design preference ([render, look, fix loops](../concepts/render-look-fix-loops.md);
  mostly search-snippet level).
- Running code is not correct code: in Text2Vis 87% executed vs 26% passed
  ([strand: tooling](../syntheses/strand-tooling.md), [render validate repair loop](../concepts/render-look-fix-loops.md)).
- GenUI's per-query adaptive rubric ([GenUI](../entities/genui-salt-nlp.md), [evaluating generated explanations](../concepts/evaluating-generated-explanations.md)).
- Accessibility checks that can run in the loop ([accessibility checks for generated explanations](../concepts/accessibility-checks-for-generated-explanations.md)).
- Convergence and bans becoming defaults ([distributional convergence](../concepts/distributional-convergence-and-the-ai-look.md)).
- Failure modes to look for ([generated explanation failure modes](../concepts/generated-explanation-failure-modes.md)).

## Generating it from text
The loop is downstream of the plan; the rubric is derived from the plan's finding, steps and emphasis. Log every
failed check with the element ID; repair prompts quote the failing element and the rule.

## Fits
All rendered outputs: HTML (browser), static (SVG/PNG), slides (render each slide to image).

## Related patterns
[Plan before render](plan-before-render.md) · [Editorial lint pass](editorial-lint-pass.md) ·
[Page system from tokens](page-system-from-tokens.md) · [Layered figure description](layered-figure-description.md)
