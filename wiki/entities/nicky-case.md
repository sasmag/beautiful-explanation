---
title: Nicky Case
type: entity
tags: [person, explorable-explanations, game-design, simulation, process]
sources: [raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/explorable-explanations/case-i-do-and-i-understand.md, raw/explorable-explanations/case-neurotic-neurons-design-patterns.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/explorable-explanations/case-evolution-of-trust.md, raw/production-processes/nicky-case-how-i-make-explorable-explanations.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md]
updated: 2026-12-03
---
# Nicky Case

Independent maker of explorable explanations (https://ncase.me, blog https://blog.ncase.me) and the
person who has written down the most about *how* they are made. Coming from game design, Case treats
an explanation as something the reader plays. All six process posts/talks listed below were read in
full from Case's public source repositories.

## Works examined here
- [Parable of the Polygons](parable-of-the-polygons.md) (with [Vi Hart](vi-hart.md)) - Schelling's segregation model as a "playable post".
- [The Evolution of Trust](evolution-of-trust.md) (2017) - iterated prisoner's dilemma as a 30-minute guided game.
- Others named in the posts but not examined: Neurotic Neurons, The Wisdom and/or Madness of
  Crowds, To Build a Better Ballot, Fireflies, Emoji Simulator, LOOPY, Joy.js, Nutshell.

## What Case has documented

| Source | Year | Content | Wiki page |
|---|---|---|---|
| Workshop notes "Explorable Explanations" | 2014 | Do/Show/Tell, interest curve, start small build big, gating, see-model-apply | [Explorable narrative structure](../concepts/explorable-narrative-structure.md) |
| "I Do And I Understand" | 2015 | Cause->Effect to rules; mechanical plot twists; visible model | [Proving it to yourself](../concepts/proving-it-to-yourself.md) |
| "Neurotic Neurons: Design Patterns" | 2015 | Seven playtested interaction rules | [Interaction as a cost](../concepts/interaction-as-a-cost.md) |
| "How I Make Explorable Explanations" | 2017 | Question -> ladder of abstraction -> question | [Explorable narrative structure](../concepts/explorable-narrative-structure.md) |
| "4 More Design Patterns" | 2018 | Puzzle it out, place your bets, role play, sandbox mode | [Prediction before reveal](../concepts/prediction-before-reveal.md), [Explorable narrative structure](../concepts/explorable-narrative-structure.md) |
| "How To Explain Things Real Good" | 2022 | Five medium-independent tricks | below |

## The five tricks (2022 talk)
Case presents these as the survivors of eight years of trying advice and discarding what failed or
was "too easy to mess up" (raw/explorable-explanations/case-how-to-explain-things-real-good.md):

1. **Show what made you care.** Open with the specific puzzle, artifact or story that hooked the
   author - not a claim that the topic is important. (Mirrors flipping left-right but not up-down, as
   the door into group theory.)
2. **Show, then tell.** Picture, example or analogy *before* the definition ("PEA"). Concrete then
   abstract; familiar then unfamiliar.
3. **Therefore & But, not And Then.** For expository material: problem -> therefore a solution ->
   but a new problem -> therefore a refinement. A labelled-parts diagram is an "and then"
   explanation; a design history is a "therefore/but" one.
4. **Write a draft, then cut 10%.** A fixed numeric target, applied to the word count.
5. **Do real tests, early and often.** Test from the outline stage; ask testers to interrupt at the
   first redundant or unclear moment; have them summarise and apply, to measure recall and transfer
   rather than the feeling of having understood.

These apply unchanged to static pages and slides.

## Process observations
- Iteration is expensive and mostly discarded: nine months of prototypes versus one month for the
  released Neurotic Neurons (raw/explorable-explanations/case-neurotic-neurons-design-patterns.md).
- Playtesting changes designs: content gating in Earth: A Primer; the removal of a mascot, a rhyme
  and a clever framing from Neurotic Neurons because testers were confused.
- Named beta-readers are credited on Parable of the Polygons.
- Vocabulary is deliberately de-jargonised and the precise terms are moved to notes (Tit for Tat ->
  "Copycat").

## Relation to others
Case credits [Bret Victor](bret-victor.md) (ladder of abstraction; interaction considered harmful)
and Ian Bogost (procedural rhetoric), and co-runs the community hub [explorabl.es](explorabl-es.md).
Where Victor stresses that interaction is a cost, Case stresses that passive material teaches little;
the two are reconciled in Case's own rule "no crap-interaction" - see
[Interaction as a cost](../concepts/interaction-as-a-cost.md).

## Process pattern (strand: production-processes)
Question first, concrete experience, BUT-chained climb up the ladder of abstraction, end in a sandbox with
the reader's own questions; Case stresses the real process involves "backtracking and wrong turns"
([note](../../raw/production-processes/nicky-case-how-i-make-explorable-explanations.md)). See
[question-first-story-planning](../concepts/question-first-story-planning.md).

## Teardown (2026-12-03)
Parable of the Polygons was rendered and measured in a browser
([note](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md); summary on
[Parable of the Polygons](parable-of-the-polygons.md)). The instruction line above every experiment and the
one-change-per-panel sequence described in his process writing are visible in the rendered page.
