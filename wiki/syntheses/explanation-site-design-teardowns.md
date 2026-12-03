---
title: Design teardowns of admired explanation sites
type: synthesis
tags: [teardown, fonts, colour, layout, aesthetics]
sources: [raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/distill-template-css.md, raw/aesthetics/tufte-css-source.md, raw/aesthetics/red-blob-games-css.md, raw/aesthetics/3b1b-manim-palette-and-site.md, raw/aesthetics/explanation-site-css-survey.md]
updated: 2026-12-03
---
# Design teardowns of admired explanation sites

Method: read each site's served CSS (regex summaries; no rendering or screenshots), so statements are about declared styles, not perceived look. Figures drawn by JS/WebGL were not inspected.

**Update 2026-12-03.** Sixteen pages were rendered and measured in a browser: [exemplar teardowns](exemplar-teardowns.md). That page takes precedence where the two disagree. Corrections to the table below: Ciechanowski body renders at 19.2 px / 1.6 in a 704 px column (44rem), and the prose uses about 8 (Engine), 14 (Watch) and 33 (GPS) colour classes per article, of which about five show in one figure. Distill has two template generations (2017: Georgia 20 px / 1.55, figures about 1.5x the column; 2019: system sans 16.96 px / 1.7, figures at column width); the 14-16 px / 1.6 row fits only the second. Red Blob Games measures about 70 characters per line at 20 px / 1.5.

| Site | Type | Ground / ink | Accent hues | Layout | Distinct move |
|---|---|---|---|---|---|
| [Ciechanowski](../entities/bartosz-ciechanowski.md) | IBM Plex Sans + Inter headings | `#F8F8F8` / `#444` | muted red/orange/yellow/green/cyan/blue/violet used as inline text classes | 44rem single column, figures at natural size | colour binds sentence, slider and part |
| [Distill](../entities/distill-pub.md) | system sans, 14-16px, lh 1.6 | white / black, captions 60% | blue links `#004276` | 8-col text, page/screen widths, gutter | named-line grid; strict caption style |
| [Tufte CSS](../entities/tufte-css.md) | ET Book serif, 15px root | `#fffff8` / `#111` (dark `#151515`/`#ddd`) | none | text 55%, margin notes | sidenotes hang in margin |
| [Red Blob Games](../entities/red-blob-games.md) | serif body, sans headings | white / black | one `--hue` per page; blue #406abf, red #bf4040, green #478547 | 66-char measure, font from width | everything derived from 3 variables |
| [3Blue1Brown](../entities/grant-sanderson-3blue1brown.md) | site: Source Serif 4 + Figtree; video: manim defaults | video bg `#333333` | A-E shades of BLUE/TEAL/GREEN/YELLOW/GOLD/RED/MAROON/PURPLE | n/a (video) | shade ladders; pastel on dark grey |
| Setosa / MLU-Explain / [Seeing Theory](../entities/seeing-theory.md) / [Nicky Case](../entities/nicky-case.md) / [The Pudding](../entities/the-pudding.md) | Lato / Amazon Ember / Assistant / handwritten / Atlas Grotesk + Tiempos | varies | flat-UI reds/blues; chapter tints; bright accents | varies | one typeface decision each ([survey](../../raw/aesthetics/explanation-site-css-survey.md)) |

## What recurs
- A **neutral off-white or dark grey ground**, not saturated backgrounds.
- **Small palettes** (3-7 hues), mid-saturation, with a role per hue.
- **One typographic personality**, otherwise plain.
- **Figure frame rules** are minimal (no heavy shadows or gradient cards).
- Interactivity styled as quiet controls (Ciechanowski: 4px track, grey knob that takes the concept hue).

## What the AI look does instead
Purple gradients, rounded cards on every block and fade-in on all elements ([distributional convergence](../concepts/distributional-convergence-and-the-ai-look.md)). None of the sites above use these defaults as a whole (assumption, from palettes and CSS). The browser teardowns found single elements of the list on admired pages (Inter headings on Ciechanowski, 16 px rounded figure frames on samwho, shadowed scroll cards on Pudding Wiki death), see [exemplar teardowns](exemplar-teardowns.md).

## Gaps
Ciechanowski's figures were rendered and sampled in the browser teardowns on 2026-12-03 ([exemplar teardowns](exemplar-teardowns.md)); canvas content was judged from screenshots, not measured. See [strand overview](strand-aesthetics.md).
