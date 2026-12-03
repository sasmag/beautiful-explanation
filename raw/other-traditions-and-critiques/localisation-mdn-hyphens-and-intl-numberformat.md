---
title: "MDN: CSS hyphens; Intl.NumberFormat"
author: MDN contributors
year: 2026
url: https://developer.mozilla.org/en-US/docs/Web/CSS/hyphens ; https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat
type: docs
accessed: 2026-12-03
fetched: partial
---
## Summary
Two MDN reference pages, read through a summarising fetch tool (the hyphens page was read for about the first 100,000 of 131,000 characters). Behaviour in particular browsers was not tested in this strand.

## Key points
- hyphens: none | manual (initial value) | auto. manual breaks only at U+00AD soft hyphen (&shy;) or U+2010. auto lets the browser hyphenate; it needs a lang attribute and an available dictionary, and exact break points differ between browsers. Baseline widely available since Sept 2023 (per MDN) with variable support of some parts. word-break: break-all suppresses hyphens. hyphenate-character sets the break glyph. hyphenate-limit-chars exists but was not described in the read portion.
- NumberFormat, same number 123456.789: de-DE gives 123.456,789; en-IN gives 1,23,456.789; de-DE currency EUR gives 123.456,79 EUR with symbol after the number; ja-JP JPY gives no decimals (123,457); en-IN with 3 significant digits gives 1,23,000; unit style and unit names follow locale ("16 litres" in en-GB).

## Why it matters for this wiki
Concrete rules for generated pages: set lang per element, enable hyphens:auto for German body text but keep soft hyphens for known long labels, and format numbers via Intl rather than writing them as strings.
