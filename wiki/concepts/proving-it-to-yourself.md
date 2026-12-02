---
title: Proving it to yourself (simulation as argument)
type: concept
tags: [explorable-explanations, simulation, procedural-rhetoric, learning-by-doing]
sources: [raw/explorable-explanations/case-i-do-and-i-understand.md, raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md]
updated: 2026-12-02
---
# Proving it to yourself (simulation as argument)

Instead of asserting a counter-intuitive claim, give the reader the rules that produce it and let
them run the rules. The claim arrives as something the reader watched happen. [Nicky Case](../entities/nicky-case.md)'s
term for the designed surprises is **mechanical plot twists**: readers "weren't simply told the
counterintuitive thing - they proved it to themselves".

## From message to mechanics (Case, 2015)
1. **Write the idea as a causal chain.** "Cause -> Effect", possibly several links. Example given:
   wider audience -> fewer common interests -> more generic art.
2. **Turn the chain into a rule set.** A few numbered rules whose logical consequence is the
   intended result. Monopoly's original: (1) more money buys more land, (2) more land earns more
   money -> the rich get richer. Schelling/Polygons: (1) two kinds of shapes on a grid, (2) move if
   fewer than a third of neighbours are like you, (3) repeat until nobody wants to move.
3. **Make the model visible.** The reader must be able to see the whole state of the system - a
   board, a population, a graph.
4. **Start simple, then add.** Simplifying is legitimate if the important parts remain, nuance is
   added, and limits are acknowledged.
5. **Package.** Characters and a story make the abstract concrete and emotionally resonant; framing
   steers away from misreadings. Do not worry about being "a real game".

## Staging the twists
- Let the reader **execute the rule by hand** first (drag the unhappy shapes), then automate. Hohman
  et al. single this out: the reader manually runs an algorithm that is later simulated.
- Let the reader **generate their own data points** and notice the pattern (See, Model, Apply:
  firing angle vs landing position in Angry Physics).
- Order the runs so each overturns an expectation the previous one created
  ([Explorable narrative structure](explorable-narrative-structure.md)).
- Then expose a parameter so the reader can find where the outcome changes.

## Why it persuades
Procedural rhetoric (Ian Bogost, as cited by Case): a system of rules can make an argument that the
person enacts rather than hears. Because the reader chose the moves, the conclusion cannot be
dismissed as the author's opinion - only the rules can be disputed, and they are on the table.

## Limits and risks
- Only works for claims that are consequences of a statable rule set.
- The model is a simplification chosen by the author; a persuasive simulation of a wrong model is
  still wrong. Polygons addresses this by naming its source model, saying "real life is more
  nuanced" and pointing to an empirical test.
- Case's later question remains open: can a reader use the author's own simulation to challenge the
  author's conclusions?
- "Hands-on" is not enough: prescribed steps with a prescribed result involve no thinking (the school
  chemistry lab counter-example).

## Generating it from text
Extract the causal chain; check each link is expressible as a rule over visible state; choose a
spatial or graphical encoding of that state; define the default run that produces the claim and one
parameter that flips it; write the limits paragraph from the source's own caveats. If the chain
cannot be made into rules, fall back to [prediction before reveal](prediction-before-reveal.md) or a
static worked example.

Related: [Parable of the Polygons](../entities/parable-of-the-polygons.md),
[The Evolution of Trust](../entities/evolution-of-trust.md), [Interaction as a cost](interaction-as-a-cost.md).
