---
title: Cast and scene
type: pattern
tags: [strategy, personification, comics, dialogue, static, slides]
sources: [raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md, raw/static-visual-formats/mccloud-understanding-comics-secondary.md, raw/visual-math-craft/muller-2008-misconceptions-in-multimedia.md, raw/other-traditions-and-critiques/french-tv-explainers-wikipedia-fr.md, raw/other-traditions-and-critiques/educational-manga-search-snippets.md, raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md]
updated: 2026-12-03
---
# Cast and scene

Merges "Cast and scene" and "Asker/explainer dialogue skeleton".

## Intent
Personify the three to five components or forces that matter as simple characters, then stage the
smallest concrete situation (a conflict, a wait, a hand-off) in which the main point becomes visible.
Speech and thought bubbles state what each component is trying to do, and only say true things.

## When to use / when not
- Use for systems of interacting agents (processes, programs, network components, institutions, inner
  psychological forces) where intent and timing matter.
- Use a two-voice variant (an asker who poses the reader's questions, an explainer who answers with
  models) when misconceptions should be voiced.
- Not as a wrapper around content that does not involve agents: search summaries of manga/comic studies
  found no clear comprehension gain from story wrappers (unverified), and irrelevant charm risks becoming
  a seductive detail.

## How it works
1. **Cast**: pick the 3-5 components that matter; draw each as a simple figure (stick figures suffice).
   Choosing the cast is already an explanation.
2. **Scene**: one specific situation, one idea. "Two programs and one mutex: program 2 thinks 'not my turn
   yet'."
3. Bubbles carry intent and state; captions carry the general rule.
4. Decide the narrator: author or character, visible or not, showing or telling.
5. Cut the scene into panels where the reader could not narrate the gap otherwise
   ([key-frame panels](key-frame-panels.md)).

## Exemplars
- [Julia Evans](../entities/julia-evans.md)'s zines and comics, e.g. the mutex comic (https://jvns.ca/teach-tech-with-cartoons/).
- [Tim Urban](../entities/tim-urban-wait-but-why.md)'s characters for procrastination in Wait But Why (https://waitbutwhy.com).
- C'est pas sorcier's split between a field reporter and an explainer with models
  ([raw note](../../raw/other-traditions-and-critiques/french-tv-explainers-wikipedia-fr.md); Wikipedia only).
- Muller's "dialogue" treatment: one speaker voices misconceptions, both work through them.
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): samwho's Hashing uses a cartoon husky, Haskie, as the reader's proxy: four full-bleed
  grey asides with a drawing and an italic quote voice the reader's objection, and the next paragraph answers it
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md)). This is a variant where the character is the reader, not a system
  component. Polygons personifies its agents with faces and moods ([raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)).

## Evidence
- Practitioner documentation: [personification and staged scenes](../concepts/personification-and-staged-scenes.md);
  Evans lists "staging relevant scenarios" among three core skills.
- McCloud (secondary) on simple characters being easier to identify with
  ([comics grammar](../concepts/comics-grammar-closure-and-transitions.md)).
- Muller 2008: the dialogue treatment produced a large gain (0.83) over plain exposition, abstract-level
  ([misconceptions first](../concepts/misconceptions-first.md)).
- No controlled evidence for personification as such (open); coherence research warns against amusing
  elements that do not carry the mechanism ([coherence and seductive details](../concepts/coherence-and-seductive-details.md)).

## Generating it from text
Extract agents and their goals from the input; keep 3-5; write each character's one job; find the
smallest situation where their interaction produces the point; write bubbles as claims to be fact-checked
against the source. Render as SVG panels with code-drawn text ([labels on the marks](annotate-the-finding.md)).

## Fits
Static comics and one-pagers: native. Slides: one panel per build. Interactive HTML: panels in a stepper;
optionally let the reader trigger the event.

## Related patterns
[Key-frame panels](key-frame-panels.md) · [One-page explainer](one-page-explainer.md) ·
[Wrong model made to fail](wrong-model-made-to-fail.md) · [Bounded analogy](bounded-analogy.md)
