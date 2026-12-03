---
title: Flagged simplification (honest hand-waving)
type: concept
tags: [visual-math-craft, accuracy, simplification, trust, sourcing]
sources: [raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/feynman-explanatory-style-secondary.md, raw/visual-math-craft/kurzgesagt-process.md, raw/visual-math-craft/sanderson-2016-essence-of-linear-algebra-preview.md, raw/visual-math-craft/sanderson-2021-some1-results.md]
updated: 2026-12-03
---
# Flagged simplification

Every explanation for non-experts simplifies. The practice the sources converge on: simplify
freely, but **say where** - mark each approximation, omitted case or deliberate falsehood at the
point where it occurs, and state the scope of what is being claimed.

## Statements of the rule
- [Grant Sanderson](../entities/grant-sanderson-3blue1brown.md), asked when to stop being
  rigorous: "you can always be honest about when you're being hand-wavy". Either tip your hat to
  the exceptions or narrow the setup so that the claim is true inside it. He adds that it does not
  take long (raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md).
- He credits [Richard Feynman](../entities/richard-feynman.md)'s Lectures: physics teaching is
  "constantly lying to people less and less", and Feynman named the simplifying assumptions as he
  made them (same source; Sanderson's characterisation, the Lectures were not consulted here).
- Intermediate falsehoods are legitimate in a [rediscovery path](rediscovery-path.md) - most of
  such a lesson describes constructs that are wrong - "assuming that you're very honest" about
  which and why.
- Scope statements belong up front: the linear algebra series opens by saying a short series
  cannot teach the subject and is meant to lay intuitions
  (raw/visual-math-craft/sanderson-2016-essence-of-linear-algebra-preview.md).
- [Kurzgesagt](../entities/kurzgesagt.md) institutionalises it: simplification is negotiated with
  two or three experts per topic over several rounds, and a source document is published with
  each video (raw/visual-math-craft/kurzgesagt-process.md; official page and Forbes interview read 2026-12-03).

## Related language rule
Avoid "obviously" and "clearly", and tell the reader that not seeing it at once is normal
(Sanderson, Q&A).

## Devices (collected from the sources; the mapping to page formats is our assumption)
| Device | Seen in | Page / slide form |
|---|---|---|
| Inline flag: "this is a simplifying assumption" | Feynman per Sanderson | a consistent marker or margin note |
| Narrowed setup stated first | Sanderson | a "what this covers / does not cover" line under the title |
| Appendix for the technical remainder | SoME1 entry praised for an appendix video (raw/visual-math-craft/sanderson-2021-some1-results.md) | expandable section, backup slides |
| Published source list | Kurzgesagt | linked source sheet, per-claim footnotes |
| Superseded stage marked as such | discovery fiction | greyed or struck-through earlier diagram |
| "Where the analogy breaks" note | our addition for [ADEPT](adept-method.md) | one line under each analogy |

## Why it matters more for generated explanations
A reader cannot tell a model's deliberate simplification from its error unless the simplification
is declared (assumption). A generated explanation should therefore carry, alongside the visual:
the scope line, the list of simplifications made, and the sources - mirroring this wiki's own
rule that claims carry a source or are marked as assumptions.

## Tension
- Flags cost attention; Sanderson's claim that they are cheap is plausible for speech, untested
  here for dense visual pages. [Details on demand](details-on-demand.md) is the obvious mitigation.
- "Teach the truth, nothing but the truth, but never the whole truth" (a maxim quoted by a
  questioner in the talk) and discovery fiction (teach flagged untruths on purpose) are different
  policies. Sanderson endorses both in different situations.
