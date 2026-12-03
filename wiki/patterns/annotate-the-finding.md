---
title: Annotate the finding
type: pattern
tags: [visual-form, annotation, headline, direct-labels, contiguity, all-formats]
sources: [raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/mayer-2023-research-based-principles-handout.md, raw/data-storytelling/pearce-2016-chart-diary-and-tools.md, raw/data-storytelling/propublica-data-style-guide.md, raw/data-storytelling/nyt-ai2html-and-archieml.md, raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md, raw/data-storytelling/ft-visual-vocabulary.md, raw/data-storytelling/rosling-presentation-technique-secondary.md, raw/learning-science/principle-specific-meta-analyses.md, raw/static-visual-formats/munroe-what-if-and-thing-explainer.md, raw/accessible-and-inclusive-explanations/highcharts-accessibility-and-sonification.md, raw/llm-generated-explanations/notebooklm-nano-banana-overviews.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md]
updated: 2026-12-03
---
# Annotate the finding

Merges "Finding headline", "Direct labelling (redesign until labels fit)", "Direct labels instead of a
legend", "Labels on the object", "Data-bound callout", "Reading instruction first", "Top matter", "Labels
out, data behind the pointer", "Live-text annotation over static art", "Function-first labelled anatomy"
and "Text drawn in code, not in the image model".

## Intent
Write on the graphic what it means: a headline that states the conclusion as a full sentence, names on the
marks instead of in a legend, one callout per specific fact anchored to its data point, a reading
instruction when the encoding is new, and a few lines of top matter, all as real text.

## When to use / when not
- Use on every explanatory figure, chart, diagram and slide visual; in static output the annotation layer
  is the only narration.
- Exploratory reference graphics for experts may need less; a headline still helps.
- If the one-sentence headline cannot be written, there may be nothing to explain
  ([plan before render](plan-before-render.md)).

## How it works
1. **Finding headline**: the claim with a verb ("Crossovers now outsell sedans", not "Car sales by type").
2. **Top matter** (4-5 lines above): why it matters, how to read or use it, where the full story is.
3. **Reading instruction first** if the form is unfamiliar: teach the encoding on one labelled example mark
   ("each dot is one country"), as Rosling explains axes before any data moves.
4. **Direct labels**: names and key values at the marks; redesign the chart form or shrink it until every
   needed label fits without interaction. Label groups with an enclosing shape.
5. **Data-bound callouts**: each entity, value, date or threshold the text mentions becomes a note with a
   connector anchored by data coordinates; ranges become bands; "compared with X" becomes a reference line.
6. **Function-first anatomy** for objects: label each part by what it does in plain words, proper term in
   parentheses (Thing Explainer).
7. **Labels as live text**: render the picture as SVG or image and the text as HTML over it, re-composed per
   screen width rather than scaled; never let an image model draw text.
8. **Hover inverted**: print all labels for scanning; put only secondary data behind the pointer.
9. Budget about three to five annotations per view (assumption); beyond that, split into steps.

## Exemplars
- Adam Pearce's chart diary: a bubble chart needing mouse-over redesigned so every name fits
  (https://roadtolarissa.com/2016-chart-diary).
- NYT ai2html: artwork as image, labels as HTML text, one artboard per width (http://ai2html.org/).
- Randall Munroe's Thing Explainer (function-first labels in the ten hundred most common words)
  ([Randall Munroe](../entities/randall-munroe-xkcd.md)).
- [FT Visual Vocabulary](../entities/ft-visual-vocabulary.md): "Don't be afraid to highlight the points of interest"
  (https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary).

Measured in a browser on 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)):
- Reuters, drone rescue: three ai2svelte graphics (artwork plus HTML text). Part names are set at 16 px weight 300,
  and two or three numbered callouts per graphic are full sentences with the key phrase bold. Step numbers are
  21 px weight 900 in yellow circles. On a phone the graphics switch to separately laid-out narrow artboards
  ([raw](../../raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md),
  https://www.reuters.com/graphics/UKRAINE-CRISIS/DRONE-RESCUE/znvngmqxzpl/). This confirms live-text labels and
  re-composition per width.
- Pudding Pockets: the third scroll step labels both averages on the figure (5.6" vs 9.1" deep) and the step text
  states the finding ("48% shorter and 6.5% narrower") ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)). Wiki death:
  boxed purple callouts anchored to people in a ridgeline chart, with an annotations on/off toggle
  ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md)).
- Distill momentum: labels on the marks ("Starting Point", "Optimum", "Solution") and a short phrase on each term of
  the update rule; Distill GP: annotations written on the hero plot, colour-matched to the marks they name
  ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md), [raw](../../raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md)).
- Counter-practice: Ciechanowski's figures have no captions or finding headlines; labels are drawn in the canvas,
  and the finding is said in the prose after the figure ("Notice that ...", 25 times in Watch). His engine plots
  carry titles that name the quantity, not the conclusion ([raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md),
  [raw](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md)). Explorables thus put the finding next to the figure in
  the prose; newsrooms put it on the figure.
- Failure case for labels baked into images: Alammar's raster figures scale to 0.39x on a phone, so 20 px labels
  render at about 8 px ([raw](../../raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md)).

## Evidence
- Spatial contiguity: g = 0.63 [0.55, 0.71] over 58 comparisons (Schroeder and Cenkci 2018) and 0.74 over 46 for
  contiguity generally (Ginns 2006); signaling g = 0.43 over 209 effects (Schneider et al. 2018) - quoted in Noetel
  et al. 2022, read in full; Mayer's 2021 medians 0.82 and 0.70 (2023 chapter, read). The primary reviews were not
  opened ([signaling and contiguity](../concepts/signaling-and-contiguity.md)).
- Sarma and Kay: authored messaging plus order raised recall about 10 points
  ([explanatory narrative vs exploratory interactivity](../concepts/explanatory-narrative-vs-exploratory-interactivity.md)).
- Newsroom practice: [annotation layer](../concepts/annotation-layer.md),
  [static-first visual storytelling](../concepts/static-first-visual-storytelling.md) (Tse: assume no one sees a tooltip).
- Accessibility guidance lists the same items (title stating the takeaway, axis titles, units, visible
  description) ([strand: accessible and inclusive explanations](../syntheses/strand-accessible-and-inclusive-explanations.md)).
- Image-model text is hard to edit and unreliable; code-rendered labels stay exact
  ([NotebookLM visual overviews](../entities/notebooklm-visual-overviews.md), [strand: LLM-generated explanations](../syntheses/strand-llm-generated-explanations.md)).
- No study on annotation density was found (open). Measured practice: Reuters uses two or three numbered
  callouts per graphic; Pudding one finding statement per scroll step ([exemplar teardowns](../syntheses/exemplar-teardowns.md)).
- The finding sentence can sit in the prose directly after the figure instead of on it (Ciechanowski, samwho,
  Polygons); for generated pages with figures at column width that is the cheaper default (assumption). On static
  slides and in stand-alone figures the headline stays on the figure.

## Generating it from text
This is the most direct text-to-graphic mapping available: headline = the passage's claim; for every sentence
naming a specific entity, value, date or threshold, emit a callout bound to that datum; named series get
direct labels, unnamed ones go grey and unlabelled; one reading instruction if the form is unfamiliar. Then
check label collisions at narrow width and drop or move labels rather than shrinking below legibility.

## Fits
All. Slides: one annotation per build; the headline is the slide title
([assertion-evidence slide](assertion-evidence-slide.md)).

## Experiment notes (2026-12)

This project's own observations from four generated pages, two model reviews each and simulated readers; no human reader yet ([experiment README](../../experiments/2026-12-first-four/README.md)). Finding headlines were used on every figure of all four pages. The simulated hurried readers read headings,
figure titles, captions and first sentences only, and each lost one transfer item because a headline or label was a
slogan true only with a qualifier stated elsewhere: "Abstaining counts like voting no" (true for consent, false for an
objection; [legislation](../../experiments/2026-12-first-four/german-federal-legislation/critique.md), section 3), "The extra heat is moved, not made" without "+ the work" ([heat pump](../../experiments/2026-12-first-four/heat-pump/critique.md)),
"A full column is a signal, not a failure" read as "the full column is the problem" ([Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md)), "The cost of a
road is the best road you don't take" without "net value" ([opportunity cost](../../experiments/2026-12-first-four/opportunity-cost/critique.md)). The polish pass applied three
rules, now in the [pipeline](../processes/text-to-explanation-pipeline.md#the-skim-rule) and the
[quality rubric](../processes/quality-rubric.md) (C9):

- the headline is true as it stands ("An abstention is not a vote for the motion: 31 for is short of the 35 needed");
- the caption carries the qualifier ("The motion here is consent, so ...") and describes the encoding, instead of
  repeating the headline, which reviewers flagged on two pages;
- a finding that answers an interactive goal is shown only once the goal is reached.

Costs: headings and titles grew (legislation figure titles 90 to 123 words, headings 77 to 122) and wrapped to two
lines, which one reviewer counted against the page's calm. Whether point-stating titles help human skimmers is
untested; the simulated skimmers of the polished pages kept the lost items, but no-text models scored the same.

## Related patterns
[Accent on grey](accent-on-grey.md) · [Colour-coded vocabulary](colour-coded-vocabulary.md) ·
[Form from the question](form-from-the-question.md) · [Layered figure description](layered-figure-description.md)
