---
title: Tufte CSS - tufte.css stylesheet (design tokens, sidenotes, fullwidth figures)
author: Dave Liepmann and contributors
year: n.d.
url: https://github.com/edwardtufte/tufte-css (file fetched: https://raw.githubusercontent.com/edwardtufte/tufte-css/gh-pages/tufte.css)
type: docs
accessed: 2026-12-02
fetched: full
---
## Summary
Read the stylesheet itself. First pass used a summarising fetch tool; second pass (fact-check, 2026-12-02) downloaded the raw CSS and checked every number below against it. It encodes Edward Tufte's book layout as CSS: a narrow text column with a wide right margin used for sidenotes, margin notes and figure captions.

## Key points
- Root font size 15px; body `87.5%` wide, left padding `12.5%`, max-width 1400px.
- Text column: `55%` of the body width for p, tables and footers; lists 50% (plus 5% start padding, so they align with the 55% paragraph edge).
- Body font stack: et-book, Palatino, Palatino Linotype, Book Antiqua, Georgia, serif. Sans (`.sans`): Gill Sans / Calibri. Code: Consolas, Liberation Mono, Menlo.
- Scale (rem on 15px root): h1 3.2, h2 2.2 italic, h3 1.7 italic, subtitle 1.8 italic, body 1.4 with line-height 2rem (about 1.43), sidenotes 1.1 with line-height 1.3.
- Colours: light bg `#fffff8`, text `#111`; dark mode via `prefers-color-scheme`: bg `#151515`, text `#ddd`; rules `#ccc`. Links inherit text colour, subtle underline (offset .1em, thickness .05em).
- Sidenote mechanics: note floated right with `width:50%; margin-right:-60%` so it hangs into the margin; CSS counters number them; a hidden checkbox + label toggles them inline on narrow screens.
- Figures: `max-width:55%` default (inside text column); `figure.fullwidth` / `.fullwidth` to 90-100% width; captions float right at 40% max width, 1.1rem, line-height 1.6.
- Breakpoint `max-width:760px`: column becomes ~84% wide, sidenotes and margin notes hidden until their toggle is checked, then shown inline.
- `span.newthought` = small caps lead-in for a new section.

## Short quotes (optional, each < 40 words)
none

## Why it matters for this wiki
A complete, copyable token set for the "text + margin" layout and the cleanest worked example of figure-text integration by position (caption and note beside the thing they explain). See also existing page [tufte-css](../../wiki/entities/tufte-css.md).
