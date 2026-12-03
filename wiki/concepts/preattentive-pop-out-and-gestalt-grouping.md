---
title: Preattentive pop-out and Gestalt grouping
type: concept
tags: [information-design, perception, attention, grouping, emphasis, layout]
sources: [raw/information-design/preattentive-and-gestalt-secondary.md, raw/information-design/holtz-from-data-to-viz.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md]
updated: 2026-12-02
---
# Preattentive pop-out and Gestalt grouping

Two findings from perception research that information designers (Colin Ware,
Christopher Healey, [Stephen Few](../entities/stephen-few.md)) turned into design rules. None of the
primary texts could be opened from this session; this page rests on search summaries
([note](../../raw/information-design/preattentive-and-gestalt-secondary.md)) and should be re-checked
against Healey's "Perception in Visualization" and Ware's books.

## Pop-out

- A target that differs from **all** surrounding items in **one** basic feature (hue, lightness, size,
  orientation, shape, enclosure, ...) is detected at a glance, and detection time does not grow with the
  number of other items. That independence from the number of distractors is the test for calling a
  feature preattentive.
- A target defined only by a **combination** of features that each also occur elsewhere (the one red
  circle among red squares and blue circles) does not pop out; the reader must search item by item.
- Reported timings differ (under about 250 ms in one paper; other sources use other criteria). No single
  number is verified here.

Design rules that follow (the first two are direct; the rest are our inferences, assumption):

1. **One emphasis channel per view.** Use a single feature, usually hue against grey, for "look here".
   See [layering and separation](layering-and-separation.md).
2. **Do not make the reader find a conjunction.** If categories are coded by colour and sub-categories by
   shape, "the blue triangles" will not stand out. Split into panels or relabel.
3. **Pop-out is used up by repetition.** With many categorical colours nothing stands out; From Data to
   Viz's legend caveat ("you should worry if you have 14 groups") and Wilke's warning about matching many
   colours to a legend describe the practical ceiling.
4. **Accidental pop-out misleads.** An arbitrary bright colour, a bold label, an outlier-sized icon will
   be read as "important". A University of Iowa course page puts it as: recognise when preattentive
   features might mislead.

## Grouping

Viewers see marks as belonging together when they are:

| Principle | Use in a graphic or page |
|---|---|
| **Proximity** (near each other) | Put a label next to its mark, a caption next to its figure, bars of one group adjacent ("grouped barplots must be grouped", [From Data to Viz](../entities/from-data-to-viz.md)) |
| **Similarity** (same colour, shape, size) | One colour = one category everywhere in the piece; consistency across figures |
| **Enclosure / common region** (inside one boundary or tint) | Panel backgrounds, a tinted band for a time period, a box around a sub-system |
| **Connection** (joined by a line) | Lines between points that form a series ("connect your dots" when x is ordered); arrows in a process diagram |
| **Continuity** (aligned on a smooth path) | Alignment in tables and grids; a line that continues behind a label is still one line |
| **Closure** (the eye completes an incomplete shape) | Axes can be open; a frame need not be drawn on all four sides |

Lists of principles vary between sources. On relative strength the sources conflict: lecture slides
attribute to Ware that connectedness overrules proximity, size, colour and shape; a Stanford handout ranks
connectedness first and proximity second; one grouping study found in the same search saw little added
effect of connection over proximity. Safe use: do not let two principles disagree. If items are connected
by a line they should not also be grouped differently by colour unless that is a second, real attribute.

## Why this matters for explanations in general

Grouping is how a reader recovers structure from a layout before reading a word. A generated explanation
states structure in text ("three stages", "two kinds of X"); the layout should state the same structure
by proximity, enclosure and connection, and nothing else should be near, alike or boxed together. This
generalisation from charts to explanation layouts is ours (assumption). It matches the spatial
contiguity principle on this wiki ([signaling and contiguity](signaling-and-contiguity.md)).

## Generating it from text

- From the text extract (a) the one thing to emphasise per view, (b) the groups, (c) the sequences or
  links. Map (a) to the single pop-out channel, (b) to proximity plus enclosure, (c) to connection.
- Lint: any two elements that share a colour, a box or a connecting line must share something in the
  content.

## Related

- [Visual encoding channels](visual-encoding-channels.md), [Small multiples](small-multiples.md)
- [Cognitive load theory](cognitive-load-theory.md)
