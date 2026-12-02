---
title: Explorable narrative structure
type: concept
tags: [explorable-explanations, structure, sequencing, storytelling, process]
sources: [raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/explorable-explanations/case-evolution-of-trust.md]
updated: 2026-12-02
---
# Explorable narrative structure

The macro-structure [Nicky Case](../entities/nicky-case.md) documents for explorables, consistent
across the 2014 workshop notes, the 2017 "How I Make" post and both worked examples. It answers:
in what order do the pieces of an explanation go, and how are they joined?

## The arc

**1. Open with a question the reader comes to care about.**
"You've got to make them love your question." Forms: a story (WWI truce in
[The Evolution of Trust](../entities/evolution-of-trust.md)), a game
([Parable of the Polygons](../entities/parable-of-the-polygons.md)), a puzzle (mirrors and group
theory). The 2014 notes add the constraint: the hook gives an overview and motivates but must need
*no upfront knowledge*. The 2022 talk adds how to find it: show the thing that made *you* care, not
a claim of relevance.

**2. Give a concrete experience first.**
The first interactive moment is small, physical and foundational: drag one shape, make one
cooperate/cheat choice. Show, then tell: picture, example or analogy before any definition.

**3. Build up in small steps - isolate, then combine.**
Break the system into mechanics; teach each alone; then combine. The Miegakure ordering from the
workshop notes is explicit: A, B, A+B, C, A+C, B+C, A+B+C. In Polygons each panel adds exactly one
element. This is the climb up the [ladder of abstraction](ladder-of-abstraction.md).

**4. Join the steps with BUT and THEREFORE, never AND THEN.**
Each step should be the consequence of, or a complication to, the previous one. For expository
content the loop is problem -> therefore solution -> but new problem -> therefore refinement. A
BUT is a surprise; Trust is engineered to deliver "a new counter-intuitive idea every few minutes".
Transitions can be written as unfinished sentences that the next section completes ("...more than
once?").

**5. Gate.**
Do not let readers reach a part whose prerequisites they lack. Earth: A Primer added gating after
playtests showed skimming readers getting lost: "by withholding some content, the explorer learned
more". Gates can be explicit (complete the task to proceed) or implicit (a puzzle that is only
solvable with the idea). Embedded challenges double as assessment ("See, Model, Apply";
"Puzzle It Out").

**6. End by opening up.**
A sandbox containing everything introduced so far - meaningful only because each control has
already been met - then explicit takeaways. "In the beginning, I start by giving the player my
question. And at the end, I want them to explore their own questions." The ending "should make use
of the knowledge the explorer's learnt" and be something they could not have appreciated before.

## How much to leave to the reader
The 2018 post orders four interaction patterns by openness, each with a fit condition:

| Pattern | Reader does | Good for | Risk |
|---|---|---|---|
| Place your bets | commits to a guess, then sees the answer | clear right/wrong answers | none much; cheap |
| Puzzle it out | constructs a solution among many | simulable topics: math, programming, science | cost of building; too-hard puzzles |
| Role play | chooses within a dilemma | questions without right answers: ethics, politics | preaching |
| Sandbox | explores freely | understanding simulations, creative tools | "they could drown" |

Sandbox mitigations: make it tiny, or put it last after introducing its parts.

## Author-guided and player-driven
The reader acts freely inside a path the author has shaped, "a sailboat [that] can sail anywhere, but
still follows the wind and the river". The means of guiding are goals, constraints and what is made
possible to do (procedural rhetoric, after Ian Bogost) - plus, in practice, a one-line instruction
over every interactive.

## Caveats
- Case: there are "no plug-and-chug formulas"; the real process is backtracking and discarded
  versions.
- All evidence is practitioner experience and informal playtesting.
- Case's own wish list concedes limits: the structure is linear and the same for every reader; it
  does not adapt to prior knowledge.

## For generation from text
Slots to fill: hook question (no prerequisites); first concrete experience; ordered list of
mechanics with the combination schedule; the BUT/THEREFORE chain (each link one sentence); a
checkpoint per link; closing sandbox or open question; three takeaways. The same skeleton works for
a slide deck: one link of the chain per slide, with the BUT as the slide transition (assumption).
