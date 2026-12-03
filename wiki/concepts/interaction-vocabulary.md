---
title: Interaction vocabulary of interactive articles
type: concept
tags: [interaction, widgets, catalogue, sliders, direct-manipulation, sandbox]
sources: [raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/seeing-theory.md, raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/interactive-articles/case-2018-four-more-design-patterns.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/rose-samwho-visualisations.md, raw/interactive-articles/explorabl-es-faq.md]
updated: 2026-12-02
---
# Interaction vocabulary of interactive articles

The exemplars in this strand use a small, repeating set of interaction types. This page lists them with
what each is for, where it was observed, and what it costs, ordered roughly from least to most reader
effort. It is a vocabulary, not the pattern catalogue; whether to interact at all is covered in
[interaction as a cost](interaction-as-a-cost.md) and [cost of interactivity](cost-of-interactivity.md).

## The vocabulary

| # | Interaction | Reader does | Good for | Seen in |
|---|---|---|---|---|
| 1 | Watch-only live figure | nothing; maybe sets speed | first contact with a behaviour | Setosa Markov figure 1 (controls disabled, speed slider only) |
| 2 | Stepper / segmented sequence | next, back, scrub | processes with discrete states; pacing | cited by Hohman et al. (segmenting; stepper vs scroller studies); Alammar's numbered steps are the static form |
| 3 | Run once / run many | presses "flip" or "flip 100 times" | anything stochastic: mechanism, then law | Seeing Theory |
| 4 | Parameter slider | drags a slider bound to one variable | how output depends on one quantity | Momentum (step-size, momentum); Setosa matrix cells; Patel's first drafts |
| 5 | Scrubbable number in prose | drags a number inside a sentence | tying a sentence to a figure | Patel line drawing (after [Tangle](../entities/tangle.md)) |
| 6 | Direct manipulation | drags the object itself (endpoint, centre, radius handle) | geometric inputs: positions, sizes | Patel; reported for Ciechanowski (unverified) |
| 7 | Choose a preset / case | dropdown or buttons | comparing named cases; safe starting points | Setosa kernel dropdown and playground presets |
| 8 | Hover / tap to inspect | points at an element | details on demand; linking two views | Setosa pixel inspection and matrix-to-arrow highlight |
| 9 | Predict, then reveal | commits a guess, sees the truth | surprising facts and trends | NYT "You Draw It" via Hohman et al. and Case |
| 10 | Bring your own input | uploads an image, types a town or job | relevance, transfer to the reader's case | Setosa image upload / webcam; personalisation examples in Hohman et al. |
| 11 | Puzzle / goal | must reach a state to proceed | proving understanding | Case's "Puzzle It Out" |
| 12 | Playground / sandbox | edits anything | consolidation at the end | Setosa playgrounds; Case's sandbox endings |

For item 9 see [prediction before reveal](prediction-before-reveal.md). Items 11 and 12 are treated at
length in [explorable narrative structure](explorable-narrative-structure.md).

## The default: reader controls input, page shows output

Amit Patel: "What I most often do for interaction is let the reader change the inputs to the algorithm
and then I show the outputs." This covers items 4 to 7 and is the backbone of Red Blob Games, Setosa,
Seeing Theory and the [Distill](../entities/distill-pub.md) momentum figures. To design one, decide:

- **What varies and what is fixed.** Few inputs. Patel's diagrams expose two or three. (His 2021 redesign
  posts reportedly make this choice the centre of diagram design; unverified. His Diagram Design page of 3 Nov 2022 does show him trying many variants of one diagram.)
- **Slider or direct manipulation.** Slider for abstract scalars (a rate, a probability, a count). Drag the
  thing itself for positions and sizes. Patel prototypes with sliders, then upgrades; drag handles more
  than doubled his code (about 130 versus 55 lines).
- **Constraints.** Clamp to valid ranges, snap to meaningful values, handle degenerate cases (zero-length
  line). Setosa turns invalid matrix input red instead of failing.
- **Immediate, continuous response.** The output updates during the drag, not on release (observed in all
  exemplars read in source; stated as a requirement by none of them, so listed here as observed practice).
- **A starting state that already shows the point.** The momentum hero opens at step-size 0.02 and
  momentum 0.99 (values visible in the page source), a setting where the behaviour in question is on
  screen before the reader touches anything (assumption about the intent).

## Affordance and polish

From Patel's finishing checklist
([line-drawing note](../../raw/interactive-articles/patel-2017-making-of-line-drawing.md)):

- Change the cursor over anything interactive; add a drop shadow to handles.
- Interactive elements look bolder than passive ones.
- Hit areas larger than the visible handle (an invisible circle behind the visible one); larger still for
  touch.
- Keep the control's size stable as its content changes (number of digits).
- On touch: capture the pointer, stop the page from scrolling while dragging.
- State the instruction in the prose above the figure (Setosa, Seeing Theory).
- (unverified) Pause simulations that are off-screen ([Sam Rose](../entities/sam-rose-samwho.md)).

## Sequencing interactions within a piece

A pattern visible across Setosa, Patel and Case (the generalisation is ours; assumption):

1. watch-only figure,
2. one control,
3. two linked views,
4. a preset-driven comparison,
5. open playground.

Control is handed over gradually. Each figure adds at most one new kind of interaction, and the open
sandbox comes last, where Case says it belongs for all but the simplest systems.

## What does not count

The explorables hub draws the line at "a boring ol' quiz with only one right answer"
([FAQ note](../../raw/interactive-articles/explorabl-es-faq.md)). "Click to continue" is navigation, not
one of the interactions above; see [interaction as a cost](interaction-as-a-cost.md).

## Generating it from text

Given a planned figure and its concept, select by the kind of thing the reader should vary (assumption;
our mapping):

| The text says... | Use |
|---|---|
| "depends on", "as X increases" | parameter slider on X |
| a position, shape or layout matters | direct manipulation |
| "on average", "in the long run", "probability" | run once / run many |
| "first ..., then ..., finally ..." | stepper |
| "surprisingly", "most people think" | predict, then reveal |
| "for example A, B, C" | presets |
| "each term", "each component" | hover to inspect |
| "in your case" | bring your own input |

Then cap it: at most two or three inputs per figure, one new interaction type per figure, and a default
state that makes the point without any input.

## Related

- [Interaction as a cost](interaction-as-a-cost.md)
- [Cost of interactivity](cost-of-interactivity.md)
- [Affordances of interactive articles](affordances-of-interactive-articles.md)
- [Linked representations](linked-representations.md)
- [Reactive document](reactive-document.md)
- [Red Blob Games](../entities/red-blob-games.md), [Seeing Theory](../entities/seeing-theory.md),
  [Setosa](../entities/setosa-explained-visually.md)
