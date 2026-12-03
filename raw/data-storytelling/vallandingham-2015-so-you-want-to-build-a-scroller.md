---
title: So You Want to Build A Scroller
author: Jim Vallandingham
year: 2015
url: https://vallandingham.me/scroller.html
type: article
accessed: 2026-12-03
fetched: partial
---
Verification 2026-12-03: the live page at the URL above was reached; it is dated April 6th, 2015, calls Bostock's
essay "a wonderful set of best practices", names Aisch's World Cup piece and Pearce's "American Truck Addiction"
and "Measles Outbreak", ties the tutorial to his OpenVis Conf talk in April, and has a section on tracking the
last section seen to deal with fast scrolling. The copy-based reading below therefore matches the original on
these points; the code walk-through was still only skimmed.

Original access note: vallandingham.me was not reachable. The tutorial text was read from a copy in a public GitHub
repository (raw.githubusercontent.com/pdiazq/Scrolltelling/master/post.md), which reproduces the post in
markdown; fidelity of that copy to the original was not checked. Introduction and structure sections were
read; the code walk-through was skimmed. The README of his demo repository (vlandham/scroll_demo) was read
in full. Year: the post accompanied his OpenVis Conf talk "So You Think You Can Scroll", which appears in
attendee notes for OpenVis Conf 2015.

## Summary
A step-by-step tutorial for building the text-beside-a-fixed-graphic scroller with D3, written as
preparation for the author's conference talk on scrolling in data stories. Its lasting value is the code
organisation it proposes for the graphic's states.

## Key points
- Framing: orienting users to what they are looking at is critical; in a multi-faceted data story it helps
  to move the reader explicitly through the views. He had earlier covered steppers as one guidance system;
  scrolling is another, combined "intuitively with a guiding narration".
- Exemplars named: NYT "The Clubs That Connect The World Cup" (Gregor Aisch); Bloomberg "American Truck
  Addiction" and "Measles Outbreak" (Adam Pearce). He credits Bloomberg's work for much of the scroll code
  and cites Bostock's "How To Scroll" as best practice.
- Demo story: the filler words ("ah", "um", "uh") in his own 2013 talk, shown as a grid of words, then
  highlighted, then a bar chart, then histograms.
- Structure: a `#sections` column of `section.step` text blocks and a `#vis` element with fixed position.
- Scroll detection: record each section's vertical position, find the one nearest the current scroll
  position, dispatch an `active` event when the index changes and a `progress` event (0 to 1) within a
  section.
- State design: draw all elements of all views once at set-up and hide them (opacity 0); keep an array
  `activateFunctions[i]`, one function per section, each showing what belongs to its view and hiding its
  neighbours' elements.
- The catch he reports: with fast scrolling, scroll events may not fire for sections passed through
  quickly, so on a jump the code must run the activate functions of every section in between, in order.

## Why it matters for this wiki
It spells out the engineering rule that makes "rapid, incremental, reversible" scrolling real: each step
must define the complete visible state it expects, or all intermediate steps must be replayed, so that any
step can be reached from any other in either direction. A generator should emit declarative per-step
states, not chains of incremental animations.
