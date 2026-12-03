---
title: Progressive disclosure
type: concept
tags: [explanation-structure, layering, interaction, nng, levels]
sources: [raw/explanation-structure/nng-inverted-pyramid-and-progressive-disclosure.md, raw/explanation-structure/minto-pyramid-principle.md, raw/explanation-structure/wired-5-levels-format.md]
updated: 2026-12-02
---
# Progressive disclosure

Show the little that most readers need first; keep the rest one deliberate step away. The term
comes from interface design, where Nielsen Norman Group define it as deferring advanced or rarely
used features to a secondary screen so that the primary one is easier to learn and less error-prone
([note](../../raw/explanation-structure/nng-inverted-pyramid-and-progressive-disclosure.md);
secondary sources only).

## The rules attributed to NN/g (rule 3 confirmed against an excerpt of the article; rules 1 and 2 unverified)

1. **Get the split right.** The first level must contain what most people need most of the time.
   If readers routinely have to open the second level, the split is wrong.
2. **Make the next level obvious.** A clearly labelled control that says what is behind it.
3. **Two levels, rarely more.** NN/g: beyond two levels designs typically have low usability because users get lost; with three or more levels needed, simplify the design.
4. **Staged disclosure is different**: a fixed linear sequence of steps (a wizard). In explanation
   terms that is a stepper or [progressive construction](progressive-construction.md), where
   everyone sees everything, in order.

## In explanation

Progressive disclosure is the time-and-space version of two ordering principles: importance
([inverted pyramid](answer-first-structures.md)) and logical depth (the lower levels of a
[Minto tree](answer-first-structures.md)). Typical splits:

| First level | Second level |
|---|---|
| the claim and one figure | derivation, proof, data, method |
| plain-language sentence | the technical term and formal definition |
| the common case | edge cases and exceptions |
| the simplified model, flagged | the correction ([flagged simplification](flagged-simplification.md)) |
| what it does | how it is implemented |

The interactive mechanisms - tooltips, expandable sections, stretchtext, footnotes, zoom - are
covered under [details on demand](details-on-demand.md) and
[visual information-seeking mantra](visual-information-seeking-mantra.md). In static media the
equivalents are margin notes, boxes, appendices and backup slides.

## What the explanation literature adds to the UI rule (assumption, synthesis)

- **The first level must be a complete explanation**, not a teaser: a reader who never expands
  anything should leave with a correct skeleton
  ([illusion of explanatory depth](illusion-of-explanatory-depth.md) on skeletons).
- **Never hide a step of the main causal chain.** Hidden content should be elaboration (more
  detail on a node), not a missing link between nodes. A collapsed step produces exactly the
  "then somehow" gap.
- **Hidden content is mostly unread.** Interaction has a cost and many readers do not interact
  ([interaction as a cost](interaction-as-a-cost.md), [cost of interactivity](cost-of-interactivity.md)).
  Anything essential belongs at level one.
- **Disclosure by reader, not only by click.** A level switch chosen once ("new to this / know the
  basics / expert") changes the whole page; see [levels of explanation](levels-of-explanation.md).
  It answers the [expertise reversal effect](expertise-reversal-effect.md): support that helps
  novices can be removed for experts.

## Generating it from text

Tag every statement in the input as *spine* (needed to follow the main line), *elaboration*,
*qualification* or *evidence*. Level one = spine plus the single most important qualification.
Everything else attaches to the spine node it elaborates and is rendered behind a labelled control
there. Check: level one alone passes the "numbered causal steps" test.
