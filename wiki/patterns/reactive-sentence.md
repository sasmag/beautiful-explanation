---
title: Reactive sentence
type: pattern
tags: [interaction, reactive-document, tangle, scrubbable-number, accessibility]
sources: [raw/explorable-explanations/victor-tangle.md, raw/explorable-explanations/victor-explorable-explanations.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md]
updated: 2026-12-02
---
# Reactive sentence

Merges "Reactive sentence", "Scrubbable number in prose", "State-generated caption" and "Reactive sentence
with polite atomic live region".

## Intent
Make the numbers in a prose claim draggable so dependent numbers, verdict sentences and the adjacent figure
recompute; the sentence with nothing touched still states the author's case.

## When to use / when not
- Use when a claim depends on quantities a reader would question or that differ between readers (costs,
  rates, doses, budgets, model parameters), and the formula linking them is known.
- Not when the formula is not in the source: every relation must be traceable or flagged; inventing a model
  is the main risk.
- Static fallback: two or three contrasting scenarios side by side.

## How it works
1. Start from a sentence worth reading with its default numbers.
2. Classify quantities: independent (reader-set, with default, range, step), derived (update function), named
   constants (assumptions, exposable later).
3. Put the control on the number itself, visibly marked; no separate form.
4. Write the thresholds where the conclusion flips and the alternative verdict sentences; the verdict is a
   sentence that changes, not a number to interpret.
5. Bind the adjacent figure to the same state; generate its caption from the current values so the figure
   always says in words what it shows.
6. Accessibility: keyboard-operable control; each recomputed sentence lives in an empty-at-load
   `role="status"` region with `aria-atomic="true"` so changes are announced as whole settled sentences.

## Exemplars
- Victor's cookie example and Tangle (https://worrydream.com/Tangle/), "Explorable Explanations"
  (https://worrydream.com/ExplorableExplanations/).
- [Red Blob Games](../entities/red-blob-games.md) scrubbable numbers and state-generated captions in line drawing
  (https://www.redblobgames.com/making-of/line-drawing/).

## Evidence
- Design rationale, not experiment: [reactive document](../concepts/reactive-document.md) (shows dependency
  and sensitivity; "a spreadsheet is not an explanation", Victor, verified); [Tangle](../entities/tangle.md).
- Hohman et al. report personalisation can raise engagement and learning (study not identified)
  ([reactive document](../concepts/reactive-document.md)).
- Interaction is a cost; the untouched paragraph must stand alone ([interaction as a cost](../concepts/interaction-as-a-cost.md)).
- Live-region contract: [accessible interactive figures](../concepts/accessible-interactive-figures.md).

## Generating it from text
Extract every quantity; classify; recover the formula (ask or mark "(assumption)"); compute thresholds and
write the alternative phrasings; output the paragraph with bound spans plus an update function and unit
tests at the thresholds. Keep adjustable values to the two or three a reader would plausibly question.

## Fits
Interactive HTML: native. Static: scenario table or two to three scenario sentences. Slides: one scenario per
build.

## Related patterns
[Input-output figure](input-output-figure.md) · [Linked dual view](linked-dual-view.md) ·
[Slider becomes axis](slider-becomes-axis.md)
