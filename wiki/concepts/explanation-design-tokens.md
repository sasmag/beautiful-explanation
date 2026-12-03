---
title: Explanation design tokens (a reproducible style system)
type: concept
tags: [design-system, tokens, css, aesthetics, generation, ai-look]
sources: [raw/aesthetics/butterick-practical-typography.md, raw/aesthetics/tufte-css-source.md, raw/aesthetics/red-blob-games-css.md, raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/3b1b-manim-palette-and-site.md, raw/aesthetics/okabe-ito-palette.md, raw/aesthetics/heer-robertson-2007-animated-transitions.md, raw/aesthetics/explanation-site-css-survey.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md]
updated: 2026-12-03
---
# Explanation design tokens

**Why.** The admired sites are not hand-styled element by element; each reduces to a handful of variables ([Red Blob Games](../entities/red-blob-games.md) literally: measure, hue, line-height). An LLM that emits *tokens plus semantic markup* gets consistency for free, and the token set is the place to be deliberately non-generic ([distributional convergence](distributional-convergence-and-the-ai-look.md)).

## Superseded by the measured default (2026-12-03)
Browser teardowns of 16 admired pages ([exemplar teardowns](../syntheses/exemplar-teardowns.md)) gave measured values for most of these tokens. The proposed default now lives on [page system from tokens](../patterns/page-system-from-tokens.md#default-token-set-derived-from-the-teardowns). The main changes from the starter set below:
- Body in one sans family (IBM Plex Sans at 18-19.2 px, leading 1.6, as measured on Ciechanowski), with a serif-body variation (Newsreader, 20 px, leading 1.5, as measured on Reuters). The starter set's Source Serif 4 body plus Plex/Inter UI pairing was not observed on any measured page.
- Measure as a column width in em (about 35em for 66-72 characters per line) rather than a character count.
- Okabe-Ito hues as contrast-gated ladders (mark at least 3:1, text at least 4.5:1, tint), computed on #F8F8F8, which fixes the two hues that failed below.
- Links in the text colour with an underline, so no bound hue is spent on links.
- Figure width classes as multiples of the column (0.64 / 1.0 / 1.4 / full), taken from the measured pages.

## Earlier starter set (2026-12-02; synthesised from the sources; values are our synthesis, assumption where not quoted)
```css
:root {
  /* type */
  --font-body: "Source Serif 4", Georgia, serif;        /* 3b1b site uses Source Serif 4 */
  --font-ui:   "IBM Plex Sans", "Inter", system-ui, sans-serif; /* Ciechanowski pairing */
  --font-mono: "Roboto Mono", Consolas, monospace;
  --measure-ch: 66;                 /* Red Blob Games; Butterick 45-90 */
  --size: 1.2rem;                   /* Butterick 15-25px; Ciechanowski 1.2em */
  --leading: 1.5;                   /* Butterick 1.2-1.45; sites use 1.5-1.6 */
  --h-scale: 1.25;                  /* few levels, small steps; our choice. Butterick wants small increments but explicitly rejects modular scales */
  /* space */
  --unit: calc(var(--size) * var(--leading));   /* one line = rhythm unit (RBG) */
  /* colour: neutral ground, 1 ink, <=5 bound hues */
  --ground: #F8F8F8; --ink: #444; --ink-soft: #666;     /* Ciechanowski values */
  --c1: #0072B2; --c2: #D55E00; --c3: #009E73; --c4: #CC79A7; --c5: #E69F00; /* Okabe-Ito */
  /* motion */
  --dur-micro: 150ms; --dur-step: 1000ms; --ease: ease-in-out;  /* Heer & Robertson ~1s/stage */
}
@media (prefers-color-scheme: dark) {
  :root { --ground: #151515; --ink: #ddd; }   /* [Tufte CSS](../entities/tufte-css.md) dark values */
}
@media (prefers-reduced-motion: reduce) { :root { --dur-step: 0ms; } }
```
Contrast-check `--ink` on `--ground` and each `--c*` on the ground (4.5:1 text, 3:1 marks) before shipping ([WCAG](../../raw/aesthetics/wcag-contrast-minimum.md)); Okabe-Ito yellow and orange need dark outlines on light ground. Computed on `#F8F8F8`: `--c4` reddish purple is 2.9:1 and `--c5` orange 2.1:1, both below 3:1 for marks; `--c1` blue 4.9, `--c2` vermillion 3.6 and `--c3` bluish green 3.2 pass. `--ink` `#444` is 9.2:1 and `--ink-soft` `#666` 5.4:1.

## Layout tokens
Width classes `column | wide | full | margin` ([layout page](page-layout-and-figure-width-ladder.md)); caption style one rule; one image frame treatment.

## Per-topic variation (to avoid sameness)
Red Blob Games varies a single `--hue` per page; [Seeing Theory](../entities/seeing-theory.md) tints each chapter ([teardowns](../syntheses/explanation-site-design-teardowns.md)). Choose *one* variation axis (hue, typeface pairing or ground) per topic, keep the rest fixed. Spend personality in one place (see the "one bold choice" advice in [AI look](distributional-convergence-and-the-ai-look.md)).

## Hand-drawn vs precise register
Pick one register per page and keep illustration style consistent (stroke width, corner radius, palette). Nicky Case-style handwriting suits models and games; precise vector suits measurements ([hand-drawn style](hand-drawn-style.md)).

## Generating it from text
1. Classify the content (mechanism, data, concept) and audience; pick register and the variation axis. 2. Emit tokens. 3. Emit semantic markup with `width` and colour-binding classes. 4. Run checks: measure in range, contrast, category count, reduced-motion path ([evaluating generated explanations](evaluating-generated-explanations.md)).
