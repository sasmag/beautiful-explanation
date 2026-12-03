---
title: Localising generated explanations (German and other languages)
type: concept
tags: [localisation, i18n, german, css, hyphenation, numbers, icons, metaphor]
sources: [raw/other-traditions-and-critiques/localisation-w3c-i18n-text-expansion-and-quicktips.md, raw/other-traditions-and-critiques/localisation-mdn-hyphens-and-intl-numberformat.md]
updated: 2026-12-03
---
# Localising generated explanations

A generated page that works in English can break in German or Japanese without any content change. The sources read here (W3C and MDN documentation) give mostly layout rules; the cultural-metaphor part rests on W3C's brief tips and vendor guidance seen only as search snippets. Browser behaviour was not tested.

## 1. Language tagging
- Put `lang` on the document and on every switch of language ("declare the language ... and indicate internal language changes", W3C tips). Hyphenation, quotation marks, fonts for CJK and screen-reader voices depend on it.
- Right-to-left languages need `dir="rtl"`.

## 2. Hyphenation of long compounds
- `hyphens` has `none`, `manual` (the initial value; breaks only at U+00AD `&shy;` or U+2010) and `auto` (browser decides; needs `lang` and a dictionary; break points differ by browser). MDN states `hyphens` is widely available since September 2023.
- German compounds, like Finnish and Dutch, "resist wrapping" (W3C). Rule: for German body text use `hyphens:auto` with `lang="de"`; for labels inside diagrams, insert soft hyphens at known compound joints (e.g. `Geschwindigkeits&shy;vektor`) or break manually, because SVG text does not wrap.
- `word-break: break-all` removes hyphens entirely (MDN), so avoid it as a blanket fix. `overflow-wrap` and `hyphenate-limit-chars` exist but were not read.

## 3. Text expansion
W3C reproduces an IBM table: the shorter the English string, the greater the growth when translated - up to 10 characters 200-300%; 11-20: 180-200%; 21-30: 160-180%; 31-50: 140-160%; over 70: 130% (the 51-70 row as printed reads 151-170%, which breaks the pattern; treat as a likely typo). Example: Flickr's "views" label is 2.8 times English width in German, 0.8 in Korean; CJK characters are about two English characters wide, while Thai needs about 150% of the vertical space.
Rules for generated figures:
- Keep text in a **separate layer** from the drawing so it can be swapped (W3C: "graphics with text on a separate layer"); see [content-style separation](content-style-separation.md).
- Size label boxes for the longest plausible translation (plan for 2-3 times the English width for labels under 10 characters, and about 1.3-1.6 times for long ones, per the table); prefer callouts with leader lines over text inside shapes.
- Do not build sentences from fragments with fixed slot positions ("Page 1 of 10"), because word order varies.
- Avoid space-saving abbreviations; provide expansions for translators.
- Test the longest and the shortest language; the shortest leaves gaps (alignment drift).

## 4. Numbers, dates and units
MDN's `Intl.NumberFormat` shows the same number 123456.789 as `123.456,789` (de-DE), `1,23,456.789` (en-IN), euro as `123.456,79 €` (de-DE), yen with no decimals in ja-JP. The W3C tip: label date entry because order varies. Rules: never hard-code separators in generated text; pass numbers through `Intl` with the page's locale; write axis ticks, tooltips and prose from one formatter; spell months in words in examples. In text sentences, the decimal comma in German prose and charts must match (a chart showing "0.5" in a German paragraph reads as an error).

## 5. Culture-specific icons and metaphors
W3C's tips: check images, colour, humour and body language with in-country users. W3C's "About internationalization" page gives the check mark as an example (correct in many places, but can mean "wrong" in Japan), as seen in a search snippet. Vendor guidance (Microsoft, SAP, via snippets) advises avoiding hand gestures such as thumbs-up and local objects such as a US roadside mailbox, and defaulting to abstract, widely understood icons (a cog for settings). These bear directly on [conceptual metaphor](conceptual-metaphor.md) and [limited analogy and visual metaphor](limited-analogy-and-visual-metaphor.md): metaphors that map "up = more", "left to right = time" or "red = bad" are conventions, and sports, food or household analogies are local. Rules: prefer structural metaphors (container, path, balance) over objects; name the source domain in text so a translator can replace it; keep semantic colour roles configurable ([semantic colour binding](semantic-colour-binding.md)).

## 6. Order of work for a generation pipeline (assumption)
1. Generate content as data (strings, numbers, step lists) separate from layout ([steps as data](steps-as-data.md)).
2. Translate strings; format numbers and dates at render time.
3. Render with flexible layout; run a render-look-fix pass per language ([render-look-fix loops](render-look-fix-loops.md)) that checks overflow, clipped labels and unbroken tokens wider than the container.
4. Have a native reader check metaphors and examples; keep a per-locale override table.

## Open
Not examined: translation by LLM of figures with embedded text; CJK line breaking rules; Arabic and Hebrew mirroring of diagrams (is a left-to-right process arrow reversed?); readability of hyphenated German by pupils.
