---
title: Tufte CSS
type: entity
tags: [tooling, css, typography, sidenotes, single-file]
sources: [raw/aesthetics/tufte-css-source.md, raw/tooling/tufte-css.md]
updated: 2026-12-02
---
# Tufte CSS

Dave Liepmann's stylesheet, now an [Edward Tufte](edward-tufte.md) project, applying print ideas to web articles: sidenotes and margin notes instead of footnotes, full-width figures, epigraphs, ET Book typography, tight text/graphic integration.

How to use: copy `tufte.css` and the `et-book` fonts, link the stylesheet, structure content as `<article>` > `<section>` with h1/h2/h3 only. The docs argue that needing level-4 headings means "consider redesigning your document".

Why it matters: one stylesheet gives generated pages an editorial default that supports [text-figure integration](../concepts/text-figure-integration.md) and [annotation layers](../concepts/annotation-layer.md) without JS. Fonts are separate files, so strictly single-file use needs base64 embedding or a system-font fallback (assumption). The authors warn: "The web is not print"; treat it as a starting point.

## Design tokens (aesthetics strand, stylesheet read)
Root 15px; text column 55% of body; sidenote `width:50%; margin-right:-60%`; type scale h1 3.2rem, h2 2.2 italic, h3 1.7 italic, body 1.4rem/2rem; colours `#fffff8`/`#111`, dark `#151515`/`#ddd`; breakpoint 760px collapses notes behind a toggle. Details and use in [page layout](../concepts/page-layout-and-figure-width-ladder.md), [typography](../concepts/typography-for-long-form-reading.md), [colour](../concepts/colour-for-explanation.md). Source: [raw note](../../raw/aesthetics/tufte-css-source.md).
