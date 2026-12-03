---
title: Page layout - text column, margin column and the figure-width ladder
type: concept
tags: [layout, grid, figures, sidenotes, responsive, aesthetics]
sources: [raw/aesthetics/distill-template-css.md, raw/aesthetics/tufte-css-source.md, raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/red-blob-games-css.md]
updated: 2026-12-02
---
# Page layout: text column, margin column, figure-width ladder

**Idea.** Fix one reading column, then let each figure take the *smallest width its content needs*, from column-width up to full-bleed. Three sites show three variants:

1. **[Distill](../entities/distill-pub.md)**: a CSS grid with named lines (`screen`, `page`, `middle`, `text`, `gutter`, `kicker`). Article children default to the 8-column `text` span; figures opt into `page` (wider) or screen (full bleed). Columns 45-60px with 16-32px gaps depending on viewport (768 / 1000 / 1180 px breakpoints) ([raw](../../raw/aesthetics/distill-template-css.md)). Captions 12-13px, 60% black.
2. **[Tufte CSS](../entities/tufte-css.md)**: text at 55% of the body; the right 40% is a margin where sidenotes (`margin-right:-60%`, width 50%) and captions hang at the height of what they annotate; `.fullwidth` figures break the column to 90-100%. Below 760px notes collapse behind a toggle ([raw](../../raw/aesthetics/tufte-css-source.md)).
3. **Ciechanowski**: a single 44rem column; each interactive figure keeps a per-figure `max-width` (300-600 px) and sits centred in the column, with sliders directly below ([raw](../../raw/aesthetics/ciechanowski-site-css.md)). Narrower than text is a legitimate rung: a small figure does not need to be stretched.
[Red Blob Games](../entities/red-blob-games.md) centres figures and spaces every block by exactly one line-height (`margin: var(--line-height) 0`), giving vertical rhythm ([raw](../../raw/aesthetics/red-blob-games-css.md)).

## Rules to apply
- Define 3-4 width classes (column, wide, full-bleed, margin) and assign by content, not by taste: a 2-series chart = column; a 12-panel [small multiple](small-multiples.md) = wide/full; a note or tiny sparkline = margin.
- Keep caption adjacent to the figure (above or beside; Tufte CSS puts it in the margin). Link caption to the paragraph by shared colour or numbering ([text-figure integration](text-figure-integration.md), [signaling and contiguity](signaling-and-contiguity.md)).
- Vertical rhythm: one spacing unit (e.g. 1 line-height) between blocks; double it between sections.
- Mobile: margin content moves inline or behind a toggle; wide figures reflow, not shrink ([responsive-figure note in the strand synthesis](../syntheses/strand-aesthetics.md)).
- One image treatment only: Ciechanowski frames raster images with a 15px white border, 10px radius and 3px `#eaeaea` ring; Distill external figures use a 1px border + soft shadow. Pick one and apply to all.

## Generating it from text
Emit semantic blocks with a `width` attribute (`column|wide|full|margin`) chosen from the figure's data density, then let a fixed stylesheet do the grid. This keeps layout out of the content ([content-style separation](content-style-separation.md)).

## Open
Tested evidence that margin notes beat footnotes for comprehension was not found in this strand (assumption: the benefit is reduced search cost, per [Tufte](../entities/edward-tufte.md)).
