---
title: Conceptual metaphor (highlighting and hiding)
type: concept
tags: [explanation-structure, metaphor, lakoff, framing, visual-metaphor]
sources: [raw/explanation-structure/lakoff-johnson-1980-metaphors-we-live-by.md, raw/explanation-structure/gentner-1983-structure-mapping.md, raw/other-traditions-and-critiques/localisation-w3c-i18n-text-expansion-and-quicktips.md]
updated: 2026-12-03
---
# Conceptual metaphor

Lakoff and Johnson's claim in *Metaphors We Live By* (1980): metaphor is a property of concepts, not
of decoration. We understand one kind of thing in terms of another, the choice is visible in
ordinary vocabulary, and it steers reasoning
([note](../../raw/explanation-structure/lakoff-johnson-1980-metaphors-we-live-by.md); the book was
not read, summaries only).

## What the book contributes

- A metaphor is a **mapping between domains** written TARGET IS SOURCE: ARGUMENT IS WAR. The
  evidence is that a whole vocabulary comes along coherently ("attacked my weak points", "won the
  argument").
- Three kinds:
  - **structural** - one concept organised by another (ARGUMENT IS WAR, TIME IS MONEY);
  - **orientational** - spatial direction carries value or quantity (MORE IS UP, GOOD IS UP);
  - **ontological** - abstractions treated as objects, substances or containers (IDEAS ARE OBJECTS,
    "in" a state, "full of" energy).
- **Highlighting and hiding**: a metaphor makes the aspects of the target that fit the source easy
  to think about and the others hard to see. Arguing-as-war hides that the parties are cooperating.
- A critical essay disputes the ARGUMENT IS WAR analysis and its universality; the general
  highlighting/hiding point does not depend on that example.

## Why this matters more for pictures than for prose

Every diagram is metaphorical in the orientational and ontological sense before any deliberate
"visual metaphor" is added (assumption, applying the book to graphics):

| Graphic convention | Underlying metaphor | What it hides |
|---|---|---|
| y-axis up = more | MORE IS UP | nothing, if respected; breaking it (inverted axis) misleads |
| left to right = earlier to later | TIME IS A PATH | simultaneity, cycles |
| box inside box | CATEGORIES ARE CONTAINERS | overlapping or fuzzy membership |
| arrows and pipes | CAUSATION / DATA IS FLOW | that nothing is conserved, delays, feedback |
| layers, stack | DEPENDENCE IS SUPPORT | cross-layer shortcuts |
| tree | ORGANISATION IS A PLANT / DESCENT | shared children, lateral links |

So the practical rules are:

1. **Do not fight the orientational defaults** (more is up, forward is right in left-to-right
   scripts) without a reason and a label.
2. **Name the metaphor the source text already uses** - its verbs give it away ("flows", "sits on
   top of", "branches", "leaks") - and draw *that*, consistently. Mixed metaphors in the text become
   incoherent pictures.
3. **Ask what it hides.** If the hidden aspect is something the reader must understand, add a
   second view built on a different metaphor rather than stretching the first.
4. **Entailments are claims.** If the picture is a pipe, readers will infer that what goes in comes
   out. Every inference the source domain licenses is either intended or needs a caveat
   ([flagged simplification](flagged-simplification.md)).

## Relation to analogy

[Structure-mapping](structure-mapping-and-analogy.md) and conceptual metaphor describe the same
operation - cross-domain mapping of relational structure - at different scales. An analogy is
offered once and explicitly, so it can be checked and left behind. A conceptual metaphor is built
into vocabulary and layout, usually unnoticed. The check is the same: list what transfers and what
does not. For the deliberate, drawn kind see
[limited analogy and visual metaphor](limited-analogy-and-visual-metaphor.md).

## Generating it from text

Extract the metaphorical verbs and prepositions of the input; cluster them by source domain; pick
the dominant one as the layout metaphor; list its entailments and mark each true / false for the
target; false entailments on something important trigger either a caveat or a different form.

## Localisation caveat (strand: other traditions and critiques)
Metaphors and icons are conventional and local: W3C's internationalisation tips advise testing images, colour, humour and body language with in-country users, and give the check mark (right in many places, possibly "wrong" in Japan) as an example. Rules for generated output are on [localising generated explanations](localising-generated-explanations.md).
