---
title: The Pudding visual essay process
type: process
tags: [process, data-story, visual-essay, pitch, scrollytelling, editorial-gate]
sources: [raw/production-processes/pudding-how-to-make-dope-shit-part-3.md, raw/production-processes/pudding-pitching-gendered-descriptions.md, raw/data-storytelling/davis-2020-pitching-a-visual-essay.md, raw/production-processes/storybench-pudding-structures-stories.md, raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md, raw/data-storytelling/pudding-scrollytelling-sticky.md]
updated: 2026-12-02
---
# The Pudding visual essay process

How [The Pudding](../entities/the-pudding.md) gets from an idea to a published data-driven visual essay. The
team's stated summary: "Come up with an interesting idea, find data, analyze it and produce an intriguing
product" ([Storybench 2018](../../raw/production-processes/storybench-pudding-structures-stories.md)). The
detailed sources are Ilia Blinderman's three-part "Making Internet Things / How to Make Dope Shit" series,
Erin Davis's account of a rejected and an accepted pitch, and the team's open-source starter template.

**Source quality.** Davis's post and part 3 of the series were read in full; parts 1-2 in the relevant
sections; the starter README in full. Time figures are self-reported.

## Steps and artefacts

| # | Step | What happens | Artefact handed on | Source |
|---|---|---|---|---|
| 1 | Audience and constraints | "Who is it for?" Passion project (freedom, risk) or work for others ("minimum viable product first, everything else later") | brief | [part 3](../../raw/production-processes/pudding-how-to-make-dope-shit-part-3.md) |
| 2 | Question | Start from a central question and gather data to answer it; open exploration is needed to learn the data, but "the output of this exercise is not a story" | one question | part 3 |
| 3 | Data and prototype analysis | Davis prototyped her NLP extraction on a few pages before scaling; built a solid dataset *before* pitching | dataset; first findings | [Davis](../../raw/data-storytelling/davis-2020-pitching-a-visual-essay.md) |
| 4 | So-what gate (pitch) | The pitch must contain the finding: "I wanted to tell the Pudding a story, not tell them that I would tell them a story"; at least four full drafts of the pitch | pitch with finding | Davis |
| 5 | Message and static drafts | "Think about your message": the most important points first; draft static visualisations in a simple tool such as Keynote; Davis brainstormed many sketches, "most of them bad", then stripped to a tight draft | message list; static sketches | [series parts 1-3](../../raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md); Davis |
| 6 | Story shape | Decided after deep familiarity with the data; no fixed arc; e.g. a V that funnels 7,000 bands down to 11, then widens; variety of shape, "not just a flat line" | story shape | [Storybench](../../raw/production-processes/storybench-pudding-structures-stories.md) |
| 7 | Structure by cost | (a) one point, one chart, stacked; (b) scrollytelling (explicit state per step, mobile height problems, slow iteration); (c) tap/step (forces brevity, "helps organize your thoughts into bite-sized chunks when storyboarding") | format decision; step list | part 3 |
| 8 | Build | SvelteKit starter; copy kept in a Google Doc and pulled in via ArchieML; shared design tokens; helpers for scrolly steps, swipe slider, label overlap, reduced motion, screen-reader text | page + copy doc | [starter README](../../raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md) |
| 9 | Method section | A Method section after the conclusion with data sources and calculations | method | part 3 |

Duration: "a couple of days to a couple of months"; Davis's piece took a year from idea to publication, with
an illustrator turning her "ramblings about data" into the essay.

## Iteration and testing points
- **Editorial gate at pitch time.** The rejected parking-lot pitch (about 40 hours of manual data collection)
  had a "great hook" but the editors wanted "a stronger narrative coming out of the data". The accepted pitch
  was chosen so that "no matter the results, there'd be something interesting to write about".
- **Pitch drafts** (at least four) and **sketch rounds** (many discarded).
- **Structure choice** is explicitly an iteration-cost decision: scrollytelling makes later changes touch code
  in many places.
- No reader testing is documented in the sources read.

## Hardest part
Finding a conclusion that carries a story: visual stories "need clear, hard, underlying conclusions in order to
be interesting" (Blinderman, Storybench). Davis's diagnosis of her failed pitch: "I mistook hard work and
unusual data for an interesting article."

## Disagreement inside the sources
Question-first (Blinderman) versus data-first (Davis often starts by collecting data and calls it a trap only
when no finding emerges; the editors themselves explore data to find insights). Reconciled on this wiki as:
explore freely, but nothing is built until a finding can be stated ([finding before form](../concepts/finding-before-form.md),
[question-first story planning](../concepts/question-first-story-planning.md)). The 2017 advice against
tap/swipe sits beside a current starter that ships a swipe helper ([strand: data storytelling](../syntheses/strand-data-storytelling.md)).

## What transfers to generating explanations (assumption)
- The **so-what gate** is the first check on any input text: state the finding in one sentence with a verb, or
  stop ([plan before render](../patterns/plan-before-render.md)).
- **Format by iteration cost**: default to the stacked one-point-one-chart form; scroller only when change over
  steps is the point ([one step list, many renders](../patterns/one-step-list-many-renders.md),
  [scroller vs stepper](../concepts/scroller-vs-stepper.md)).
- **Copy outside the code** (ArchieML) is the same text/page interface a generator needs: steps as data, text
  editable without touching rendering ([steps as data](../concepts/steps-as-data.md)).
- The starter's helper list doubles as a checklist of non-chart needs (label collision, reduced motion,
  screen-reader text).

## Related
[Common shape](common-shape.md) · [Newsroom graphics desk process](newsroom-graphics-desk-process.md) ·
[Annotate the finding](../patterns/annotate-the-finding.md) · [Scrollytelling](../concepts/scrollytelling.md)
