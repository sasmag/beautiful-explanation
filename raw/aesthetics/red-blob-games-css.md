---
title: Red Blob Games - stylesheet and page design (A* introduction)
author: Amit Patel
year: 2007-2026 (stylesheet copyright range as served on 2026-12-02)
url: https://www.redblobgames.com/pathfinding/a-star/introduction.html
type: example
accessed: 2026-12-02
fetched: partial
---
## Summary
Extracted the inline CSS variables and a regex-based summary of the site stylesheet (rendered page and figures not viewed; interactive diagram styling beyond CSS not inspected). The stylesheet header invites copying with credit.

## Key points
- Serif body, sans headings/captions: `main{font-family:var(--serif)}`; headings, figcaption use sans with `text-wrap:balance`. Serif stack "Iowan Old Style, Cambria, Georgia"; sans stack "Avenir Next, Candara, Ubuntu, Fira Sans, system-ui"; mono "Roboto Mono, Cascadia, Consolas".
- Fluid measure: `--body-max:41.25rem`, `--body-linelen:66` (target characters per line), `--font-size = body-width / 33` (i.e. width/(linelen/2)); `--line-height = 1.5 * font-size`; minimum side margin 2.25rem. Font size is derived from the measure so 66 characters always fit.
- Single `--hue` variable (site pages set e.g. hue 0) drives accent colour: one hue per topic page, `theme-color` hsl(0,50%,45%) on one page.
- Vertical rhythm: `p, figure, ul, ol {margin: var(--line-height) 0}` - one line of space between blocks. Figures centred, `max-width:100%` on img/svg/canvas.
- Most frequent hex colours: #fff, #000, #ddd, #406abf (blue), #bf4040 (red), #478547 (green), #e8e8e3 - muted blue/red/green used as a semantic trio (assumption: roles inferred from the palette, not read from the CSS rules).
- Print stylesheet: `--font-size: 14pt`, 0.5in page margin, orphans/widows 5 (confirmed second pass; the CSS also confirmed `--hue: 0` on this page, `text-wrap:balance`, 2.25rem margin and the colour hexes).

## Short quotes (optional, each < 40 words)
none

## Why it matters for this wiki
Shows a design system expressed as a handful of CSS variables (measure, hue, line-height) - exactly the form an LLM can emit per topic. Entity page: [red-blob-games](../../wiki/entities/red-blob-games.md).
