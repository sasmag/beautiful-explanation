---
title: Levels of explanation (one concept, several audiences)
type: concept
tags: [explanation-structure, audience, levels, wired, layering]
sources: [raw/explanation-structure/wired-5-levels-format.md, raw/explanation-structure/pinker-2014-curse-of-knowledge.md, raw/explanation-structure/keil-2006-explanation-and-understanding.md]
updated: 2026-12-02
---
# Levels of explanation

The same concept can be explained correctly at several depths. WIRED's video series
[5 Levels](../entities/wired-5-levels.md) is the best-known demonstration: one expert explains one
concept to a child, a teenager, an undergraduate, a graduate student and a peer
([note](../../raw/explanation-structure/wired-5-levels-format.md); format analysis seen as excerpt).
Video is not a target format of this wiki; the structure is what transfers.

## What changes between levels

The levels are not one script at five lengths. Reading the format (assumption - derived from the
format's design, not stated in the sources):

| Dimension | Child | Teen | Undergraduate | Graduate | Expert |
|---|---|---|---|---|---|
| goal | "what is it like?" | "what is it and why care?" | "how does it work?" | "how exactly, and where does the simple story fail?" | "what is open?" |
| main device | one everyday analogy or a thing to hold | analogy plus a real example | mechanism with defined terms | formalism, edge cases | shared vocabulary, disagreement |
| vocabulary | none new | one or two new terms | the field's basic terms, defined | terms assumed | jargon as shorthand |
| simplification | heavy, unflagged | heavy, flagged | moderate | corrected | none |
| type of explanation | functional / by analogy | functional + example | mechanistic | mechanistic + formal | evaluative |

Two points worth keeping:

- **Lower levels are different explanations, not diluted ones.** A level-1 explanation picks one
  true relational point and an analogy that carries it
  ([structure-mapping](structure-mapping-and-analogy.md)); it does not shorten level 3.
- **Each level starts by finding out what the partner knows.** The format is a conversation. A
  page cannot ask, so it must state its assumed reader or offer a switch.

This agrees with [audience-specific explanation](audience-specific-explanation.md) ("no generally
good explainer") and gives the [curse of knowledge](curse-of-knowledge.md) a constructive remedy:
write the reader down, then choose devices for that reader
([note](../../raw/explanation-structure/pinker-2014-curse-of-knowledge.md)).

## Levels as depth versus levels as audience

Two different things are called "levels" and are easy to conflate:

1. **Audience level** (this page): how much the reader already knows.
2. **Level of analysis**: what scale the explanation is pitched at - purpose, behaviour, mechanism,
   implementation. Keil's work points out that knowing the higher level feels like knowing the lower
   one ([illusion of explanatory depth](illusion-of-explanatory-depth.md);
   [note](../../raw/explanation-structure/keil-2006-explanation-and-understanding.md)).

They correlate (novices are usually given purpose and behaviour) but they are independent: an
expert in another field may want the mechanism with every term defined.
[Ladder of abstraction](ladder-of-abstraction.md) is a third, separate axis (concrete instance to
general pattern).

## Using it in generated explanations

- **Minimum:** state the assumed reader at the top ("for someone who knows X but not Y").
- **Level switch:** offer two or three levels, not five; each a complete explanation sharing the
  same figures where possible, with more labels and formalism switched on at higher levels. This is
  [progressive disclosure](progressive-disclosure.md) keyed to the reader rather than to clicks.
- **Stacked levels:** a page that runs level 1 -> 2 -> 3 in order, each section re-explaining with
  more precision, gives every reader an entry and an exit - the same logic as the
  [inverted pyramid](answer-first-structures.md), and close to
  [concreteness fading](concreteness-fading.md).
- **As a self-check:** if no honest level-1 version can be written, the explainer's own
  understanding is suspect (the Feynman-style test; see
  [Richard Feynman](../entities/richard-feynman.md)).

## Open points

- No evidence was found in this strand that multi-level pages teach better than one well-targeted
  level; the support is the format's popularity and the general
  [expertise reversal](expertise-reversal-effect.md) literature.
- Whether readers pick the right level for themselves is doubtful given the
  [illusion of explanatory depth](illusion-of-explanatory-depth.md) (assumption).
