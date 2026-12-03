---
title: Cost of interactivity, and when it earns its place
type: concept
tags: [interactive-articles, production, economics, evidence, longevity, accessibility]
sources: [raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/interactive-articles/distill-2021-hiatus.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/case-2014-explorable-explanations-design-patterns.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/ciechanowski-articles-secondary.md]
updated: 2026-12-02
---
# Cost of interactivity, and when it earns its place

Every source in this strand that talks about production says the same thing: interactive explanations are
expensive, the expense is mostly design and editing, and interactivity should be spent only where it does
something a static element cannot.

## What it costs

| Source | Figure or statement |
|---|---|
| Hohman et al. 2020 | Making one is "closer to building a website than writing a blog post"; often more effort than an academic paper; needs editorial, design and programming skills, usually a team |
| Distill hiatus 2021 | Editors gave "more than 50 hours" of unpaid help per article on some early pieces, on top of the authors' work |
| Momentum article 2017 | A designer redid many of the author's widgets; an editor worked from structure down to equation alignment |
| Amit Patel 2022 | Drag handles took about 130 lines of JavaScript against about 55 with plain sliders for the same diagrams |
| Parametric Press (via Hohman et al.) | Four months of supported development per issue; every hour on one graphic is an hour not spent on the text |
| Ciechanowski | Effort per article unknown; the archive lists 22 articles 2014-2024, 1 to 5 a year |

Other recurring costs:

- **Rot.** Web technology changes break pages "after just a few years" (Hohman et al.). The Setosa
  repository's README says its code is "quite outdated" and only builds with Node v9. Patel reduces build steps so that pages
  stay updatable in ten or twenty years (he still uses some fast build steps he controls). The Parametric Press ships a WARC archive with each article.
- **Devices.** Bespoke figures must be redesigned for small screens and touch (Hohman et al.; Patel's
  larger touch targets and pointer capture).
- **Accessibility.** Called an open challenge by Hohman et al.; dynamic figures need alternative
  presentations.
- **Skill mix.** The Distill editors name "the unusual combination of scientific and design expertise" as
  the real bottleneck.

## What it buys, and what is not proven

- Lab evidence supports specific mechanisms: prediction prompts improve recall; segmenting helps; aesthetic
  appeal increases time spent ([affordances](affordances-of-interactive-articles.md)).
- Field evidence is thin. Hohman et al.: "There is limited empirical evaluation of the effectiveness of
  interactive articles." The New York Times reported that only a fraction of readers interact; other work
  found readers do interact when the interaction is core to the message.
- A static article can succeed without any of it. The Illustrated Transformer has no interaction; its own
  header lists many translations and use in courses at several universities
  ([Jay Alammar](../entities/jay-alammar.md)).

## Rules the practitioners agree on

1. **Not everything should be interactive.** Hohman et al.: in the worst case it distracts or goes unused.
   Case: "Use interactivity only when interactivity works best, otherwise, supplement it with text &
   images."
2. **Match medium to content** (Case's Do & Show & Tell): text for abstract concepts; graphs for
   relationships at a glance; animation for change over time; interaction for processes, systems, models.
3. **Interaction must be the message.** If the reader can understand the point without touching the
   figure, most will not touch it (inference from the NYT discussion in Hohman et al.; assumption).
4. **Cheap controls first.** Patel prototypes with sliders and upgrades to direct manipulation only where
   the thing being changed is a position or size the reader would naturally grab.
5. **Every figure should still say something untouched.** Setosa's first figures run on their own; Patel
   generates captions from the current state. A reader who never interacts still gets the default view
   (assumption that this is the reason; the practice itself is observed).
6. **Playtest.** Case reports that Earth: A Primer added gating after watching readers skim and get lost.

## Where the practitioners disagree

- **One-offs or a library.** Patel: no general framework; early abstraction "makes my diagrams worse". Sam
  Rose rewrote his posts' code onto a shared web-component base and publishes it
  ([Sam Rose](../entities/sam-rose-samwho.md)). Distill shipped a shared page template but bespoke figures.
- **Dependencies.** Patel: as few build steps as possible. Idyll, the Distill template and Setosa: toolchains. Ciechanowski
  reportedly writes everything by hand without libraries (unverified).

## What changes when an LLM writes the code

This section is our inference (assumption), not a claim from the sources.

- The implementation cost in the table (lines of JavaScript, widget redesign) falls sharply. The design
  cost does not fall by itself: choosing what each figure is about, what the reader may change, and what
  to leave static. Patel observed the same shift in his own practice: on his Diagram Design page (3 Nov 2022) he writes that the hard
  part used to be making diagrams interactive and is now designing them (checked).
- The Distill finding becomes the central risk: without the 50 hours of editorial critique the result is
  an interactive page that is not an explanation. Patel's phrase for this state is exact: "Now I have an
  interactive diagram. But this isn't an explanation."
- Rot and device costs remain and argue for generated pages that are single-file, dependency-free HTML
  with SVG, which is also what the longest-lived exemplars use.

## Related

- [Interaction as a cost](interaction-as-a-cost.md) (the reader's cost; this page is about the author's)
- [Affordances of interactive articles](affordances-of-interactive-articles.md)
- [One diagram per concept](one-diagram-per-concept.md)
- [Interaction vocabulary](interaction-vocabulary.md)
- [Research debt and distillation](research-debt-and-distillation.md)
- [Distill](../entities/distill-pub.md)
