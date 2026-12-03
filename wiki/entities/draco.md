---
title: Draco
type: entity
tags: [information-design, tool, automation, constraints, vega-lite, recommendation]
sources: [raw/information-design/draco-soft-constraints.md, raw/information-design/uw-visualization-curriculum-marks-encoding.md]
updated: 2026-12-02
---
# Draco

A research system from the University of Washington Interactive Data Lab that represents visualization
design knowledge as logical constraints and uses a solver to find the best chart specification for given
data fields and a task. Repository: https://github.com/uwdata/draco (original); successor
https://github.com/cmudig/draco2. The repository README and constraint files were read; the paper was not
([note](../../raw/information-design/draco-soft-constraints.md)).

## How it works

- Input: facts about the data (field types, cardinality, entropy) and optionally a partial chart and a
  task (value or summary).
- **Hard constraints** remove invalid designs. **Soft constraints** each add a weighted penalty when
  violated. The solver (Clingo, answer set programming) returns the Vega-Lite-style specification with
  the lowest total penalty.
- Weights can be set by hand or learned from results of graphical perception experiments (README).
- It stands in the line Bertin -> Mackinlay's APT -> Voyager/CompassQL -> Draco named by the UW curriculum
  ([note](../../raw/information-design/uw-visualization-curriculum-marks-encoding.md)).

## What this wiki takes from it

- The soft-constraint file as a **catalogue of small, checkable chart rules** (149 annotated
  preferences). Selections are on
  [Visual encoding channels](../concepts/visual-encoding-channels.md) and
  [Design knowledge as constraints](../concepts/design-knowledge-as-constraints.md).
- The **hard/soft split and weighting** as the right shape for design rules that conflict.
- The default **channel preference order per data type**.

## Limits

- Covers single-view statistical charts in the [Vega-Lite](vega-lite.md) vocabulary. No annotation, no narrative, no
  diagrams, no layout beyond row/column facets.
- The default weights are the authors' judgment; several are placeholders (zero).
- That the weights are costs to be minimised is our reading of the files (assumption).

## Related

- [From Data to Viz](from-data-to-viz.md), [FT Visual Vocabulary](ft-visual-vocabulary.md),
  [Jacques Bertin](jacques-bertin.md)
