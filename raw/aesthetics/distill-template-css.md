---
title: Distill template - base and layout stylesheets
author: Distill Template Authors
year: 2018
url: https://github.com/distillpub/template (files: src/styles/styles-base.css, styles-layout.css)
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Read two stylesheets from the Distill article template (`styles-base.css` fully; `styles-layout.css` the grid parts; `styles-article.css` path returned 404, so article body font sizes were not read). Also skimmed the Hohman et al. 2020 Distill article "Communicating with Interactive Articles" header only.

## Key points
- Base: `html` font-size 14px, 16px from 768px up; `line-height:1.6em`; font stack is the system stack (-apple-system, Segoe UI, Roboto, ... Helvetica Neue, Arial) with "Libre Franklin" commented out.
- Links `#004276`. Captions: 12px (13px from 1024px), line-height 1.5em, colour `rgba(0,0,0,0.6)`; `<strong>` in caption goes to full black, weight 600. Kicker/marker 15px weight 600 at 50% black.
- Figure margins: 1.5em top, 2.5em bottom. `figure.external img` gets 1px border, soft shadow, 18px padding.
- Layout is a CSS grid with named lines: `screen`, `page`, `text`, `middle`, `gutter`, `kicker`. Article children default to the `text` span (8 columns); `.l-page` spans `page` (seen in the file). Further classes `l-middle`, `l-screen`, `l-gutter` match the named lines but their rules were not seen in the output (unverified).
- Column widths: 8px gutters on mobile; 45px columns + 16px gap from 768px; 50px from 1000px; 60px + 32px gap from 1180px (so text span is about 8 columns).
- Hierarchy of figure widths: text < middle < page < screen, chosen by how much horizontal room the figure's content needs.

## Short quotes (optional, each < 40 words)
none

## Why it matters for this wiki
The named-line grid is the most reusable way to express "figure widths as a ladder" and "margin column for annotations"; a generator can emit one width class per figure. Existing entity page: [distill-pub](../../wiki/entities/distill-pub.md).
