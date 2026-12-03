---
title: Linked representations
type: concept
tags: [multiple-representations, colour-coding, notation, hover, brushing]
sources: [raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/patel-redblobgames-secondary.md, raw/interactive-articles/seeing-theory.md]
updated: 2026-12-02
---
# Linked representations

Show the same idea in two or more forms at once (picture, numbers, formula, words, code) and make the
correspondence between them visible. The exemplars in this strand do this constantly, and it is the
cheapest technique with a clear rationale: it removes the reader's work of matching a symbol to the thing
it stands for.

## Why

- Hohman et al.: interactive articles "commonly communicate a single idea or concept using multiple
  representations"; a circle has an algebraic and a geometric definition and "both are useful, inform one
  another, and lead to different ways of thinking". Once each representation is familiar, an author can
  let readers manipulate them together.
- Mayer's multimedia principle (words plus pictures beat either alone) is the cited learning-science basis
  ([survey note](../../raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md)).
- Olah and Carter call notation "the user interface of research"
  ([research debt](research-debt-and-distillation.md)); linking a notation to a picture is a way to repair
  a bad interface without replacing it.

## Kinds of link, from cheapest to richest

1. **Shared colour.** A term in the prose, a variable in the formula and a shape in the figure have the
   same colour. The Illustrated Transformer marks words with classes such as "encoder" and "decoder" to
   colour them like their boxes. Patel's hexagon guide reportedly colours the three axes and the matching
   variables (unverified). Works in static output and slides.
2. **Side by side.** Setosa shows the Markov diagram next to its transition matrix and says what
   corresponds to what: "the cells do the same job that the arrows do in the diagram." Image Kernels shows
   the picture next to its grid of numbers.
3. **Hover or tap highlight.** Pointing at an element in one view highlights its counterpart in the other:
   a matrix cell lights its arrow (Setosa); a pixel shows the nine numbers and the sum that produce it
   (Setosa); an equation term highlights the phrase that explains it ("Colorized Math Equations", cited by
   Hohman et al.).
4. **Shared live state.** All views read the same variables, so changing one changes all. Patel binds two
   sliders and a drag handle to one radius and they stay in sync; his captions are generated from the same
   state. [Seeing Theory](../entities/seeing-theory.md) shows counts, the formula's current value and the picture updating together.
5. **Editable from either side.** The reader can change the matrix cell or drag the diagram; edit the
   number in the sentence or the handle in the figure (Patel's scrubbable numbers; see
   [Tangle](../entities/tangle.md) and [reactive document](reactive-document.md)).

## Design rules

- **Introduce representations one at a time**, then link them. Setosa shows the diagram alone first, the
  matrix second. Hohman et al.: link "once these are familiar and known".
- **Say the mapping in words once.**
- **Keep the colour assignment fixed for the whole piece.** A colour that changes meaning breaks the link.
- **Do not let one representation shout over the other.** Patel's redesign of the distance diagram is a
  case where the output colouring hid the numbers ([one diagram per concept](one-diagram-per-concept.md)).
- **Tell the truth about scale.** If the picture abbreviates (4 boxes for 512 dimensions), the caption says
  so (Alammar).
- **Pair the dense notation with the concrete one, concrete first** (vectors, then matrices).

## Generating it from text

From the source text, extract the entities that appear in more than one form: every symbol in a formula,
every named component, every quantity with a value. Build one table: entity, colour, where it appears in
prose, formula, figure and code. Render (assumption; our procedure):

- static and slides: apply the colour everywhere the entity appears, plus a legend-free direct label;
- interactive: add a shared hover state keyed by entity, and one shared state object that prose numbers,
  captions and figures all read.

This is mechanical once the entity table exists, which makes it one of the most automatable techniques in
the strand.

## Related

- [Details on demand](details-on-demand.md)
- [One diagram per concept](one-diagram-per-concept.md)
- [Interaction vocabulary](interaction-vocabulary.md)
- [Setosa "Explained Visually"](../entities/setosa-explained-visually.md)
