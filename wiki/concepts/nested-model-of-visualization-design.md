---
title: Nested model of visualization design (and What / Why / How)
type: concept
tags: [information-design, munzner, process, validation, task-abstraction, decision-order]
sources: [raw/information-design/munzner-nested-model-and-vad.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/draco-soft-constraints.md, raw/information-design/cairo-how-charts-lie-secondary.md]
updated: 2026-12-02
---
# Nested model of visualization design

[Tamara Munzner](../entities/tamara-munzner.md)'s model (2009) says a visualization is the result of four
decisions, each nested inside the previous one, and that each can fail in its own way. Its value for this
wiki is the **order of decisions** and the insight that a failure high up cannot be repaired lower down.
The paper and book were not readable from this session; this page is built on summaries
([note](../../raw/information-design/munzner-nested-model-and-vad.md)).

## The four levels

| Level | Question | How it fails (as summarised) | Translated to "explanation from text" (assumption) |
|---|---|---|---|
| 1 Domain situation | Who is this for and what do they do? | Wrong problem: they do not actually do that | Who reads this and what should they be able to do afterwards? |
| 2 Data / task abstraction | What is the content, abstractly, and what is the task, abstractly? | Wrong abstraction: you are showing the wrong thing | What structure does the passage have (quantities, hierarchy, process, relation...) and what must the reader see in it (compare, locate, follow, see the whole)? |
| 3 Encoding / interaction idiom | Which visual form and which interactions? | Wrong idiom: the way it is shown does not work | Which chart, diagram or layout; static, stepped or interactive |
| 4 Algorithm | How is it computed and drawn? | Wrong algorithm: slow or incorrect | Does the generated code render what was specified, on every screen size |

Because the levels are nested, the output of one is the input of the next. An excellent bar chart of the
wrong quantity is a level-2 failure. Validation has to match the level: timing the code says nothing
about level 3; a preference survey says nothing about level 2. Some upstream questions can only be
answered downstream, by watching a real reader use the finished thing.

## What / Why / How

The book reduces the analysis of any visualization to three questions (per slide summaries):

- **What** is shown: the data abstraction. Tables of items and attributes, networks, trees, fields,
  geometry; attributes categorical, ordered or quantitative (list from background knowledge, unverified).
- **Why**: the task abstraction, written as an **action** on a **target** (for example: compare trends,
  locate outliers, summarise a distribution, explore a topology; examples from background knowledge,
  unverified).
- **How**: the idiom: how marks are arranged and encoded, and how the view can be manipulated, faceted or
  reduced.

Two principles govern the How (per a lecture deck based on the book): **expressiveness** (show all of and
only what is in the data) and **effectiveness** (most important attribute on the best channel). See
[visual encoding channels](visual-encoding-channels.md).

Slide statements reported from Munzner's tutorials, useful as maxims: tasks constrain design; idioms do
not serve all tasks equally; most of the design space is ineffective; function before form.

## Other sources that land on the same order

- Wilke's "figure for the generals": decide the one point first; a sophisticated multi-encoding
  scatterplot loses to a plain bar chart when the point is a ranking
  ([note](../../raw/information-design/wilke-2019-fundamentals-of-data-visualization.md)). That is a
  level-2 correction.
- [Draco](../entities/draco.md) takes the task (value vs summary) as an input next to the data fields
  before it scores any encoding ([note](../../raw/information-design/draco-soft-constraints.md)).
- [Cairo](../entities/alberto-cairo.md)'s five ways charts lie: four are failures above level 3 (dubious
  data, insufficient data, hidden uncertainty, misleading pattern)
  ([note](../../raw/information-design/cairo-how-charts-lie-secondary.md)).
- This wiki's [finding before form](finding-before-form.md) is the newsroom statement of the same thing.

## A pipeline for text-to-explanation derived from it (assumption; our proposal)

1. **Reader and goal** (level 1): one sentence, "after this, a reader who knows X can do/say Y".
2. **Abstraction** (level 2): for each unit of the text, record its content structure and the reader's
   task as action + target. Stop here and check with a human or a critic model: is this the right thing
   to show? This is the cheapest place to catch the most expensive error.
3. **Idiom** (level 3): look up candidate forms from structure x task
   ([visual form decision rules](visual-form-decision-rules.md)); apply channel and integrity checks.
4. **Rendering** (level 4): generate code; test that it draws, fits, and matches the specification.
5. **Validate at each level with a matching test**: level 4 by rendering and screenshot; level 3 by a
   reading test ("what is the largest? what changed?") answered from the picture alone; level 2 by asking
   whether the answer to that reading test is the point of the source passage; level 1 only with real
   readers.

## Related

- [Visual information-seeking mantra](visual-information-seeking-mantra.md),
  [Design knowledge as constraints](design-knowledge-as-constraints.md)
- [Audience-specific explanation](audience-specific-explanation.md),
  [Pedagogical clarity checklist](pedagogical-clarity-checklist.md)
