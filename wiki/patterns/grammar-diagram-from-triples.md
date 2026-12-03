---
title: Grammar diagram from triples
type: pattern
tags: [visual-form, concept-map, causal-loop, argument-map, architecture, static]
sources: [raw/static-visual-formats/novak-canas-2008-theory-underlying-concept-maps.md, raw/static-visual-formats/systems-thinker-causal-loop-diagrams.md, raw/static-visual-formats/brown-c4-model.md, raw/static-visual-formats/richards-engelhardt-framework-secondary.md, raw/non-stem-and-professional-explanation/cullen-2018-argument-visualization.md, raw/non-stem-and-professional-explanation/wikipedia-argument-map.md, raw/tooling/mermaid-intro.md, raw/tooling/d2-readme.md]
updated: 2026-12-02
---
# Grammar diagram from triples

Merges "Proposition map (concept map)", "Feedback loop with behaviour curve", "Argument map to repair",
"Self-explanatory box-and-arrow checklist" and the static half of "Zoom-level diagram set".

## Intent
Extract (thing, relation, thing) triples from the text and render them in a diagram type that has an
explicit grammar, chosen by the question: concept map (how do these ideas hang together?), causal loop
diagram (why does it grow, stall or oscillate?), argument map (what supports or objects to this claim?),
architecture diagram (what is it made of, at which zoom?). Verify by reading every triple back as a
sentence against the source.

## When to use / when not
- Concept map: structure of a body of knowledge under one focus question; weak for sequence and quantity.
- Causal loop: feedback behaviour over time; not magnitudes, not sequence.
- Argument map: contested claims; benefits are reported for coached *production*, not for reading a finished
  map.
- Architecture (C4-style): systems at one level of abstraction per diagram.
- Not free-form boxes and arrows: without a grammar a diagram "fails utterly".

## How it works
1. Focus question in the title, plus diagram type and scope.
2. Extract triples; budget about 15-25 concepts (concept map) or apply the boundary test ("if I doubled or
   halved this variable, would it matter to the issue?") for loops.
3. Grammar per type:
   - Concept map: noun nodes, verb-phrase link labels, general on top, informative cross-links only.
   - Causal loop: variables named as quantities (not events), links signed +/-, loops labelled R or B by the
     parity rule (odd number of opposite links = balancing), delay marks; pair each loop with a one-sentence
     loop story and a small behaviour-over-time curve; one loop per step.
   - Argument map: contention on top, "because" (supports) and "however" (objections) brackets, linked
     co-premises grouped, dashed box for an implicit premise; a reader task can be to fill the missing
     premise.
   - Architecture: typed, described boxes; one-way, verb-labelled arrows; one level per diagram.
4. Key for every visual variable; one meaning per visual means; acronyms expanded.
5. Read each triple back as a sentence; walk each loop aloud as a story.

## Exemplars
- [C4 model](../entities/c4-model.md) (https://c4model.com/).
- Novak and Cañas's technical report on concept maps (https://cmap.ihmc.us/docs/theory-of-concept-maps).
- The Systems Thinker on causal loop construction (https://thesystemsthinker.com/causal-loop-construction-the-basics/;
  not re-checked, returned 403).
- Cullen et al.'s argument-map notation (https://www.nature.com/articles/s41539-018-0038-5).

## Evidence
- Grammar and procedures are practitioner documentation: [concept map](../concepts/concept-map.md),
  [causal loop diagram](../concepts/causal-loop-diagram.md), [argument and issue maps](../concepts/argument-and-issue-maps.md),
  [self-explanatory diagram rules](../concepts/self-explanatory-diagram-rules.md).
- Argument mapping: Cullen et al. 2018 quasi-experiment (seminar with weekly mapping and feedback, LSAT
  logical reasoning d = 0.71), mostly proponents; no evidence that reading a finished map helps
  ([argument and issue maps](../concepts/argument-and-issue-maps.md)).
- Richards-Engelhardt (secondary): meaningless gradients and sizes are the typical defect of published
  diagrams ([strand: static visual formats](../syntheses/strand-static-visual-formats.md)).
- Concept-mapping research literature not reviewed (open).

## Generating it from text
Triples are the intermediate representation: emit them as a table with a source sentence per triple, a sign
(loops) or support/objection type (arguments). A finished map shows everything at once, so present it by
[one new thing per step](one-new-thing-per-step.md) or with a marked reading path. Render via [Mermaid](../entities/mermaid.md), D2 or
Graphviz (layout automated) and check the output against the checklist.

## Fits
Static: native. Slides: build one loop or branch per slide. Interactive: step through loops; hover a node
for its source sentence.

## Related patterns
[Form from the question](form-from-the-question.md) · [Black-box zoom](black-box-zoom.md) ·
[Swimlane and step list](swimlane-and-step-list.md) · [Editorial lint pass](editorial-lint-pass.md)
