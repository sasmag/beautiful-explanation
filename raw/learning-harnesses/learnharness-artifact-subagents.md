---
title: LearnHarness – demo-builder, visual-maker and researcher sub-agents (src/agent/subagents/)
author: Amos Blomqvist
year: 2026
url: https://github.com/amosblomqvist/learnharness/tree/main/src/agent/subagents
type: docs
accessed: 2026-12-04
fetched: partial
---
Read at commit `3b57d21`: the instruction strings and tool definitions in `demo-builder.ts`, `visual-maker.ts`,
`researcher.ts`. The surrounding runtime code was not read in full.

## Summary

Three background workers that the teacher dispatches with a self-contained brief. Each works in an isolated context
without the lesson, and each must verify its own output before delivery: the demo builder by running the page in a
headless browser, the visual maker by rendering its SVG and looking at the image.

## Key points

**Demo builder** (`demo-builder.ts`)
- Output: one self-contained HTML file (vanilla JS with Canvas 2D or SVG; CDN imports allowed but discouraged) that
  runs in an iframe with `sandbox="allow-scripts"`; no web storage.
- Quality rules: every control named in the brief exists and works; controls are labelled and show current values;
  a learner should be able to operate it unguided; light background.
- "House rule": `write_demo`, then `run_demo`, which loads the file headlessly, waits about two seconds and reports
  console errors, uncaught errors and failed requests; an optional probe expression asserts on page state. Iterate
  until it passes. The final message is one to three sentences of notes for the teacher, never the HTML.
- On failure the result carries a failure note and no page.

**Visual maker** (`visual-maker.ts`)
- For figures that need exact placement (coordinate geometry, number lines, vectors, function plots, physical
  layouts). The maker does not choose the idea; the teacher did.
- Tools: `write_svg`, `edit_svg` (exact-match replacement), `render_svg` (returns a PNG the model then sees).
- The governing rule is to verify by looking at the render: coordinates and directions correct, labels not
  overlapping, nothing clipped, idea readable from the picture alone.
- Style rules: explicit size and viewBox, white background, dark strokes, generous sans-serif labels, fewest
  elements, at most one accent colour, no invented data.
- Two variants: annotate a learner's image (marks in the picture's pixel coordinates, labels with a white halo,
  never guess a feature that is not there) and find, crop and annotate one figure on a PDF page.

**Researcher** (`researcher.ts`)
- Splits a question into two to four facets, searches several angles, fetches the two or three best sources, reads
  PDFs by page, and returns a brief in a fixed format: summary, numbered findings with citations, sources kept and
  dropped, gaps.

## Short quotes

- "Never claim success you did not see: a PASSED run_demo is the only definition of done."
- "Rendering success only proves the SVG parsed; it says nothing about whether the geometry is right or the picture
  is readable."
- "One idea, fewest elements — sparse and large beats busy and tiny."

## Why it matters for this wiki

Independent confirmation, in a shipped product, of two patterns the wiki derived from papers and its own experiment:
plan before render (the teacher writes a complete brief; a separate worker renders) and render, look, fix (a browser
or image check before delivery). The checks are narrower than the wiki's rubric: the demo check is "runs without
errors", not "teaches".
