---
title: "Strand overview: data storytelling, narrative visualisation and scrollytelling"
type: synthesis
tags: [data-storytelling, strand-overview, scrollytelling, annotation, interactivity, newsroom]
sources: [raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md, raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md, raw/data-storytelling/segel-heer-2010-narrative-visualization.md, raw/data-storytelling/goldenberg-2017-responsive-scrollytelling.md, raw/data-storytelling/goldenberg-2017-how-to-implement-scrollytelling.md, raw/data-storytelling/pudding-scrollytelling-sticky.md, raw/data-storytelling/scrollama-readme.md, raw/data-storytelling/svelte-scroller-readme.md, raw/data-storytelling/bostock-2014-how-to-scroll.md, raw/data-storytelling/vallandingham-2015-so-you-want-to-build-a-scroller.md, raw/data-storytelling/reuters-graphics-components-scroller.md, raw/data-storytelling/nyt-ai2html-and-archieml.md, raw/data-storytelling/ft-visual-vocabulary.md, raw/data-storytelling/pearce-2016-chart-diary-and-tools.md, raw/data-storytelling/davis-2020-pitching-a-visual-essay.md, raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md, raw/data-storytelling/propublica-data-style-guide.md, raw/data-storytelling/mckenna-2017-visual-narrative-flow.md, raw/data-storytelling/zhi-2019-linking-and-layout.md, raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md, raw/data-storytelling/rosling-presentation-technique-secondary.md]
updated: 2026-12-03
---
# Strand overview: data storytelling, narrative visualisation and scrollytelling

This strand looked at how newsrooms and visual-essay publishers explain with data: the New York Times
graphics desk, The Pudding, Reuters Graphics, the Financial Times, ProPublica, and the research that
describes or tests their forms. It is the strand with the most production experience at scale and under
deadline, and therefore the most opinionated about what is *not* worth building.

## Source quality, stated first

Update 2026-12-03 (fact-check pass): the network was wider, and several sources were re-read directly: Bostock's
"How To Scroll" (full), Segel and Heer 2010 (design-space section and discussion), Kosara's essay and its
comments, Aisch's "In Defense of Interactive Graphics", the abstracts of McKenna et al. and Zhi et al., the
Pudding posts, the Making Internet Things series, Sarma and Kay (key claims re-checked against the PDF), and
TED's page for Rosling's 2006 talk. Still unverified: Armstrong and Baur (medium.com blocked), FT Chart Doctor
columns, Rosling talk content beyond Dlugan's analysis, nytimes.com and reuters.com story pages. The paragraph
below describes the state before that pass.

The first research pass could reach GitHub only. Read in full or in substantial part, from primary files:
Tse's slides, the Sarma and Kay manuscript, three Pudding process posts and one contributor essay, the
Scrollama, svelte-scroller, Reuters Scroller, FT Visual Vocabulary, ai2html, ArchieML and ProPublica
documents, Pearce's chart diary, a copy of Vallandingham's tutorial. **Known only from search summaries** at that time:
Segel and Heer 2010, Bostock's "How To Scroll", McKenna et al. 2017, Zhi et al. 2019, the Kosara / Armstrong
/ Baur / Aisch / FT essays, all Rosling material, The Pudding's "Making Internet Things". Claims resting on
the second group were marked (unverified) on the pages; those marks that the re-read resolved have been
removed. No published story page from any newsroom was
opened, so nothing here is based on looking at the exemplars themselves.

## What this strand teaches

**1. The explanation is the authored sequence and its words; the chart is the evidence.** Tse: going
static meant "writing and editing a lot more text". Sarma and Kay measured it: messaging plus a prescribed
order raised recall by about 10 points; free exploration by about 2
([evidence](../concepts/explanatory-narrative-vs-exploratory-interactivity.md)). The Pudding rejects
pitches that have a hook and a dataset but no narrative
([Finding before form](../concepts/finding-before-form.md)).

**2. Nothing essential behind an interaction.** Tse's rules: only scrolling is assumed; a tooltip is seen by
no one; anything else must be spectacular and is expensive across devices
([Static first](../concepts/static-first-visual-storytelling.md)). Practitioners enforce this by
redesigning the chart until the labels fit, not by adding hover.

**3. Annotation is the craft.** The finding headline, direct labels, callouts and reference lines are where
the author says what the picture means. Tools exist for exactly this layer: ai2html keeps labels as live
text over static art; swoopy-drag places arrows by hand
([Annotation layer](../concepts/annotation-layer.md)).

**4. Scroll is the default sequencer, used with restraint.** A pinned graphic steps through states as text
scrolls past; the page monitors scrolling and never hijacks it. Keep the pinned graphic only when the
transition itself carries meaning; otherwise stack static charts
([Scrollytelling](../concepts/scrollytelling.md)).

**5. A visual story is a small data structure.** Reuters, the NYT and The Pudding all keep the words and
the step order in a plain document and render from it:
`steps[] = {graphic state, text, alt text}` ([Steps as data](../concepts/steps-as-data.md)).

**6. Choose the chart from the claim.** The FT's nine relationships map what a sentence asserts to a family
of forms ([Chart choice by relationship](../concepts/chart-choice-by-relationship.md)).

**7. Structure has a vocabulary.** Genre, visual narrative tactics, ordering, interactivity, messaging;
author-driven vs reader-driven; martini glass, interactive slideshow, drill-down
([design space](../concepts/narrative-visualization-design-space.md),
[martini glass](../concepts/martini-glass-structure.md)).

## Strongest transferable techniques

Ranked by how directly they can be applied when generating from text, with the page that carries the detail.

| # | Technique | In one line | Works in |
|---|---|---|---|
| 1 | Finding headline | Title states the conclusion as a sentence | all |
| 2 | Direct labelling, no legend | Names sit on the marks; redesign until they fit | all |
| 3 | Callouts bound to data points | Each specific fact in the text becomes an on-chart note | all |
| 4 | Highlight and grey | The 1-3 marks the sentence names in colour, the rest grey | all |
| 5 | Stepped reveal of one graphic | Same axes throughout; each step adds or highlights one thing | HTML, slides |
| 6 | Scroll or stack rule | Pin only if transitions mean something; else static series | HTML, static |
| 7 | Reading instruction first | Teach the encoding on one example mark before the data | all |
| 8 | Expectation, then data | State the common belief, then show what is true (Rosling) | all |
| 9 | Zoom to one case | Follow one concrete instance through the chart | all |
| 10 | Labels out, data behind pointer | When hover exists, print the labels and tuck the detail away | HTML |
| 11 | Stem then bowl | Argument first; optional "find yourself" exploration last | HTML |
| 12 | Top matter | 4-5 lines: purpose, how to read or use, where the full story is | all |
| 13 | Text-mark linking | Same word, same colour in sentence and chart | all |
| 14 | Per-step alt text | Describe the state and what changed | HTML, slides |
| 15 | Per-width layout | Re-compose annotations for narrow screens; do not scale | HTML, static |

## A default recipe for this strand's kind of explanation

Our synthesis (assumption), to be tested in a later stage:

1. Extract the one finding; if none, do not build a narrative piece.
2. Classify the relationship; pick the form; check the FT guard rails.
3. Write 3 to 8 steps, one claim each; give each a complete graphic state, highlight set, annotations and
   alt text.
4. Render static-first: the stacked version must be complete and correct on its own.
5. Upgrade to a pinned scroller only if consecutive steps share the base graphic and the change between
   them is the point. For slides, each step is one build.
6. Add interaction only for prediction, personal look-up or simulation; put free exploration last.
7. Check Bostock's five rules, touch, keyboard, narrow width, reduced motion.

## Disagreements between sources

- **Scroller or stepper.** Practitioners (Tse, Goldenberg, Bostock) prefer scroll because clicks lose
  readers. The two controlled studies found that level of control (discrete vs continuous) may not change engagement
  (McKenna et al., abstract) and *better*
  comprehension with a slideshow (Zhi et al.). Armstrong argues for hybrids (search summary, unverified: medium.com blocked). Unresolved; likely they
  measure different things: completion in the field vs comprehension among those who finish
  ([Scroller vs stepper](../concepts/scroller-vs-stepper.md)).
- **How dead is hover.** NYT: assume nobody sees it. ProPublica: fine for detail, never for a comparison.
  Pearce's diary still uses linked hover for secondary structure in a personal project. Aisch: the lesson is "don't hide",
  not "don't interact".
- **Is scrollytelling good at all.** Kosara: awkward, brittle, in the way. The Pudding: neutral on
  comprehension, but at least it hides nothing. Both condemn scrolljacking.
- **Value of exploration.** Sarma and Kay: little for recall. Aisch: trust and transparency (untested).
  ProPublica: for news applications, personal relevance is the whole point.
- **The Pudding against itself.** 2017 advice against steppers and swipe/tap; current starter includes a
  swipe/tap slider helper.
- **Mobile first or not.** Goldenberg: either, if planned; mobile-first sharpens content, desktop-first
  allows bigger ideas.

## Relation to the other strands

- The explorable-explanations canon reaches the same restraint from the other side
  ([Interaction as a cost](../concepts/interaction-as-a-cost.md)). The difference: in explorables the
  manipulated system *is* the content; in data stories the data rarely needs manipulating to make the
  point. The study evidence here covers the second case only.
- [Prediction before reveal](../concepts/prediction-before-reveal.md) is the one interaction type both
  camps endorse and the one with positive recall evidence.
- [Progressive construction](../concepts/progressive-construction.md) and the stepped reveal are the same
  move; this strand adds the delivery mechanics (scroll, sticky, per-step state).
- [Cost of interactivity](../concepts/cost-of-interactivity.md) gets a newsroom data point: rule 3 of Tse
  is purely about cross-platform cost.

## Open questions

1. **Full-text verification** (partly done 2026-12-03). Done: Bostock, Aisch, Kosara, Segel and Heer (design
   space), abstracts of McKenna and Zhi. Still open: full text of McKenna and Zhi (study conditions, effect
   sizes; Wiley/Eurographics PDFs), Armstrong and Baur (medium.com blocks automated fetches), the FT Chart
   Doctor column, and the Rosling talk itself (TED transcript not read).
2. **Look at the exemplars.** No story page was opened. A later pass should dissect five to ten pieces step
   by step (what each step shows, highlights, says).
3. **Field data on scroll vs click.** Is there any published completion or reach data behind "readers just
   want to scroll"?
4. **Annotation density and placement.** No evidence found; the "three to five per view" budget on the
   annotation page is our guess.
5. **Beyond recall.** No study here measures conceptual understanding or transfer for narrative vs
   exploration.
6. **Non-data content.** The whole strand assumes a dataset. Which of these techniques hold for explaining a
   mechanism or an argument from text with no numbers? Annotation, stepped reveal and steps-as-data should
   transfer; chart choice does not (assumption).
7. **Missing voices.** Amanda Cox's and Hannah Fairfield's talks, Tony Chu on pacing, Reuters' and the
   Washington Post's process writing, [Alberto Cairo](../entities/alberto-cairo.md), Lisa Charlotte Muth and Datawrapper's annotation
   guidance, the paper "Scrolling into the Newsroom: A vocabulary for scrollytelling
   techniques in visual online articles" (Information Design Journal; seen as a search result title only).
8. **LLM-specific.** Can a model reliably produce complete per-step states and data-bound annotations from
   prose, and can a human check them in the plain-text form before rendering?

## Pages from this strand

Concepts: [Static first](../concepts/static-first-visual-storytelling.md) ·
[Explanatory narrative vs exploratory interactivity](../concepts/explanatory-narrative-vs-exploratory-interactivity.md) ·
[Narrative visualisation design space](../concepts/narrative-visualization-design-space.md) ·
[Martini glass structure](../concepts/martini-glass-structure.md) ·
[Scrollytelling](../concepts/scrollytelling.md) ·
[Scroller vs stepper](../concepts/scroller-vs-stepper.md) ·
[Annotation layer](../concepts/annotation-layer.md) ·
[Chart choice by relationship](../concepts/chart-choice-by-relationship.md) ·
[Steps as data](../concepts/steps-as-data.md) ·
[Finding before form](../concepts/finding-before-form.md)

Entities: [NYT Graphics](../entities/nyt-graphics.md) · [The Pudding](../entities/the-pudding.md) ·
[Reuters Graphics](../entities/reuters-graphics.md) · [FT Visual Vocabulary](../entities/ft-visual-vocabulary.md) ·
[Scrollama](../entities/scrollama.md) · [Mike Bostock](../entities/mike-bostock.md) ·
[Hans Rosling](../entities/hans-rosling.md)
