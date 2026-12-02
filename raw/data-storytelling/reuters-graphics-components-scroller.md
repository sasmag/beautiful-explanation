---
title: Reuters Graphics components: Scroller and ScrollerBase documentation
author: Reuters Graphics
year: not stated (current main branch as of access date)
url: https://github.com/reuters-graphics/graphics-components/blob/main/src/components/Scroller/Scroller.mdx
type: docs
accessed: 2026-12-02
fetched: partial
---
Access note: read Scroller.mdx (about the first two thirds closely, the rest skimmed) and the start of
ScrollerBase.mdx from raw.githubusercontent.com, plus the directory listing of src/components. The hosted
Storybook (reuters-graphics.github.io) with live demos was not reachable.

## Summary
Reuters Graphics publishes the Svelte component library its graphics pages are built from. The Scroller
component is the desk's standard scrollytelling block. Its documentation shows how a scroll-driven
graphic is specified as data: an array of steps, each pairing a background graphic with foreground text and
an alt text, optionally written by reporters in an ArchieML document.

## Key points
- `Scroller` "creates a basic scrollytelling graphic with layout options" and is meant to cover most common
  layouts; `ScrollerBase` is the bare mechanism for custom work and is described as a Svelte 5 version of
  svelte-scroller.
- A step object has: `background` (a component), optional `backgroundProps`, `foreground` (a markdown
  string or a custom component), and `altText` describing the background graphic at that step.
- Layout is set by a few props seen in the examples: `foregroundPosition` (e.g. "middle", "left", "right"),
  `backgroundWidth` (e.g. "fluid"), `stackBackground` (boolean).
- Workflow with static artwork: backgrounds are often ai2svelte graphics (Illustrator artboards exported as
  Svelte components); the example uses three versions of one map, each highlighting more locations.
- Workflow with a text document: the steps are written in an ArchieML doc as a block of type `ai-scroller`
  with a `[.steps]` array; each step names its background, gives the foreground text and the alt text; the
  page code maps names to components.
- Accessibility is part of the step contract: the docs say that with a custom foreground component, authors
  must still add alt text that describes the background graphic.
- ScrollerBase exposes `index`, `offset`, `progress`, `count` and `top`, `threshold`, `bottom`, the same
  model as svelte-scroller (a fixed background and a scrolling foreground split into sections).
- The component directory also contains, among about 65 components: BeforeAfter, GraphicBlock,
  HorizontalScroller, ScrollerVideo, SimpleTimeline, InsetMap, TileMap, Legend, Table, DatawrapperChart,
  EndNotes, InfoBox.

## Why it matters for this wiki
This is a working newsroom schema for "a scroll-driven explanation as data": `steps[] = {background state,
foreground text, alt text}` plus two or three layout switches. It shows that the step text and the graphic
states can be authored in a plain document by non-programmers, which is the hand-off point an LLM would
fill. The mandatory per-step alt text is a concrete accessibility rule worth copying.
