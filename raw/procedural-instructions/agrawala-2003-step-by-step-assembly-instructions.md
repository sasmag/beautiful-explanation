---
title: "Designing Effective Step-By-Step Assembly Instructions"
author: Maneesh Agrawala, Doantam Phan, Julie Heiser, John Haymaker, Jeff Klingner, Pat Hanrahan, Barbara Tversky
year: 2003
url: https://graphics.stanford.edu/papers/assembly_instructions/assembly.pdf
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
SIGGRAPH 2003 paper (ACM Transactions on Graphics 22(3), pp. 828-837; volume and issue confirmed in the
Crossref record 2026-12-03, the Heiser et al. 2004 reference list gives only the pages). Project page: https://graphics.stanford.edu/papers/assembly_instructions/ . The authors derive
design principles for assembly instructions from their own three-stage experiments with a TV stand
(people assemble it and draw instructions; others rate the instructions; a third group assembles with the
highly rated ones) and from prior cognitive research, then build a system with a **planner** (chooses which
parts to add in each step) and a **presenter** (renders one diagram per step, places parts, guidelines and
arrows). Key insight stated by the authors: planning an easy-to-follow sequence and presenting it clearly
are intertwined problems and must be solved together.

## Key points
- **Hierarchy and grouping of parts.** People segment an assembly into parts by perceptual salience and
  group them by function (legs of a chair, drawers); they prefer that parts of a group are added at the same
  time or one after another.
- **Hierarchy of operations.** People think of assembly as a hierarchy of actions (citing Zacks et al.
  2001): subassemblies at the top, significant parts in the middle, fasteners and small parts at the bottom.
  For most build-at-home objects a two-level hierarchy (significant parts; less important parts plus
  fasteners) suffices, and the system handles only these two levels.
- **Step by step.** Confirming Novick and Morse (2000), people prefer a sequence of diagrams to one diagram
  showing everything, and prefer each diagram to add **one significant part** (plus any number of
  non-significant parts such as fasteners or wheels).
- **Not too many steps, skip repetition.** Too many diagrams make instructions tedious; a repeated operation
  (each shelf of a bookcase) should be shown in detail a few times, then skipped. Their 80/20 table example
  shows bracket fastening fully only for the first steps and omits nuts and bolts later.
- **Structural vs action diagrams.** Structural diagrams show all parts in final position (the reader must
  compare consecutive diagrams to infer what was added); action diagrams spatially separate the new parts
  and use guidelines to show where they attach. Action diagrams were superior for the TV stand. LEGO
  instructions use structural diagrams, which the authors explain by most LEGO parts fastening the same way.
- **Orientation.** Use natural, preferred views that show the most important features and avoid accidental
  alignments; large parts may be reoriented between stages (bookcase frame lying, then standing).
- **Visibility** is called perhaps the strongest principle: every new part in a step must be visible; for a
  symmetric group one visible member can be enough; some portion of earlier parts must stay visible as
  context.
- System input: part geometry, default camera and orientation; optional groupings (fasteners, significant
  parts, symmetry, similar-action) and ordering constraints ("attach p_i before p_j"). The total visibility
  score is the plain sum of three scores (current, previous and future parts); minimum thresholds of 50%
  (current), 10% (previous) and 25% (future parts) are reported as found empirically to "produce good
  results" (corrected 2026-12-03: an earlier version of this note said "hand-tuned weights"). Fastener
  insets in the 80/20 table example were added manually for the first 3 steps.
- Limits stated by the authors: two-level hierarchy only, single-step translations along principal axes.
  The paper itself reports no user study of the generated output (that is Heiser et al. 2004).

## Short quotes (optional, each < 40 words)
- "Perhaps the strongest design principle is that all the new parts added in each step of the assembly must be visible."

## Why it matters for this wiki
The cleanest documented case of turning procedural design knowledge into a generator: principles become
hard and soft constraints over a step plan, then each step is rendered. The step-plan fields (what is new,
what stays visible as context, which view, which group, which steps can be skipped as repeats) transfer
directly to generating step-by-step visuals of any procedure from text.
