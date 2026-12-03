---
title: "Tufte's principles as distilled in a third-party agent skill (principles.md of tufte-claude-skill)"
author: aref-vc (GitHub user); principles attributed to Edward Tufte
year: undated (repository found via search in 2026)
url: https://github.com/aref-vc/tufte-claude-skill/blob/main/principles.md
type: docs
accessed: 2026-12-02
fetched: full
---
Access note: this is a SECONDARY source. edwardtufte.com was not reachable and Tufte's books are not
online. The file was read in full. Its quotations and page numbers were not checked against the books.
Two of them (the data-ink definition and "Maximize the data-ink ratio, within reason") are independently
quoted by Wilke (see wilke-2019 note), which raises confidence for those two only.

Re-check 2026-12-03: a search for the page numbers (VDQI p. 92, p. 67), "Compared to what?" wording and the 0.95-1.05 lie-factor band found no independent confirmation; one course source cites a "what is being compared" passage at p. 54 instead. Treat all page numbers and the band as unverified. The lie-factor definition itself (effect shown / effect in data) is confirmed by datavis.ca.

## Summary
Ten rules for chart making, each with a quote or paraphrase from Tufte's "The Visual Display of
Quantitative Information" (VDQI), "Envisioning Information" and "Visual Explanations", followed by the
skill author's practical reading.

## Key points
1. **Show the data.** Everything else (gridlines, frames, legends) is overhead judged by whether it helps
   the reader see the data.
2. **Maximize the data-ink ratio, within reason.** Test given by the skill author: would this element
   change if the data changed? If not, it is a candidate for deletion.
3. **Erase non-data-ink**: borders, heavy gridlines, minor ticks, axis line beyond the data (range frame).
   The file claims Tufte's redrawings typically remove 50-65% of the ink (unverified).
4. **Erase redundant data-ink**: a bar states its value several times (edges, top, shading, label).
5. **Graphical integrity.** Lie factor = size of effect shown in the graphic / size of effect in the data.
   The file gives 0.95-1.05 as the honest band (attributed to Tufte; unverified). Violations listed:
   truncated axes on bars, area or volume for one-dimensional values, 3D perspective, inconsistent scales
   across small multiples, dual axes.
6. **Small multiples** for any cross-cut, tied to the question "Compared to what?". Practical reading:
   before adding a second line, a stack or a second axis, try two small charts side by side on the same
   scale.
7. **Layering and separation.** Data on top, labels next, scaffolding faintest. When two elements interact
   to create visual noise, the file says Tufte calls it "1+1=3" (attribution plausible, wording
   unverified).
8. **Micro/macro readings**: one overall shape from afar, every data point legible up close.
9. **Smallest effective difference**: make distinctions as subtle as possible while still clear; keep
   strong contrast for the one or two things that matter.
10. **Word-data integration**: charts inside sentences and tables, numbers next to their graphic;
    sparklines as word-sized graphics.
- Closing five-line summary attributed to VDQI p. 105: show the data; maximize the data-ink ratio; erase
  non-data-ink; erase redundant data-ink; revise and edit.

## Short quotes (optional, each < 40 words)
All as quoted by the secondary source, not checked against the books:
- "Above all else show the data." (given as VDQI p. 92)
- "At the heart of quantitative reasoning is a single question: Compared to what?" (given as VDQI p. 67)
- "Make all visual distinctions as subtle as possible, but still clear and effective." (given as Visual
  Explanations p. 73)
- "To clarify, add detail." (given as Envisioning Information)

## Why it matters for this wiki
Two reasons. It gives the Tufte canon in checklist form when the primary texts are out of reach. And it
is itself an exemplar of the thing this repository wants to build: design principles rewritten as
instructions an LLM applies while generating a chart.
