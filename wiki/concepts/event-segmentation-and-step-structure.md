---
title: Event segmentation and step structure (how to cut a procedure into steps)
type: concept
tags: [action-knowledge, procedures, segmentation, steps, hierarchy, assembly-instructions, step-grammar, tversky]
sources: [raw/procedural-instructions/zacks-tversky-2003-structuring-interfaces-for-procedural-learning.md, raw/procedural-instructions/agrawala-2003-step-by-step-assembly-instructions.md, raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md, raw/how-to-exemplars/google-developer-style-guide-procedures.md, raw/how-to-exemplars/wikihow-writers-guide.md, raw/procedural-instructions/lego-how-we-design-building-instructions.md, raw/how-to-exemplars/zhuang-2018-ikea-wordless-instructions.md]
updated: 2026-12-03
---
# Event segmentation and step structure

What a **step** is, how big it should be, how steps group, and what goes inside one. Research on how people perceive
activity (Zacks, [Tversky](../entities/barbara-tversky.md)) and on assembly instructions (Agrawala, Heiser, Tversky
and colleagues) agrees with documented style guides (Google, wikiHow). The step *object* for generation is on
[steps as data](steps-as-data.md); diagram forms are on [process and procedure diagrams](process-and-procedure-diagrams.md).

## How people segment activity

People chunk continuous activity into discrete, **hierarchically nested** units. Coarse units change with the object
or a large part; fine units change with the action on that object; more than 90% of people's segment descriptions
were actions on objects ([Zacks & Tversky 2003](../../raw/procedural-instructions/zacks-tversky-2003-structuring-interfaces-for-procedural-learning.md)).
People think of assembly as a hierarchy of operations (subassemblies, significant parts, fasteners); for most
build-at-home objects a two-level hierarchy suffices ([Agrawala et al. 2003](../../raw/procedural-instructions/agrawala-2003-step-by-step-assembly-instructions.md)).

Consequence: **a step is verb + object**, and steps group under subgoals named by the object or the result.

## Hierarchy helps only when it matches the task

Zacks & Tversky tested a hierarchical (subgoal-structured) interface on two tasks:

- **Saxophone** (obligatory order; hierarchy taken from people's own segmentation, n = 35): fewer order errors in
  recall, but the effect only approached significance.
- **Zoob toy** (several possible orders; hierarchy from the manufacturer, n = 32): the structured interface
  significantly worsened order of performance (p < .01) and recall (p < .05).

So the "hurt" is the firmer result. Impose a hierarchy only when the order is obligatory or the text gives natural
subgoals (recorded as contested on the [procedural strand](../syntheses/strand-procedural-instructions.md)).

## Step size and number

- One diagram per major step, **one significant new part per step** (fasteners may be grouped); people prefer a
  sequence of diagrams to one diagram showing everything (Agrawala; Heiser).
- **No step omitted**, order explicit by number or reading order (Heiser et al. 2004,
  [note](../../raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md)).
- **Collapse repetition** after a few full showings (Agrawala; the system's default shows the first two).
- LEGO's instruction team decides steps, pieces per step and camera angle, and derives the building order by building
  the model many times from scratch (second-hand through a summarising tool; unverified)
  ([note](../../raw/procedural-instructions/lego-how-we-design-building-instructions.md)).
- Order for momentum, not only logic: IKEA starts a chest of drawers with the frame so the user sees an early success
  ([note](../../raw/how-to-exemplars/zhuang-2018-ikea-wordless-instructions.md)).

## Inside a step: a stable grammar

| Element | Rule | Source |
|---|---|---|
| Location | first ("In Google Docs, click ...") | Google style guide |
| Goal | before the action ("To start a new document, click ..."), or the colon form when "To ..." would make a required step look optional | Google |
| Action | imperative verb, one action per step, verb first | Google; wikiHow |
| Result | after the action, in the same paragraph ("The query results appear ...") | Google; Diataxis' "narrative of the expected" |
| Justification | after the action ("You need it later.") | Google |
| Summary | the first sentence summarises the whole step, for skimmers | wikiHow |
| Decisions | "Focus on one reader decision at a time"; optional steps marked "Optional:" | Google |
| Alternatives | separate Methods (alternative approaches) from Parts (all required) | wikiHow |

Sources: [Google developer style guide](../../raw/how-to-exemplars/google-developer-style-guide-procedures.md);
[wikiHow Writer's Guide](../../raw/how-to-exemplars/wikihow-writers-guide.md). Google orders location, goal and
action explicitly; it does not rank result against justification.

## Pictures and text

People with busy hands skip text: the picture must carry the action, text carries what pictures cannot show
(conditions, reasons, tolerances) (Heiser, stage 3). **Action diagrams** (new part pulled apart, guidelines and arrows
to its attachment point) beat **structural diagrams** where attachments differ; **visibility** of new parts and
attachment points is "perhaps the strongest" principle; keep the viewpoint constant (Agrawala; Heiser). Principle-based
generated instructions beat factory instructions on assembly time (10.2 vs 16.0 min; n = 30, 10 per condition; errors
0.5 vs 0.6, a negligible gap) ([Heiser](../../raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md)).
Motion: see [animation versus static graphics](animation-versus-static-graphics.md#human-movement-and-procedural-motor-knowledge).

## Beyond physical tasks (assumption)

For conversations and meetings the same logic suggests phases (coarse units, named by goal) and moves (fine units,
verb + object: "name the observed behaviour", "ask for the other person's view"). A phase map differs from a step list
in that its phases are goals with judgement, not fixed actions ([interpersonal strand](../syntheses/strand-interpersonal-skills.md)).
Untested.

Related: [minimalism](minimalism-in-instruction-design.md), [key-frame panels](../patterns/key-frame-panels.md),
[swimlane and step list](../patterns/swimlane-and-step-list.md), [one new thing per step](../patterns/one-new-thing-per-step.md),
[knowledge-types hub](knowledge-types-for-explanation.md).
