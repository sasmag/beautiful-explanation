---
title: Explorable explanation
type: concept
tags: [explorable-explanations, active-reading, interactive-html, genre]
sources: [raw/explorable-explanations/victor-explorable-explanations.md, raw/explorable-explanations/victor-tangle.md, raw/explorable-explanations/explorables-hub.md, raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md, raw/explorable-explanations/matuschak-why-books-dont-work.md]
updated: 2026-12-02
---
# Explorable explanation

An explanation whose reader can change things and watch the consequences: text, graphics and a live
model woven together so that reading becomes experimenting. The term comes from
[Bret Victor](../entities/bret-victor.md)'s 2011 essay; the practice was developed most visibly by
[Nicky Case](../entities/nicky-case.md) and the [explorabl.es](../entities/explorabl-es.md) community.
Caveat from Victor himself: a postscript added in February 2024 says the term has been applied so
broadly that it "seems to mean 'any article with interactive pictures'", and that this is not what he
meant. His meaning is "a written argument whose assertions are backed by explorable computational
models, whose facts, assumptions, and calculations are all visible and editable": the author's role is
to convince, the reader's to evaluate and rebut by changing the models. The community usage (mostly
pedagogical, e.g. Case's) is therefore wider than the original; this wiki uses the wide sense and
flags where Victor's narrower sense matters (the reactive document and its transparency rationale).
Neighbouring names for the same family: interactive article, active essay, interactive non-fiction,
playable post, exploranation (Hohman et al.).

## The goal: active reading
Victor's aim is "truly active reading": a reader who asks questions, considers alternatives, questions
assumptions and even the author's trustworthiness, instead of accepting the text; he wants text "to be
used as an environment to think in" (primary essay, March 10, 2011, read in the fact-check pass). Two later formulations of the same idea:
- Case: "Learning requires thinking" - hands-on activity with a prescribed result teaches nothing.
- Matuschak: books succeed only for readers who bring their own metacognition; the medium itself does
  none of that work (verified in the primary essay, May 2019; see [Mnemonic medium](mnemonic-medium.md)).

An explorable tries to build the questioning into the artifact.

## Victor's three techniques
1. **[Reactive document](reactive-document.md)** - numbers and assumptions in the prose are
   adjustable; dependent statements update.
2. **Explorable example** - an abstract statement is accompanied by one concrete, manipulable
   instance, so the reader builds intuition for how the system behaves (e.g. a filter whose parameters
   are dragged on its response curve).
3. **Contextual information** - definitions, background and sources available in place, so the
   reader can learn prerequisites just in time and cross-check claims. In Victor's example, hovering
   a word in a wind-power passage and pressing a key looks it up in Wikipedia in place, which shows the
   passage is outdated (Texas and Iowa now lead California). In later vocabulary: details-on-demand
   (Hohman et al.).

## What the community added
- A **narrative arc**: hook question, concrete experience, stepwise abstraction, sandbox
  ([Explorable narrative structure](explorable-narrative-structure.md)).
- **Simulation as argument**: the reader runs the model and proves the claim to themselves
  ([Proving it to yourself](proving-it-to-yourself.md)).
- **Interaction patterns** by how much is left to the reader: puzzle, bet, role play, sandbox
  ([Prediction before reveal](prediction-before-reveal.md)).
- A boundary: "more interactive than a boring ol' quiz with only one right answer", and not
  gamification - the reward is understanding, not points.

## When the form fits
Case's workshop notes give a division of labour: text for very abstract concepts, graphs for broad
relationships at a glance, animation for temporal relationships, interactives for **processes,
systems and models**. An explorable is the right form when the subject has a model with parameters
whose effects are not obvious. It is the wrong form for a fact, a definition, or a narrative without a
model - there the interaction would be decoration ([Interaction as a cost](interaction-as-a-cost.md)).

## Evidence
Thin. Hohman et al., surveying the research, conclude that "there is limited empirical evaluation
of the effectiveness of interactive articles"; support exists for components (self-explanation
prompts, the testing effect, segmenting, multimedia principles) rather than for the genre. One
newsroom report says only a fraction of readers interact at all; other research says they do when the
interaction is central to the message. Practitioner evidence is playtesting (Case).

## Relevance to generation from text
The static fallback matters: an explorable should read as a complete explanation with every control
at its default. Verified in the primary: the example "works as a static explanation - it can be read
like normal text", the reader "is not forced to interact in order to learn", and the document can be
skimmed, read as is, adjusted, or explored with the reader's own scenarios. This also makes the same content exportable to static pages and slides.

See also: [Affordances of interactive articles](affordances-of-interactive-articles.md) for the
research-side taxonomy of the same genre, and [Cost of interactivity](cost-of-interactivity.md).
