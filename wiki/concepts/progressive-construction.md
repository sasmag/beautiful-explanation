---
title: Progressive construction (build it up, or zoom in)
type: concept
tags: [sequencing, structure, scaffolding, need-driven, zoom]
sources: [raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/case-2014-explorable-explanations-design-patterns.md, raw/interactive-articles/case-2017-how-i-make-explorable-explanations.md, raw/interactive-articles/case-faq-accessible-explanations.md, raw/interactive-articles/ciechanowski-articles-secondary.md, raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md]
updated: 2026-12-02
---
# Progressive construction

The sequencing principle shared by nearly every exemplar in the interactive-articles strand: the reader
never sees the full system cold. Either the system is **assembled** in front of them one part at a time,
or it is shown whole as a closed box and **opened** one level at a time. In both cases each step adds
exactly one new thing to a picture the reader already understands.

## Variant A: bottom-up, need-driven assembly

Start with the smallest thing that works at all. Show what it cannot do. Add the part that fixes that.
Repeat.

- **Ciechanowski, Internal Combustion Engine** (checked 2026-12-03 against the page): begins with a crank, then a cannon that
  pushes the crank only once (the ball is gone after a partial turn), and replaces the ball with a piston and
  rod so the push can repeat. Mechanical Watch starts with the mainspring (section "Power") and adds gears,
  escapement and balance in functional order.
- **Momentum ([Distill](../entities/distill-pub.md))**: gradient descent is analysed first; its failure in badly scaled valleys is shown;
  momentum is then introduced as a small tweak ("We give gradient descent a short-term memory").
- **Setosa, Markov Chains**: two states before the general matrix; independent draws fail to imitate the
  weather; the chain is the fix.
- **Red Blob Games, line drawing**: interpolate numbers, then points, then choose how many, then snap to
  the grid. Each diagram keeps the previous layers and adds one.
- **Case, "Start small, build big"**: teach each mechanic alone, then in combination: A, B, A+B, C, A+C,
  B+C, A+B+C (from the game Miegakure).

The motivating device has a name in Case's FAQ: "First give them the headache, then give them the
aspirin." A part is introduced only after the reader has felt the lack of it.

## Variant B: top-down zoom

Start with the whole as a black box with visible input and output. Open it one level. Repeat.

- **The Illustrated Transformer**: "Let's begin by looking at the model as a single black box", then
  encoder and decoder blocks, then the stack, then one encoder's two sub-layers, then the vectors, then the
  six numbered steps inside self-attention.
- This is Shneiderman's "overview first, zoom and filter, then details-on-demand" applied to exposition
  instead of to a data display (the mantra is cited by Hohman et al.; applying it to exposition is our
  reading, an assumption).

## Choosing between them

No source in the strand states a rule; the following is inferred from which exemplars use which
(assumption):

- Use **assembly** when the thing was invented to solve a sequence of problems (mechanisms, algorithms,
  derivations). The order of needs gives the order of the text.
- Use **zoom** when the thing is a fixed architecture whose parts make sense only by their role in the
  whole (a model architecture, an organisation, a pipeline). The reader needs the map before the streets.
- They combine: zoom to locate the hard part, then assemble the hard part from a minimal example. Alammar
  does this: zoom down to self-attention, then build its calculation step by step on two words.

## Rules that hold for both

1. **One new element per step**, visible as one new thing in the figure.
2. **Keep the scene constant.** Same example, same layout, same colours from step to step, so the eye
   finds the difference at once ([one diagram per concept](one-diagram-per-concept.md)).
3. **Join steps with "but" or "therefore", not "and then"** (Case). Assembly gives "but" for free: this
   works, but it fails here, therefore add the next part.
4. **Intuition before mechanism** for the hardest step (Alammar's two-pass treatment; Case's order of
   purpose, intuition, practice).
5. **Concrete before compact.** The per-item version precedes the matrix or formula version.
6. **Stop and consolidate** with a figure that shows everything built so far.
7. **Gate if readers skip.** Earth: A Primer added gating after playtests showed readers skimming past
   prerequisites (reported by Case).
8. **Segment for pacing.** Small steps the reader advances at their own speed are supported by Mayer's
   segmenting principle (as cited by Hohman et al.).

## Failure modes

- **The cold full diagram**: the complete architecture as figure one. No exemplar read does this.
- **The unguided sandbox**: every control at once. Case reports the Neural Network Playground as
  "information overload" for a beginner.
- **Unmotivated parts**: components listed in catalogue order instead of need order.
- **Scene changes**: a new example for every step, so nothing accumulates.

## Generating it from text

Extract (assumption; our procedure):

- the parts or sub-ideas and their dependencies;
- for each part, the problem that exists without it (the "headache");
- the smallest instance that exhibits the whole behaviour;
- whether the source describes a problem history (assembly) or a fixed structure (zoom).

Render a sequence of frames over one constant scene, where each frame adds one layer and is paired with a
caption of the form "X works, but Y; therefore Z". In interactive HTML this is a stepper or a scrolling
series of figures; in static output a small-multiple strip; in slides one frame per slide.

## Related

- [Anatomy of an interactive explainer](interactive-article-anatomy.md)
- [Ladder of abstraction](ladder-of-abstraction.md)
- [Explorable narrative structure](explorable-narrative-structure.md)
- [Bartosz Ciechanowski](../entities/bartosz-ciechanowski.md), [Jay Alammar](../entities/jay-alammar.md),
  [Red Blob Games](../entities/red-blob-games.md), [Nicky Case](../entities/nicky-case.md)
