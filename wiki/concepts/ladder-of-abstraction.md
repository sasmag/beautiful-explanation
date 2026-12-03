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

**Source status.** Verified against the primary essay (October 2011) in the fact-check pass; the
first version of this page was a reconstruction from snippets and its rung 3 was wrong (see below).
Case's use of the idea is verified too.

## The rungs
Running example: an algorithm steering a car along a road (turn right by r degrees when left of the
road, left when right of it; the road has a bend angle).
Order in the essay: concrete -> control time -> control the algorithm's parameter -> abstract over time
-> step down -> abstract over the algorithm -> step down -> control the data -> abstract over the data.

| Rung | What the reader sees | How it is produced |
|---|---|---|
| 0 Concrete | the car at one moment, with one parameter setting, on one road | simulate |
| 0 + control | a slider for time; a slider for a parameter | interaction over one variable |
| 1 Abstract over time | the whole trajectory drawn as a trail | replace the time slider by drawing every time step |
| 2 Abstract over a parameter | trajectories for all turning rates overlaid; or a metric (time to finish) plotted against turning rate | replace the parameter slider by drawing every value, or summarise each run by one number |
| 3 Abstract over the data | the road's bend angle varied too; three attempts: overlay (unreadable, each trajectory sees a different road), small multiples, and a coordinate transform that "unbends" every road | the environment gets a controllable parameter, then is abstracted |
| Down | point at a spot in an abstract view, see the concrete case it stands for (e.g. compare 6.5 and 6.6 degrees to see why a trajectory bundle scatters) | linked views |

Victor stresses that the third-rung "unbent roads" picture is "too abstract" to understand alone: it
only makes sense after stepping down to a concrete case, so abstractions need a way back down.

The general move: **a slider becomes an axis.** Whatever the reader could vary by hand is next shown
for all values simultaneously, as a trail, an overlay, small multiples or a plot against that
variable. Victor states (verified) that any such system has the same anatomy: an independent variable
(usually time), a structure (e.g. an algorithm) and a dataset (e.g. an environment) - three things
to abstract over. His appendix restates abstraction as wildcards, as a line or plane in variable
space, and as adding a function argument (stepping down = partial application).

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
