---
title: One-page explainer
type: pattern
tags: [visual-form, one-pager, zine, cheat-sheet, overview, static]
sources: [raw/static-visual-formats/evans-2016-zines-and-cute-drawings.md, raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md, raw/static-visual-formats/evans-2020-how-i-write-useful-programming-comics.md, raw/static-visual-formats/wang-2020-cheat-sheets-for-data-visualization-techniques.md, raw/static-visual-formats/sketchnoting-rohde-and-wikipedia.md, raw/static-visual-formats/munroe-what-if-and-thing-explainer.md]
updated: 2026-12-02
---
# One-page explainer

Merges "Surprising-fact one-pager", "Curated list one-pager", "Slot-based cheat sheet", "Function-first
labelled anatomy" (as a template), "Overview one-pager paired with long form" and "Concept swap when it will
not fit".

## Intent
Fit one explanation on a single page or screen, using the hard budget to force selection: one surprising
fact, a curated list of under ten items, a fixed-slot cheat sheet, or a labelled anatomy. Its job is
orientation and threshold-lowering, paired with a longer form, not complete instruction.

## When to use / when not
- Use as the overview companion of any long explanation, a handout, a summary slide, a social card.
- Not as the only material for a hard topic; Evans does not claim a page teaches a topic completely.
- If the concept cannot be explained in the budget, swap to a simpler explainable neighbour rather than
  compressing.

## How it works
Pick a template:
1. **Surprising fact**: the non-obvious fact as headline ("a git branch is a pointer to a commit"), one scene
   or diagram showing it, one line on why it matters; about 50-60 words.
2. **Curated list**: "the most important N things about X", under ten items, each in a few words, in a visible
   list or grid; the selection is the value.
3. **Slot-based cheat sheet** for any thing-with-parts: anatomy, step-wise construction, meaningful patterns,
   pitfalls, well-known relative, false friends, variations.
4. **Labelled anatomy**: one large drawing, every part labelled by what it does, term in parentheses.
Then: plain register, real text, a link to the long form.

## Exemplars
- [Julia Evans](../entities/julia-evans.md)'s zines and comics (https://wizardzines.com; process posts at https://jvns.ca/blog/2016/08/29/how-i-made-a-zine/).
- Visualization cheat sheets (https://visualizationcheatsheets.github.io/).
- Munroe's Thing Explainer anatomies ([Randall Munroe](../entities/randall-munroe-xkcd.md)).

## Evidence
- Practitioner documentation only: [one-page explainer formats](../concepts/one-page-explainer-formats.md).
  Evans reports a 1200-word post taking 15 minutes versus 30 seconds for the comic of its main ideas, enough
  to decide whether to read on; budgets (about 50-60 words, under ten items) are one practitioner's examples.
- Selection under a budget as the mechanism recurs across [Isotype](../entities/isotype.md)'s transformer, Urban and Rohde
  ([strand: static visual formats](../syntheses/strand-static-visual-formats.md)).
- Overview first ([visual information-seeking mantra](../concepts/visual-information-seeking-mantra.md)).
- No measured comprehension evidence for one-pagers was found (open).

## Generating it from text
Choose the template by content: a single counter-intuitive fact -> surprising fact; many options or
commands -> curated list; a construct with parts -> cheat sheet or anatomy. Enforce the word and item budget
as hard limits in the plan; if the key idea does not fit, propose a neighbour concept instead. Run the
removal and key-idea tests ([editorial lint pass](editorial-lint-pass.md)).

## Fits
Static: native (A4, card, image). Slides: summary or handout slide. HTML: overview panel above a long article.

## Related patterns
[Main line plus details](main-line-plus-details.md) · [Cast and scene](cast-and-scene.md) ·
[Annotate the finding](annotate-the-finding.md) · [Wrong model made to fail](wrong-model-made-to-fail.md)
