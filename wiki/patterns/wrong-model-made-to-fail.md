---
title: Wrong model made to fail
type: pattern
tags: [strategy, misconceptions, refutation, conceptual-change, all-formats]
sources: [raw/learning-science/schroeder-kucera-2022-refutation-text-meta-analysis.md, raw/visual-math-craft/muller-2008-misconceptions-in-multimedia.md, raw/learning-science/refutation-text-meta-analyses-and-conceptual-change.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/setosa-explained-visually.md, raw/data-storytelling/rosling-presentation-technique-secondary.md, raw/other-traditions-and-critiques/gapminder-dollar-street.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md]
updated: 2026-12-03
---
# Wrong model made to fail

Merges "Wrong model made to fail", "Familiar story and its gap", "Expectation, then data", "Wrong model
drawn beside the right one", "Did-you-notice contrast" and the refutation half of "Predict, reveal,
refute".

## Intent
Where readers already hold a plausible but wrong or insufficient model, voice that model fairly, show a
concrete case in which it predicts wrongly, say explicitly that it is wrong (and why it is tempting), and
then give the correct model tied to that point of failure.

## When to use / when not
- Use when a documented or very likely misconception exists: everyday physics, statistics, stereotypes
  about countries, folk explanations of technology, "the usual explanation".
- A gentler form for insufficient rather than wrong pictures: "the familiar story is not wrong, but it
  cannot explain X".
- Do not invent a strawman for topics where readers have no prior model (much abstract mathematics);
  it wastes attention (assumption from [misconceptions first](../concepts/misconceptions-first.md)).
- Do not use a fabricated misconception; mark generated ones as hypotheses unless sourced.

## How it works
1. State the wrong model as the reader would: a quote, a character in a dialogue, or the reader's own
   prediction ([predict, then reveal](predict-then-reveal.md)).
2. Grant what it gets right.
3. Show a case, measurement or picture where it predicts the wrong thing. Draw the wrong model in the
   same visual language as the right one, in aligned panels "what people expect / what happens", clearly
   marked as wrong.
4. Say plainly that the common idea is wrong, and why it is tempting.
5. Give the right model, anchored on the failure case; the explanation is the repair.

Variants: **familiar story and its gap** ([Distill](../entities/distill-pub.md) momentum: the heavy-ball picture "isn't wrong" but
cannot explain what follows); **naive model beside real data** (Setosa: independent coin flips fail to
look like real weather; ask the reader to spot the difference before naming the Markov chain);
**expectation, then data** (Rosling asks the audience what they believe before showing the data);
**dialogue** (one voice holds the misconception, the other works through it).

## Exemplars
- https://distill.pub/2017/momentum/ (familiar story and its gap).
- https://setosa.io/ev/ (Markov chains: coin flips vs weather).
- Gapminder Dollar Street replaces national stereotypes with photos of the same object across incomes
  (https://www.gapminder.org/dollar-street).
- Sanderson's hook: the falling pitch of an approaching plane is commonly attributed to the Doppler
  effect, which cannot be right ([motivation](../concepts/motivation-macro-and-micro.md)).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): the Momentum prose voices the heavy-ball story and says it "isn't wrong, but it fails
  to explain many important behaviors of momentum" ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md)). samwho's Hashing
  shows a "hash function" that always returns 0 as useless, then lets stringSum look fine on sequential numbers before
  it fails with over 90% collisions on three datasets ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md)). Setosa contrasts
  real weather with a coin-flip simulation and asks "Did you notice ...?" ([raw](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md)).
  Ciechanowski attaches a hand to the barrel and it "spins way too fast" ([raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md)).

## Evidence
- Muller (2008, 364 students; abstract-level): refutation and dialogue videos produced the largest gains,
  effect sizes 0.79 and 0.83 against plain exposition; the clear exposition raised confidence but barely
  moved answers, and the misconception videos were rated more confusing
  ([misconceptions first](../concepts/misconceptions-first.md)).
- Refutation-text meta-analysis (Schroeder and Kucera 2022, read in full): g = 0.41 [0.30, 0.51] over 44
  comparisons, g = 0.28 after trim-and-fill; text-based, mostly science topics, no significant moderator (adding
  images did not help); only two studies tested after more than a month. A pre-registered analysis of 76 studies
  reported a consistent advantage (snippet-level) ([refutation text and conceptual change](../concepts/refutation-text-and-conceptual-change.md)).
- Chi: misconceptions differ in kind; only false beliefs yield to simple refutation; flawed mental models
  and category mistakes need more (same page).
- Felt clarity is not learning ([critiques of the explainer canon](../concepts/critiques-of-the-explainer-canon.md)).
- Open: whether stating a misconception can entrench it for some readers was not addressed in the sources.

## Generating it from text
The input rarely contains the misconception. Generate candidate wrong beliefs for the stated audience,
keep only documented ones (concept inventories, FAQs, the source itself) or label them "(assumption)";
for each, find or construct a case where it fails and verify the failure is real (compute it). Emit: wrong
model sentence, why-tempting sentence, failure case spec, correct model sentence, and a two-panel figure
spec with identical encodings.

## Fits
All. Interactive: let the reader run the wrong model and see it fail. Static: aligned two-panel figure.
Slides: "what most people think" slide, "what happens" slide, "why" slide.

## Experiment notes (2026-12)

This project's own observations from four generated pages, two model reviews each and simulated readers; no human reader yet ([experiment README](../../experiments/2026-12-first-four/README.md)). Every page made at least one documented or planned misconception fail, and the reviewers passed B6
("misconception confronted") on all four pages in at least one review. Two observations concern order:

- **Skim-first rewriting can break a refutation.** A polish pass moved each paragraph's key sentence to the front, which
  put the correct rule before the belief in legislation s3 and Kanban scene 3; both second reviewers said this weakened
  the refutation, and both were reverted, with the heading stating the rule so a skimmer still gets it
  ([legislation](../../experiments/2026-12-first-four/german-federal-legislation/critique.md), fix 9; [Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md), fix 9).
- **A first sentence that voices the belief reads as the page's claim to a skimmer.** On the heat-pump page the sentence
  after the first figure said a heat pump "makes heat from electricity" (M1), so a skim would keep it; it now follows the
  correct statement ([heat pump](../../experiments/2026-12-first-four/heat-pump/critique.md), section 3). Voicing the belief as a belief ("It feels as if ...") is the
  cheaper fix (assumption).
- **Simulated misconception holders** accepted the correction where the page met their belief and kept it elsewhere
  (heat pump M1 at the compressor; Kanban M1 as "pace sets time"), and on legislation the M2 holder gave right answers
  on every objection-side item, so the items could not see whether M2 survived
  ([testing explanations with simulated readers](../processes/testing-explanations-with-simulated-readers.md)).

## Related patterns
[Predict, then reveal](predict-then-reveal.md) · [Contrasting cases](contrasting-cases.md) ·
[Flaw-and-fix path](flaw-and-fix-path.md) · [Test with questions, not ratings](test-with-questions-not-ratings.md) ·
[Mistake gallery and error-framed practice](mistake-gallery-and-error-framed-practice.md) (errors of action rather than of understanding)
