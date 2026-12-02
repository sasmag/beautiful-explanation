---
title: Ladder of abstraction
type: concept
tags: [explorable-explanations, abstraction, method, sequencing, visualisation]
sources: [raw/explorable-explanations/victor-ladder-of-abstraction.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/explorable-explanations/victor-learnable-programming.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md]
updated: 2026-12-02
---
# Ladder of abstraction

A method for understanding and explaining a system: begin with one concrete, running instance; climb
by turning each thing that varies into a view of *all* its values at once; climb down again whenever
the abstract view needs grounding. From [Bret Victor](../entities/bret-victor.md)'s *Up and Down the
Ladder of Abstraction* (2011), adopted by [Nicky Case](../entities/nicky-case.md) as the middle of
every explorable.

**Source status.** Victor's essay could not be fetched. The section names "Interaction: controlling
time", "Controlling the algorithm", "Up: Abstracting over time" and "Up: abstracting algorithm
parameters" come from a secondary outline; the description of each rung below is recalled, not
checked, and marked (unverified). Case's use of the idea is verified.

## The rungs (unverified reconstruction)
Running example: an algorithm steering a car along a road.

| Rung | What the reader sees | How it is produced |
|---|---|---|
| 0 Concrete | the car at one moment, with one parameter setting, on one road | simulate |
| 0 + control | a slider for time; a slider for a parameter | interaction over one variable |
| 1 Abstract over time | the whole trajectory drawn as a trail | replace the time slider by drawing every time step |
| 2 Abstract over a parameter | trajectories for all parameter values overlaid | replace the parameter slider by drawing every value |
| 3 Abstract over the data | a summary measure plotted against a property of the road | replace the environment by a family of environments |
| Down | point at a spot in an abstract view, see the concrete case it stands for | linked views |

The general move: **a slider becomes an axis.** Whatever the reader could vary by hand is next shown
for all values simultaneously, as a trail, an overlay, small multiples or a plot against that
variable. A secondary analysis reports Victor's anatomy of any such system as independent variable
(time), structure (the rules) and data (the environment) - three things to abstract over.

## What is verified from Case
- Start on the ground: "The very first thing you should do is give the reader a concrete experience",
  chosen as a foundation for everything built on it.
- Move up "step by step, slowly"; lecturers "talking in the clouds while their audience is still on
  the ground" is the common failure.
- Sometimes step back down from abstract to concrete (Case citing Victor).
- In talk form: "Concrete, then abstract. Familiar, then unfamiliar."

*Learnable Programming* (via secondary notes) states the same sequencing for creating: "Start
constant, then vary" and "Start with one, then make many"
([Learnable Programming principles](learnable-programming-principles.md)).

## Worked instance
[Parable of the Polygons](../entities/parable-of-the-polygons.md): one shape and its rule -> the
reader moves shapes on one board -> automatic run with a graph of segregation over time (abstract
over time) -> a slider for bias (control over a parameter) -> a different starting state (vary the
data). It stops short of plotting outcome against bias, which would be the next rung.

## Why it works
(assumption, consistent with the sources) An abstraction is only meaningful to someone who knows
what it abstracts *from*. Building it in front of the reader, from a case they have handled, gives
every axis and curve a referent; the downward link lets them check any point.

## Applying it without interactivity
The upper rungs are static pictures (trails, overlays, small multiples, plots). A static page or a
slide sequence can present rung 0 as a single annotated example and each higher rung as the next
figure, with one highlighted case carried through all figures as the downward link (assumption).

## Generating it from text
Identify (1) a canonical concrete instance, (2) the variables: a progress variable (time, step),
parameters, and inputs/environment, (3) an outcome measure. Emit: the instance; a view per variable
abstracted; a consistent highlight for the original instance in every view.
