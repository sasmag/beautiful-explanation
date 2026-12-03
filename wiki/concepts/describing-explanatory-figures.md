---
title: Describing explanatory figures (text alternatives that explain)
type: concept
tags: [accessibility, alt-text, long-description, diagrams, charts, generation]
sources: [raw/accessible-and-inclusive-explanations/lundgard-satyanarayan-2022-four-level-model.md, raw/accessible-and-inclusive-explanations/jung-2021-visualization-alt-text.md, raw/accessible-and-inclusive-explanations/diagram-center-poet-image-description-guidelines.md, raw/accessible-and-inclusive-explanations/w3c-wai-complex-images-tutorial.md, raw/accessible-and-inclusive-explanations/highcharts-accessibility-and-sonification.md]
updated: 2026-12-02
---
# Describing explanatory figures

**Principle.** An explanatory figure needs a two-part text alternative: a *short* one that names the figure and says
where the long one is, and a *long* one that carries what the figure shows, in a fixed order. The long one should be
visible to everyone, not hidden ([W3C complex images](../../raw/accessible-and-inclusive-explanations/w3c-wai-complex-images-tutorial.md);
[Highcharts](../../raw/accessible-and-inclusive-explanations/highcharts-accessibility-and-sonification.md) says a hidden
description is not recommended because a visible one also helps cognitive accessibility).

## What a good description contains, in order
Synthesis of four sources (the combination is this wiki's, assumption):
1. **Type and one-line gist first.** "Line chart of X by Y; Y rose from A to B between ..." Blind readers in Jung et al.
   wanted the chart type first because it acts as a template for imagining the rest; an uncommon type is explained by
   reference to a common one. A cue such as "details follow" lets listeners stop after the summary
   ([Jung 2021](../../raw/accessible-and-inclusive-explanations/jung-2021-visualization-alt-text.md)). DIAGRAM/Poet says
   the same: "general to specific" ([DIAGRAM Center](../entities/diagram-center.md)).
2. **Frame (Lundgard-Satyanarayan Level 1):** title, axes with ranges (tick increments usually unnecessary), encodings,
   legend, parts and labels.
3. **Facts (Level 2):** extrema, comparisons, values that matter, ranges over which a trend holds ("increasing between
   Jan 3 and Feb 3"), referring to data ("the English cluster") not visual attributes ("the orange cluster").
4. **Pattern (Level 3):** the shape of the trend, clusters, exceptions in lay language.
5. **Data:** a table sorted like the chart, with a caption saying what it holds and how it is sorted, short column names;
   sampled with a note when large (Jung et al.: every participant wanted the data).
6. **Claim / context (Level 4):** the explanation's argument, kept **separate and labelled** ([four-level model](../../raw/accessible-and-inclusive-explanations/lundgard-satyanarayan-2022-four-level-model.md)).

## Why Level 4 is the conflict
Blind readers (n=30) ranked Levels 2 and 3 most useful and Levels 1 and 4 least; 63% of them said a description should
not contain the author's interpretation, versus 4% of sighted readers (n=90), 41% of whom wanted a story. An explanation's
headline *is* a Level 4 claim. Resolution used here: state the claim in the visible prose and caption as the author's
claim, and keep the figure description factual so the reader can check one against the other. Evaluative adverbs
("only", "very large gap") read as opinion (Jung et al.) and are lintable.

## Rules by diagram type (DIAGRAM/Poet)
- **Flow chart / cycle:** a nested or numbered list; boxes as items, transitions as sub-bullets; give line labels not line
  appearance; for several entry points give an overview then each section; say where branches merge.
- **Arrows:** describe their function ("leads to", "yields"), not the arrow.
- **Hierarchy:** overview of levels then parts, top-to-bottom, left-to-right.
- **Bar/line/pie:** brief description plus accessible table; pie values largest first.
- **Comparison / multi-part:** same features, same order, same sentence structure for each part; complex ones a table
  after a narrative summary of the pattern.
- **Timeline:** left to right; a list if more than three events; summary first if events cluster.
- **Maths diagrams:** linear order, units spelled out, describe parts rather than re-teach what the text says.
- Colour: Poet says skip arbitrary colours; Jung et al. found several blind readers wanted colours named, briefly.
  **Disagreement, recorded.** Rule of thumb (assumption): mention colour only when it carries meaning in the figure
  (see [semantic colour binding](semantic-colour-binding.md)), else offer it as optional.

## Context decides depth (Poet)
Central to the lesson: describe thoroughly. Introductory: little. Decorative: mark decorative. Part of an assessment:
only what the task needs. In an explanation the text beside the figure usually states the point, so do not repeat it
in the alt text (Microsoft says the same; [slides note](../../raw/accessible-and-inclusive-explanations/microsoft-accessible-powerpoint.md)).

## Markup a generator should emit
W3C's third approach: `<figure role="group">` containing the `<img>` or SVG, and a `<figcaption>` holding the headings,
prose and a data table; short `alt` that names the figure and its long description. For a chart with a spec, Highcharts
shows that title, axis titles, series names and units are exposed automatically; only the visible description is
extra. Where the structure is richer than one string, emit a navigable tree
([Olli and Data Navigator](../entities/olli-and-data-navigator.md); [accessible interactive figures](accessible-interactive-figures.md)).
Lundgard and Satyanarayan propose to auto-generate Levels 1-2 from the spec and have a human author Level 3; for an
LLM generator that means: compute Levels 1-2 from the data (do not let the model recompute numbers), let the model write
Level 3, and run [checks](accessibility-checks-for-generated-explanations.md).

## Generating it from text
Extract: figure type, axes/parts, the 1-3 values or relations the prose points at, the claim. Render: gist sentence, frame,
facts, pattern, table, then the claim in the caption. Step-wise figures (see [steps as data](steps-as-data.md)) get one
description per step phrased as *what changed* since the last step.

## Fits
Interactive HTML (full pattern); static (caption + long description + table); slides (short alt, and the headline
carries the claim; see [accessible slides](accessible-slides-and-documents.md)).

## Related
[text-figure integration](text-figure-integration.md), [annotation layer](annotation-layer.md),
[self-explanatory diagram rules](self-explanatory-diagram-rules.md), [cognitive accessibility](cognitive-accessibility.md).
