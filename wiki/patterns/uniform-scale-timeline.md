---
title: Uniform-scale timeline
type: pattern
tags: [visual-form, time, history, narrative, non-stem, static]
sources: [raw/non-stem-and-professional-explanation/wikipedia-chart-of-biography.md, raw/non-stem-and-professional-explanation/rosenberg-grafton-cartographies-of-time-secondary.md, raw/non-stem-and-professional-explanation/passera-2017-flowcharts-swimlanes-timelines.md, raw/other-traditions-and-critiques/french-tv-explainers-wikipedia-fr.md]
updated: 2026-12-02
---
# Uniform-scale timeline

Covers "Chronograph of simultaneity"; adds scenario tracks from Passera.

## Intent
For history and other sequences, draw durations (lives, periods, reigns, phases) as bars on one uniform
time scale in category bands, so that overlap, simultaneity and gaps become visible; state the selection
rule; annotate the one overlap the reader should notice.

## When to use / when not
- Use when the point is simultaneity or overlap ("who was alive at the same time", "what else was
  happening") or durations, which prose cannot show.
- If the text only narrates sequence, a numbered list may suffice.
- Alternative layouts are legitimate for cyclic, nested or political structures; the single evenly scaled
  axis is a convention, not a default.
- For professional scenarios, the axis can be "stage" rather than calendar time, one track per possible
  path (how a contract can end).

## How it works
1. Extract events with dates, durations, category and uncertainty.
2. One uniform scale; bars for durations; bands for categories (a second axis); empty space is information.
3. Mark uncertain dates visibly (e.g. faded ends).
4. State the editorial filter (Priestley: fame, not merit).
5. Highlight the period under discussion; one annotation states the overlap
   ([annotate the finding](annotate-the-finding.md), [accent on grey](accent-on-grey.md)).

## Exemplars
- Joseph Priestley's *A Chart of Biography* (1765): about 2,000 lives as lines, 1200 BC-1800 AD, in six
  category bands (https://en.wikipedia.org/wiki/A_Chart_of_Biography).
- Rosenberg and Grafton's *Cartographies of Time* surveys earlier and alternative forms (review only).

## Evidence
- No comprehension measurement for chronographs was found; Priestley's popularity is historical testimony
  ([timelines and chronographics](../concepts/timelines-and-chronographics.md)).
- Timelines were one of three diagram types in Passera's guide that made professionals faster and more
  accurate ([process and procedure diagrams](../concepts/process-and-procedure-diagrams.md)).
- History-video explainers were not researched; nothing claimed.

## Generating it from text
Extract an event table {label, start, end, category, uncertainty, source}; decide the job (sequence vs
simultaneity) before drawing; compute the scale in code; never invent dates (leave unknown ends open and
marked). Include the selection rule as a caption line.

## Fits
Static: native. Slides: build bands one at a time, then highlight the overlap. Interactive: hover a bar for
details; brush to zoom a period.

## Related patterns
[Swimlane and step list](swimlane-and-step-list.md) · [Small multiples with shared scale](small-multiples-shared-scale.md) ·
[Form from the question](form-from-the-question.md)
