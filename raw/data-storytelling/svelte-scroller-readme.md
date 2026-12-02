---
title: svelte-scroller README
author: Svelte project (sveltejs organisation)
year: not stated
url: https://github.com/sveltejs/svelte-scroller
type: docs
accessed: 2026-12-02
fetched: full
---
Access note: README read from raw.githubusercontent.com/sveltejs/svelte-scroller/master/README.md. The
linked REPL demo was not reachable.

## Summary
A minimal scroller component for Svelte. It formalises the scroll-driven layout as two slots: a
`background` that stays fixed and a `foreground` made of sections that scroll over it. Reuters' ScrollerBase
is described in Reuters' own docs as a Svelte 5 version of it.

## Key points
- Exactly one `slot="background"` and one `slot="foreground"` element are required.
- Parameters: `top` and `bottom` (viewport proportions between which the background is fixed), `threshold`
  (default 0.5; the line a section must cross to become active), `query` (selector for sections, default
  `section`), `parallax` (default false).
- Bindable state: `index` (active section), `offset` (0 to 1, how far the active section has passed the
  threshold), `progress` (0 to 1 over the whole foreground), `count` (number of sections).
- On parallax the README warns that the effect "can be unpleasant for people with high motion sensitivity,
  so use it advisedly".

## Why it matters for this wiki
Together with Scrollama it shows that practitioners converged on the same tiny state model for scroll
stories: an active index, a within-step offset, and an overall progress value. Discrete changes hang off
`index`; continuous ones (a camera move, a morph) hang off `offset` or `progress`. The motion-sensitivity
warning is a rule for generated pages: no parallax by default.
