---
title: Audience-specific explanation (no generally good explainer; content is king)
type: concept
tags: [visual-math-craft, audience, topic-choice, novelty, sanderson]
sources: [raw/visual-math-craft/sanderson-2023-some3-results.md, raw/visual-math-craft/sanderson-2021-some1-announcement.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/sanderson-2021-some1-results.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md]
updated: 2026-12-02
---
# Audience-specific explanation

Two linked claims from [Grant Sanderson](../entities/grant-sanderson-3blue1brown.md)'s contest
judging: an explanation is good *for someone*, and most of its value is decided before any
rendering starts - by the choice of what to explain and from which angle.

## "No generally good explainer"
After three years of judging he concluded: "I don't think there's such a thing as a generally
good math explainer for a general audience." There are pretty good pieces for everyone and great
pieces for a particular reader, and the second kind is where online material excels
(raw/visual-math-craft/sanderson-2023-some3-results.md). Examples of how he states the fit:
- for people who write shaders: a piece on anti-aliasing pixel art, which rightly skips
  fundamentals they know;
- for students in a group theory course: a mental image for the semidirect product;
- for those about to take complex analysis: where analytic continuation fails;
- for a high-school physics class: a fully worked case study with no steps left as exercises.

Consequences:
- **Prerequisites are a design decision**, and omitting basics can be correct.
- **Comparison across audiences is meaningless** ("apples to oranges"); any quality rubric has to
  be evaluated relative to a stated reader.
- **Do not dilute.** People "don't want to feel like they're just being watered down or talked
  down to"; material built like a real course supplement often travels further than material built
  to be popular (raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md).

## Content is king
His advice to first-time makers (raw/visual-math-craft/sanderson-2021-some1-announcement.md):
- The topic and the way of explaining it determine "the majority of the value"; production
  quality is secondary. Yet choosing gets roughly one percent of the time. Spend more: list
  candidates, try sample lessons on people, ask whether it adds something.
- Go **more specific and esoteric** than instinct suggests. Broad topics are crowded; a specific
  reader who finds exactly what they needed is the most grateful audience.
- Contest evidence: a plainly produced proof of Pick's theorem had "more staying power" for him
  than polished entries because of its core idea (raw/visual-math-craft/sanderson-2021-some1-results.md).

## Novelty, properly understood
Of the four criteria, novelty means chiefly: would this be hard to find elsewhere - through topic
or through *perspective* (raw/visual-math-craft/sanderson-2022-some2-results.md)? A new format for a familiar topic
can qualify: an interactive linear algebra piece was marked down by peer reviewers for an
unoriginal topic, and he featured it anyway because the interactive form with a closing playground
added something he had wanted to exist (raw/visual-math-craft/sanderson-2023-some3-results.md). His "zeroth law" for
his own work: a video happens only when there is a cool thing to show, typically a slightly
different perspective.

## Layering for mixed audiences
Devices he praises for serving more than one reader without diluting: a main line plus an appendix
for technical detail; visuals that give experts new questions while beginners follow the main
thread ("raising the ceiling and lowering the floor"). In page formats:
[details on demand](details-on-demand.md).

## For ad hoc generation
This is where generating from text has a structural advantage: a human author must choose one
audience per piece, a generator can produce a different piece per reader (assumption). That only
pays off if the audience is an explicit input. Minimum to ask for or infer: what the reader
already knows (which layer of abstraction they are fluent at), why they are reading (course,
job, curiosity), and how much time they have. Then: choose examples from the reader's domain,
set the prerequisite cut-off, pick the hook type
([motivation, macro and micro](motivation-macro-and-micro.md)).

The "content is king" claim also sets a limit: if the source text has no angle - nothing that
makes the topic land - rendering quality will not rescue it. Finding the angle (the question, the
picture, the surprising instance) is the step to spend effort on (assumption: our conclusion).

## A scale for start and target level

Tim Urban (Wait But Why) uses a 1-10 scale of understanding - 1 never heard of the idea, 4 can
explain what was learned in own words, 6 can answer any layman's question and holds intelligent
opinions, 10 leading expert - and places both himself and the intended reader on it before writing.
He aims to take readers to 6 and declines to stop at 4, arguing that readers who want a 6 are
underserved ([Tim Urban](../entities/tim-urban-wait-but-why.md);
[note](../../raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md)). Julia
Evans's related advice: pick one specific person and write for them, and test the result on people
who do not already know the topic ([Julia Evans](../entities/julia-evans.md)). For generation, the
two numbers (start level, target level) are a compact way to state the audience in a prompt
(assumption).

## Tension
The [Kurzgesagt](../entities/kurzgesagt.md) model addresses a mass general audience with heavy
production investment, the opposite of "specific and esoteric". Sanderson's remark allows for
"pretty good" general pieces; the sources do not settle how far design can compensate for a broad
audience.
