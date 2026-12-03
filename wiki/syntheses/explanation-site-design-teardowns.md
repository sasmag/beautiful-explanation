---
title: Design teardowns of admired explanation sites
type: synthesis
tags: [teardown, fonts, colour, layout, aesthetics]
sources: [raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/distill-template-css.md, raw/aesthetics/tufte-css-source.md, raw/aesthetics/red-blob-games-css.md, raw/aesthetics/3b1b-manim-palette-and-site.md, raw/aesthetics/explanation-site-css-survey.md]
updated: 2026-12-02
---
# Design teardowns of admired explanation sites

Method: read each site's served CSS (regex summaries; no rendering or screenshots), so statements are about declared styles, not perceived look. Figures drawn by JS/WebGL were not inspected.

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
Purple gradients, rounded cards on every block and fade-in on all elements ([distributional convergence](../concepts/distributional-convergence-and-the-ai-look.md)). None of the sites above use these defaults (assumption, from palettes and CSS, no visual check).

## Gaps
Ciechanowski's figures themselves (WebGL/canvas) were not viewed or rendered. See [strand overview](strand-aesthetics.md).
