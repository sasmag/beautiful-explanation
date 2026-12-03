---
title: Form from the question
type: pattern
tags: [visual-form, selection, chart-choice, format-selection, slides, all-formats]
sources: [raw/data-storytelling/ft-visual-vocabulary.md, raw/information-design/few-graph-selection-matrix.md, raw/information-design/holtz-from-data-to-viz.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/munzner-nested-model-and-vad.md, raw/information-design/meirelles-2013-design-for-information.md, raw/information-design/li-friends-dont-let-friends.md, raw/static-visual-formats/roam-back-of-the-napkin-secondary.md, raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md, raw/slides-course-material/tufte-cognitive-style-of-powerpoint.md, raw/non-stem-and-professional-explanation/passera-2017-flowcharts-swimlanes-timelines.md]
updated: 2026-12-03
---
# Form from the question

Merges "Chart choice by asserted relationship", "Structure-first form selection", "Question-to-format
router", "Sorted bars or dots on a common scale", "Unrolled part-to-whole", "Show the distribution, not just
the mean", "Replace the bullet list with a relation-specific form" and "Question-per-diagram guide".

## Intent
Choose the visual form from what the passage asserts and which question it answers, never from habit: first
classify the content's structure, then the relationship or question, then filter by data shape and
constraints, and only then pick a form from that family. One diagram per reader question.

## When to use / when not
- Use for every figure decision and every bullet list in a slide or page.
- Do not force a figure when prose answers the question as well (sequence only, one number).

## How it works
1. **Structure**: quantities, hierarchy, network, time, space, space-time, text, process.
2. **Question / relation**:
   - Quantitative claims, nine relationships (FT): deviation, correlation, ranking, distribution, change over
     time, magnitude, part-to-whole, spatial, flow.
   - Non-quantitative passages, by dominant question (Roam): who/what -> portrait, anatomy, cast; how much ->
     chart or unit chart; where -> map, context diagram; when -> timeline; how -> flow or swimlane; why ->
     causal or multi-variable picture.
   - Lists (Tufte's critique; his Wired essay read, the pamphlet not; Doumont adds: lists are for comparable items, five
     or fewer): classify the hidden relation (steps, causes, comparison, parts) and render as
     flow, causal diagram or table.
3. **Filters and defaults**:
   - Magnitudes on one aligned axis, sorted by value: bars from zero when ratios matter, dots when the axis
     should not start at zero.
   - Parts of several wholes: adjacent stacked bars with the discussed segment on the baseline; a single pie
     only for a simple fraction of one whole.
   - Several observations per group: show points or distribution shape (strip, box, violin, ridgeline by
     sample size), not a bar of means.
   - Position first; at most one non-positional channel.
4. **One question per diagram**, titled as the question; carry source references on each chunk (legal and
   policy text).

## Exemplars
- [FT Visual Vocabulary](../entities/ft-visual-vocabulary.md) poster (https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary).
- [From Data to Viz](../entities/from-data-to-viz.md) decision tree (https://github.com/holtzy/data_to_viz).
- "Friends Don't Let Friends Make Bad Graphs" (https://github.com/cxli233/FriendsDontLetFriends).
- Passera's JYSE Visual Guide: a contract re-laid as swimlanes for roles, flowcharts for consequences,
  timelines for endings ([process and procedure diagrams](../concepts/process-and-procedure-diagrams.md)).

## Evidence
- Passera: same wording, re-laid by question; 72 professionals answered faster (819 s vs 991 s per five tasks)
  and more accurately (4.17 vs 3.63), yet felt slower ([process and procedure diagrams](../concepts/process-and-procedure-diagrams.md)).
- Perception ranking: position on a common scale is most accurate for magnitude comparison
  ([graphical perception ranking](../concepts/graphical-perception-ranking.md)); channel types
  ([visual encoding channels](../concepts/visual-encoding-channels.md)).
- Decision procedures: [chart choice by relationship](../concepts/chart-choice-by-relationship.md),
  [visual form decision rules](../concepts/visual-form-decision-rules.md), [format selection by question](../concepts/format-selection-by-question.md),
  [nested model](../concepts/nested-model-of-visualization-design.md) (form is the last decision).
- Bullet lists hide relations ([bullets and the cost of the list](../concepts/bullets-and-the-cost-of-the-list.md)).
- Disagreements recorded: pie charts, truncated axes, message-first vs data-first
  ([strand: information design](../syntheses/strand-information-design.md)).

## Generating it from text
Make the classification explicit in the plan: {structure, relation/question, data shape, chosen form, reason,
rejected alternatives}. For data, emit a channel-mapping spec and lint it against the rule list
([render, look, fix loop](render-look-fix-loop.md)). For lists, require a relation label before rendering
bullets; only "unrelated items" may stay a list.

## Fits
All. Slides: replaces bullet slides. Static and interactive: governs each figure.

## Related patterns
[Grammar diagram from triples](grammar-diagram-from-triples.md) · [Swimlane and step list](swimlane-and-step-list.md) ·
[Uniform-scale timeline](uniform-scale-timeline.md) · [Unit pictogram chart](unit-pictogram-chart.md) ·
[Plan before render](plan-before-render.md)
