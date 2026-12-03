---
title: Anatomy of an interactive explainer article
type: concept
tags: [structure, interactive-articles, sequencing, template, comparison]
sources: [raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/seeing-theory.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/interactive-articles/case-2017-how-i-make-explorable-explanations.md, raw/interactive-articles/case-2014-explorable-explanations-design-patterns.md, raw/interactive-articles/ciechanowski-articles-secondary.md, raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md]
updated: 2026-12-02
---
# Anatomy of an interactive explainer article

This page compares the structure of the exemplars read in the interactive-articles strand and extracts
the parts that recur. It concerns the long-form article (text column with embedded figures). For the
game-like explorable see [explorable narrative structure](explorable-narrative-structure.md).

Basis: sources of five exemplars were read (Why Momentum Really Works, The Illustrated Transformer, two
Setosa pages, one Seeing Theory chapter, two Red Blob Games making-of pages). Ciechanowski's articles are
included from secondary descriptions only and marked (unverified).

## Three sizes of the form

| Size | Exemplar | Shape | Length |
|---|---|---|---|
| Short | [Setosa](../entities/setosa-explained-visually.md) | one concept, about six beats, ends in a playground | roughly 450 to 600 words, 3 to 5 figures |
| Long argument | [Distill](../entities/distill-pub.md) momentum article, [Jay Alammar](../entities/jay-alammar.md), [Ciechanowski](../entities/bartosz-ciechanowski.md), [Red Blob Games](../entities/red-blob-games.md) | one topic built up over many sections | Alammar: about 4,600 words, 37 images |
| Textbook grid | [Seeing Theory](../entities/seeing-theory.md) | uniform units, no arc | 2 to 3 sentences plus one visualisation per section |

## The recurring parts

### 1. Opening: something to look at, and a question
- Momentum: a live figure with two sliders above the first paragraph; its caption ends "What is going
  on?".
- Setosa: one paragraph with an everyday anchor, then a running animation.
- Red Blob Games (in the making-of pages): the finished interactive diagram is shown first as "the goal".
- Alammar: the whole model as one box.
- Case's rule for explorables is the same: start with a question the reader cares about
  ([how I make explorables](../../raw/interactive-articles/case-2017-how-i-make-explorable-explanations.md)).

Common element: within the first screen the reader sees the phenomenon in its simplest whole form, before
any definitions. Prerequisites and history do not come first in any exemplar read.

### 2. The familiar story and its gap (optional but strong)
Momentum states the popular picture (a heavy ball rolling downhill), grants that it "isn't wrong", then
lists what it cannot explain. Setosa's Markov page does a small version: independent coin flips fail to
look like real weather. The reader's existing model is used as the starting point and shown to be
insufficient, which creates the need for the article.

### 3. A minimal model carried all the way through
- Momentum: the convex quadratic, "rich enough ... yet simple enough to be understood in closed form".
- Alammar: a two-word input sentence; a six-word output vocabulary.
- Setosa: a two-state chain.
- Seeing Theory: a coin, a die.
- Ciechanowski: a crank, then a cannon that fires once, then a piston engine (checked 2026-12-03).

Every exemplar picks the smallest instance that still shows the behaviour and keeps the same instance on
screen across many figures. This is also what makes [layered diagrams](one-diagram-per-concept.md)
possible.

### 4. The body: units of "short text + one figure"
- One idea per unit. The figure follows the paragraph that sets it up.
- The instruction for the figure is written into the prose directly above it ("Hover over a pixel...",
  "Roll the die to see...").
- Units are ordered by one of two schemes, see [progressive construction](progressive-construction.md):
  bottom-up (add one part at a time: Patel, Ciechanowski, Setosa) or top-down zoom (open the box one level
  at a time: Alammar).
- Hard units are done twice: intuition first, then mechanics (Alammar's "at a High Level" then "in
  Detail"); or concrete form first, then compact notation (vectors then matrices; diagram then transition
  matrix).
- Long articles alternate theory with worked cases: Momentum has two sections titled "Example: ...".

### 5. Consolidation points
After several partial views, one figure or section gathers them: Alammar's "put them all in one visual"
and "Recap Of Training"; Patel's final diagram with all layers on. (Assumption: this compensates for the
fragmentation that one-idea-per-figure causes.)

### 6. Ending: open the system up
- Setosa: a playground with presets where the reader builds their own case.
- Case: a sandbox, so the reader can ask their own questions.
- Momentum and Alammar: no sandbox; a "where to go next" section with other interpretations and reading.
- Seeing Theory sections just stop.

### 7. Around the text
- Asides are moved out of the main line (Distill notes; Case's blog uses hover footnotes and expandable
  "nutshell" explanations, per the blog's credits file).
- Acknowledgements that credit editors and designers by contribution (Momentum).
- Source code public (all exemplars read).

## A default skeleton

Synthesised from the above (assumption; no single source prescribes this):

1. Hook figure showing the whole phenomenon in its simplest form, with a question.
2. What you probably believe, and where that belief runs out.
3. The minimal model we will use, introduced in one unit.
4. Body units, each: two to five sentences, one figure about one concept, one instruction, one takeaway.
   Order by construction or by zoom. For each hard concept: intuition unit, then mechanics unit.
5. A consolidation figure after every three to five units.
6. One worked example on a realistic case.
7. Ending: playground with presets (interactive output) or recap figure plus next steps (static output).

The same skeleton maps to slides by making each body unit one slide and each consolidation figure a
summary slide, which is how The Illustrated Transformer is reused in teaching (assumption about how
lecturers use it; the course use itself is stated on the page).

## What varies, and what that suggests

- **Narrative versus template.** Distill, Ciechanowski and Case build an argument; Seeing Theory and
  Setosa fill a template. Templates are easier to generate and easier for readers to navigate; arguments
  are more memorable (assumption) and need the but/therefore chaining Case describes.
- **Voice.** Alammar and Patel write in the first person and admit confusion or mistakes; Seeing Theory is
  impersonal. [Sam Rose](../entities/sam-rose-samwho.md)'s playful framing drew mixed reactions (unverified).
- **Amount of text.** From Seeing Theory's two sentences per figure to Momentum's full mathematical
  derivations.

## Related

- [Progressive construction](progressive-construction.md)
- [One diagram per concept](one-diagram-per-concept.md)
- [Interaction vocabulary](interaction-vocabulary.md)
- [Explorable narrative structure](explorable-narrative-structure.md)
- [Ladder of abstraction](ladder-of-abstraction.md)
- [Strand overview](../syntheses/strand-interactive-articles.md)
