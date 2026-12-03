---
title: "The C4 model for visualising software architecture (official website)"
author: Simon Brown
year: n.d. (website; no date read)
url: https://c4model.com/
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Official site by the model's creator. Read in full: home, /introduction, /abstractions, /diagrams
(overview), /diagrams/notation, /diagrams/checklist. Read in part: /faq. Not read: the individual
diagram pages, tooling, history. Example diagrams not viewed. C4 is a small set of hierarchical
abstractions plus one diagram type per zoom level, with rules that make each diagram readable
without its author.

## Key points
- Motivating contrast: ask somebody in the building industry to communicate a building's architecture
  and you get site plans, floor plans, elevation views, cross-sections and detail drawings; ask a developer and you get "a confused mess of boxes and lines".
- The site's list of common faults in ad hoc diagrams: unexplained or inconsistent notation (colour,
  shape, size, line style); ambiguous element meaning; missing relationships; unlabelled
  relationships; generic terms such as "business logic"; unexplained acronyms; missing technology
  choices; mixed levels of abstraction. Across a set of diagrams: inconsistent notation and naming,
  unclear reading order, no clear transition from one diagram to the next.
- Abstractions: a software system is made of containers (applications and data stores), each made of
  components, implemented by code elements; people use the systems. "Abstraction-first".
- Core diagrams, as zoom levels ("maps of your code", compared to zooming in an online map):
  1. System context - the system in its environment.
  2. Container - applications and data stores inside the system.
  3. Component - inside one container.
  4. Code - e.g. a UML class diagram for one component.
  Supporting diagrams: system landscape, dynamic, deployment. Context and container diagrams are said
  to be sufficient for most teams; different zoom levels tell different stories to different
  audiences.
- Notation-independent, but with rules:
  - every diagram has a title stating type and scope, and a key/legend;
  - every element states its type, has a short description of its responsibility, and (containers,
    components) its technology;
  - every line is one-directional and labelled with the intent of the relationship, as specific as
    possible, avoiding single words like "Uses"; inter-container links name the protocol;
  - colour coding is free but must be consistent within and across diagrams; watch black-and-white
    printing and colour blindness.
- Stand-alone test: can each diagram be (mostly) understood without a narrative?
- Review checklist (yes/no questions): title? type and scope clear? key? every element named, typed
  and understood? meaning of every colour, shape, icon, border style, element size understood? every
  arrow labelled, with the label matching its direction? arrow heads and line styles understood?
- FAQ: C4 covers static structure only; for processes, state or data models use other diagrams. When
  one diagram gets too complex, split it into several simpler diagrams each with a specific focus.
- Boxes and arrows are the default, not a requirement; the site mentions force-directed graphs and
  interactive zoomable diagrams as alternatives over the same model.

## Short quotes (optional, each < 40 words)
- "ask a software developer to communicate the software architecture of a software system using
  diagrams and you'll likely get a confused mess of boxes and lines."
- "Every line should be labelled, the label being consistent with the direction and intent of the
  relationship".

## Why it matters for this wiki
The clearest available example of a diagram *discipline* rather than a notation: fixed levels of
abstraction, one level per diagram, and a checklist that a program can run against a generated
diagram. The rules generalise to any box-and-arrow explanation.
