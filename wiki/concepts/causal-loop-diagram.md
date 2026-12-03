---
title: Causal loop diagram - explaining feedback
type: concept
tags: [static-visual-formats, diagram, systems-thinking, feedback, process, grammar]
sources: [raw/static-visual-formats/systems-thinker-causal-loop-diagrams.md]
updated: 2026-12-03
---
# Causal loop diagram

A causal loop diagram (CLD) shows variables connected by signed arrows that close into loops. It is
a static format for explaining *why* a system grows, stalls or oscillates.
Source for everything below: two practitioner articles from The Systems Thinker
([note](../../raw/static-visual-formats/systems-thinker-causal-loop-diagrams.md)). The site returned a
403 when a fact-check pass tried to re-read them on 2026-12-03, so the grammar below was not re-checked.

## What it explains well

Behaviour over time that comes from feedback: self-reinforcing growth or decline, growth that is
checked by a counter-force, delayed reactions. It does not show magnitudes, and it does not show sequence in the
flowchart sense - every link is "always on".

## Grammar

- **Variable** (the noun): something that can go up or down over time. Name it as a quantity or
  level ("resistance by middle managers"), not as an event ("managers objected").
- **Link** (the verb): an arrow from cause to effect.
- **Link sign**: "s" or "+" when the effect moves in the *same* direction as the cause; "o" or "-"
  when it moves in the *opposite* direction.
- **Loop label**: R for reinforcing (change compounds), B for balancing (change is countered; the
  loop seeks a target).
- **Parity rule**: count the opposite-direction links in a loop. None or an even number means
  reinforcing; an odd number means balancing.
- **Delay mark** on links whose effect arrives late.

## Building procedure

Before drawing (Kim):

1. Choose a theme - a specific issue, not "the organisation".
2. Choose a time horizon long enough for the dynamics to show. Time itself is never a variable.
3. Sketch the behaviour over time of the key variables first. The loops must be able to produce
   those curves.
4. Apply the boundary test to every candidate variable: "If I were to double or halve this variable,
   would it have a significant effect on the issue I am mapping?"
5. Keep variables at the level of patterns, not single events.

Drawing (Lannon): name variables, draw and sign links, label loops, then **talk through the loop**:
read it aloud as a story and compare it with what was observed.

The worked example in the source: a quality programme. More activity creates demand for training,
which creates more activity (R). More activity also raises perceived threat, which raises
middle-manager resistance, which lowers activity (B). The two loops share one variable, and together
they tell the observed story: early enthusiasm, then stalling.

## Failure modes

- **Event nodes or verb nodes** ("launch product"): the sign of a link becomes meaningless.
- **Ambiguous variable polarity** ("morale problems" going "up"?). Name variables so that "more" is
  unambiguous (assumption drawn from the grammar; not stated in the texts read).
- **Whole-system spaghetti**: no theme, no boundary test. The source is explicit that the aim is
  "only what is critical to the theme".
- **Sign errors**: caught by the parity rule plus walking the loop.
- **Reading it as a flowchart**: lay readers follow arrows as steps (assumption). Counter by
  presenting one loop at a time and pairing each with its behaviour-over-time sketch.

## Generating one from text

1. Extract quantities that the text says rise or fall.
2. Extract influence statements ("the more X, the more/less Y") as signed pairs. A text that only
   says "X affects Y" does not give a sign; do not invent one.
3. Find cycles in the resulting graph; label each by parity.
4. Render one loop per step ([progressive construction](progressive-construction.md)), each with a
   one-sentence story and a small curve of the expected behaviour (exponential for R, approach to a
   level or oscillation for B).
5. Run the talk-through as a check: the generated loop story must paraphrase the source.

The pairing of structure (loop) with behaviour (curve) is an instance of
[linked representations](linked-representations.md). In an interactive page the same model can be
simulated; static output shows the curve.

## Related

- [Concept map](concept-map.md): labelled links instead of signed links.
- [Format selection by question](format-selection-by-question.md).
