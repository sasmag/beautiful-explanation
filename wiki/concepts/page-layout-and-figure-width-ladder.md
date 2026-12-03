---
title: Page layout - text column, margin column and the figure-width ladder
type: concept
tags: [layout, grid, figures, sidenotes, responsive, aesthetics]
sources: [raw/aesthetics/distill-template-css.md, raw/aesthetics/tufte-css-source.md, raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/red-blob-games-css.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/red-blob-and-distill-hexagons.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md]
updated: 2026-12-03
---
# Page layout: text column, margin column, figure-width ladder

**Idea.** Fix one reading column, then let each figure take the *smallest width its content needs*, from column-width up to full-bleed. Three sites show three variants:

1. **[Distill](../entities/distill-pub.md)**: a CSS grid with named lines (`screen`, `page`, `middle`, `text`, `gutter`, `kicker`). Article children default to the 8-column `text` span; figures opt into `page` (wider) or screen (full bleed). Columns 45-60px with 16-32px gaps depending on viewport (768 / 1000 / 1180 px breakpoints) ([raw](../../raw/aesthetics/distill-template-css.md)). Captions 12-13px, 60% black.
2. **[Tufte CSS](../entities/tufte-css.md)**: text at 55% of the body; the right 40% is a margin where sidenotes (`margin-right:-60%`, width 50%) and captions hang at the height of what they annotate; `.fullwidth` figures break the column to 90-100%. Below 760px notes collapse behind a toggle ([raw](../../raw/aesthetics/tufte-css-source.md)).
3. **Ciechanowski**: a single 44rem column; each interactive figure keeps a per-figure `max-width` (300-600 px) and sits centred in the column, with sliders directly below ([raw](../../raw/aesthetics/ciechanowski-site-css.md)). Measured in a browser: the column is 704 px; 83 of 93 Watch figures are 450 px (0.64x the column); GPS adds 704 px side-by-side views and two full-bleed black bands ([Watch](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md), [GPS](../../raw/exemplar-teardowns/ciechanowski-gps.md)). Narrower than text is a legitimate rung: a small figure does not need to be stretched.
[Red Blob Games](../entities/red-blob-games.md) centres figures and spaces every block by exactly one line-height (`margin: var(--line-height) 0`), giving vertical rhythm ([raw](../../raw/aesthetics/red-blob-games-css.md)).

**Measured ladder (browser teardowns, 2026-12-03).** Figure width relative to the text column runs from 0.3x to 2.3x across 16 admired pages, in four strategies: everything at column width (samwho, Red Blob A*, Distill 2019 GP, Setosa); narrower than the column, centred or floated beside the text (Ciechanowski 0.64x, Red Blob hexagons 0.3-0.8x, Alammar 0.44-1.0x); wide break-outs at 1.4-1.6x (Distill 2017 momentum, Pudding Pockets, Reuters, Seeing Theory's side panel); full-bleed bands for the hero or main experiment (GP hero, GPS, Polygons playables, Pudding Wiki death's sticky chart). Newsrooms name tiers: Reuters 660 / 930 / 1,200 px. Distill's two template generations differ: 2017 figures at about 1.5x, 2019 at 1.0x ([exemplar teardowns](../syntheses/exemplar-teardowns.md)).

## Rules to apply
- Define 3-4 width classes (column, wide, full-bleed, margin) and assign by content, not by taste: a 2-series chart = column; a 12-panel [small multiple](small-multiples.md) = wide/full; a note or tiny sparkline = margin.
- Keep caption adjacent to the figure (above or beside; Tufte CSS puts it in the margin). Seven of 16 measured admired pages have no HTML captions at all and put the instruction in the sentence above the figure; captions are optional, the introducing sentence is not. Link caption to the paragraph by shared colour or numbering ([text-figure integration](text-figure-integration.md), [signaling and contiguity](signaling-and-contiguity.md)).
- Vertical rhythm: one spacing unit (e.g. 1 line-height) between blocks; double it between sections.
- Mobile: margin content moves inline or behind a toggle. Measured practice qualifies "reflow, not shrink": the usable interactive pages (Ciechanowski, samwho, Red Blob A*, GP) shrink vector figures to the column and keep the text size, and only Reuters reflows into separate narrow artboards. What fails is shrinking raster art with baked-in labels (Alammar: 20 px labels at about 8 px) and keeping desktop widths (Distill momentum overflows and crops its slider). Rule: shrink vector figures while their rendered text stays at or above about 12 px (assumption); otherwise reflow to a narrow layout ([exemplar teardowns](../syntheses/exemplar-teardowns.md), [responsive-figure note in the strand synthesis](../syntheses/strand-aesthetics.md)).
- One image treatment only: Ciechanowski frames raster images with a 15px white border, 10px radius and 3px `#eaeaea` ring; Distill external figures use a 1px border + soft shadow. Pick one and apply to all.

## Generating it from text
Emit semantic blocks with a `width` attribute (`column|wide|full|margin`) chosen from the figure's data density, then let a fixed stylesheet do the grid. This keeps layout out of the content ([content-style separation](content-style-separation.md)).

## Open
Tested evidence that margin notes beat footnotes for comprehension was not found in this strand (assumption: the benefit is reduced search cost, per [Tufte](../entities/edward-tufte.md)).
