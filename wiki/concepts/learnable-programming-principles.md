---
title: Learnable Programming principles (explaining a process)
type: concept
tags: [explorable-explanations, process-explanation, checklist, state, flow]
sources: [raw/explorable-explanations/victor-learnable-programming.md, raw/explorable-explanations/case-i-do-and-i-understand.md, raw/explorable-explanations/case-evolution-of-trust.md]
updated: 2026-12-02
---
# Learnable Programming principles (explaining a process)

[Bret Victor](../entities/bret-victor.md)'s *Learnable Programming* (2012) lists what an environment
must provide for a learner to understand a program. Read as advice on explaining **any step-by-step
process** (an algorithm, a mechanism, a procedure, a derivation), the list is a compact checklist.

**Source status.** The primary essay (September 2012) was fetched in the fact-check pass; the headings,
principles and the three quoted lines were confirmed verbatim. The demos were not run. Our
generalisation beyond programming is an (assumption); Victor himself says the principles "apply
universally" and "are not training wheels".

## The five environment principles

| Principle | In the essay (programming) | Generalised to any process explanation |
|---|---|---|
| **Read the vocabulary** | every token explains itself on hover; no "unlabeled buttons" | label every symbol, term and part *where it appears*; no legend hunting |
| **Follow the flow** | make flow visible; make time tangible (scrub back and forth); make time visible (whole path at once) | show the order of steps; let the reader step at their own pace; also show the whole timeline in one picture |
| **See the state** | show the data; show comparisons across iterations as a table, then as a plot; eliminate hidden state | show what each step *does to the thing*; put successive states side by side; nothing important happens off-stage |
| **Create by reacting** | get something on screen at once; lay out all the parts to react to | give a working example to modify rather than a blank start |
| **Create by abstracting** | start constant, then vary; start with one, then make many | one fixed concrete case first; then turn a constant into a variable; then go from one instance to many |

Key lines as excerpted: "People understand things that they can see and touch"; the rule recorded
for hidden state is that all state must be eliminated or shown.

## The language principles
Identity and metaphor (Logo's turtle: the learner can imagine *being* the thing), decomposition
("Modularity is the human mind's lever against complexity"), recomposition, readability. For
explanations: give the process an agent the reader can identify with; cut it into mind-sized pieces;
show how pieces join.

## Three views of time
The "follow the flow" trio is the most reusable piece:
1. **Stepping** - one state at a time under reader control ("step-by-step, or reset" in
   [The Evolution of Trust](../entities/evolution-of-trust.md)).
2. **Scrubbing** - continuous back-and-forth, so cause and effect can be replayed.
3. **Time made spatial** - all steps laid out at once (a trail, a filmstrip, a table of states), so
   patterns across steps are visible without memory. This is the first rung up the
   [ladder of abstraction](ladder-of-abstraction.md) and the form that survives on a static page.

## Checks for a generated explanation of a process
- Is every term labelled at the point of use?
- Can the reader see the state before and after each step?
- Is there a single picture of the whole run?
- Is anything changed invisibly (a counter, a mode, an assumption)? Show it or remove it.
- Does the explanation start from one concrete, constant case?

Related: Case's requirement "Your model should be visible" - the player can clearly see the entire
state of the system ([Proving it to yourself](proving-it-to-yourself.md)).
