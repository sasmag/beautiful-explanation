---
title: Reuters Graphics
type: entity
tags: [newsroom, data-storytelling, components, scrollytelling, accessibility]
sources: [raw/data-storytelling/reuters-graphics-components-scroller.md, raw/data-storytelling/svelte-scroller-readme.md, raw/data-storytelling/nyt-ai2html-and-archieml.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md]
updated: 2026-12-03
---
# Reuters Graphics

The graphics desk of Reuters publishes stand-alone visual stories and, unusually, the component library
they are built from: https://github.com/reuters-graphics/graphics-components ("Svelte components, SCSS and
more for Reuters Graphics pages"). No Reuters story page or process article could be reached in this
strand, so this page describes the desk only through its tooling.

## What the component library shows

- **A standard scroll block.** `Scroller` covers "most common layouts for scrollytelling"; `ScrollerBase`
  is the bare mechanism, a Svelte 5 version of svelte-scroller.
- **Steps are data.** A scroll section is an array of `{ background, backgroundProps, foreground, altText }`
  with layout switches `foregroundPosition`, `backgroundWidth`, `stackBackground`
  ([Steps as data](../concepts/steps-as-data.md)).
- **Reporters write the steps.** The docs show the array authored in an ArchieML document, the NYT-born
  format.
- **Static artwork as backgrounds.** The main documented workflow feeds Illustrator artboards (via
  ai2svelte) into the scroller: a sequence of hand-made static graphics, revealed by scroll. The example is
  three versions of one map with progressively more highlighted.
- **Alt text per step** is part of the documented contract.
- **The vocabulary of a visual story**, read off the component directory (about 65 entries): before/after
  comparison, graphic block with title and notes, horizontal scroller, scroll-driven video, simple timeline,
  inset and tile maps, legend, table, info box, end notes, Datawrapper chart embed.

## Why it matters here

It is the most explicit published schema for a scroll-driven explanation, and it shows a wire-service desk
converging on the same pattern as the NYT and The Pudding: static, annotated graphic states sequenced by
scroll, with words kept in a document.

## Gaps

Reuters' published stories, any written house rules and process talks were not reachable; the "why" behind
these components is inferred from the docs (assumption).

## Teardown (2026-12-03)

The gap above is partly closed: one story was rendered and measured in a real browser,
[the drone rescue of a Ukrainian soldier](../../raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md)
(Hunder, Hnidyi and Zafra, Oct. 2026).

- **No scrollytelling.** Three annotated Illustrator graphics (ai2svelte: artwork plus HTML labels) sit in
  the text flow after the paragraph they explain: the machine with three numbered callouts, the harness
  procedure in two steps, the rescue in three steps. Interaction is limited to a header that lets the
  reader pick Takeoff / Flight / Landing clips, and video controls.
- **Width tiers.** Text 660px (Newsreader Text 20.9px / 1.5, about 66 characters); figures at 660, 930
  ("wide") and 1200px ("wider"), i.e. up to 1.8x the column. Labels in the house sans (Knowledge) 16px;
  step numbers in yellow circles that echo the yellow harness.
- **Mobile artboards.** On a 390px screen the graphics switch to separately drawn narrow layouts (callouts
  stacked, steps vertical), the ai2html practice described for the NYT.
- **Alt text per graphic** of about 700 characters walking through the numbered steps, matching the
  `altText` field in the component docs.
- This confirms the desk pattern inferred from the component library: hand-made static graphic states with
  words kept close to them, sequenced by the reader's scrolling, not driven by it.

## Related

- [NYT Graphics](nyt-graphics.md), [The Pudding](the-pudding.md), [Scrollama](scrollama.md)
- [Scrollytelling](../concepts/scrollytelling.md)
