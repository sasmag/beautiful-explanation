---
title: Tangle
type: entity
tags: [tool, reactive-document, javascript, explorable-explanations]
sources: [raw/explorable-explanations/victor-tangle.md, raw/explorable-explanations/victor-explorable-explanations.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md]
updated: 2026-12-02
---
# Tangle

JavaScript library by [Bret Victor](bret-victor.md) for [reactive documents](../concepts/reactive-document.md)
(https://worrydream.com/Tangle/, source https://github.com/worrydream/Tangle). Tagline:
"explorable explanations made easy". The home page and Getting Started guide were read in full.

## Model
A Tangle binds a DOM subtree to a model object with two functions:

- `initialize` - sets the independent variables (the ones a reader may change).
- `update` - recomputes every derived variable; runs whenever anything changes.

In the HTML, `data-var="name"` on an element displays a variable; a class decides how it behaves
(`TKAdjustableNumber` = drag to change, `TKNumberField` = type); `data-format` gives printf-style
formatting. Classes can also render plots or choose between alternative phrases.

## Authoring steps (from the guide)
1. Write the sentence with real numbers ("When you eat 3 cookies, you consume 150 calories.").
2. Identify which parts vary.
3. Decide which are inputs and which are derived.
4. Wrap them in spans; write `initialize` and `update`.
5. Name the constants (`caloriesPerCookie`) so they can later become adjustable without touching code.
6. Choose formats so derived values are not over-precise.

## What the bundled examples show beyond number substitution
- **Conditional prose**: in the Proposition 21 example one of four verdict sentences is displayed
  depending on the computed budget; words flip too ("collect an extra" / "lose"; "rise" / "fall").
- **Switchable assumptions**: toggles in the sentence change the basis of the calculation
  (taxpayers vs vehicle registrations; free admission for payers vs everyone).
- **Dragging on a plot**: the filter example lets the reader drag parameters directly on
  frequency-response curves, with an "Unstable" flag.

## Limits
Tangle supplies bindings, not design: which numbers deserve to be adjustable, and what range is
meaningful, is the author's judgement. Hohman et al. make the same point about the later tool Idyll
(it "encodes no knowledge" of what helps learning). The repository appears unmaintained
(assumption, from its age and structure).

## Use for this wiki
The initialize/update split is a convenient intermediate representation for generating reactive
prose from text; a modern implementation needs only a few lines of plain JavaScript (assumption).
