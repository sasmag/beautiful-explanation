---
title: C4 model (Simon Brown)
type: entity
tags: [static-visual-formats, tool, architecture-diagram, zoom-levels, checklist, software]
sources: [raw/static-visual-formats/brown-c4-model.md]
updated: 2026-12-02
---
# C4 model

An approach to drawing software architecture created by Simon Brown, documented at
https://c4model.com/ ([note](../../raw/static-visual-formats/brown-c4-model.md)). It is included in
this wiki not for its software content but as the best-documented example of turning "boxes and
lines" into a readable, repeatable explanation format.

## The idea in one paragraph

Fix a small vocabulary of things at different levels of abstraction - person, software system,
container (an application or data store), component, code - and draw **one diagram per level**, each
zooming into one box of the level above: system context, container, component, code. The site's
metaphor is "maps of your code", like zooming an online map. Three supporting diagrams cover what
the static hierarchy cannot: system landscape, dynamic (runtime interactions), deployment.

## Why it matters here

1. **Zoom levels as a set of static pictures.** It is
   [overview first, details on demand](../concepts/visual-information-seeking-mantra.md) and the
   [ladder of abstraction](../concepts/ladder-of-abstraction.md) implemented without interactivity:
   the reader moves between diagrams instead of zooming one.
2. **Different levels for different audiences.** The context diagram is for everyone; lower levels
   for those who build. The site says context and container diagrams are enough for most teams.
3. **Notation-independent rules.** C4 does not prescribe shapes. It prescribes that whatever you use
   is explained: title with type and scope, key, typed and described elements, one-directional
   labelled arrows. Generalised in
   [self-explanatory diagram rules](../concepts/self-explanatory-diagram-rules.md).
4. **A yes/no review checklist** that a person or a program can run.
5. **A catalogue of what goes wrong** in ad hoc diagrams: unexplained notation, ambiguous elements,
   unlabelled relationships, generic terms, mixed levels of abstraction, inconsistent naming across
   diagrams, no clear reading order.

## Scope and limits (from the site's FAQ)

- Static structure only. Business processes, workflows, state machines and data models need other
  diagram types.
- It replaces heavier notations (UML and others) only where teams have already stopped using them;
  if a notation works for a team, the advice is to keep it.
- Crowded diagrams should be split into several focused ones.
- Boxes and arrows are a default; the site mentions force-directed graphs and interactive zoomable
  diagrams as other views of the same model.

## Applying the pattern outside software (assumption)

Any nested system can be explained the same way: an organisation (environment, departments, teams),
a cell (tissue, cell, organelle), a law (statute, part, section). Recipe:

1. Name three or four levels and what counts as an "element" at each.
2. Level 1: the subject as one box among its neighbours and users, with labelled relationships.
3. Level 2: open the box; show five to nine parts and how they relate.
4. Level 3: open only the part the explanation is about.
5. Keep names, colours and shapes identical across levels; state the scope in each title.

## Related

- [Format selection by question](../concepts/format-selection-by-question.md)
- [One diagram per concept](../concepts/one-diagram-per-concept.md)
