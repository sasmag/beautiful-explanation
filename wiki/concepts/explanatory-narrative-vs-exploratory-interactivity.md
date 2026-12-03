---
title: Explanatory narrative vs exploratory interactivity (the evidence)
type: concept
tags: [data-storytelling, evidence, recall, narrative, interactivity, engagement-metrics]
sources: [raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md, raw/data-storytelling/zhi-2019-linking-and-layout.md, raw/data-storytelling/mckenna-2017-visual-narrative-flow.md, raw/data-storytelling/segel-heer-2010-narrative-visualization.md, raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md]
updated: 2026-12-03
---
# Explanatory narrative vs exploratory interactivity (the evidence)

"Interactive data story" bundles two separable ingredients. Sarma and Kay's experiment
([note](../../raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md)) pulls them apart and measures
each. It is the main piece of controlled evidence behind the practitioner rule
[static first](static-first-visual-storytelling.md).

## The two ingredients

| | Explanatory narrative | Exploratory interactivity |
|---|---|---|
| Definition in the study | Textual messaging plus an author-prescribed sequence of steps | Controls that let the reader explore the data by changing the visual mapping |
| In Segel and Heer's terms | Messaging + ordering (author-driven) | Interactivity (reader-driven) |
| Typical form | Annotated steps via scroll or stepper | Filters, toggles, selectors, free navigation |
| Not counted | | Hover that only gives exact values of what is already shown ("trivial" interaction) |

## The experiment

- Four professionally made communicative visualisations, each rebuilt in four versions: neither ingredient,
  narrative only, exploration only, both. The "both" versions used a
  [martini glass](martini-glass-structure.md): narrative first, exploration after.
- Mechanical Turk participants; a ten-item true/false questionnaire on facts the piece was meant to convey;
  pre-registered analysis.

## Results

- **Narrative: about +10 percentage points of recall** (95% CI 6.1 to 14.3), consistent across the four
  pieces.
- **Exploration: about +2.3 points** (95% CI -1.4 to 6.0): "likely little or no practical effect".
- Time on page correlated weakly with recall. **Number of interactions did not.** The authors conclude that
  "engagement is at best an imperfect proxy for learning".

## How to read it

- Their explanation: narrative gives the information "in a concise and crystallised form" and points readers
  at what matters; undirected exploration may never reach the relevant facts, especially for readers with
  less graph literacy, and can produce spurious conclusions.
- Cost side: exploration that works across devices is the expensive part to design and build. Small benefit
  and high cost together explain, they suggest, the newsroom retreat from exploratory interactives.
- What it does **not** show:
  - Only factual recall of the author's message was measured, not understanding, transfer, or what readers
    found for themselves.
  - Interaction that asks for a prediction and gives feedback was deliberately excluded, and earlier work
    (Kim et al.; NYT "You Draw It") found it improves recall. See
    [Prediction before reveal](prediction-before-reveal.md).
  - Trust and transparency benefits (Aisch's argument) were not measured and, per the authors, have not been
    tested.
  - Systems where manipulation is the content (simulations, see
    [explorable explanation](explorable-explanation.md)) are not "exploration of a dataset" and are outside
    the study (assumption about scope; the paper studies data visualisations).

## Neighbouring findings

- Zhi, Ottley and Metoyer 2019 (abstract read directly; effect sizes not seen): a slideshow layout gave better
  comprehension than vertical scroll; explicit text-to-chart **linking** raised engagement and, with
  slides, recall ([note](../../raw/data-storytelling/zhi-2019-linking-and-layout.md)).
- McKenna et al. 2017 (abstract read directly; the preference result is second-hand via Hohman et al.): visuals
  and navigation feedback affected engagement while level of control (discrete vs continuous) may not; Hohman
  et al. report readers preferred scroller or stepper over static, with no engagement difference between the two
  ([note](../../raw/data-storytelling/mckenna-2017-visual-narrative-flow.md)).

Taken together: sequencing and messaging help; which input advances the sequence matters less; free
exploration adds little to recall of the intended message. See [Scroller vs stepper](scroller-vs-stepper.md).

## Consequences for generating explanations

1. Always generate the narrative layer: a claim per step, in order, attached to the graphic.
2. Treat exploration as optional and last. If included, it goes after the argument, labelled as such.
3. Link words to marks: the term in the sentence and the mark in the chart share a colour, label or
   highlight ([Annotation layer](annotation-layer.md)).
4. Do not judge a generated explanation by clicks or time spent. Test recall or the ability to restate the
   point.
5. Reserve interaction for the categories with their own evidence or rationale: prediction, personal
   relevance, simulation.

## Open questions

- Publication venue and final version of the Sarma and Kay paper were not checked; the note is based on a
  manuscript PDF.
- No study found in this strand measures conceptual understanding (rather than recall) for narrative vs
  exploration.
