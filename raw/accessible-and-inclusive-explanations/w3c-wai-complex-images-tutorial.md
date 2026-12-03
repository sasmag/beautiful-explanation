---
title: Complex Images (W3C WAI Images Tutorial)
author: W3C Web Accessibility Initiative
year: n.d. (examples dated "first quarter 2025")
url: https://www.w3.org/WAI/tutorials/images/complex/
type: docs
accessed: 2026-12-02
fetched: full
---
## Summary
Full tutorial page read. Complex images (graphs, flow charts, org charts, diagrams the text relies on, maps) need a
two-part text alternative: a short description that identifies the image and says where the long description is,
and a long description that conveys the essential information. Three markup approaches are shown.

## Key points
- Two parts: **short description** (alt) identifies the image and, where appropriate, points to the long one;
  **long description** is "a textual representation of the essential information".
- Composition can matter: "the sequence of colors used and the relative heights of the columns in a bar chart may
  be relevant information about the structure of the chart, in addition to the actual values and trends".
- Make long descriptions **available to everyone**, e.g. as part of the main content; complex images are hard for
  people with low vision, learning disabilities and limited subject experience.
- Also reduce unnecessary complexity in the image itself.
- Refer to and summarise the image in the surrounding text ("The following graph shows that visitors were lost in
  the first quarter, but the numbers recovered in the second quarter").
- Approach 1: a text link next to the image to a separate page/section; can be grouped with
  `<figure role="group">` and `<figcaption>`.
- Approach 2: alt names the location, e.g. "... Described under the heading Site visitors full text."
- Approach 3: `<figure role="group">` wrapping the `<img>` and a `<figcaption>` that holds headings, text and a
  data table (the long description itself).
- Example long description content: overview, then values (table), with scales, values, relationships and trends
  (declining site 1, steady site 2, rising site 3).

## Short quotes (optional, each < 40 words)
- "Make long descriptions available to everyone to reach a wider audience with your content."

## Why it matters for this wiki
Gives the markup pattern a generator should emit for every non-trivial figure, and an argument (from the standards
body itself) for visible, not hidden, long descriptions - which coincides with the explanation-design goal of
text-figure integration. Used in [describing explanatory figures](../../wiki/concepts/describing-explanatory-figures.md).
