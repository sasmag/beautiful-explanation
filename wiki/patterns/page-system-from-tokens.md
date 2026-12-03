---
title: Page system from tokens
type: pattern
tags: [aesthetics, system, typography, layout, tokens, theme, ai-look]
sources: [raw/aesthetics/butterick-practical-typography.md, raw/aesthetics/tufte-css-source.md, raw/aesthetics/distill-template-css.md, raw/aesthetics/red-blob-games-css.md, raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/explanation-site-css-survey.md, raw/llm-generated-explanations/anthropic-frontend-design-blog.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/tooling/rough-js-readme.md, raw/other-traditions-and-critiques/localisation-w3c-i18n-text-expansion-and-quicktips.md, raw/other-traditions-and-critiques/localisation-mdn-hyphens-and-intl-numberformat.md, raw/other-traditions-and-critiques/doshi-hauser-2024-ai-homogenisation.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/red-blob-and-distill-hexagons.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md]
updated: 2026-12-03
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
1. **Measure first**: target characters per line (about 45-90; [Red Blob Games](../entities/red-blob-games.md) uses 66; the
   well-set admired pages measure 66-80 on desktop and 35-45 on a phone), derive font size, leading (12 of 16 measured
   pages use 1.5-1.7; Butterick advises 1.2-1.45) and block spacing (about one line) from it.
2. **Width ladder**: text column plus margin; each figure takes the smallest of narrow / column / wide /
   full-bleed (or margin) its content needs; sidenotes at the height of their referent, collapsing inline on
   narrow screens. On a phone, vector figures may shrink to the column as long as their rendered text stays
   legible; figures with baked-in text or fixed widths must reflow (a narrow layout) instead. The measured pages
   that shrink raster art (Alammar) or keep desktop widths (Momentum) break on a phone.
3. **Colour roles**: neutral ground, one ink, a soft ink for captions, grey for context, at most five bound hues
   visible per view ([colour-coded vocabulary](colour-coded-vocabulary.md)), one accent per comparison
   ([accent on grey](accent-on-grey.md)); links and action links styled without spending a hue; dark mode via
   `prefers-color-scheme`.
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

- Measured in a browser on 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)):
  Ciechanowski IBM Plex Sans 19.2 px / 1.6, 704 px column, about 72 cpl, ground #F8F8F8, ink #444, figures
  450 px (0.64x the column) ([Watch](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md));
  Red Blob Games serif 20 px / 1.5, 660 px, about 70 cpl, one line between blocks, font scaled to the viewport
  ([A*](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md)); Reuters Newsreader Text 20.93 px / 1.5,
  660 px, figure tiers 660 / 930 / 1,200 px and separate phone artboards
  ([drone rescue](../../raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md)); samwho 18.67 px / 1.5,
  every figure at column width, nothing breaks on a phone
  ([load balancing](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md)).
- Counter-exemplars, also admired: Alammar at about 105 cpl and leading 1.4
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md)), Setosa at about 104 cpl
  and leading about 1.2 with a fixed 1,100 px viewport
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md)), Polygons without a responsive
  viewport ([raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)). Measure and phone handling are
  not what made these pages admired; they are still worth getting right.

## Evidence
- Browser measurements of 16 pages: [exemplar teardowns](../syntheses/exemplar-teardowns.md) (the token defaults
  below are derived from them).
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

## Default token set (derived from the teardowns)
Proposed 2026-12-03 for the first experiment's single-file HTML pages. It is derived from the
[browser teardowns](../syntheses/exemplar-teardowns.md) and replaces the earlier starter set on
[explanation design tokens](../concepts/explanation-design-tokens.md). Marks: (m) measured on an admired page,
(c) computed with the WCAG contrast formula on the stated ground, (s) our synthesis or choice. None of it has been
tested on readers. The aesthetic policy (open question 1.7) is still the owner's decision.

```css
:root {
  /* Type. One sans family for prose, headings, figure labels and controls, so prose and figure read as one object. */
  --font-body:  "IBM Plex Sans", system-ui, sans-serif;     /* (m) Ciechanowski body. OFL 1.1 */
  --font-head:  var(--font-body);                           /* (s) weight 600; Ciechanowski uses Inter 600, an "AI look" tell */
  --font-label: var(--font-body);                           /* (s) captions, in-figure labels, buttons */
  --font-mono:  "IBM Plex Mono", ui-monospace, monospace;   /* (s) OFL 1.1 */
  --size:    clamp(1.125rem, 1rem + 0.5vw, 1.2rem);         /* (s) 18 px on a 390 px phone .. 19.2 px desktop (m Ciechanowski) */
  --leading: 1.6;                                           /* (m) Ciechanowski; measured range 1.5-1.7 */
  --measure: 35em;          /* (s) column max width, about 670 px at 19.2 px; aims at 66-72 cpl (Ciechanowski: 36.7em = ~72 cpl) */
  --h1: 2.4em; --h2: 1.6em; --h3: 1.2em;                    /* (s) inside the measured spread: H2 1.25-2.1em */
  --h-weight: 600; --h-leading: 1.2;                        /* (m) Ciechanowski 600 */

  /* Space. Vertical rhythm from the text size. */
  --space-para: 1.4em;                                      /* (m) Ciechanowski 26.9 px at 19.2 px; others 1.0-1.5em */
  --space-fig-above: 1.9em; --space-fig-below: 1.7em;       /* (m) Ciechanowski 36.8 / 32 px */
  --space-h2-above: 3em;    --space-h2-below: 0.5em;        /* (m) Reuters 63 / 11 px at about 21 px */

  /* Colour roles on the ground; contrast ratios (c) against --ground. */
  --ground:    #F8F8F8;   /* (m) Ciechanowski */
  --ink:       #444444;   /* (m) Ciechanowski; 9.2:1 */
  --ink-head:  #333333;   /* (s) 11.9:1 */
  --ink-soft:  #666666;   /* (m) Reuters captions; 5.4:1. Captions, byline, axis titles */
  --ink-mute:  #717171;   /* (s) de-emphasised equation terms, dates; 4.6:1 (Ciechanowski's #aaa date is 2.2:1) */
  --context:   #8C8C8C;   /* (s) grey context marks in figures; 3.2:1, meets 3:1 for graphics */
  --scaffold:  #D0D0D0;   /* (s) gridlines, frames, slider tracks; 1.45:1, decoration only */
  --link-line: var(--ink-soft);   /* (m) Reuters, Pudding: links in text colour with a 1 px underline; spends no hue */
  --action-line: dashed;          /* (s) action links (set a figure state): ink text, dashed underline, role=button */

  /* Bound hues: Okabe-Ito, one ladder per hue (c). mark >= 3:1, text >= 4.5:1, tint = 18 % on the ground.
     At most five visible per view; one-off items stay grey. */
  --c1-mark: #0072B2; --c1-text: #0072B2; --c1-tint: #CBE0EB;   /* blue            4.9:1 */
  --c2-mark: #D55E00; --c2-text: #C24D00; --c2-tint: #F2DCCB;   /* vermillion      3.6 / 4.5:1 */
  --c3-mark: #009E73; --c3-text: #00835A; --c3-tint: #CBE8E0;   /* bluish green    3.2 / 4.5:1 */
  --c4-mark: #C875A3; --c4-text: #A75885; --c4-tint: #F0E1E9;   /* reddish purple  3.0 / 4.5:1 */
  --c5-mark: #C78100; --c5-text: #A66200; --c5-tint: #F5E8CB;   /* orange          3.0 / 4.5:1 */
  --accent: var(--c2-mark);  /* (s) the one highlight in a comparison figure when no bound hue applies */

  /* Figures: width classes as multiples of the column. */
  --w-narrow: 0.64;      /* (m) Ciechanowski 450/704: small mechanisms, single diagrams */
  --w-column: 1;         /* (m) samwho, A*, GP: the default */
  --w-wide:   1.4;       /* (m) Reuters 930/660 (Momentum 1.5, Pockets 1.6): side-by-side views, small multiples */
  --w-full:   100vw;     /* (m) GP hero, GPS bands: hero or main experiment only, at most one or two per page */
  --label-size: 0.8em;   /* (s) in-figure labels and captions, about 15 px; measured 13-16 px */
  --label-min:  12px;    /* (s) smallest rendered text in a figure; below it switch to the narrow layout instead of scaling */

  /* Controls (quiet, coloured by what they move). */
  --knob: 40px; --track: 4px;   /* (m) Ciechanowski */
  --knob-rest: #777777;         /* (m) Ciechanowski; 4.2:1. A knob takes the --cN-mark of the thing it moves */

  /* Motion: unchanged from explanation design tokens (about 1 s per stage, reduced-motion path). */
}
@media (max-width: 30em) { :root { --w-wide: 1; } }  /* (s) wide and full figures fall back to the column or a narrow layout */
```

Variation axis, one per document (s):
- **Serif body.** `--font-body: "Newsreader", Georgia, serif`, `--size` up to 20 px, `--leading: 1.5`, `--measure: 33em`.
  Measured on Reuters (Newsreader Text 20.93 px / 1.5, 660 px) and Red Blob Games (serif 20 px / 1.5, 660 px = 33em,
  about 70 cpl). Headings, labels and controls stay in the sans, as on Red Blob Games and Reuters.
- **Ground.** White (`#FFFFFF`, as Red Blob Games, Reuters and Distill) instead of #F8F8F8. All ratios above rise
  slightly on white.
- **Hue order.** Rotate which Okabe-Ito hue is `--c1` per topic.

Fonts: IBM Plex Sans, IBM Plex Mono, Newsreader, Source Serif 4 and Inter are all under the SIL Open Font License 1.1
(licence files in the Google Fonts repository, e.g.
https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsans/OFL.txt and
https://raw.githubusercontent.com/google/fonts/main/ofl/newsreader/OFL.txt, read 2026-12-03). IBM Plex declares the
Reserved Font Name "Plex". The Newsreader, Source Serif 4 and Inter files name none in their copyright lines. Whether
subsetting a font to embed it in a single-file page counts as a modification that triggers the reserved name is
unchecked (assumption: it may). Until checked, embed the unmodified Latin files or use Newsreader for the body.

Lints for this set (s): median cpl 60-80 desktop and 35-45 at 390 px; leading 1.5-1.7; body at least 17 px desktop
and 16 px phone (measured minimum on usable pages); every `--cN-text` and ink at least 4.5:1, every mark at least 3:1;
at most five bound hues per view; no rendered figure text under `--label-min`; no horizontal overflow at 390 px; each
figure has a width class; at most two full-bleed figures.

## Generating it from text
Classify content and audience; pick register and variation axis; emit tokens; emit semantic markup with width
and colour-binding classes; run lints (measure in range, contrast, category count, reduced-motion path) in the
[render, look, fix loop](render-look-fix-loop.md).

## Fits
Interactive and static HTML: native. Slides: the same tokens as a deck theme. Print: same measure rules.

## Experiment notes (2026-12)

This project's own observations from four generated pages, two model reviews each and simulated readers; no human reader yet ([experiment README](../../experiments/2026-12-first-four/README.md)). One page system built from the default token set ([shared README](../../experiments/2026-12-first-four/shared/README.md): Literata embedded at
about 99 KB, tokens, template, an inliner that refuses network loads) served all four pages.

- **What held:** the reading system (G4) and "not the default look" (G5) passed in all eight reviews; text contrast
  passed everywhere; all four first renders opened offline without console errors. The system was built once and
  reused unchanged, which made the pages comparable.
- **What it lacked, found on several pages:** a rule for 320 px (three pages each wrote their own scaling to keep figure
  text at 12 px or more); an intermediate width (between about 577 and 900 px the desktop figures shrink, to 8.8 px text
  at 640 px on Kanban, because the switch to phone twins sits at 36em); a slider knob of 28 px against the plans'
  40 px hit area (two pages); a boxed flag style that reviewers called clutter on all four pages.
- **System-level findings stall at page level.** A reviser declined to change the flag style on one page because the
  style "is part of the shared page-system.css used by all four experiment pages"; the Kanban reviser left the 640 px
  shrink for "a decision for all four pages" ([legislation](../../experiments/2026-12-first-four/german-federal-legislation/critique.md), section 4; [Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md), 5.4). A page system needs
  a version number and a place where such findings are collected and fixed once (assumption).
- Its colour-vision analysis predicted two of the later colour findings (c2/c5 close for deuteranopes; a hue's text
  shade on its own tint below 4.5:1); see [colour-coded vocabulary](colour-coded-vocabulary.md).

## Related patterns
[Colour-coded vocabulary](colour-coded-vocabulary.md) · [Main line plus details](main-line-plus-details.md) ·
[Key-frame panels](key-frame-panels.md) · [Render, look, fix loop](render-look-fix-loop.md)
