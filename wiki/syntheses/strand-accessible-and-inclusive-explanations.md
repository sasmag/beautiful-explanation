---
title: "Strand: accessible and inclusive explanations"
type: synthesis
tags: [strand, accessibility, inclusion, plain-language, generation]
sources: [raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/accessible-and-inclusive-explanations/diagram-center-poet-image-description-guidelines.md, raw/accessible-and-inclusive-explanations/highcharts-accessibility-and-sonification.md, raw/accessible-and-inclusive-explanations/jung-2021-visualization-alt-text.md, raw/accessible-and-inclusive-explanations/lundgard-satyanarayan-2022-four-level-model.md, raw/accessible-and-inclusive-explanations/olli-and-data-navigator.md, raw/accessible-and-inclusive-explanations/w3c-coga-making-content-usable.md, raw/accessible-and-inclusive-explanations/w3c-wai-complex-images-tutorial.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md, raw/accessible-and-inclusive-explanations/netzwerk-leichte-sprache-regelwerk.md, raw/accessible-and-inclusive-explanations/plain-language-sources-digital-gov-iso-din.md, raw/accessible-and-inclusive-explanations/wery-diliberto-2017-opendyslexic.md, raw/accessible-and-inclusive-explanations/microsoft-accessible-powerpoint.md, raw/accessible-and-inclusive-explanations/gernsbacher-2015-captions-and-curb-cut.md, raw/accessible-and-inclusive-explanations/readability-formulas-limits.md]
updated: 2026-12-02
---
# Strand: accessible and inclusive explanations

**Scope.** 15 raw notes on describing figures, accessible interactives, motion, plain language, slides and curb-cut evidence.
Fetch depth varies (see each note's `fetched:`); gaps are listed at the end.

## What the strand teaches
1. **Accessibility for explanation is mostly explanation craft made explicit.** Takeaway titles, stated purpose, one axis, annotations, one term for one thing, chunking, a
   visible summary next to the figure: Chartability, COGA and Highcharts all list these as accessibility requirements. Highcharts' best
   advice needs no accessibility option at all: title, axis titles, series names, units, and a *visible* description.
2. **A figure needs a described structure, not one string.** Short alt + visible long description + data table
   ([describing figures](../concepts/describing-explanatory-figures.md)); richer structure as a navigable tree
   ([Olli, Data Navigator](../entities/olli-and-data-navigator.md)). A generator already holds the spec or graph, so this is cheap.
3. **Order matters and is testable:** type and gist, frame, facts, pattern, data; claim separate.
4. **Interaction contracts are small and standard:** slider keys, a non-drag alternative, polite atomic live region
   ([accessible interactive figures](../concepts/accessible-interactive-figures.md)).
5. **Motion needs a first-class static path** ([motion](../concepts/motion-and-transition-design.md)).
6. **Language level is a parameter**, because plain, Einfache and Leichte Sprache differ and some rules contradict explanation
   craft ([plain language](../concepts/plain-language-and-easy-read.md), [cognitive accessibility](../concepts/cognitive-accessibility.md)).
7. **Checks can run in the repair loop** ([checks](../concepts/accessibility-checks-for-generated-explanations.md)).

## Strongest transferable techniques
- Emit every non-trivial figure as `figure > img/svg + figcaption (headings, prose, table)`.
- Compute Levels 1-2 of the description from data; let the model write Level 3; keep the author's claim as a separate caption (Lundgard and Satyanarayan's own proposal).
- Steps-as-data: each step already has text and `altText`; add a long description and a "what changed" line, and the stacked
  linear fallback and keyboard stepper come almost free ([steps as data](../concepts/steps-as-data.md)).
- Use a single reduced-motion renderer path: cuts plus changed-element emphasis plus a text line.
- Do not optimise readability scores; apply structural rules (one idea per sentence, defined terms, consistent words).
- Assertion-evidence headlines double as unique slide titles ([slides](../concepts/accessible-slides-and-documents.md)).

## Disagreements and tensions (recorded)
- **Interpretation in descriptions:** blind readers (63%) wanted none; sighted readers (41%) wanted a story (Lundgard and Satyanarayan). Explanations need the claim: separate it.
- **Colour in descriptions:** Poet says skip arbitrary colours; Jung et al.'s participants often wanted them.
- **Length:** most guidelines say two sentences; most Jung participants wanted more, because charts carry information absent from the article.
- **Hidden vs visible descriptions:** screen-reader-only text is common; W3C and Highcharts both argue visible helps everyone.
- **Easy-read vs craft:** no metaphor, no percentages, no questions in text versus [analogy](../concepts/conceptual-metaphor.md), quantitative argument and question-driven explanation.
- **Dyslexia fonts:** popular, but the one study read found no benefit; plain spacing and alignment rules are the evidence-backed part (small, mixed evidence).
- **Easy vs Einfache Sprache standards:** sources disagree whether a rulebook exists for Einfache Sprache.
- **Motion limits:** Chartability's 2 s ceiling is stricter than the Heer-Robertson transition timings used elsewhere in this wiki.

## Open questions
- Do visible long descriptions or plain-language variants help non-disabled learners of explanatory graphics? No direct study found; Gernsbacher's captions claim is contested and was read secondarily only.
- How do real screen readers handle scrollytelling steps and sticky graphics? No study found.
- Does sonification aid *explanation*? Only vendor claims seen.
- What are ISO 24495-1's four principles and the BDA style guide's exact advice? Paywall and 404; unread.
- Can an LLM judge approximate Leichte Sprache testing? The rulebook says only target readers can validate.
- MathML/MathJax speech and STEM description guidelines (requested for this strand) were not researched; remains open.
- reveal.js and accessible PDF specifics, Apple's slide guidance, and Data Navigator's paper were not read.
- Machine-checkable status of each Chartability heuristic was not tested by running axe-core.

## Candidate pages from this strand
Concepts: [describing explanatory figures](../concepts/describing-explanatory-figures.md), [accessible interactive figures](../concepts/accessible-interactive-figures.md),
[plain language and easy read](../concepts/plain-language-and-easy-read.md), [cognitive accessibility](../concepts/cognitive-accessibility.md),
[accessibility checks](../concepts/accessibility-checks-for-generated-explanations.md), [accessible slides](../concepts/accessible-slides-and-documents.md).
Entities: [Chartability](../entities/chartability.md), [Olli and Data Navigator](../entities/olli-and-data-navigator.md), [DIAGRAM Center](../entities/diagram-center.md), [plain-language standards](../entities/plain-language-standards.md).
