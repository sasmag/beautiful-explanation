---
title: Anthropic skills for visual output (frontend-design, web-artifacts-builder, canvas-design, webapp-testing)
type: entity
tags: [claude, skills, prompting, ai-look]
sources: [raw/llm-generated-explanations/anthropic-frontend-design-blog.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/anthropic-artifact-and-canvas-skills.md]
updated: 2026-12-02
---
# Anthropic skills for visual output

Published at https://github.com/anthropics/skills (read through fetch summaries, not verbatim).

| Skill | What it contributes |
|---|---|
| frontend-design | Ground design in the subject; plan (4-6 named hex colours, type roles, prose layout and ASCII wireframes) then review then build; list of generic "tells" (numbered clusters plus typography bullets); screenshot self-review; "Spend your boldness in one place." |
| web-artifacts-builder | Multi-file React/Tailwind/shadcn bundled to one HTML file; repeats the anti-AI-slop list; tells the model *not* to test upfront |
| canvas-design | Write a design philosophy first, then one visual; ~90% visual / 10% text; no overlap, margins respected |
| webapp-testing | Playwright reconnaissance-then-action loop with screenshots and console logs |

**Method, per the blog.** Name the model's convergent defaults, offer concrete alternatives, write guidance "at the right altitude", load it only when needed ([blog note](../../raw/llm-generated-explanations/anthropic-frontend-design-blog.md)). See [distributional convergence](../concepts/distributional-convergence-and-the-ai-look.md).

**Disagreements inside the collection.** frontend-design wants screenshot review; web-artifacts-builder defers testing. canvas-design minimises text; explanations usually need labels and captions ([text-figure integration](../concepts/text-figure-integration.md)).

**Gap.** All are written for product UI or art, not explanation. None encodes learning science; that layer would come from this wiki's concept pages (assumption).
