---
title: "Cheat Sheets for Data Visualization Techniques (project site)"
author: Zezhong Wang, Lovisa Sundin, Dave Murray-Rust, Benjamin Bach
year: 2020 (ACM CHI 2020)
url: https://visualizationcheatsheets.github.io/
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Only the project website was read (abstract and the definitions of the sheet types); the CHI paper
PDF and the cheat-sheet images were not opened. The project designs one-page "cheat sheets" that
explain a visualization technique (box plots, adjacency matrices, parallel coordinates, treemaps,
time curves, confluence graphs) and derives a component model for such sheets.

## Key points
- Definition: cheat sheets are "sets of concise graphical and textual explanations", inspired by
  infographics, data comics and cheat sheets in other fields, for learning, teaching and regular use.
- Six components named in the abstract: anatomy, build-up, visual patterns, pitfalls, false friends,
  variations. The site's menu also lists introduction, construction and "well-known relative".
- Definitions given on the site:
  - *Anatomy*: the visual elements of the technique, their composition, their names, and how each
    relates to the data.
  - *Construction* (build-up): a step-wise account of how data become the picture; meant both as a
    procedural explanation and as a blueprint for explaining the technique to others.
  - *Visual patterns*: a catalogue of configurations that mean something, needed to interpret the
    picture.
  - *Pitfalls*: possible misreadings.
  - *Well-known relative*: relates the unfamiliar technique to a familiar one showing the same data.
  - *False friends*: techniques that are visually similar but functionally different (site text,
    re-read 2026-12-03; examples given: boxplots vs candlestick charts and error bars on bar charts;
    parallel coordinates vs line charts; time curves vs connected scatter plots).
  - *Variations*: listed in the abstract; no definition appears in the site text.
- Method: iterative design with data-science and visualization teachers, designers and students; a
  qualitative study gathered subjective feedback on readability and usefulness. No learning-outcome
  measurement is claimed in the text read.

## Short quotes (optional, each < 40 words)
- "Cheat sheets are sets of concise graphical and textual explanations, inspired by infographics,
  data comics, and cheat sheets in other domains."

## Why it matters for this wiki
A researched slot structure for a one-page explainer of any "thing with parts and readings": name
the parts, build it up, show what patterns mean, show misreadings, tie it to something known. The
slots generalise beyond chart types (assumption).
