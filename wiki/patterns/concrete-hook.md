---
title: Concrete hook
type: pattern
tags: [strategy, opening, motivation, hook, all-formats]
sources: [raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/strogatz-2015-physics-today-qa.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/static-visual-formats/munroe-what-if-and-thing-explainer.md, raw/explanation-structure/loewenstein-1994-information-gap.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/red-blob-and-distill-hexagons.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md]
updated: 2026-12-03
---
# Concrete hook

Merges the candidates "Hook question with no prerequisites", "Example-not-promise hook", "Hero figure
with a question", "Absurd question, serious answer" and "Borrowed-interest vehicle".

## Intent
Open with a concrete phenomenon, puzzle, pattern, application or story that makes the reader want the
answer, phrased so that it needs no prior knowledge, and pay it off later in the piece. Never open
with a claim that the topic is important.

## When to use / when not
- Use for any explanation the reader is not obliged to read: articles, explorables, talks, lessons.
- Keep it very short or replace it with an answer-first opening when the reader arrived with a question
  and wants the result ([main line plus details](main-line-plus-details.md)); a puzzle hook that delights
  enthusiasts does nothing for someone who needs the result for work.
- Do not use a hook that the piece never returns to.

## How it works
1. Find what made the author (or the field) care: a phenomenon the usual explanation gets wrong, an
   application the reader already holds, a striking pattern, a puzzle, a history of struggle, an
   existing craze, or a vivid "what if" question.
2. Render it as the first screen: a figure of the whole phenomenon in its simplest form, captioned with
   the question the piece answers, in a default state that already shows the effect.
3. State no definitions yet. The hook must be understandable to the target reader cold.
4. Return to it: the explanation ends by answering the opening question explicitly.

Variants:
- **Hero figure with a question**: a live or striking figure above the first paragraph whose caption
  ends in the question.
- **Absurd question, serious answer**: re-pose a dry principle as a vivid question, give a blunt verdict,
  then an escalating "suppose that worked, then what?" chain with familiar yardsticks.
- **Borrowed interest**: teach the concept through something the audience already cares about.
- **Three-way choice**: pose a question with plausible options; this merges into
  [predict, then reveal](predict-then-reveal.md).

## Exemplars
- [Distill](../entities/distill-pub.md), "Why Momentum Really Works": a live figure with two sliders above the first paragraph, caption
  ending "What is going on?" (https://distill.pub/2017/momentum/).
- [The Evolution of Trust](../entities/evolution-of-trust.md) opens with a story (a WWI truce) (https://ncase.me/trust/).
- [Parable of the Polygons](../entities/parable-of-the-polygons.md) opens with a game (https://ncase.me/polygons/).
- [Randall Munroe](../entities/randall-munroe-xkcd.md)'s What If? answers absurd reader questions seriously (https://what-if.xkcd.com/).
- Sanderson's catalogue of hook types from [Summer of Math Exposition](../entities/summer-of-math-exposition.md) entries, e.g. the falling pitch of an
  approaching plane that is not the Doppler effect, and Wordle as a way into information theory.

## Evidence
- Practitioner consensus, not experiment: Sanderson's "macro motivation" criterion and his rules "keep it
  short" and "use an example, not a promise" ([motivation, macro and micro](../concepts/motivation-macro-and-micro.md));
  Case's "make them love your question", with the 2014 constraint that the hook needs no upfront knowledge
  ([explorable narrative structure](../concepts/explorable-narrative-structure.md)).
- Strogatz: if the audience does not appreciate the question, a clear answer will not move them
  ([raw note](../../raw/visual-math-craft/strogatz-2015-physics-today-qa.md)).
- Curiosity as an information gap (Loewenstein) and the "unexpected" element of SUCCESs
  ([SUCCESs](../concepts/success-sticky-ideas.md)); strand notes are search-snippet level.
- Every interactive-article exemplar read shows the phenomenon within the first screen, before definitions
  ([anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)).
- Measured openings of 16 admired pages (browser teardowns, 2026-12-03, [exemplar teardowns](../syntheses/exemplar-teardowns.md)). Concrete openings: the finished
  object as a draggable figure plus a promise to build it from something simpler (Ciechanowski, all three
  articles, [raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md)); a working demo, then input and output
  ([A*](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md)); a puzzle figure ([momentum](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md));
  a relatable frustration ([Pockets](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)); a living celebrity as yardstick
  before the first death ([Wiki death](../../raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md)); a story premise
  ([Polygons](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)); the event itself in a three-clip header
  ([Reuters](../../raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md)). Non-concrete openings, also admired: scope and
  provenance ([hexagons](../../raw/exemplar-teardowns/red-blob-and-distill-hexagons.md)), a chapter cover
  ([Seeing Theory](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md)), a definition with an everyday anchor
  ([Setosa](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md)), a link to the previous post and a black box
  ([Alammar](../../raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md)), a promise subtitle plus result hero, then
  relevance claims ([GP](../../raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md)), context and a road map below an
  animated hero ([samwho](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md)). The hook holds on roughly half; reference
  and textbook pages open with scope. This contradicts the hook as a universal default and supports keying it to
  the reader's goal (see When to use).
- Caveat: hook material that does not carry the idea can become a seductive detail
  ([coherence and seductive details](../concepts/coherence-and-seductive-details.md)).

## Generating it from text
Extract from the input: the phenomenon or application the topic explains; any common wrong explanation;
any surprising number or pattern; the reader's likely interests. Choose one hook type by what was found
and by the stated audience. Write one question sentence plus one figure spec. Budget: about a tenth of
the piece at most (assumption). Record the payoff location in the plan so the ending answers the hook.
If nothing concrete is found, use answer-first rather than a promise of importance.

## Fits
Interactive HTML: hero figure or tiny game. Static: opening figure with question caption. Slides: title
slide replaced by the question slide; the closing slide answers it.

## Related patterns
[Predict, then reveal](predict-then-reveal.md) · [Wrong model made to fail](wrong-model-made-to-fail.md) ·
[But/therefore spine](but-therefore-spine.md) · [Minimal running example](minimal-running-example.md) ·
[Why, how, you can](why-how-you-can.md) (a "why this matters" hook for action knowledge must be followed by how and you-can)
