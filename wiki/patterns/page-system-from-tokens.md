---
title: Page system from tokens
type: pattern
tags: [aesthetics, system, typography, layout, tokens, theme, ai-look]
sources: [raw/aesthetics/butterick-practical-typography.md, raw/aesthetics/tufte-css-source.md, raw/aesthetics/distill-template-css.md, raw/aesthetics/red-blob-games-css.md, raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/explanation-site-css-survey.md, raw/llm-generated-explanations/anthropic-frontend-design-blog.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/tooling/rough-js-readme.md, raw/other-traditions-and-critiques/localisation-w3c-i18n-text-expansion-and-quicktips.md, raw/other-traditions-and-critiques/localisation-mdn-hyphens-and-intl-numberformat.md, raw/other-traditions-and-critiques/doshi-hauser-2024-ai-homogenisation.md]
updated: 2026-12-02
---
# Page system from tokens

Merges "Measure-derived type system", "Figure-width ladder", "Margin note / sidenote" (layout side),
"Token-first generation", "One register, one variation axis", "Content/style split with a human-made theme",
"Sketch pass for conceptual diagrams", "Compile heavy, inline light", "Banned-defaults list" (style side) and
"Text-layer separation for localisation".

## Intent
Let the LLM write structured content and emit a small set of design tokens (type, colour roles, motion, width
classes) once, and let a curated stylesheet derive everything else: a reading column sized by characters per
line, a figure-width ladder with a margin column, one register and one deliberate variation per topic.

## When to use / when not
- Use for every generated page, article or deck theme.
- Do not hand-style element by element; do not let the model pick fonts and colours per element.

## How it works
1. **Measure first**: target characters per line (about 45-90; [Red Blob Games](../entities/red-blob-games.md) uses 66), derive font size,
   leading (sites use about 1.5-1.6; Butterick advises 1.2-1.45) and block spacing (one line height) from it.
2. **Width ladder**: text column plus margin; each figure takes the smallest of margin / column / wide /
   full-bleed its content needs; sidenotes at the height of their referent, collapsing inline on narrow
   screens; reflow, don't shrink.
3. **Colour roles**: neutral ground, one ink, at most five bound hues ([colour-coded vocabulary](colour-coded-vocabulary.md)),
   one accent ([accent on grey](accent-on-grey.md)); dark mode via `prefers-color-scheme`.
4. **Register**: hand-drawn (Rough.js-style) for models and simplifications so they read as drafts, precise
   vector for measurements; one register per page.
5. **One variation axis per topic** (hue, type pairing or ground); name the model's convergent defaults and
   ban them; rotate the list because bans become new defaults.
6. **Content/style split**: semantic markup plus a human-made theme ([Tufte CSS](../entities/tufte-css.md), a Marp theme).
7. **Portability**: render heavy tools (D2, TikZ, [Manim](../entities/manim.md) stills) offline and inline the SVG into a single
   dependency-light HTML file.
8. **Localisation**: all figure text in a swappable layer, label boxes sized for 2-3x English width for short
   labels, `lang` set, German hyphenated, numbers via `Intl.NumberFormat`.

## Exemplars
- Tufte CSS (https://edwardtufte.github.io/tufte-css/), [Distill](../entities/distill-pub.md) template grid (https://github.com/distillpub/template),
  Red Blob Games stylesheet (https://www.redblobgames.com/pathfinding/a-star/introduction.html), Ciechanowski's
  44rem column (https://ciechanow.ski/mechanical-watch/).
- Anthropic's frontend-design skill on naming and banning defaults
  (https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md).

## Evidence
- CSS teardowns, read at source: [explanation-site design teardowns](../syntheses/explanation-site-design-teardowns.md),
  [typography for long-form reading](../concepts/typography-for-long-form-reading.md),
  [page layout and figure-width ladder](../concepts/page-layout-and-figure-width-ladder.md),
  [explanation design tokens](../concepts/explanation-design-tokens.md) (starter token set; values partly assumption).
- Convergence to an "AI look" and the cure by naming defaults ([distributional convergence](../concepts/distributional-convergence-and-the-ai-look.md));
  Doshi and Hauser: AI help raised individual ratings but made outputs more similar to each other (stories,
  not figures).
- [Content-style separation](../concepts/content-style-separation.md), [single-file portability](../concepts/single-file-portability.md),
  [hand-drawn style](../concepts/hand-drawn-style.md) (no evidence on trust or learning),
  [localising generated explanations](../concepts/localising-generated-explanations.md).
- Whether a distinctive look improves learning is untested ([strand: aesthetics](../syntheses/strand-aesthetics.md)).

## Generating it from text
Classify content and audience; pick register and variation axis; emit tokens; emit semantic markup with width
and colour-binding classes; run lints (measure in range, contrast, category count, reduced-motion path) in the
[render, look, fix loop](render-look-fix-loop.md).

## Fits
Interactive and static HTML: native. Slides: the same tokens as a deck theme. Print: same measure rules.

## Related patterns
[Colour-coded vocabulary](colour-coded-vocabulary.md) · [Main line plus details](main-line-plus-details.md) ·
[Key-frame panels](key-frame-panels.md) · [Render, look, fix loop](render-look-fix-loop.md)
