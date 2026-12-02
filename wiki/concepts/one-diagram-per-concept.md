---
title: One diagram per concept (designing explanatory diagrams)
type: concept
tags: [diagram-design, attention, colour, layers, red-blob-games]
sources: [raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/interactive-articles/setosa-explained-visually.md]
updated: 2026-12-02
---
# One diagram per concept

A working rule taken from Amit Patel's making-of pages ([Red Blob Games](../entities/red-blob-games.md)):
the first diagram of a tutorial shows the algorithm's output with reader-controlled input; after that,
"I try to make one diagram for each concept", and each diagram is designed so that its concept, and
nothing else, attracts the eye
([circle-drawing note](../../raw/interactive-articles/patel-2022-making-of-circle-drawing.md)).

## Output diagrams versus concept diagrams

- An **output diagram** answers "what does it do?". Inputs are manipulable, the result updates.
- A **concept diagram** answers "why does it do that?". It shows an intermediate quantity the algorithm
  reasons with (a distance, an interpolation parameter, a bounding box) and may hide the final output
  entirely.

Patel's line-drawing tutorial has one output diagram and then one diagram each for: interpolating numbers,
interpolating points, choosing the number of steps, snapping to the grid
([line-drawing note](../../raw/interactive-articles/patel-2017-making-of-line-drawing.md)). His summary of
the moment between the two kinds: "Now I have an interactive diagram. But this isn't an explanation."

## The redesign that shows the rule

In the circle tutorial, the second diagram was meant to teach the distance test. First version: the grid
from diagram one, in-circle tiles filled red, distance numbers printed on top. Patel says he did not see
the problem for over a year: red is the boldest colour on the page and it was attached to the output, so
the reader looked at the output. The redesign:

1. Remove the red fill.
2. Print the distances in two colours, inside and outside.
3. Draw the true circle so the reader sees what is being approximated.
4. Crop empty grid so the circle gets the space.
5. Bring red back for exactly one thing, the radius measure line, because the radius is the number each
   distance is compared with.

"If distances are the main idea here, then distances should draw the reader's attention."

## Rules that follow

- **Name the concept before drawing.** One sentence: "this diagram is about X". If X is two things, make
  two diagrams.
- **One accent colour per diagram, spent on the concept.** Patel: "I try to use red to highlight the main
  concept." Everything else is grey or muted.
- **Mute the scaffolding.** Draw grid edges in the background colour (negative space) when the grid is
  context; draw them normally only when the grid is the subject.
- **Do not inherit styling from the previous diagram.** The red tiles were there "because the first diagram
  did".
- **Show the quantity, not only the verdict.** Print the distance, draw the measure line, state the
  current values in a generated caption.
- **Remove what the concept does not need.** The bounding-box diagram deletes distances outside the box
  because the algorithm never computes them.
- **Build from layers.** Grid, track, points, handles, labels are separate layers; each new diagram reuses
  earlier layers and adds one. This keeps a visual constant across the series so the reader only has to
  parse the new layer.
- **Hierarchy of marks.** Interactive handles look bolder than passive labels; overlays are translucent so
  what lies beneath stays readable.
- **The diagram's code serves the reader.** It need not run the real algorithm: "The point of the diagram
  is help the reader understand the concepts."
- **Let diagrams diverge.** Copy the previous diagram and change it freely; shared abstractions come
  later, because an early abstraction pulls every diagram toward the same shape.

## Same rule in non-interactive work

The Illustrated Transformer follows it with static images: one picture per step of the self-attention
calculation, a fixed colour per kind of object across all pictures, and a separate consolidation picture
when the parts need to be seen together ([Jay Alammar](../entities/jay-alammar.md)). Setosa's Markov chain
page gives each beat its own figure even though all figures draw the same chain
([Setosa](../entities/setosa-explained-visually.md)).

## Generating it from text

For a planner working from text (assumption; our procedure):

1. List the concepts the passage needs, in dependency order.
2. For each, write the one-sentence "this figure is about X" and the quantity that makes X visible.
3. Decide the shared base layer (the constant scene) and what each figure adds.
4. Assign the accent colour to X in each figure and use the same colour for the word X in the adjacent
   prose ([linked representations](linked-representations.md)).
5. Check: would a reader glancing for two seconds look at X first? If not, mute something.

## Related

- [Red Blob Games](../entities/red-blob-games.md)
- [Linked representations](linked-representations.md)
- [Interaction vocabulary](interaction-vocabulary.md)
- [Progressive construction](progressive-construction.md)
