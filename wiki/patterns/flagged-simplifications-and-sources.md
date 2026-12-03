---
title: Flagged simplifications and sources
type: pattern
tags: [system, honesty, sources, scope, integrity, all-formats]
sources: [raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2016-essence-of-linear-algebra-preview.md, raw/visual-math-craft/kurzgesagt-process.md, raw/production-processes/kurzgesagt-our-video-process.md, raw/production-processes/pudding-how-to-make-dope-shit-part-3.md, raw/other-traditions-and-critiques/kurzgesagt-can-you-trust-video.md, raw/other-traditions-and-critiques/french-tv-explainers-wikipedia-fr.md, raw/information-design/cairo-how-charts-lie-secondary.md, raw/data-storytelling/propublica-data-style-guide.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md]
updated: 2026-12-03
---
# Flagged simplifications and sources

Merges "Scope line and simplification flags", "Claims ledger and method section", "Content honesty
pre-check" and "Map-led argument with fixed apparatus" (its sources block).

## Intent
Simplify freely but say where: state what the piece covers and does not, mark each simplification and each
analogy's breaking point where it occurs, check the content for honesty traps before drawing, and ship a
sources-and-method block that maps claims to evidence.

## When to use / when not
- Use on every factual explanation, generated ones above all.
- Keep flags short; Sanderson notes honesty about hand-waving does not take long. Avoid "obviously" and
  "clearly".

## How it works
1. **Scope line** near the top: what this is and is not ("a short series cannot teach the subject; it lays
   intuitions").
2. **Inline flags**: "(simplified: ...)", narrow the setup so the claim is true inside it, or tip the hat to
   exceptions; mark superseded or deliberately wrong intermediate stages.
3. **Honesty pre-check** before drawing: missing baseline or denominator, selected time window, unstated
   uncertainty, correlation presented as cause, interpolated or predicted data; surface each in an annotation.
4. **Model limits** for simulations: source model, what it leaves out, an empirical check.
5. **Sources and method** block at the end (collapsible): each claim -> supporting passage or URL; list of
   simplifications; opinion marked as opinion.

## Exemplars
- [Kurzgesagt](../entities/kurzgesagt.md) publishes a source document with each video (https://kurzgesagt.org/youtube/).
- [The Pudding](../entities/the-pudding.md)'s method sections (https://pudding.cool/process/how-to-make-dope-shit-part-3/).
- Le Dessous des cartes ends every episode with sources and further reading
  ([Le Dessous des cartes](../entities/le-dessous-des-cartes.md); Wikipedia only).
- [Parable of the Polygons](../entities/parable-of-the-polygons.md) names its source model and says "real life is more nuanced" (https://ncase.me/polygons/).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Ciechanowski flags the flame front as "a simplified visualization" and lists what the
  Engine leaves out ([raw](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md)). Reuters states in the prose that it "could
  not independently verify all elements of his account" ([raw](../../raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md)). Alammar
  puts simplification notes in grey captions ("We'll represent those vectors with these simple boxes")
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md)). samwho ends with "Obligatory disclaimer"
  ([raw](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md)).

## Evidence
- Practitioner consensus: [flagged simplification](../concepts/flagged-simplification.md),
  [source sheets and method sections](../concepts/source-sheets-and-method-sections.md); Sanderson's checklist
  item 8 ([pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md)).
- Kurzgesagt's own account of its errors confirms that explainers should cite sources
  ([critiques of the explainer canon](../concepts/critiques-of-the-explainer-canon.md)).
- Cairo: most ways charts lie are about content, not drawing ([graphical integrity and proportional ink](../concepts/graphical-integrity-and-proportional-ink.md),
  [Alberto Cairo](../entities/alberto-cairo.md); secondary).
- FT: unless told, readers assume correlation is causal ([annotation layer](../concepts/annotation-layer.md)).

## Generating it from text
Keep a claims ledger during generation: every factual sentence carries a pointer to the input passage or a URL,
or is marked "(assumption)". Generate the scope line from the plan's audience and goal. Run the honesty
pre-check as a prompt over the data spec. Output the ledger as the sources block.

## Fits
All. Static: footnotes or end block. Interactive: collapsible "Sources and method". Slides: final sources slide
plus notes.

## Related patterns
[Main line plus details](main-line-plus-details.md) · [Plan before render](plan-before-render.md) ·
[Editorial lint pass](editorial-lint-pass.md) · [Simulation as argument](simulation-as-argument.md)
