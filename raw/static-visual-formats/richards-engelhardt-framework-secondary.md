---
title: "Richards-Engelhardt framework ('DNA of Visualization') via Marshall, Jay & Freitas: Understanding scholarly NLP system diagrams through application of the Richards-Engelhardt framework"
author: Guy Clarke Marshall, Caroline Jay, André Freitas (applying Yuri Engelhardt & Clive Richards, 2018)
year: 2020
url: https://ar5iv.labs.arxiv.org/html/2008.11785
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
The primary source - Engelhardt & Richards, "A Framework for Analyzing and Designing Diagrams and
Graphics" (2018; https://link.springer.com/10.1007/978-3-319-91376-6_20) - was NOT read. This note
rests on an application paper (sections 1, 3 and 4 read) and on the home page of https://visdna.com/
(read; it only announces a forthcoming book, "Elements of Diagramming"). The framework proposes
universal building blocks for all diagrams and information graphics.

## Key points
- Size of the framework as reported: three representational modes, five types of visual encoding and
  fifteen visual encoding principles. visdna.com's tagline: "Universal building blocks of all
  'visualization species'".
- Modes mentioned in the application paper: mode of correspondence (literal vs non-literal), mode of
  depiction (realistic/precise vs schematic), mode of visual encoding (picturing vs mapping).
- Encoding types the paper discusses by name: scaling, ordering, grouping, linking (the fifth type is
  "depicting": the paper refers to "visual encoding: depicting" and to "picturing" as its key principle
  there - checked 2026-12-03 in the ar5iv text).
- Caution on one finding: the "symbol in the caption does not match the diagram" case is a single
  diagram (a "++" symbol used unconventionally), not a recurring pattern; the paper also asks whether a
  caption counts as part of the diagram.
- Principles are of the form "type by means", e.g. grouping by colour, by alignment, by proximity, by
  boundary, by nesting; emphasis by colour; ordering by gradient; scaling by proportion.
- Findings when applied to four example system diagrams from scholarly NLP proceedings (ACL 2019 for
  the vector forms; the authors separately sampled over 150 diagrams from top NLP proceedings as
  background and found none used UML or block-diagram standards; re-checked 2026-12-03):
  - the same grouping is often encoded several times at once (nesting, colour, proximity, alignment,
    boundary, label and caption);
  - visual techniques are used without meaning what they normally mean (a colour gradient that is not
    an ordering; sizes that are not proportional);
  - nine different graphical forms for "a vector" were found across papers;
  - applying the vocabulary exposed internal inconsistencies and outright errors in diagrams.
- Gaps the authors report: no terms for author-assumed knowledge and conventions (acronyms, maths
  notation), for internal consistency, for the choice of language mode (symbols, code, natural
  language), for a diagram that shows one example rather than the system, or for graphic economy.
- They suggest authors and reviewers check diagrams against the visual encoding principles.

## Short quotes (optional, each < 40 words)
- "In general, we found the visual encoding principles unambiguous and straightforward to identify."

## Why it matters for this wiki
Suggests a compositional view of diagrams: a diagram is a set of relations (group, order, link,
scale) each realised by a visual means. A generator can then check that each visual means is used for
exactly one relation - the failure the paper documents most often. The primary source should be read.
