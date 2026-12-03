---
title: "Narrative Visualization: Telling Stories with Data"
author: Edward Segel, Jeffrey Heer
year: 2010
url: https://homes.cs.washington.edu/~jheer/files/narrative.pdf
type: paper
accessed: 2026-12-03
fetched: partial
---
Access note: first note (2026-12-02) came from search snippets. On 2026-12-03 the 6-page PDF was downloaded
from homes.cs.washington.edu (the earlier URL on vis.stanford.edu does not resolve from here) and its text
extracted. Read directly: abstract, introduction, section 4 (design space: 4.1-4.4, genres, tactics, the
author-driven / reader-driven table, the three structures) and the discussion. Not read: the case studies
(section 3), the per-example table (Fig. 7) and the reference list. Venue: IEEE InfoVis 2010 / IEEE TVCG
(as reported by search results and by Sarma and Kay; the PDF text itself carries no venue line) (unverified).

## Summary
The founding academic paper for "narrative visualization". The authors review the design space of data
stories: seven genres, three groups of narrative tactics, and a spectrum between author-driven and
reader-driven stories with three recurring hybrid structures. The corpus is 58 examples "from online
journalism, graphic design, comics, business, art, and visualization research"; they say it is not
exhaustive (no games or e-learning tools).

## Key points
- Seven genres (as named in the paper): magazine style, annotated chart, partitioned poster, flow chart,
  comic strip, slide show, film/video/animation. Genres vary by number of frames and ordering of elements;
  they are "not mutually exclusive" and combine like building blocks (e.g. Gapminder and the budget forecast
  are annotated graphs inside a slide show). Messaging and interactivity can be layered on any genre.
- Visual narrative tactics (three groups, names as in the paper): visual structuring (establishing shot,
  checklist, consistent visual platform, progress/timeline slider), highlighting (colour, motion, framing,
  size, audio), transition guidance.
- Narrative structure tactics (three groups): ordering (linear, user-directed path, random access),
  interactivity (navigation buttons, hover highlighting, hover details-on-demand, filtering, searching,
  drill-down, zooming, time sliders), messaging (headlines, annotations, introductions, summaries,
  repetition of key points).
- Author-driven pole: linear ordering of scenes, heavy messaging, no interactivity (film, non-interactive
  slide shows). Reader-driven pole: no prescribed ordering, no messaging, high interactivity (Tableau,
  Spotfire). All interactive examples in the dataset mix the two.
- Three common hybrid structures: martini glass (author-driven first via questions, observations or
  an article; then a reader-driven stage; "the most common across the interactive visualizations we
  examined"); interactive slideshow (interaction mid-narrative within each slide; individual slides often
  work as small martini glasses); drill-down story (a general theme, the reader picks instances; author
  still decides which interactions and stories exist).
- Observations in the discussion: interactive graphs often lack sufficient messaging; narrative messaging is
  used most in slide shows and videos; the "magazine style" genre is common for static visualisations but
  less richly used with interactive ones. They also write that data stories "appear to be most effective when
  they have constrained interaction at various checkpoints within a narrative" (hedged generalisation, not a
  tested result).
- Sarma and Kay's reading (see sarma-kay-2018-tell-dont-just-show.md): martini glass primarily author-driven,
  drill-down primarily reader-driven.
- A later Microsoft Research report (MSR-TR-2016-14, seen in search result only) says its own corpus used a
  narrower scope that excluded the extreme reader-driven cases.

## Why it matters for this wiki
It supplies the vocabulary this strand uses everywhere else (author-driven vs reader-driven, messaging,
martini glass). The three tactic groups also work as a completeness check for a generated explanation: does
the page tell the reader where they are, where to look, what just changed, in what order to go, and what
each view means.
