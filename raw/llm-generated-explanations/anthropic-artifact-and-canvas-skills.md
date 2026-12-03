---
title: "anthropics/skills: web-artifacts-builder, canvas-design, webapp-testing"
author: Anthropic
year: 2026
url: https://github.com/anthropics/skills/tree/main/skills
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Three sibling skills read through the fetch tool's summaries (not verbatim).

## Key points
- web-artifacts-builder: React 18 + TypeScript + Vite + Tailwind + shadcn/ui, bundled with Parcel into one self-contained bundle.html. Marked "VERY IMPORTANT": avoid excessive centred layouts, purple gradients, uniform rounded corners, Inter. Says not to test before delivery unless asked (speed over verification).
- canvas-design: two-step. First write a design philosophy (name the movement, 4-6 paragraphs on space, colour, scale, rhythm, hierarchy); then express it as a one-page PNG/PDF. Roughly 90% visual / 10% text; "Information lives in design, not paragraphs"; nothing overlaps, all elements inside margins; final pass refines rather than adds. Aimed at art posters, not explanatory diagrams.
- webapp-testing: Playwright recon-then-action loop: wait for networkidle, screenshot + DOM dump, then act on discovered selectors; capture console logs.
- Re-read 2026-12-02 (raw SKILL.md files via fetch summaries): web-artifacts-builder says to avoid testing the artifact upfront (test later, only if needed) and lists Tailwind 3.4.1, Parcel; canvas-design says "90% visual design, 10% essential text", philosophy 4-6 paragraphs, outputs .md/.pdf/.png; webapp-testing waits for networkidle, screenshots, reads DOM; console logging is a bundled helper, not a numbered recon step.
- Directory also lists a discernment-nudge skill (confirmed: "Silence is the right default", at most once per conversation, excluded for educational explanations) that appends 2-3 specific verification questions after consequential answers, and explicitly stays silent for "purely educational explanations".

## Why it matters for this wiki
Shows two tensions: philosophy-first (canvas-design) vs plan-then-critique (frontend-design); and "no upfront testing" vs screenshot loops. canvas-design's text-minimal bias is the opposite of what most explanations need (assumption).
