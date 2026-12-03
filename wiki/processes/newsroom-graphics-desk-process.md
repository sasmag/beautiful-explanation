---
title: Newsroom graphics desk process (NYT graphics, Guardian US interactive team)
type: process
tags: [process, newsroom, graphics-desk, sketching, scene-list, interactive]
sources: [raw/production-processes/corum-see-think-design-produce-3.md, raw/production-processes/storybench-nyt-graphics-ebola.md, raw/production-processes/guardian-homan-square-how-we-made.md, raw/data-storytelling/nyt-ai2html-and-archieml.md, raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md]
updated: 2026-12-02
---
# Newsroom graphics desk process

How explanatory graphics are made inside a news organisation, from three documented cases: Jonathan Corum's
account of science graphics at the New York Times ("See, Think, Design, Produce"), the NYT graphics desk on its
Ebola coverage (Sergio Peçanha interviewed by Storybench, 2015), and the Guardian US interactive team on
"Homan Square: a portrait of Chicago's detainees" (OpenNews Q+A, 2015). Entities:
[NYT graphics](../entities/nyt-graphics.md), [Jonathan Corum](../entities/jonathan-corum.md),
[Guardian US interactive team](../entities/guardian-us-interactive-team.md).

**Source quality.** Storybench interview read in full; Corum transcript and Guardian Q+A in substantial part.
Effort figures are self-reported.

## Steps and artefacts

| # | Step | What happens | Artefact | Source |
|---|---|---|---|---|
| 1 | Assess | "assess resources, time available, and the visual potential of the story" | go/no-go, scope | [NYT Ebola](../../raw/production-processes/storybench-nyt-graphics-ebola.md) |
| 2 | Read the draft for opportunities | Graphics editors read the reporter's draft "looking for opportunities": statistical trends, locations, processes | opportunity list | NYT Ebola |
| 3 | Find the clear thought | Translate a dense source into its "clear thought"; resist showing all the data collected | one thought per graphic | [Corum](../../raw/production-processes/corum-see-think-design-produce-3.md) |
| 4 | Brainstorm and sketch | Meetings, then sketches; "sketches are not commitments"; "ugly is fine"; also sketch in the browser; "some ideas materialize and some die along the way" | sketches (paper or screen) | Corum; NYT Ebola |
| 5 | Script as scenes (Guardian) | The text is called a "script" made of "scenes" so visuals are not bolted onto a finished story; four people "sketched out the bones"; the format (scroll with objects re-arranging) fixed early | scene list | [Guardian](../../raw/production-processes/guardian-homan-square-how-we-made.md) |
| 6 | Build | Charts, maps, diagrams, motion graphics; Guardian chose WebGL over pre-rendered video because video locks aspect ratio, forces linear flow and slows iteration | graphic / interactive | all three |
| 7 | Hand layout to writers (Guardian) | Reporters typed their own text into the layout the designers built | page with final copy | Guardian |
| 8 | Final edit | Graphics director has final say on art direction and placement (NYT); final tweaks gathered around one screen (Guardian) | published piece | NYT Ebola; Guardian |

Effort: NYT Ebola: seven people "on and off"; animation about a week plus a day for the vertical mobile version;
maps about two weeks; script about two weeks. Guardian: about four weeks, two up front on data and design, two
of build.

## Iteration and testing points
- **Sketch stage** is the main cheap iteration: Corum's Kepler sketch asked "what's the smallest number of data
  points I'd need to draw a planet moving around a star"; after the first D3 prototype, variations are cheap.
- **Restraint as a team ritual** (Guardian): one person proposes something "out there", the others "impose a bit
  of restraint"; "Trying to allow taste to triumph over possibility" (many colours and camera angles cut).
- **Early design pivot** (Guardian): records first imagined as paper documents, rejected because the look
  dehumanised; illustrated human icons instead; the decision not to reveal names was taken at the start.
- **Separate mobile and desktop versions** are planned cost (NYT).
- No reader testing is described; quality control is editorial.

## Hardest part
Corum: finding the clear thought behind dense material and not showing everything. The Guardian team's story
"changed" during the work while the format stayed fixed, so keeping scenes and visuals in step was the ongoing
work.

## What transfers to generating explanations (assumption)
- **Opportunity scan of the input text** is the closest human analogue of the LLM task
  ([LLM mirror of human production](../concepts/llm-mirror-of-human-production.md), step 4 of
  [plan before render](../patterns/plan-before-render.md)).
- **One clear thought per graphic, smallest data that shows it** ([sketch before build](../concepts/sketch-before-build.md),
  [finding before form](../concepts/finding-before-form.md)).
- **Scenes as shared currency** between text and visuals; text stays editable inside a fixed layout
  ([script-first pipeline](../concepts/script-first-pipeline.md), [steps as data](../concepts/steps-as-data.md)).
- **Restraint pass**: a critic whose only job is cutting ([editorial lint pass](../patterns/editorial-lint-pass.md)).
- The newsroom trend towards fewer bespoke interactives (Tse 2016) supports static-first defaults
  ([static-first visual storytelling](../concepts/static-first-visual-storytelling.md)).

## Related
[Common shape](common-shape.md) · [The Pudding process](the-pudding-visual-essay-process.md) ·
[Annotate the finding](../patterns/annotate-the-finding.md)
