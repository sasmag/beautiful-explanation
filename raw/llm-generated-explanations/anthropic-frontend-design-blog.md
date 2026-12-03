---
title: Improving frontend design through skills
author: Anthropic
year: 2025
url: https://claude.com/blog/improving-frontend-design-through-skills
type: article
accessed: 2026-12-02
fetched: full
---
## Summary
Anthropic (post dated 2025-11-12 per fetch) explains why LLM interfaces look generic and how a ~400-token skill steers away from that.

## Key points
- Diagnosis: "distributional convergence" - safe high-probability choices (Inter, purple gradients on white, minimal motion) dominate.
- Skills are documents loaded just-in-time, keeping the context lean.
- Guidance is written "at the right altitude": between exact hex codes and vague appeals.
- Four dimensions: typography (extreme weight contrast, 3x+ size jumps, one distinctive font), colour (CSS variables, dominant colour + sharp accent), motion (one orchestrated page-load reveal), backgrounds (layered gradients, patterns).
- Anti-convergence guardrails list patterns to avoid and warn that the model still converges on new defaults (e.g. Space Grotesk).
- web-artifacts-builder skill: multi-file React/Tailwind/shadcn projects bundled to one HTML file for Artifacts.
- Recipe: identify convergent defaults, give concrete alternatives, write at the right altitude, package as a skill.

## Why it matters for this wiki
Names the "AI look" mechanism and gives a reusable method for countering it. Aimed at product UIs, not explanations; transferability to explanatory graphics is an (assumption).
