---
title: Reactive document
type: concept
tags: [explorable-explanations, interactive-html, technique, prose]
sources: [raw/explorable-explanations/victor-tangle.md, raw/explorable-explanations/victor-explorable-explanations.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md]
updated: 2026-12-02
---
# Reactive document

Prose in which some values are inputs the reader can change and others are outputs that recompute
immediately. Introduced by [Bret Victor](../entities/bret-victor.md) (*Ten Brighter Ideas?*, dated March 29, 2010 on the page;
*Explorable Explanations*, 2011) and packaged as the library [Tangle](../entities/tangle.md).

## The idea in one example
Static: "When you eat 3 cookies, you consume 150 calories. That's 7% of your recommended daily
calories." True, but it "only applies directly to those few readers who eat 3 cookies a day".
Reactive: the 3 is draggable; 150 and 7% follow. Each reader makes the sentence about themselves.

## Anatomy
- **Independent variables** - what the reader may set. Each has a default (the author's claim), a
  sensible range and a step.
- **Derived variables** - computed from the others by an update function.
- **Named constants** - assumptions that are fixed for now but named, so they can be exposed later.
- **Conditional phrases** - words and whole sentences that switch at thresholds: "collect an extra"
  vs "lose", or one of four verdict sentences depending on whether a budget is insufficient,
  sufficient, more than sufficient, or in surplus.
- **Switchable assumptions** - categorical choices embedded in the sentence (who pays, who benefits).
- Optionally a small chart bound to the same variables.

## Why it explains better than the static sentence
- It shows the *dependency*, not just one point of it: the reader finds out how sensitive the
  conclusion is to each assumption, and where it flips.
- It differs from a spreadsheet in that an author interprets the model in prose: "a spreadsheet is not
  an explanation. It is merely a dataset and model; it cannot be read" (Victor, verified).
- It exposes the model behind a claim to checking. Victor's civic example: if both sides of a ballot
  proposition published reactive analyses, readers could compare models instead of soundbites.
- It stays a readable text. With nothing touched it is an ordinary paragraph stating the author's
  case; the interaction is optional depth ([Interaction as a cost](interaction-as-a-cost.md)).
- It personalises: Hohman et al. report that personalised content has been shown to increase
  engagement and learning (study not identified in our notes).

## Design rules (derived from the Tangle guide and examples)
1. Start from a sentence that is worth reading with its default numbers.
2. Make adjustable only what a reader would plausibly question or what differs between readers.
3. Put the control *on the number itself*, in the sentence - no separate form.
4. Format outputs to the precision the argument needs.
5. Let the verdict be a sentence that changes, not a number the reader has to interpret.
6. Mark adjustable values visibly and consistently (Tangle underlines them; assumption from
   convention, the styling was not inspected).

## Generating it from text
Extract every quantity in the passage; classify as input, derived, or constant; recover the formula
linking them (ask for it or mark it as an assumption if the text does not state it); find the
thresholds at which the text's conclusion would change and write the alternative phrasings. Output:
the paragraph with bound spans plus an update function. Risk: inventing a model the source does not
support - every formula must be traceable to the text or flagged.

## Fits
Interactive HTML: native. Static: show two or three contrasting scenarios side by side (assumption).
Slides: one scenario per build step (assumption).

Related: [Explorable explanation](explorable-explanation.md), [Ladder of abstraction](ladder-of-abstraction.md)
(a reactive value is a control at the lowest rung; a chart of the output against that value is the
next rung).
