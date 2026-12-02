---
title: Tufte CSS (project page)
author: Dave Liepmann; now maintained as an Edward Tufte project
year: undated page (project started mid-2010s; year unverified)
url: https://github.com/edwardtufte/tufte-css
type: docs
accessed: 2026-12-02
fetched: partial
---
Access note: read the text of `index.html` (gh-pages branch) from raw.githubusercontent.com, from the top
through the Figures and Code sections (about 12,000 of 20,000 characters). The rendered page
(edwardtufte.github.io/tufte-css) was not reachable, so the layout itself was not seen.

## Summary
A stylesheet and a demonstration page that turn the page design of Tufte's books and handouts into HTML/CSS
conventions: a main text column with a wide margin that holds sidenotes, margin notes and small figures;
figures kept with the text that discusses them; restrained typography and colour.

## Key points
- Self-description: Tufte's style is known for "its simplicity, extensive use of sidenotes, tight
  integration of graphics with text, and carefully chosen typography".
- Explicit caveat: "The web is not print"; the project is "a starting point, not a design goal".
- **Structure**: `article` > `section`; h1 title, a subtitle paragraph, h2 and h3 only. A need for h4 is
  treated as a signal to redesign the document. The page quotes a Tufte forum post noting that the Feynman
  lectures cover all of physics with two heading levels and with sentences cumulating into paragraphs
  instead of bullet points.
- **Colour**: off-white background (#fffff8) and off-black text (#111111) to "dial down the harsh
  contrast"; greyscale for text, "reserving color for specific, careful use in figures and images".
- **Links** are underlined and keep the body colour so sentences stay readable.
- **Sidenotes and margin notes**: numbered sidenotes replace footnotes; unnumbered margin notes distract
  less but make it harder to match note and referent. On small viewports margin content is hidden behind a
  toggle next to the reference.
- **Figures**: default figure sits in the main column with its caption as a margin note; **margin figures**
  for ancillary graphics; **full-width figures** for wide ones (the demo uses Minard's Napoleon march).
  On the web, tight integration means reading graphic and text "without extra clicks, tab-switching, or
  scrolling".
- **Epigraphs** and **newthought** (small-caps opening words in place of a heading) as section openers;
  the page says to choose headings or newthought, not both.

## Short quotes (optional, each < 40 words)
- "The goal is to present related but not necessary information such as asides or citations as close as
  possible to the text that references them."
- "Data, graphs, and figures are kept with the text that discusses them."

## Why it matters for this wiki
It is a working, copyable page architecture for explanations in static or interactive HTML: main line in
one column, secondary material adjacent in the margin, three figure sizes. It is the layout counterpart of
"details on demand" without interaction.
