---
title: Interaction as a cost
type: concept
tags: [explorable-explanations, interaction-design, information-design, checklist]
sources: [raw/explorable-explanations/victor-magic-ink.md, raw/explorable-explanations/case-neurotic-neurons-design-patterns.md, raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md]
updated: 2026-12-02
---
# Interaction as a cost

The canon that invented explorable explanations is also the source of the strongest warnings against
interactivity. This page collects the rules for deciding **whether** to make something interactive
and, if so, **what kind** of interaction is worth having.

## Victor: information first, interaction last
From *Magic Ink* (primary text fetched and the relevant sections checked in the fact-check pass):
- Most software - and every explanation - exists so that someone can learn something. Design it
  "initially and primarily as a graphic design project": what is shown and how it is arranged.
- Begin with the reader's questions and the decisions they face. **Show the data** that answers them;
  **arrange** it so the eye does the comparing.
- What the designer really needs is *context* (which subset matters to this reader). Context can
  come from the environment, from history, or - last resort - from asking the reader to interact.
- Costs of interaction: the reader must make the first move, must know how to ask, fears getting
  into a bad state, and is kept busy operating instead of looking.
- If interaction is needed, make it cheap: manipulate the graphic itself; offer a good guess the
  reader *corrects* rather than a blank they must fill ("relative navigation"); respond instantly so
  they can stop when close enough.

## Case: no crap-interaction, but no obtuse animation either
From the Neurotic Neurons post-mortem (playtested across versions):
- "Click to continue" with no meaningful choice is **crap-interaction**; where the reader's input
  adds nothing, play it automatically and keep interaction optional.
- The opposite failure: a piece with three clickable things "felt like an obtuse animation", not a
  system. Interaction is worth having when there is a **large possibility space** in which the
  reader's choices matter.
- **Direct manipulation**: no intermediaries between action and effect.
- **Juice**: one action yields a rich visible response; curate the starting state so the *first*
  action is guaranteed to be interesting.
- **Consistent mechanics**: the same rules in every section; enforce constraints with mechanics
  already taught rather than with special-case locks.
- **Clarity over cleverness**; and clarity is not more exposition.

From the 2014 workshop notes: "Use interactivity only when interactivity works best" - text for
abstract concepts, graphs for relationships at a glance, animation for change over time,
interactives for processes, systems and models.

## Hohman et al.: the research view
"Not everything needs to be interactive": in the worst case it distracts or goes unused. A newsroom
report that only a fraction of readers interact became a designers' rule of thumb; other research
found readers do interact when interaction is core to the message. More evidence is needed on when
interactivity repays its cost.

## Is there a contradiction?
On the surface: Victor says minimise interaction; Case says "always be interactive" (low
non-interaction). They are talking about different things. Victor's target is interaction as
*navigation* - work the reader does to get at information the page could have shown. Case's target
is interaction as *thinking* - choices whose consequences are the lesson. *Magic Ink* itself contains the same exception (verified): "Unless it is enjoyable or educational in
and of itself, interaction is an essentially negative aspect of information software." Remaining real disagreement: Case found
players wanted the *option* to act at all times even if they did not use it; Victor's argument would
predict that unused options are clutter. Not resolved by our sources.

## Decision checklist
1. Does the default state already answer the reader's main question? If not, fix that first.
2. Is there a model with parameters whose effect is not obvious? If no -> static.
3. Would the reader's choice change what they see in a way that carries the lesson? If no -> animate
   or show small multiples instead.
4. Is the control on the thing itself, pre-set to a meaningful value, instantly responsive?
5. Is the first possible action guaranteed to produce something interesting?
6. Does every interactive element use the same rules as the others?
7. Could any click be deleted without loss? Delete it.

Related: [Explorable explanation](explorable-explanation.md), [Reactive document](reactive-document.md),
[Prediction before reveal](prediction-before-reveal.md).

See also (interactive-articles strand): [Cost of interactivity](cost-of-interactivity.md) covers the
*production* cost to the author (hours, rot, devices); this page covers the cost to the *reader* and
the design rules that follow. [Affordances of interactive articles](affordances-of-interactive-articles.md)
lists what interaction can buy when it is justified.
