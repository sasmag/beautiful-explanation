---
title: Accessible interactive figures (sliders, drag handles, live results, navigable charts, scrollytelling)
type: concept
tags: [accessibility, interactive, keyboard, aria, scrollytelling, reactive-document, sonification]
sources: [raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md, raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/accessible-and-inclusive-explanations/olli-and-data-navigator.md, raw/accessible-and-inclusive-explanations/highcharts-accessibility-and-sonification.md]
updated: 2026-12-02
---
# Accessible interactive figures

**Principle.** Every interaction an explanation offers must work with keyboard and single pointer, announce its result as
text, and degrade to a static reading of the same content. Most of this is achieved by using native or standard
controls rather than custom ones ([Chartability](../entities/chartability.md) lists "custom controls override assistive-technology controls" as critical).

## Contracts for the three common controls
1. **Slider** ([ARIA APG slider pattern](../../raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md)):
   `role="slider"` with `aria-valuenow/min/max`; keys Left/Down -1 step, Right/Up +1, Home/End min/max, PageUp/Down larger
   steps; focus on the thumb; label by a visible label; add `aria-valuetext` when the number alone is unfriendly
   ("3 minutes of 10", "Monday"). Simplest route: a native `<input type="range">` with a visible `<output>`.
   Caveat from APG: touch-based assistive tech may not produce the key events; test on touch.
2. **Drag handle** (WCAG 2.5.7, AA): anything done by dragging must also work with single clicks or taps, e.g. click on
   the track, or a number input beside it. Keyboard support alone does not satisfy it. For explorables with draggable
   points, add numeric fields or step buttons (assumption: this is what Tangle-style number scrubbing needs too).
3. **Recomputed text** (live region, MDN): the output in a [reactive document](reactive-document.md) should sit in an
   element with `aria-live="polite"` (use `role="status"`), created **empty before** its first update; `aria-atomic="true"`
   so the whole sentence is read ("The set year is: 1990"), not the changed digit. Debounce: while a user holds a slider,
   announce the settled value (MDN notes fast updates announce only the final one under polite). Announcements are plain
   text; do not put links in the region. Use `assertive` only for errors.

## Navigable charts instead of 200 tab stops
Chartability: one tab stop at the chart root, then a way in, not one stop per mark; focus mirrors hover; Enter/Space
mirror click; focus indicator at least 2 px and 4.5:1; targets at least 24x24 px; brushing and zooming need standard-UI
alternatives. [Olli and Data Navigator](../entities/olli-and-data-navigator.md) supply the structure: a tree whose root is
the summary, branches for encodings and for **annotations**, lateral moves between facets. For explanation, put the
author's annotations on their own branch so a reader can follow the argument or the data (see
[annotation layer](annotation-layer.md)). Highcharts' accessibility module delivers keyboard navigation and a
data-table view with almost no configuration if titles, axis titles and series names exist.

## Scrollytelling with screen readers and zoom
What the sources say: Chartability treats scroll-driven experiences as a failure unless they can be altered ("optional",
"next" button for keyboard users), and WCAG 2.3.3 separates scroll itself (allowed) from added scroll-linked motion
(parallax; not allowed unless it can be disabled). Not found in this strand: any empirical study of screen-reader
behaviour in scrollytelling (gap). Mechanical rules (assumption, from the above):
- Steps are ordinary DOM text in reading order; the sticky graphic is `aria-hidden` unless it has its own description,
  and each step carries its description as text (the `altText` field in the [steps-as-data](steps-as-data.md) schema).
- No scroll-jacking; scroll position never required for keyboard operation: provide Next/Previous buttons and honour
  arrow keys; a step must be reachable by focus.
- At 200% zoom or narrow width the layout falls back to **stacked** (each step followed by its static figure) - same
  fallback that [scroller vs stepper](scroller-vs-stepper.md) argues for on mobile.
- Reduced motion: switch transitions to cuts ([motion](motion-and-transition-design.md)).

## Does steps-as-data give a linear fallback for free?
Largely yes, as a design consequence rather than a documented feature. Steps as data are an ordered list of full states
with text and a per-step alt text, so a no-JS or reduced-mode renderer can emit: step text, then static figure with
caption and long description, repeated in order. Two caveats: (1) the Reuters schema's `altText` is a short description,
so complex steps need a longer description field; (2) a step-diff ("what changed") description requires the author
to write it. This inference was not checked against any newsroom's actual fallback (assumption).

## Sonification
Highcharts ships sonification (`toggleSonify`, duration, sequential or simultaneous tracks) and NASA Chandra publishes
data sonifications. The Highcharts page claims, without citing a study, that blind and low-vision users find it useful
for overviews of trends and outliers. No evidence was found in this strand that sonification helps *explanation*. Treat
as optional exploration support, never the sole channel (assumption).

## Generating it from text
Emit native controls, wire a labelled status element to each computed sentence, add a numeric alternative for any drag,
keep a `<noscript>`/static twin, and run the [checks](accessibility-checks-for-generated-explanations.md).

## Fits
Interactive HTML only; the static and slide formats need the fallback path ([describing figures](describing-explanatory-figures.md)).
