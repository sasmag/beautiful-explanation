---
title: Design knowledge as constraints (rules a machine can apply)
type: concept
tags: [information-design, automation, draco, apt, linting, generation, llm]
sources: [raw/information-design/draco-soft-constraints.md, raw/information-design/bertin-1967-and-mackinlay-1986-secondary.md, raw/information-design/uw-visualization-curriculum-marks-encoding.md, raw/information-design/tufte-principles-secondary.md, raw/information-design/holtz-from-data-to-viz.md, raw/information-design/li-friends-dont-let-friends.md]
updated: 2026-12-02
---
# Design knowledge as constraints

There is a forty-year line of work on writing visualization design knowledge so that software can apply
it. It matters here because this repository wants the same thing for explanations.

## The lineage

1. **Bertin (1967)**: a table of which visual variable can express which kind of relationship. Human
   readable, but already a lookup table.
2. **Mackinlay's APT (1986)**: generate candidate designs, filter by *expressiveness*, rank by
   *effectiveness*, present the best first
   ([note](../../raw/information-design/bertin-1967-and-mackinlay-1986-secondary.md); secondary).
3. **Grammar of graphics tools** (ggplot2, [Vega-Lite](../entities/vega-lite.md)): a chart is a small declarative specification of
   data type, mark, channel and composition, so "choosing a chart" becomes filling in a few fields
   ([UW note](../../raw/information-design/uw-visualization-curriculum-marks-encoding.md)).
4. **[Draco](../entities/draco.md) (2018; year unverified)**: design guidelines as **hard constraints** (never violate)
   and weighted **soft constraints** (prefer not to), solved by a constraint solver; weights can be
   learned from perception experiments
   ([note](../../raw/information-design/draco-soft-constraints.md)).
5. **Prose rules for LLM agents** (2020s): the Tufte canon rewritten as an agent skill with a practical
   test per principle is one example found in this research
   ([note](../../raw/information-design/tufte-principles-secondary.md)).

## What the Draco file teaches about writing such rules

- **Separate "invalid" from "worse".** Hard rules for things that are always wrong (shape for a
  quantity); soft, weighted rules for preferences that trade off (zero baseline vs showing variation).
  Most real design advice is of the second kind, and sources that state it as absolute ("never use a
  pie") are compressing a trade-off.
- **Rules need the task as input.** Draco distinguishes value tasks from summary tasks and has separate
  preferences for each (e.g. do not aggregate when the reader needs individual values).
- **Rules are small and local.** "Prefer time on x." "Prefer binning with at most 12 buckets." "Avoid
  high cardinality on x or column as it causes horizontal scrolling." Each can be checked on a
  specification without looking at pixels.
- **Conflicts are normal and resolved by weight**, not by ordering rules into a hierarchy.
- **Default weights are judgment; they can be replaced by evidence.** Many task-specific weights in the
  default file are zero, placeholders for learned values.

## Three ways to use rules in LLM generation (assumption; our analysis)

| Use | How | Strength | Weakness |
|---|---|---|---|
| As prompt guidance | put principles in the generating prompt | cheap, covers judgment calls | not reliably followed; no audit trail |
| As a specification step | have the model emit a declarative spec (structure, task, marks, channels) before any code | choices become inspectable and comparable; matches the [nested model](nested-model-of-visualization-design.md) | needs a spec vocabulary for non-chart forms, which does not exist in these sources |
| As a lint pass | check the spec or the rendered output against a rule list; regenerate on violations | catches the mechanical errors; rules are testable | only finds what is on the list |

The three combine: guidance for choosing, a spec for committing, a lint for verifying.

## A starter lint list assembled from this strand

Each item is checkable on a chart specification. Sources in brackets.

- Bar or area mark with a non-zero or broken value axis [Wilke, Li]
- Shape, hue or line type bound to an ordered or quantitative field; size or lightness bound to a
  nominal field [UW, Draco]
- More than one non-positional channel in use; non-positional channel used while x or y is free [Draco]
- Nominal colour with more categories than can be told apart ([From Data to Viz](../entities/from-data-to-viz.md) worries at 14; a stricter
  default of about 7 is our choice, assumption) [From Data to Viz, Draco]
- More than about 5 overlaid lines without a highlight [From Data to Viz]
- Legend present where direct labels would fit [Wilke]
- Categories unsorted when they have no intrinsic order [From Data to Viz, Li]
- Facets with independent scales and no note [Wilke]
- Two y axes [From Data to Viz]
- Circle size scaled by radius [UW, From Data to Viz]
- 3D, radial bars, concentric donuts [Wilke, From Data to Viz, Li]
- Rainbow palette on a quantity; diverging palette on one-directional data [From Data to Viz, Li]
- Mean-only bars where per-group observations exist [Li]
- Histogram with fewer than 7 or more than 12 bins by default [Draco]
- Layout wider than the viewport [Draco]
- Any visual variation that maps to no field [Bertin's expressiveness, via secondary]

## Open problem

All of this formal machinery covers statistical charts. Nobody in these sources has written the
equivalent constraint set for explanatory diagrams, page layout, or sequencing. Building that set from
the other strands' principles is the obvious next step for this wiki.

## Related

- [Visual form decision rules](visual-form-decision-rules.md),
  [Visual encoding channels](visual-encoding-channels.md)
- [Steps as data](steps-as-data.md) for a neighbouring idea: narrative structure as a declarative spec
