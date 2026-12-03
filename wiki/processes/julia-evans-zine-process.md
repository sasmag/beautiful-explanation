---
title: Julia Evans zine and comic process
type: process
tags: [process, zines, comics, beta-readers, content-selection, learner-testing]
sources: [raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/static-visual-formats/evans-2020-how-i-write-useful-programming-comics.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md, raw/static-visual-formats/evans-2016-zines-and-cute-drawings.md, raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md]
updated: 2026-12-02
---
# Julia Evans zine and comic process

How [Julia Evans](../entities/julia-evans.md) makes one-page programming comics and multi-page zines. Her
writing is the best-documented case in this wiki of **testing an explanation with learners** at low cost, and
of the claim that choosing content, not drawing, is the hard part.

**Source quality: good.** The 2020 beta-reader post, "How I write useful programming comics" and "Patterns in
confusing explanations" read in full; the 2023 feedback-site post and 2016 post in part. Reader counts from the
2020 post could not be re-found in a fact-check (unverified).

## Steps and artefacts

| # | Step | What happens | Artefact | Source |
|---|---|---|---|---|
| 1 | Learn and get confused | Her stated cycle: try to learn a topic, read explanations that confuse her, eventually understand, write the one that would have made sense to her; only topics she knows well | understanding; list of confusions | [patterns](../../raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md); [comics](../../raw/static-visual-formats/evans-2020-how-i-write-useful-programming-comics.md) |
| 2 | Choose the content type | Surprising/hidden fact; list of the most important things about X; relatable story | comic type | comics |
| 3 | Select | "Hard mode": facts she has known for years that surprise newcomers, found by explaining to someone and watching where they react; for lists, the value is the selection (nine grep options, a few words each) | short list of facts | comics |
| 4 | Draft | Early drafts hand-drawn and scanned, later on a tablet; drawing first, layout to PDF later; "well-loved comics" photographed from a notebook | draft pages | [2016](../../raw/static-visual-formats/evans-2016-zines-and-cute-drawings.md); comics |
| 5 | Beta readers | Email part of her mailing list; state exactly what feedback is wanted: things confusing, questions, things learned; explicitly not guesses about what others might find confusing, not tech review; about six days | categorised comments per page | [beta readers](../../raw/production-processes/evans-zine-beta-readers-and-feedback-site.md) |
| 6 | Consolidate and find patterns | One card per page; several readers confused at the same place is a clear signal; disagreements settled by which reader is closer to the target audience | pattern list | beta readers |
| 7 | Change | Including replacing a concept that cannot be explained in the format (stacking contexts in 100 words / 6 panels) with a simpler one | revised zine | beta readers |
| 8 | Specialist passes | Technical reviewer; copy editor near the end | final zine | beta readers |

2023 refinement: a custom feedback site with five categories: "I learned something", "I love this" (keep the
page), "I have a question", "I'm confused" (readers cannot always formulate a question), "I have a suggestion";
readers should be learners, not experts (paraphrase).

## Iteration and testing points
- **Selection tests** before drafting: explain to a newcomer and watch the reaction (step 3).
- **Beta-reader round** with a constrained ask (steps 5-7), the core loop.
- **Self-review against her 13 confusing patterns** (strained analogy, too many concepts at once, starting
  abstract, unrealistic examples, what without why, and others).

## Hardest part
Her own words: "I find writing short things a LOT harder than writing long things." A long post can be written
while still confused; naming "the 3 most important surprising facts" cannot. Reader confusion is invisible to the
author: in her paraphrased words, people are poor at simulating what someone else might find confusing (2020 post; the raw note records no verbatim quotes).

## What transfers to generating explanations (assumption)
- The **feedback categories** are a ready output schema for a simulated-reader critic, and a ready form for real
  readers ([learner feedback loops](../concepts/learner-feedback-loops.md),
  [test with questions, not ratings](../patterns/test-with-questions-not-ratings.md)). Her warning about simulating
  confusion applies to a model that already knows the answer.
- The **13 patterns** are a lint list ([editorial lint pass](../patterns/editorial-lint-pass.md)).
- **Content templates** for short formats (one surprising fact, the curated list) ([one-page explainer](../patterns/one-page-explainer.md),
  [one-page explainer formats](../concepts/one-page-explainer-formats.md)).
- **Compress or replace** as a repair: when a concept does not fit the budget, swap it for one that does, rather
  than cramming.

## Related
[Common shape](common-shape.md) · [Hand-drawn style](../concepts/hand-drawn-style.md) ·
[Curse of knowledge](../concepts/curse-of-knowledge.md) · [Bounded analogy](../patterns/bounded-analogy.md)
