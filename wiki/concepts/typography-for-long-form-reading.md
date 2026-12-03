---
title: Typography for long-form reading (measure, size, leading, scale)
type: concept
tags: [typography, aesthetics, tokens, measure, html]
sources: [raw/aesthetics/butterick-practical-typography.md, raw/aesthetics/tufte-css-source.md, raw/aesthetics/red-blob-games-css.md, raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/explanation-site-css-survey.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md]
updated: 2026-12-03
---
# Typography for long-form reading

**Claim.** Four numbers decide most of whether an explanation page is pleasant to read: font size, line spacing, line length (measure) and the typeface. Matthew Butterick's rules are the clearest statement ([entity](../entities/matthew-butterick.md)); the admired explanation sites implement them in recognisably similar numbers.

## The rules, as numbers
| Parameter | Butterick | What the sites do |
|---|---|---|
| Body size on screen | 15-25 px | [Tufte CSS](../entities/tufte-css.md) root 15px with body 1.4rem (21px); measured in a browser: Ciechanowski 19.2px, Red Blob Games 20px, Reuters 20.93px, samwho 18.67px, Pudding 17-21px, [Distill](../entities/distill-pub.md) 20px (2017 template) and 16.96px (2019 template) |
| Line spacing | 120-145% of size | Tufte CSS 2rem/1.4rem (about 143%); measured: Ciechanowski 1.6, [Red Blob Games](../entities/red-blob-games.md) 1.5, Reuters 1.5, Distill 1.55 (2017) and 1.7 (2019), Pudding 1.7; below 1.5 only Alammar, Seeing Theory (1.4), Polygons (1.36), Setosa (about 1.2) |
| Measure | 45-90 characters (2-3 alphabets) | Red Blob Games targets 66 and measures about 70; Tufte CSS 55% column; Ciechanowski 704px (44rem) column, about 72 measured; 14 of 16 measured pages have a median of 49-80; Alammar (about 105) and Setosa (about 104) exceed the range. On a phone the usable pages run 35-45 |
| Headings | max 3 levels (two is better), small size steps judged by eye (he rejects modular scales), no caps/title case | Tufte CSS h1-h3 only, italic h2/h3 |
Sources: [Butterick](../../raw/aesthetics/butterick-practical-typography.md), [Tufte CSS](../../raw/aesthetics/tufte-css-source.md), [Red Blob Games](../../raw/aesthetics/red-blob-games-css.md), [Ciechanowski](../../raw/aesthetics/ciechanowski-site-css.md). Browser measurements of 16 admired pages on 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): 12 of 16 set leading at 1.5-1.7, so practice sits above Butterick's 1.45 ceiling; Butterick's range is for continuous prose, and he judges by eye, not by a study (assumption: no experiment cited on the pages read).

## Derive size from measure (Red Blob Games trick)
Red Blob Games sets `--body-linelen: 66` and computes `font-size = body-width / (linelen/2)` and `line-height = 1.5 * font-size`, so on any screen a line holds about 66 characters (approximating an average glyph at half an em wide). Changing one token reflows the whole system. This is the most generator-friendly formulation found.

## Type pairing patterns seen
- Serif body + sans headings/captions (Red Blob Games; 3Blue1Brown site pairs Source Serif 4 with Figtree).
- Sans throughout with one personality font for headings (Ciechanowski: IBM Plex Sans body, Inter headings).
- Bespoke book serif (Tufte CSS: ET Book, fallback Palatino/Georgia).
- One personality choice per site (Lato, Amazon Ember, handwriting, Atlas Grotesk + Tiempos) - see [teardowns](../syntheses/explanation-site-design-teardowns.md).
- Measured split: five of 16 admired pages use a serif body (Red Blob Games twice, Distill 2017, Pudding Pockets, Reuters), eleven a sans. Serif bodies always pair with sans for headings, captions and figure labels. The Pudding has no house text style: its two essays use different fonts, grounds and columns ([exemplar teardowns](../syntheses/exemplar-teardowns.md)).

## Small rules that are easy to lint
- Emphasis by space, not by stacking bold + italic + caps (Butterick).
- Caps and small caps only with 5-12% extra letter-spacing; Tufte CSS sans uses .03em.
- Captions smaller and lighter than body (Distill 12-13px at 60% black; Tufte CSS 1.1rem; Ciechanowski 0.8em `#555` in the CSS, but its articles render no HTML captions; Red Blob Games 15px; Reuters 14.24px `#666`) but they must still pass [contrast minimums](colour-for-explanation.md). Alammar's 15.3px `#999` captions reach only about 2.7:1 on white (computed).
- Curly quotes, real dashes, one space after a period.
- Keep equations and code in matching optical size (KaTeX/mono at about .8-.9em; Tufte CSS code 1.0rem vs body 1.4rem).

## Generating it from text
An LLM should emit tokens, not hand-pick values per element: `--measure-ch`, `--font-size`, `--leading`, heading scale steps, one serif and one sans stack. See [explanation design tokens](explanation-design-tokens.md). The text itself also matters: headings that state the claim (see [answer-first structures](answer-first-structures.md)) let you cut heading levels to two.

## Disagreements / open
- Phone size: Ciechanowski and samwho keep the desktop size (19.2 and 18.67px, 35-45 cpl); Red Blob Games scales to 13.9px (47-61 cpl); Pudding and Reuters drop to 16-18px. No source compares these for reading.
- Butterick says avoid system fonts; Distill and 3b1b-adjacent minimalist sites use system stacks for load speed and consistency (Distill base stylesheet, [raw](../../raw/aesthetics/distill-template-css.md)). Not resolved; for single-file output (see [single-file portability](single-file-portability.md)) system stacks are the pragmatic choice (assumption).
- No source here tests whether these numbers improve *comprehension*, only legibility conventions.
