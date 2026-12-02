---
title: "Draco: Formalizing Visualization Design Knowledge as Constraints (repository: README, soft.lp, weights.lp)"
author: Dominik Moritz, Chenglong Wang, Greg L. Nelson, Halden Lin, Adam M. Smith, Bill Howe, Jeffrey Heer (paper authors, unverified from the repository alone); uwdata
year: 2018 (paper year, unverified); repository superseded by cmudig/draco2
url: https://github.com/uwdata/draco
type: docs
accessed: 2026-12-02
fetched: partial
---
Access note: read README.md (first 60 lines), all `% @constraint` descriptions in `asp/soft.lp`, and the
whole of `asp/weights.lp` from raw.githubusercontent.com/uwdata/draco/master/. The paper (IEEE InfoVis)
and the Draco 2 documentation were not read. Draco 2's `soft.lp`, `weights.lp`, `hard.lp` were downloaded
but not analysed.

## Summary
Draco writes visualization design guidelines as logical constraints over Vega-Lite-like chart
specifications. Hard constraints rule out invalid or nonsensical charts; soft constraints each carry a
weight, and the solver (Clingo, answer set programming) returns the specification with the lowest total
penalty. The README says weights can also be learned from the results of graphical perception experiments
(sibling repository draco-learn).

## Key points
- The soft constraints are a readable inventory of chart-design preferences. Examples, in the file's own
  wording:
  - "Prefer to use fewer encodings." / "Prefer not to use the same field twice."
  - "Prefer not to use multiple non-positional encoding channels." / "Prefer not to use non-positional
    channels until all positional channels are used."
  - "Prefer binning with at most 12 buckets." / "Prefer binning with more than 7 buckets."
  - "Shape channel should not have too high cardinality." / "Prefer not to use high cardinality nominal
    for color."
  - "Avoid high cardinality on x or column as it causes horizontal scrolling."
  - "Prefer time on x." / "Prefer to use only x instead of only y."
  - "Prefer to include zero for continuous"; but "Prefer not to use zero when the difference between min
    and max is larger than distance to 0."
  - "Prefer not to use log scale."
  - "Overplotting. Prefer not to use x and y for continuous with high cardinality and low entropy without
    aggregation because the points will overplot."
  - "Prefer not to aggregate for value tasks." / "Prefer not to use row and column for summary tasks as it
    makes it difficult to compare."
- Task is modelled as two kinds: **value** tasks (read individual values) and **summary** tasks.
- Default weights in `weights.lp` (penalties; lower is better - my reading of the cost semantics, see
  note below):
  - field type: quantitative 0, ordinal 1, nominal 2.
  - continuous field on channel: x 0, y 0, size 1, color 10, text 20.
  - ordered field on channel: y 0, x 1, color 8, size 10, row 10, column 10, text 32.
  - nominal field on channel: y 0, x 3, row 7, color 10, column 10, shape 11, text 12, detail 20.
  - mark for continuous x continuous: point 0, text 2, tick 5, line 20, area 20.
  - mark for continuous x discrete without overlap: bar 0, point 20, line 20, area 20, tick 25, text 30.
  - mark for continuous x discrete with overlap: tick 0, point 10, bar 20, line 20, area 20, text 50.
  - mark for discrete x discrete: point 0, rect 0, text 1.
  - aggregate op: count 0, mean 1, sum 2, median 3, min 4, max 4, stdev 5.
  - other notable penalties: count used twice 50; only discrete fields with no aggregate 30; horizontal
    scrolling 20; same field three or more times 16; non-positional before positional 10; number treated
    as nominal 10; more than 12 bins 10; fewer than 7 bins 6.
- Several task-specific weights are 0 in this default file, i.e. placeholders for learned values.
- Some constraints cite "Kim et al." for interactions between positional channels and data entropy
  (reference not followed).

Note on interpretation: that weights are costs to minimise is not stated in the lines read; it follows
from soft constraints being "preferences" and from the ordering of the numbers (x/y at 0, text highest).
Treat as (assumption) until the paper is read.

## Short quotes (optional, each < 40 words)
- "Draco is a formal framework for representing design knowledge about effective visualization design as a
  collection of constraints."

## Why it matters for this wiki
It is the closest existing artefact to what this repository wants: design knowledge written so a machine
can apply it. The constraint list can be reused as a lint checklist for generated charts, and the
weights give a ready-made channel preference order per data type.
