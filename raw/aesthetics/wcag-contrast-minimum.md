---
title: Understanding WCAG 2.2 Success Criterion 1.4.3 Contrast (Minimum)
author: W3C WAI
year: 2023
url: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Second pass re-checked the 4.5:1 / 3:1 thresholds, the 18 pt / 14 pt bold definition, the no-rounding note, the ISO-9241-3 and ANSI-HFES-100 rationale and the 20/40 acuity rationale for 4.5:1 against the page. Read the intent and definitions part (first ~140 text lines); did not read the techniques list.

## Key points
- Text needs contrast ratio at least **4.5:1** against background; **large text 3:1**.
- Large = 18 pt, or 14 pt bold (roughly 24 px / 18.66 px bold in CSS terms (assumption, standard conversion)).
- Computed values are not rounded: 4.499:1 fails.
- Non-text contrast (icons, chart marks) is covered by SC 1.4.11 (3:1) - referenced on the page, requirement itself not read here.
- Rationale: 3:1 from ISO-9241-3 / ANSI-HFES-100; 4.5:1 compensates for vision loss.

## Short quotes (optional, each < 40 words)
none

## Why it matters for this wiki
A mechanically checkable gate; many pastel-on-dark or grey-caption designs fail it (e.g. Distill's 60% black captions on white is 5.74:1 (computed with the WCAG luminance formula on #666666 over #FFFFFF, second pass)). Used in [colour-for-explanation](../../wiki/concepts/colour-for-explanation.md).
