---
title: "Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods (1984); with the replication Crowdsourcing Graphical Perception (2010)"
author: William S. Cleveland, Robert McGill (1984); Jeffrey Heer, Michael Bostock (2010)
year: 1984; 2010
url: https://homes.cs.washington.edu/~jheer/files/2010-MTurk-CHI.pdf
type: paper
accessed: 2026-12-02
fetched: search-snippets-only
---
Access note: neither paper could be opened (vis.stanford.edu, cs.washington.edu and course mirrors are
outside this session's allowed network). Everything below comes from search-result summaries of the papers
and of course pages and later papers that describe them (Cornell INFO 3312 pages, UW CSE442 slides, arXiv
2212.10533 "The Risks of Ranking", arXiv 1908.08893). The 1984 paper appeared in the Journal of the
American Statistical Association; the 2010 paper at ACM CHI (DOI 10.1145/1753326.1753357).

Re-check 2026-12-03: Heer and Bostock CHI 2010 pp. 203-212 and the DOI re-confirmed from search results; the PDF itself still could not be fetched (host unreachable), so the ranking and experiment details remain secondary.

## Summary
Cleveland and McGill proposed that reading a graph consists of "elementary perceptual tasks" and ordered
those tasks by how accurately people perform them, backed by experiments in which subjects judged what
percentage one marked value was of another. Heer and Bostock repeated the core experiments with
crowdsourced participants and added experiments on rectangular areas, chart size and gridline spacing.

## Key points
- Ten elementary perceptual tasks are illustrated in the paper's Figure 1 (per search summary).
- **Ordering, most to least accurate** (as reported in summaries): position along a common scale; position
  on non-aligned scales; length, direction, angle; area; volume, curvature; shading, colour saturation.
  A later Cleveland-McGill statement quoted in a summary: two kinds of position judgment most accurate,
  length second, angle and slope third, area last.
- Experiments: (1) position vs length using bar-chart variants; (2) position vs angle, bar chart against
  pie chart. Results were reported as log absolute error (per lecture summaries). No specific error
  figures could be verified.
- Design consequences drawn in the 1984 paper (per summary): replace pie charts and similar forms with dot
  charts, grouped dot charts and framed-rectangle charts.
- **Replication**: Heer and Bostock found the ranking largely held with Mechanical Turk participants and
  extended it to area judgments relevant to bubble charts, treemaps and cartograms, and to chart size and
  gridline spacing. Specific findings of those extensions could not be verified.
- **Critiques and limits found in the same searches**:
  - The task is one specific judgment (ratio of two marked values). Hollands and Spence are reported to
    have found the ranking does not explain performance on discrimination-type tasks (unverified).
  - "The Risks of Ranking" (arXiv 2212.10533) reanalyses such data and argues the average ranking hides
    individual differences; Davis et al. are reported as finding the ranking is the most common one, not
    universal.
  - A course summary notes differences in average accuracy between adjacent ranks were often small.

## Short quotes (optional, each < 40 words)
None; no primary text was read.

## Why it matters for this wiki
The ranking is the empirical backbone of nearly every "which chart" rule in this strand: put the comparison
the reader must make on a common aligned scale. The critiques matter as much: the ranking is about precise
ratio reading, which is not always the reader's task in an explanation.
