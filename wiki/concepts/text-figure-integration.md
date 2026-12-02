---
title: Text-figure integration (sidenotes, margin figures, word-sized graphics)
type: concept
tags: [information-design, tufte, layout, sidenotes, sparklines, html, static]
sources: [raw/information-design/tufte-css.md, raw/information-design/tufte-principles-secondary.md, raw/information-design/wilke-2019-fundamentals-of-data-visualization.md]
updated: 2026-12-02
---
# Text-figure integration

[Tufte](../entities/edward-tufte.md)'s books are designed so that words, numbers and pictures about the
same thing sit together: figures in or beside the paragraph that discusses them, notes in the margin at
the height of their reference, tiny graphics inside sentences and table cells. Tufte CSS turns this page
design into reusable HTML conventions ([note](../../raw/information-design/tufte-css.md)); the
description of Tufte's own principles here comes through that project and a secondary distillation
([note](../../raw/information-design/tufte-principles-secondary.md)).

## The page architecture

- **One main column plus a wide margin.** The main column carries the argument; the margin carries
  everything "related but not necessary": citations, asides, definitions, small figures.
- **Sidenotes instead of footnotes.** A numbered note sits in the margin next to its reference, so the eye
  does not travel to the bottom of the page. Unnumbered **margin notes** distract less but are harder to
  match to their referent.
- **Three figure sizes**: in-column figure with its caption as a margin note; **margin figure** for
  ancillary graphics; **full-width figure** for wide ones (the demo uses Minard's map of Napoleon's
  Russian campaign).
- **Shallow hierarchy.** Title, section, sub-section, nothing deeper; the page quotes Tufte's remark that
  the Feynman lectures organise all of physics with two heading levels and with sentences that cumulate
  into paragraphs instead of bullet "grunts".
- **Quiet type and colour.** Off-white background, off-black text, greyscale text throughout, colour
  kept for figures; links underlined in the text colour so they do not interrupt reading.
- **Small screens**: margin content collapses behind a toggle at the reference.

The project warns against copying print: "The web is not print"; the stylesheet is "a starting point,
not a design goal". On the web, integration is restated as being able to read a graphic and its text
"without extra clicks, tab-switching, or scrolling".

## Word-data integration and sparklines

The secondary distillation lists as Tufte's tenth rule that charts should sit inside sentences and tables
with numbers next to their graphic, and names sparklines (word-sized line charts) as the device: a table
row can hold a label, a number and a tiny trend line and be a complete graphic with no frame. Tufte's own
sparkline essay could not be opened from this session, so his specific design rules for sparklines are
not recorded here.

## Why it works

- It is the **spatial contiguity** principle from multimedia learning applied to a whole page: related
  words and pictures placed together are understood better than when separated
  ([signaling and contiguity](signaling-and-contiguity.md)).
- It is **Gestalt proximity**: nearness says "these belong together"
  ([preattentive pop-out and Gestalt grouping](preattentive-pop-out-and-gestalt-grouping.md)).
- It is non-interactive [details on demand](details-on-demand.md): the detail is always visible but out
  of the main reading path, so nothing depends on the reader hovering or clicking.
- Wilke makes the same move inside a figure: a legend makes the reader carry information from one place
  to another; a direct label does not
  ([note](../../raw/information-design/wilke-2019-fundamentals-of-data-visualization.md)).

## Limits

- The margin needs width; on phones the layout degrades to toggles, i.e. back to interaction.
- A wide margin with dense notes can compete with the main line. Tufte CSS itself notes the trade-off
  between numbered and unnumbered notes.
- No effectiveness evidence is given in these sources; the support is by analogy to the contiguity
  principle (assumption).

## Generating it from text

1. Split the source into main line and side material (same split as on
   [details on demand](details-on-demand.md)).
2. Place each side item as a sidenote anchored at the sentence it serves.
3. For every figure decide: is it the subject of the paragraph (in-column), an aside (margin), or an
   overview (full width)?
4. Replace "see Figure 3" with adjacency: the figure follows the sentence that needs it.
5. Where a sentence states a trend of one quantity, consider an inline word-sized chart next to the
   number instead of a separate figure (assumption).

Fits: interactive HTML and static pages directly. For slides the analogue is one idea per slide with the
label on the object, not in a legend or a bullet list beside it (assumption).

## Related

- [Layering and separation](layering-and-separation.md), [Annotation layer](annotation-layer.md)
- [Interactive article anatomy](interactive-article-anatomy.md)
