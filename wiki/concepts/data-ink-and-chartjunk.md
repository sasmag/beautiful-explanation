---
title: Data-ink and chartjunk (and the limits of minimalism)
type: concept
tags: [information-design, tufte, minimalism, decoration, memorability, disagreement]
sources: [raw/information-design/tufte-principles-secondary.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/bateman-2010-useful-junk-and-few-2011.md, raw/information-design/few-graph-selection-matrix.md, raw/information-design/holtz-from-data-to-viz.md, raw/other-traditions-and-critiques/inbar-2007-bateman-2010-few-2011-chartjunk-debate.md]
updated: 2026-12-03
---
# Data-ink and chartjunk

[Edward Tufte](../entities/edward-tufte.md)'s best-known rule: of all the ink (pixels) in a graphic, as
much as possible should present data. He defines the data-ink ratio as the "proportion of a graphic's ink
devoted to the non-redundant display of data-information" and instructs: "Maximize the data-ink ratio,
within reason" (both as quoted by Wilke,
[note](../../raw/information-design/wilke-2019-fundamentals-of-data-visualization.md)). "Chartjunk" is his
word for ink that tells the reader nothing: decoration, heavy grids, moire fills, fake perspective.

## The operational test

A secondary distillation gives a test that is easy to apply: **would this element change if the data
changed?** If not, it is a candidate for removal
([note](../../raw/information-design/tufte-principles-secondary.md)). Typical removals:

- the box around the plot, the background fill, drop shadows, 3D depth;
- gridlines (remove, or fade until just visible);
- minor ticks, redundant tick labels, the stretch of axis beyond the data range;
- the legend, when marks can be labelled directly ([annotation layer](annotation-layer.md));
- a second statement of the same value (a bar plus its number plus gridlines plus a coloured fill).

The closing summary attributed to Tufte: show the data; maximize the data-ink ratio; erase non-data-ink;
erase redundant data-ink; revise and edit (wording via the secondary source, unverified).

## Where the rule stops: three objections

**1. "Within reason" (Wilke).** Wilke argues Tufte himself forgets the qualifier and "advocates overly
minimalistic designs" that are neither elegant nor easy to decode. Too little context ink is as bad as
too much: without a light grid, frame or background, points float and the reader cannot anchor them. His
reading of the rule is "remove clutter and strive for clean and elegant designs", with a wide range of
acceptable designs between the extremes. He notes one of Tufte's own devices cuts both ways: white
gridlines drawn over bars help length reading (he cites Haroz et al. 2015) but make bars look as if they
are falling apart.

**2. Embellishment can help memory (Bateman et al. 2010).** In a small experiment (reported as 14 charts,
20 participants) [Nigel Holmes](../entities/nigel-holmes.md)'s illustrated charts were read as accurately as plain versions and
remembered better after two to three weeks. The authors do not recommend the style for all charts
([note](../../raw/information-design/bateman-2010-useful-junk-and-few-2011.md)). Replies: Gelman, that
the plain charts were poor, so nothing follows about good plain charts; Few, that being remembered
matters only as far as the chart's message is what is remembered.

**3. Redundancy is sometimes the point.** Tufte's "erase redundant data-ink" conflicts with the advice to
encode redundantly for accessibility (colour plus shape plus direct label; Wilke, UW curriculum). Few
also allows well-chosen redundant embellishment. The sources do not resolve this; a workable reading is
that redundancy across *different channels* aids robustness while repetition *within* a channel is waste
(assumption).

## How this lines up with learning science

The multimedia-learning literature on this wiki reaches a similar split from the other side: decorative
"seductive details" tend to hurt learning, while signalling and relevant pictures help
([coherence and seductive details](coherence-and-seductive-details.md),
[signaling and contiguity](signaling-and-contiguity.md)). A later study in the chartjunk line is reported
to find that embellishment *relevant to the data* helped recall of the topic but not of values. Put
together (our synthesis, assumption): imagery that depicts the subject of the data is not junk for an
explanation; ornament that depicts nothing is.

## Decision rule for generated explanations (assumption)

1. Start from the minimal version: data marks, direct labels, one headline.
2. Add back context ink only when a reading task needs it: a baseline for bars, a light grid if values
   must be read off, a frame if panels must be told apart.
3. Add depiction (icon, pictogram, illustration of the subject) when the goal is recognition and recall
   and it does not alter any encoded quantity. Wilke's isotype example: repeated pictograms as the bar
   itself, so the picture *is* the data-ink.
4. Never add depth, gradients or texture that vary without meaning
   ([visual encoding channels](visual-encoding-channels.md)).

## Related

- [Layering and separation](layering-and-separation.md): what to do with the non-data ink that stays
- [Graphical integrity and proportional ink](graphical-integrity-and-proportional-ink.md)
- [Stephen Few](../entities/stephen-few.md), [Claus Wilke](../entities/claus-wilke.md)

## Added evidence: Inbar et al. 2007 and Few's methodological reply (strand: other traditions and critiques)
A third study belongs beside Bateman: Inbar, Tractinsky and Meyer (ECCE 2007) had 87 students rate a standard and a minimalist bar graph of the same data (both from Tufte 1983); the standard graph was clearly preferred, with the authors noting unfamiliarity with the minimalist version. It measures preference, not accuracy or memory. Few's 2011 reply to Bateman lists specific objections (one-sentence message charts, a talented illustrator, poorly designed plain charts, 20 participants). Details and the qualified rule: [critiques of the explainer canon](critiques-of-the-explainer-canon.md) section 3.
