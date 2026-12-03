---
title: Okabe-Ito colour-universal palette
type: entity
tags: [colour, accessibility, palette]
sources: [raw/aesthetics/okabe-ito-palette.md, raw/aesthetics/wilke-color-in-dataviz.md]
updated: 2026-12-02
---
# Okabe-Ito palette

Eight colours devised by Masataka Okabe (Jikei Medical School) and Kei Ito (University of Tokyo), both themselves protanopes, for readers with colour-vision deficiency. Their web page is dated 2002 and was revised in 2008 (Wilke cites it as Okabe and Ito 2008), and used as default qualitative scale in Claus Wilke's book ([entity](claus-wilke.md)).

| Name | Hex |
|---|---|
| black | #000000 |
| orange | #E69F00 |
| sky blue | #56B4E9 |
| bluish green | #009E73 |
| yellow | #F0E442 |
| blue | #0072B2 |
| vermillion | #D55E00 |
| reddish purple | #CC79A7 |

Hex values from the Siegal lab reference page ([raw](../../raw/aesthetics/okabe-ito-palette.md)); the original page (https://jfly.uni-koeln.de/color/) returned HTTP 500 on the first pass and loaded on the second; the authors themselves advise that thin lines and small text in sky blue or yellow are hard to read and that a darker blue and orange should be used instead. Usage in [colour for explanation](../concepts/colour-for-explanation.md). Caveat: yellow `#F0E442` on white is 1.32:1 on white (computed), far below text contrast; use it only for filled marks with a dark outline, or on dark ground (13.8:1 on `#151515`, computed).
