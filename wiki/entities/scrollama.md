---
title: Scrollama
type: entity
tags: [tool, scrollytelling, javascript, library]
sources: [raw/data-storytelling/scrollama-readme.md, raw/data-storytelling/goldenberg-2017-how-to-implement-scrollytelling.md, raw/data-storytelling/pudding-scrollytelling-sticky.md, raw/data-storytelling/svelte-scroller-readme.md, raw/data-storytelling/pearce-2016-chart-diary-and-tools.md]
updated: 2026-12-02
---
# Scrollama

Scrollama is a small open-source JavaScript library for
[scrollytelling](../concepts/scrollytelling.md), written by Russell Goldenberg of
[The Pudding](the-pudding.md) and announced in November 2017; the repository now lives under the account
`russellsamora`. Repository:
https://github.com/russellsamora/scrollama (README version 3.2.0 at access).

## What it does

It watches an ordered set of "step" elements and reports when each crosses a trigger line in the viewport.
Nothing more: no animation, no layout, no pinning.

- `setup({ step, offset, progress, ... })`: `offset` is the trigger line (default 0.5, the middle of the
  viewport), as a 0-1 fraction or in pixels.
- `onStepEnter` / `onStepExit` receive `{ element, index, direction }`, direction "up" or "down".
- `onStepProgress` receives 0-1 progress through the active step.
- Per-step `data-offset` attributes override the trigger line.

It uses IntersectionObserver instead of scroll events, for performance.

## Design choices that teach something

- **Monitor, never hijack.** The library cannot alter scrolling; it only observes it. That is the line
  between scrollytelling and scrolljacking in Goldenberg's definition.
- **Pinning left to CSS.** Since version 2.0 the README sends authors to `position: sticky` for the fixed
  graphic.
- **Direction is first-class.** Every callback says whether the reader is going up or down, because every
  step must be reversible.
- **Mobile caveats in the docs.** Avoid `vh` units; a "mobile pattern" example uses a pixel offset so the
  trigger does not jump when the scroll direction changes.

## Relatives

- graph-scroll.js (Adam Pearce): D3 plugin; dispatches `active` as text sections scroll into view and
  handles the fixed graphic itself.
- svelte-scroller: background/foreground slots with bindable `index`, `offset`, `progress`; the basis of
  Reuters' ScrollerBase.
- Named in the README as alternatives: GSAP ScrollTrigger, Waypoints, ScrollMagic, ScrollStory, enter-view.

## Who uses it

The README's "in the wild" list names stories from ProPublica, The Pudding, Politico, The Washington Post,
Vox, The Wall Street Journal, Science, elDiario.es and Stuff, plus individual authors.

## Relevance for generated explanations

A generated single-file page does not need the library; an IntersectionObserver on the step elements plus
CSS sticky is a few lines (assumption about effort). What is worth copying is the contract: ordered steps,
a trigger line, enter/exit with direction, optional progress
([Steps as data](../concepts/steps-as-data.md)).
