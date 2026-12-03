---
title: Reactive sentence
type: pattern
tags: [interaction, reactive-document, tangle, scrubbable-number, accessibility]
sources: [raw/explorable-explanations/victor-tangle.md, raw/explorable-explanations/victor-explorable-explanations.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/red-blob-and-distill-hexagons.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md]
updated: 2026-12-03
---
# Reactive sentence

Merges "Reactive sentence", "Scrubbable number in prose", "State-generated caption" and "Reactive sentence
with polite atomic live region". Includes the **action-link** variant: a clickable phrase in the prose sets the
adjacent figure to the state the phrase names.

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
6. **Action-link variant** (cheaper, no formula needed): wrap the phrase that names a state ("eccentricity is 0",
   "running behind", "satellite 2") in a button styled as a link that sets the figure to that state. The prose can
   then stage the exact moment it talks about instead of asking the reader to find it with a slider. Style it
   differently from external links (Ciechanowski: ochre underline; our default: dashed underline in the text colour).
7. Accessibility: keyboard-operable control; each recomputed sentence lives in an empty-at-load
   `role="status"` region with `aria-atomic="true"` so changes are announced as whole settled sentences.

## Exemplars
- Victor's cookie example and Tangle (https://worrydream.com/Tangle/), "Explorable Explanations"
  (https://worrydream.com/ExplorableExplanations/).
- [Red Blob Games](../entities/red-blob-games.md) scrubbable numbers and state-generated captions in line drawing
  (https://www.redblobgames.com/making-of/line-drawing/).
- Action links, measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Ciechanowski's GPS has 30 ochre in-prose links (`a.link_button`,
  `rgb(202,152,57)`) that put the figure into the named state; Watch has 4 and Engine 6 (global pause, "90° turn")
  ([GPS](../../raw/exemplar-teardowns/ciechanowski-gps.md), [Watch](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md),
  [Engine](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md), https://ciechanow.ski/gps/). Red Blob Games puts toggle
  buttons inside sentences: "flat top" / "pointy top" switches every hexagon diagram (11 buttons), and A*'s
  "made of graph nodes and edges" switches the map's representation ([hexagons](../../raw/exemplar-teardowns/red-blob-and-distill-hexagons.md),
  [A*](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md)). samwho's `<s-coderef>` buttons highlight a code line
  ([hashing](../../raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md)). Polygons' bias slider carries a live sentence ("i'll move if
  less than 33% of my neighbors are like me") ([raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)).

## Evidence
- Design rationale, not experiment: [reactive document](../concepts/reactive-document.md) (shows dependency
  and sensitivity; "a spreadsheet is not an explanation", Victor, verified); [Tangle](../entities/tangle.md).
- Hohman et al. report personalisation can raise engagement and learning (study not identified)
  ([reactive document](../concepts/reactive-document.md)).
- Interaction is a cost; the untouched paragraph must stand alone ([interaction as a cost](../concepts/interaction-as-a-cost.md)).
- Live-region contract: [accessible interactive figures](../concepts/accessible-interactive-figures.md).

## Generating it from text
For action links: list the figure states the step needs, find the phrase in the prose that names each, and bind
the phrase to a `setState(name)` call; every state reachable by link must also be reachable by keyboard.
For scrubbable numbers: extract every quantity; classify; recover the formula (ask or mark "(assumption)"); compute thresholds and
write the alternative phrasings; output the paragraph with bound spans plus an update function and unit
tests at the thresholds. Keep adjustable values to the two or three a reader would plausibly question.

## Fits
Interactive HTML: native. Static: scenario table or two to three scenario sentences; action links become a
small-multiple row of the named states. Slides: one scenario per build.

## Related patterns
[Input-output figure](input-output-figure.md) · [Linked dual view](linked-dual-view.md) ·
[Slider becomes axis](slider-becomes-axis.md)
