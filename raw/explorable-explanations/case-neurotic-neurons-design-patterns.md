---
title: "Neurotic Neurons: Design Patterns"
author: Nicky Case
year: 2015
url: https://blog.ncase.me/neurotic-neurons-design-patterns/
type: article
accessed: 2026-12-02
fetched: full
---
## Summary
Post-mortem (2015-09-27) of the explorable "Neurotic Neurons" (ncase.me/neurons): nine months of
discarded prototypes, one month for the released version. Lists seven lessons drawn from comparing
versions with "dozens of playtesters" (Case calls the evidence "semi-sorta-kinda-not-really-empirical").
Read in full from github.com/ncase/blog (GIFs not viewed).

## Key points
1. **Huge possibility space** - an earlier version with only three clickable things "felt like an
   obtuse animation", not a system; the release offers about 30 neurons clickable in any order.
2. **Direct manipulation** - no in-between steps between the click and the effect.
3. **Juice** - one action produces rich, satisfying visible reaction; the first network is hand-built
   so that any first click is interesting (a random network had dead-end neurons).
4. **Low non-interaction** - apart from short intro/outro, something is always interactive, even
   while the narrator talks; most players wait anyway.
5. **No crap-interaction** - "click to progress" with no meaningful choice is worthless (exceptions:
   building anticipation or panic). Where interaction adds nothing, let the thing play automatically
   and keep interaction optional. Cites Magic Ink's "Interaction Considered Harmful".
6. **Keep mechanics consistent** - enforce constraints with mechanics already established (spatial
   distance instead of "locking" connections); do not switch rules on and off between sections.
7. **Clarity > cleverness** - cut the clever mnemonic rhyme, the clever framing and the cute mascot
   metaphor that confused testers. And: more clarity is not more exposition; redundant explanation
   lowered attention and increased later confusion.

## Short quotes (optional, each < 40 words)
- "As my playtesters reported, it didn't feel like a system, it felt like an obtuse animation."
- "whenever you need to enforce a constraint, try to use the mechanics you already have."
- "more clarity =/= more exposition."

## Why it matters for this wiki
A rare negative-results document: it says which plausible design moves failed in testing. Directly
usable as a review checklist for generated interactives (is every interaction a meaningful choice? is
the first action guaranteed to be rewarding? are the rules the same in every section?).
