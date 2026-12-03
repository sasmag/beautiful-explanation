---
title: Colour-coded vocabulary
type: pattern
tags: [visual-form, aesthetics, colour, linking, dual-coding, all-formats]
sources: [raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/3b1b-manim-palette-and-site.md, raw/aesthetics/okabe-ito-palette.md, raw/aesthetics/wilke-color-in-dataviz.md, raw/aesthetics/wcag-contrast-minimum.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/data-storytelling/zhi-2019-linking-and-layout.md, raw/learning-science/clark-paivio-1991-dual-coding.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/red-blob-and-distill-hexagons.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md]
updated: 2026-12-03
---
# Colour-coded vocabulary

Merges "Colour-coded vocabulary", "Semantic colour binding", "Text-mark linking", "Referent image per
term", "Shade ladder per hue", "Redundant coding" and "Contrast gate".

## Intent
Give each recurring entity one colour (and one consistent picture) and use it for the word in the prose,
the symbol in the formula, the shape in the figure and the control that changes it, fixed for the whole
piece, so prose and picture read as one object.

## When to use / when not
- Use when three or more entities recur across text, formulas and figures.
- At most 4-5 bound hues visible in one view; everything else grey. One-off items get no colour. A page may
  bind more over its length (Ciechanowski: 14 classes in Watch, 33 in GPS), but each figure shows about five.
- Never encode identity by hue alone; add a label, shape or position.
- Do not reuse a bound hue for emphasis, links or decoration.

## How it works
1. Entity table: entity -> hue token, shape or icon, where it appears (prose, formula, figure, code,
   control).
2. Define the binding at first appearance: coloured word next to coloured mark, never only in a legend.
3. Shade ladder per hue (light fill, mid stroke, dark text) so one hue serves all roles on light and dark
   grounds.
4. Choose a CVD-safe base (Okabe-Ito) and check contrast: 4.5:1 for text, 3:1 for large text and marks;
   adjust lightness, add dark outlines for yellow and orange on light grounds.
5. Optional interaction: selecting a word highlights its mark and vice versa ([linked dual view](linked-dual-view.md)).
6. Each key term gets one consistent picture or diagram convention; a figure that answers no question the
   text cannot is decoration and is cut.

## Exemplars
Measured in a browser on 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)). The binding comes in three strengths:
- **Inline chips with icon** (strongest): samwho, Load Balancing, 77 bold term chips ("request" green, "server"
  slate, "drop" orange) with a small icon in the simulation's colour, also for control words ("play")
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md), https://samwho.dev/load-balancing/); Hashing binds
  murmur3 green and stringSum orange in chips, chart lines and table cells ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md)).
  Pudding Pockets sets "women" and "men", and the result percentages, as boxed tags in the figure colours
  ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)).
- **Coloured words matching the figure**: Ciechanowski's Mechanical Watch uses 14 prose colour classes 490 times; the
  word, the 3D part and the slider knob share the hue and unrelated parts are pale grey
  ([raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md), https://ciechanow.ski/mechanical-watch/). In GPS the time knob is the
  red of "our clock" ([raw](../../raw/exemplar-teardowns/ciechanowski-gps.md)). Red Blob Games binds q green, r blue, s magenta across prose,
  code and figure and instructs by colour: "Try the same for q (green) and s (purple)"
  ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-hexagons.md)); A* binds frontier, neighbors, reached, start and goal by colour and
  inline icon ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md)). Alammar: q purple, k orange, v blue, x green in prose and
  figures ([raw](../../raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md)). Seeing Theory names its two roles in
  coloured words, theory blue and observed green ([raw](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md)). Distill sets colour
  swatches in captions (momentum) and caption words in the curve colour (GP)
  ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md), [raw](../../raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md)).
- **Colour only in the figures**, consistent across views, prose silent: Setosa Markov chains (one d3 hue per state
  in diagram, matrix and letter ticker) and Polygons ([raw](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md),
  [raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)).
- Earlier, from CSS only: Ciechanowski's inline colour classes matched to slider colours per action
  (https://ciechanow.ski/mechanical-watch/).
- The Illustrated Transformer colours words like their boxes (https://jalammar.github.io/illustrated-transformer/).
- 3Blue1Brown's named colour constants with A-E shade ladders
  (https://github.com/3b1b/manim/blob/master/manimlib/default_config.yml).

## Evidence
- Signaling and dual coding support the direction; no study isolates colour-matching itself
  ([semantic colour binding](../concepts/semantic-colour-binding.md), [signaling and contiguity](../concepts/signaling-and-contiguity.md),
  [dual coding theory](../concepts/dual-coding-theory.md)).
- Zhi et al.: explicit text-chart linking raised engagement and, in a slide layout, recall (abstract-level)
  ([annotation layer](../concepts/annotation-layer.md)).
- Shared colour is the cheapest kind of link ([linked representations](../concepts/linked-representations.md)).
- Palette and contrast numbers: [colour for explanation](../concepts/colour-for-explanation.md),
  [Okabe-Ito palette](../entities/okabe-ito-palette.md), [explanation design tokens](../concepts/explanation-design-tokens.md)
  (computed contrasts for each Okabe-Ito hue on #F8F8F8).
- Tension: Ciechanowski's red/green/blue inline hues are unsafe for CVD on hue alone
  ([strand: aesthetics](../syntheses/strand-aesthetics.md)), and as text they reach only 2.1-3.5:1 on #F8F8F8
  (computed from the measured values, [colour for explanation](../concepts/colour-for-explanation.md)). The
  generator keeps the contrast gate and uses darker text shades of each hue
  ([page system from tokens](page-system-from-tokens.md#default-token-set-derived-from-the-teardowns)).
- Practice: 14 of 16 admired pages measured in a browser bind colour in some form; the two that do not are news
  stories with a single accent ([exemplar teardowns](../syntheses/exemplar-teardowns.md)). Prevalence in admired work is not evidence of a learning effect.

## Generating it from text
Mechanical once the entity table exists: list recurring terms, assign hue tokens (`--c-force`), wrap mentions
in spans with the token class, render figures from the same tokens. Lint: every figure colour appears in the
text and vice versa; no more than five bound hues per view; contrast passes (text shade for words, mark shade
for marks); each coloured mark also has a label or shape; a slider or button takes the hue of what it moves.
Choose the strength by medium: chips with icons where words alone are ambiguous, coloured words otherwise.

## Fits
All; slides and static benefit most because colour is their only linking channel.

## Experiment notes (2026-12)

This project's own observations from four generated pages, two model reviews each and simulated readers; no human reader yet ([experiment README](../../experiments/2026-12-first-four/README.md)). All four pages bound hues from the shared page system's Okabe-Ito set, and every page had a colour-binding
finding (C8 doubt or fail) in at least one of its two reviews, so the lint above is necessary but was not enough.
The failures were of four kinds:

- **One hue, two roles**: vermillion for the house and for the heat-pump bar ([heat pump](../../experiments/2026-12-first-four/heat-pump/critique.md), review 1); vermillion
  for the job, a negative profit, a gap and the prompt borders ([opportunity cost](../../experiments/2026-12-first-four/opportunity-cost/critique.md), a fail in review 1).
- **A state colour where the state does not hold**: Kanban drew purple "at limit" badges on columns below their limit,
  and in another figure on every column, so nothing stood out ([Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md), reviews 1 and 2).
- **Whole or remainder**: blue meant "what a road gives you", but where a cost is cut from the bar the visible blue is
  the net remainder, while another panel used blue for the gross amount ([opportunity cost](../../experiments/2026-12-first-four/opportunity-cost/critique.md), review 2). Bind a
  hue to one quantity and say in the text which.
- **Rendered hue differs from the token**: a vermillion route drawn as a band at 0.3 opacity turned peach, close to the
  orange government lane and under 3:1, which is the c2/c5 pair the page system had already flagged for deuteranopes
  ([legislation](../../experiments/2026-12-first-four/german-federal-legislation/critique.md), review 2; [shared README](../../experiments/2026-12-first-four/shared/README.md)). A hue's own text shade on its own tint fell to
  3.8:1 on a Kanban badge, also predicted by the page system; ink on the tint fixed it.

The lint should therefore check hues at their rendered opacity, check that a state colour appears only where the
state holds, and record per hue whether it marks a whole or a remainder (assumption, from four pages).

## Related patterns
[Accent on grey](accent-on-grey.md) · [Linked dual view](linked-dual-view.md) ·
[Page system from tokens](page-system-from-tokens.md) · [Concreteness fade](concreteness-fade.md)
