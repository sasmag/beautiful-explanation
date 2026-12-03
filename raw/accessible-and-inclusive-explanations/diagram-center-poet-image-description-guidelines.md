---
title: Poet Training Tool - How to Describe Images (DIAGRAM Center image description guidelines)
author: DIAGRAM Center (Benetech), funded by U.S. Department of Education OSEP
year: 2012-2017 (site copyright range)
url: https://poet.bornaccessible.org/how.html
type: docs
accessed: 2026-12-02
fetched: full
---
## Summary
The DIAGRAM Center's main guideline page (diagramcenter.org/table-of-contents-2.html) could not be fetched: the
host's TLS certificate did not match its name, and verification was not bypassed. The DIAGRAM Center's Poet site
(redirected to poet.bornaccessible.org) is now an "image description training site". Its "How" page loads every
guideline from two scripts (`scripts/general.js`, `scripts/specific.js`); the guideline texts were read in full
from those files. The "When to describe" page was opened but holds little text. So this note covers Poet's guideline
set, which presents itself as DIAGRAM Center guidance; whether it matches the older DIAGRAM guideline page word for
word is unverified.

## Key points
General guidelines (six):
- **Context is key**: read the surrounding text; decide the image's role. Central point of a lesson: describe as
  thoroughly as possible. Introductory: little. Decorative: say so. Part of an assessment: describe exactly the
  information needed to do the task.
- **Consider your audience**: age, culture, expertise; vocabulary to match.
- **Be concise**: "More is NOT better"; do not repeat text already in caption or body; colour only when significant
  ("arbitrary colors assigned for elements of bar graphs and line charts need not be specified"); do not introduce
  new concepts or terms.
- **Be objective**: describe what is seen, not emotions or intentions; "Don't interpret or analyze"; do not omit
  uncomfortable content.
- **General to specific**: high-level context first, then details; chunk into digestible segments so readers
  choose how much to read.
- **Tone and language**: active verbs, present tense; same terms as surrounding text; write out abbreviations and
  symbols so screen readers pronounce them; say "map", not "image".
Specific image types (selection):
- **Flow charts**: convert to nested lists; boxes as numbered items, transitions as sub-bullets; give line labels
  rather than how lines look; for multiple start points, overview first then each section; state where lines
  merge; skip visual attributes (yellow boxes, curved arrows) unless a question refers to them.
- **Arrows**: describe the arrow's function ("leads to", "yields", "changes into"), not the arrow.
- **Cycles**: list the steps like a flow chart.
- **Hierarchy/tree**: overview with levels and parts; top-to-bottom, left-to-right; narrative for beginning
  readers, bulleted list for intermediate, nested list for advanced.
- **Bar, line and pie graphs**: convert to accessible tables; brief description plus a summary "if one is
  immediately apparent"; title and axis labels; pie values largest to smallest.
- **Scatter plots**: name it, describe the change of concentration; table only if specific points matter.
- **Graphs (maths)**: type, what x and y represent, points as a bulleted list.
- **Math diagrams / geometry**: bulleted list, linear order (left to right), spell out units, describe parts
  rather than re-teach the concept already in the text; focus on what the caption does not say.
- **Comparisons**: describe the same features for each object in the same order; complex comparisons become a
  table, preceded by a narrative summary of the pattern.
- **Events over time / multi-part images**: same order, sentence structure and words for each part. "The
  description should not attempt to teach the concept."
- **Timelines**: left to right, earliest to latest; bulleted list if more than three events; a summary sentence
  first if events cluster or there is a gap.
- **Maps**: type and area; legend items folded into the description; most important information first.
- **Simple tables**: real HTML tables, no description; complex tables split into several headed tables, symbols
  replaced by words.
- The "Use the Template" practice dialog embedded in the page asks for title, caption, axis label/min/max/increment/units, number of
  points or lines, trend, and "data table required?" - a de facto schema for chart descriptions.

## Short quotes (optional, each < 40 words)
- "Start with high-level context, and then drill down to details that enhance understanding."
- "Describe the arrow's function instead of the arrow itself."

## Why it matters for this wiki
The most directly generator-ready source: per-diagram-type rules that map onto the diagram types this wiki already
generates (flow charts, cycles, trees, timelines, comparisons). The template fields are a ready-made schema.
Tension: "describe, don't teach or interpret" fits images inside a lesson whose prose teaches; in a generated
explanation the prose and the description come from the same model. Used in
[describing explanatory figures](../../wiki/concepts/describing-explanatory-figures.md) and
[DIAGRAM Center](../../wiki/entities/diagram-center.md).
