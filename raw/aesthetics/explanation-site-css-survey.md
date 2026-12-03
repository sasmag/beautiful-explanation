---
title: CSS survey of admired explanation sites (Setosa, MLU-Explain, Seeing Theory, Jay Alammar, Nicky Case, The Pudding)
author: various site authors
year: 2026 (as served on access date)
url: https://setosa.io/ev/ordinary-least-squares-regression/ ; https://mlu-explain.github.io/linear-regression/ ; https://seeing-theory.brown.edu/ ; https://jalammar.github.io/illustrated-transformer/ ; https://ncase.me/trust/ ; https://pudding.cool/
type: example
accessed: 2026-12-02
fetched: partial
---
## Summary
Fetched each page's HTML and linked CSS and tallied font-family, hex colours, sizes, widths (regex counts, no rendering, no screenshots). Counts show what the CSS declares, not what is most visible; JS-drawn figure colours are not captured.

## Key points
(Second pass 2026-12-02: Setosa Lato/#222/#e74c3c, Seeing Theory Assistant and tints, Nicky Case FuturaHandwritten and colours, The Pudding Atlas Grotesk + Tiempos and accents, MLU Amazon Ember were re-checked against served CSS/JS and match. Jay Alammar page CSS not re-checked.)
- **Setosa (explained visually):** Lato (Google Fonts, weights 100-400), text #222, accents #e74c3c red, #3498db blue, #1abc9c teal, #34495e, flat-UI palette; line-height about 1.47.
- **MLU-Explain (Amazon):** custom Amazon Ember fonts self-hosted, KaTeX for maths; palette: #003181 blue, #ff9900 orange (both found in the page JS bundle) and bg #f1f3f3 (CSS) re-verified; #2074d5, #232f3e, #df2a5d, #7c5aed were not found again in the files checked on the second pass (unverified); max-width 600px / 1000px; small type (0.6-0.85rem).
- **Seeing Theory (Brown):** Assistant (Google Fonts 300-700); colour-per-chapter pastel tints (#d6effa, #e9f5ed, #fef9d4, #fff2e8, #ffe9e7, #fff1f9) with accents #00d0a1, #ff9b3c, #6e5494, text #4a4a4a.
- **Jay Alammar:** Bootstrap 3 defaults (Helvetica Neue, #337ab7 links, #333 text), KaTeX; the visual identity lives in the hand-made diagrams (colour-coded matrices), not the page CSS (assumption: diagrams not inspected here).
- **Nicky Case (Evolution of Trust):** one handwritten display font (FuturaHandwritten), flat character colours #dd4040 red, #4089dd blue, #efc701 yellow, #52537f, #f6b24c; large sizes 18-50px.
- **The Pudding:** Atlas Grotesk (sans) + Tiempos Text (serif), mono for annotations; bright accents #3ae660, #a239ca, #4717f6, #ff533d, #e5e338; layout widths as CSS variables (--width-column-wide); line-height 1.15-1.2 for UI text.
- Pattern: every site pairs ONE distinct typeface decision (Lato, Ember, handwriting, Atlas+Tiempos) with a small flat palette of 3-5 hues; none uses the purple-gradient-on-white default (assumption, inferred from palettes).

## Short quotes (optional, each < 40 words)
none

## Why it matters for this wiki
Concrete comparison table material for [explanation-site-design-teardowns](../../wiki/syntheses/explanation-site-design-teardowns.md). Ciechanowski is analysed in its own note ([ciechanowski-site-css](ciechanowski-site-css.md)); the domain is ciechanow.ski (ciechanowski.me was the wrong domain).
