---
title: "Making of: Circle drawing tutorial"
author: Amit Patel (Red Blob Games)
year: 2022
url: https://www.redblobgames.com/making-of/circle-drawing/
type: article
accessed: 2026-12-02
fetched: partial
---
Access note: read from the Org-mode source at
https://raw.githubusercontent.com/redblobgames/making-of-circle-drawing/master/index.org. All prose was
read; embedded code listings and live step demos were not viewed. Pages it links to on redblobgames.com
("little things", "draggable", the 2021 "Redesigning my circle diagrams" blog posts) could not be fetched.

Fact-check note: Fact-check 2026-12-03: the rendered page confirms ~130 versus ~55 lines, "makes my diagrams worse", Penrose and the "documents" / "apps" passage. The "20 years" figure is not in the circle-drawing page text I could extract; it comes from his "little things" page (section 4.3 Reduce build steps): he wants pages working and updatable "in ten or twenty years", reduces build steps, but section 4.4 says he has added some fast build steps under his own control (e.g. markdown). So "no build step" below is too absolute.

## Summary
The 2022 counterpart to the line-drawing making-of, using a declarative library (Vue 2) and with much more
commentary on diagram design. Its central lesson is that a diagram should be designed around the one
concept it is meant to convey, which is often not the algorithm's output, and that the author's code for
a diagram is not the algorithm being taught.

## Key points
- Starts from an empty diagram and adds a bit at a time: shapes first, then interaction and colours.
- First diagram: output of the algorithm with reader-controlled inputs. After that, "one diagram for each
  concept", with red reserved for the main concept of that diagram.
- Redesign story: the distance diagram first kept the red in-circle tiles from the output diagram. Over a
  year after publishing he saw that red drew attention to the output when the concept was distances. The
  redesign removes the red fill, colours the distance numbers by inside/outside, draws the true circle,
  trims empty grid space and later re-uses red only for the radius measure line.
- Negative space: draw grid edges in the background colour so they do not attract attention; used when the
  focus is on paths, not when the grid itself is the subject.
- The diagram code is not the algorithm: he does not implement the whole loop, because the purpose is the
  reader's understanding, not proving the author can implement it.
- Sliders first, direct manipulation later: sliders are cheap (browser built-in), dragging the thing
  itself is usually better design but costs more (about 130 lines of JavaScript versus about 55 with
  sliders in his example). He tries the diagram with sliders before investing in drag handles.
- Drag handle details: pointer capture, touch scrolling prevention, snapping with round and clamp, screen
  to SVG to grid coordinate conversion.
- Several controls can be bound to the same variable and stay in sync.
- Dynamic figcaption that states the current values in words.
- Measure lines with arrows to show a quantity such as the radius.
- Abstraction comes late: copy/paste diagrams and let them diverge, because building the abstraction first
  "makes my diagrams worse"; the reader gets no benefit from the author's abstractions.
- Choose a coordinate system that makes the diagram code simple (1x1 centred tiles via SVG transforms).
- "Documents, not apps": start from HTML+SVG and let JavaScript power it.
- Longevity: avoids a build step so pages remain editable in 20 years; hence no React/Svelte/TypeScript.
- Considered diagramming tools such as Penrose but prefers many simple one-offs to one general tool.

## Short quotes (optional, each < 40 words)
- "The point of the diagram is help the reader understand the concepts. It's not to demonstrate that I know
  how to implement the algorithm."
- "If distances are the main idea here, then distances should draw the reader's attention."
- "I think of these as \"documents\" and not \"apps\" so I start with the HTML+SVG, and use the JavaScript
  to power the HTML+SVG."

## Why it matters for this wiki
Supplies rules a generator can apply per diagram: name the single concept, give the strongest colour only
to that concept, mute everything else, show the quantity being reasoned about (distance, radius) not just
the result. Also gives a sound default for generated pages: plain HTML+SVG, no build step, sliders unless
direct manipulation clearly pays.
