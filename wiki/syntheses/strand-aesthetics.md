---
title: Strand overview - aesthetics of explanation pages
type: synthesis
tags: [aesthetics, typography, colour, layout, motion, design-system, strand]
sources: [raw/aesthetics/butterick-practical-typography.md, raw/aesthetics/tufte-css-source.md, raw/aesthetics/distill-template-css.md, raw/aesthetics/red-blob-games-css.md, raw/aesthetics/3b1b-manim-palette-and-site.md, raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/heer-robertson-2007-animated-transitions.md, raw/aesthetics/okabe-ito-palette.md, raw/aesthetics/wilke-color-in-dataviz.md, raw/aesthetics/wcag-contrast-minimum.md, raw/aesthetics/webdev-prefers-reduced-motion.md, raw/aesthetics/disney-principles-wikipedia.md, raw/aesthetics/explanation-site-css-survey.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md]
updated: 2026-12-03
---
# Strand overview: aesthetics

## What this strand teaches
Beauty in the admired explanation sites is mostly **restraint expressed as a few reusable numbers**, not ornament. Reading their stylesheets shows the same skeleton: neutral ground, one reading column with a measure of roughly 45-90 characters, leading 1.45-1.6, 3-7 muted hues each with a role, one typographic personality, quiet controls, and figure widths chosen by content. All of it can be expressed as [design tokens](../concepts/explanation-design-tokens.md) that an LLM emits once and applies consistently.

**Measured 2026-12-03.** Browser teardowns of 16 admired pages confirm the skeleton with numbers: median measure 49-80 characters per line on 14 of 16 pages, leading 1.5-1.7 on 12 of 16, body 17-22 px, near-white grounds, colour bound across prose and figure on 14 of 16. They also show where admired pages break the rules (Alammar and Setosa above 100 characters per line, coloured prose words below the text-contrast minimum, figures that overflow on a phone). See [exemplar teardowns](exemplar-teardowns.md); the derived default tokens are on [page system from tokens](../patterns/page-system-from-tokens.md#default-token-set-derived-from-the-teardowns).

## Strongest transferable techniques
1. **Derive the system from measure**: font size from a target characters-per-line, leading as a multiple, block spacing as one line ([typography](../concepts/typography-for-long-form-reading.md); [Red Blob Games](../entities/red-blob-games.md)).
2. **Figure-width ladder** with a margin column for notes ([layout](../concepts/page-layout-and-figure-width-ladder.md)).
3. **Semantic colour binding**: one concept, one hue, across prose, figure, equation and control ([binding](../concepts/semantic-colour-binding.md)).
4. **Safe, small palettes** plus redundancy (shape, label) and contrast gating ([colour](../concepts/colour-for-explanation.md); [Okabe-Ito](../entities/okabe-ito-palette.md)).
5. **Evidence-based motion**: simple, eased, about a second per stage, object constancy, always with a reduced-motion and static fallback ([motion](../concepts/motion-and-transition-design.md); [Jeffrey Heer](../entities/jeffrey-heer.md)).
6. **One register and one variation axis per page** to avoid the AI look ([hand-drawn style](../concepts/hand-drawn-style.md), [AI look](../concepts/distributional-convergence-and-the-ai-look.md)).

## Responsive figures and dark mode (what the sources give)
- [Tufte CSS](../entities/tufte-css.md): under 760px sidenotes hide behind a toggle and show inline; figures go to 90-100% width. [Distill](../entities/distill-pub.md): column widths step at 768/1000/1180px. Red Blob Games: font and column scale fluidly with viewport. Rule: *reflow, don't shrink*; keep text at least about 15px. Measured practice (2026-12-03) qualifies this: the usable interactive pages shrink vector figures to the column and keep body text at 16-19 px; only Reuters reflows into separate phone artboards; shrunk raster art (Alammar) and fixed-width figures (Distill momentum) fail ([exemplar teardowns](exemplar-teardowns.md)).
- Dark mode: Tufte CSS swaps to `#151515`/`#ddd` via `prefers-color-scheme`; 3b1b's `#333333` ground with A-E shade ladders shows the dark-ground palette. No source here tests dark-mode legibility or learning effects.

## Disagreements and tensions
- **Leading**: Butterick 120-145% versus sites at 150-170% (measured: Ciechanowski 1.6, Red Blob Games and Reuters 1.5, Distill 1.55 and 1.7, Pudding 1.7). Craft opinion versus practice; no study read. Note Butterick also rejects modular type scales, so the `--h-scale` token in the design tokens page is not his rule.
- **System fonts vs professional fonts**: Butterick advises against system fonts, Distill uses them. Single-file output favours system stacks (assumption).
- **Staging**: Heer and Robertson find simple staging helps, but heavy staging hurts and in scatter plots staging increased tracking error; "do one thing at a time" is not uniformly good.
- **Colour for identity vs accessibility**: Ciechanowski's red/green/blue inline hues are unsafe for CVD on hue alone and, as text, reach only 2.1-3.5:1 contrast (computed from measured values); Okabe-Ito is safe but less "pretty" (assumption). Reconcile with redundant cues.
- **Hand-drawn vs precise**: sites split by register ([Nicky Case](../entities/nicky-case.md) vs Ciechanowski); no effect on trust or learning measured in the sources read.

## Open questions
- Does matching text colour to figure colour measurably improve comprehension beyond signaling studies? (see [signaling and contiguity](../concepts/signaling-and-contiguity.md))
- Margin notes versus footnotes: any experiment?
- Ideal motion durations for scroll-driven steps (Heer and Robertson tested chart transitions only).
- Does a distinctive look improve learning or only perceived quality?
- Not accessed (after the second fact-check pass): Butterick's font catalogue (only the intro of the font-recommendations page was read), Wong 2011 full text (paywall; the opening paragraph is read), Material motion specs (JS-rendered, empty), Disney principles primary source (only a Wikipedia summary), rendered screenshots of any site, Ciechanowski's figures (both since covered by the [exemplar teardowns](exemplar-teardowns.md), 2026-12-03). Distill's article stylesheet (`styles-article.css`) and parts of Heer and Robertson's related-work and results tables were not read. Resolved in the second pass: the original Okabe-Ito page now loads (dated 2002, revised 2008), Distill layout classes confirmed, all CSS values for Tufte CSS, Ciechanowski, Red Blob Games, 3b1b re-checked against the served files.

## Pages from this strand
[typography](../concepts/typography-for-long-form-reading.md), [layout](../concepts/page-layout-and-figure-width-ladder.md), [colour](../concepts/colour-for-explanation.md), [colour binding](../concepts/semantic-colour-binding.md), [motion](../concepts/motion-and-transition-design.md), [tokens](../concepts/explanation-design-tokens.md), [teardowns](explanation-site-design-teardowns.md), [measured teardowns](exemplar-teardowns.md), entities [Butterick](../entities/matthew-butterick.md), [Heer](../entities/jeffrey-heer.md), [Okabe-Ito](../entities/okabe-ito-palette.md). Compare the adjacent [information design strand](strand-information-design.md).
