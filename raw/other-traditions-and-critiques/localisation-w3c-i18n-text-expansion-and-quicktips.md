---
title: "W3C Internationalization: 'Text size in translation' and 'Quick Tips for the Web'"
author: W3C Internationalization Activity
year: n.d.
url: https://www.w3.org/International/articles/article-text-size ; https://www.w3.org/International/quicktips/
type: docs
accessed: 2026-12-03
fetched: full
---
## Summary
Two W3C guidance pages, read through a summarising fetch tool. The article reproduces IBM's expansion table for European languages; figures are the source's, not independently checked.

## Key points
- Expansion by English source length (characters -> average growth): up to 10: 200-300%; 11-20: 180-200%; 21-30: 160-180%; 31-50: 140-160%; 51-70: 151-170% (as printed, looks inconsistent with the row above); over 70: 130%. "The smaller the source message, the higher the likely translation length."
- Flickr "views" example, width ratio to English: Korean 0.8, Chinese 1.2, Portuguese and French 2.6, German 2.8, Italian 3.0. CJK characters count about two English characters wide.
- Design guidance: flexible layouts; short labels carry the most risk; don't fit text tightly inside graphics; separate content from presentation; compounds in German, Finnish and Dutch can resist wrapping; some scripts (Thai, Arabic, Devanagari, CJK) need more line height (Thai example about 150% vertical space).
- Quick tips: declare language with lang; put graphics text on a separate layer and expect expansion; get in-country feedback on images, colour, humour and body language; avoid sentences assembled from fragments with fixed variable positions; date entry must be labelled because order varies; dir="rtl" for right-to-left.

## Why it matters for this wiki
Gives numbers for label-width budgets and a rule for generated SVG: text in a separate layer, containers sized from the longest translation.
