---
title: Explanatory versus decorative illustration (the removal test and the tone rule)
type: concept
tags: [static-visual-formats, illustration, infographics, humour, chartjunk, disagreement, holmes, evans]
sources: [raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md, raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md, raw/static-visual-formats/holmes-2023-policyviz-joyful-infographics.md, raw/static-visual-formats/lupi-data-humanism-secondary.md, raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md]
updated: 2026-12-02
---
# Explanatory versus decorative illustration

Illustrated explainers attract by looking friendly. The same property makes it easy to produce
something adorable that explains nothing. Practitioners in this strand draw the line in similar
places and offer concrete tests.

## Two uses of drawing

[Julia Evans](../entities/julia-evans.md) separates drawings that make the content *clearer* from
drawings that make it more *fun*
([note](../../raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md)).
Both are legitimate. Fun gets attention and lowers the threshold. But only the first kind explains,
and the two are easily confused by the author.

## Tests

**Removal test (Evans).** Delete the drawings. Does the document still carry the same information?
If yes, the drawings were decoration. Her example is an illustrated children's-book guide to
Kubernetes in which nearly all content sits in the text; a shark drawn next to Wireshark is the
minimal case.

**Table test (Urban).** Pull the numbers and facts out of a polished graphic into a plain table. If
the table is nearly empty, the polish was covering for missing content - "ground the fireworks"
([note](../../raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md)). His own
block-grid drawings are deliberately plain: the layout carries the point.

**Key-idea test (Evans).** Ask what single fact a newcomer needs most, and check that the
illustration carries it. Her complaint about the Kubernetes book was not the giraffes but that etcd
was never mentioned.

**Tone-match test (Evans).** Playful illustration on top of a dry, dense text makes the reader feel
misled; "make the design reflect the style of the explanation"
([note](../../raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md)).

## The tone rule (Holmes)

[Nigel Holmes](../entities/nigel-holmes.md), long attacked by [Edward Tufte](../entities/edward-tufte.md)
for "chartjunk", gives a two-step rule
([note](../../raw/static-visual-formats/holmes-2023-policyviz-joyful-infographics.md)):

1. Decide from *subject* and *audience*. A weekly-magazine reader and a journal reader are different
   cases; a graphic about death or illness is a different case from one about cheese.
2. If humour fits, use it. If it does not, aim for "as unlike homework as possible": clear, friendly,
   approachable. The target reaction is "a smile of recognition", not a laugh.

He adds two commitments that cut against pure minimalism: say what the reader should see (labels that
point at the salient part - see [annotation layer](annotation-layer.md)), and do not respond to a
grave subject by replacing the picture with every available data point. He also concedes the failure
mode: at Time he gave himself "too much liberty" and produced overloaded graphics he is now
"ashamed of".

## How this relates to the chartjunk dispute

[Data-ink and chartjunk](data-ink-and-chartjunk.md) records the Tufte position and the
Bateman et al. study in which Holmes-style embellished charts were recalled better. The practitioners
here sharpen the question: the issue is not *whether* there is illustration but whether the
illustration *is* the information. An illustration that encodes the point ([Isotype](../entities/isotype.md)'s rows of
figures, Urban's blocks, Evans's characters saying what they do) passes the removal test and is not
decoration at all. The learning-science counterpart is the
[coherence principle and seductive details](coherence-and-seductive-details.md).

A third position: [Giorgia Lupi](../entities/giorgia-lupi.md)'s hand-drawn, bespoke data drawings
treat visual richness as a way to carry context and nuance, at the price of a legend the reader must
study ([note](../../raw/static-visual-formats/lupi-data-humanism-secondary.md)). Her pieces pass the
removal test - every mark encodes something - but fail a glance test. Whether that trade is right
depends on whether the audience will "spend time".

## Hand-drawn look

Several sources tie crude or hand-made style to function, not taste:

- It signals a tutor at a whiteboard instead of marketing; Urban: "I do it like I'd teach a friend
  if I had a napkin at a restaurant."
- It removes the cost barrier and with it the temptation to polish instead of think; Evans:
  "stick figures are okay!"
  ([note](../../raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md)).
- It allows free mixing of diagram, text, pasted output and arrows on one surface.

For generated output this suggests a restrained, sketch-like register for explanations and warns
against default "infographic" styling. That inference is this wiki's (assumption).

## A cautionary example inside this strand

The Periodic Table of Visualization Methods borrows a form whose meaning (periodicity) the content
does not have; its authors call it a "metaphoric homage" and admit rows were filled to avoid gaps
([note](../../raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md)).
It is memorable and widely shared (assumption), and it partly fails the removal test: the position of
a cell means less than it seems to.

## Checklist for generated illustrations

- Remove it: is any information lost?
- Does it show the key idea, or something adjacent to it?
- Does every visual difference mean something
  ([self-explanatory diagram rules](self-explanatory-diagram-rules.md))?
- Does the tone match the text, the subject and the audience?
- Is there a label telling the reader what to notice?

## Related

- [Limited analogy and visual metaphor](limited-analogy-and-visual-metaphor.md).
- [Personification and staged scenes](personification-and-staged-scenes.md).
