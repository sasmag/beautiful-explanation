---
title: Julia Evans (wizard zines, jvns.ca)
type: entity
tags: [static-visual-formats, person, comics, zines, programming, process]
sources: [raw/static-visual-formats/evans-2016-zines-and-cute-drawings.md, raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md, raw/static-visual-formats/evans-2020-how-i-write-useful-programming-comics.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md, raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md]
updated: 2026-12-03
---
# Julia Evans

Programmer and author of hand-drawn one-page comics and small booklets ("zines") about systems
topics: Linux tools, networking, SQL, git, debugging. Blog: https://jvns.ca; zines:
https://wizardzines.com. She is the most useful source in this strand because she has written
repeatedly, and concretely, about *how* she makes them.

## What she makes

- **Single-page comics**: one idea or one list per page, handwritten, with simple characters,
  diagrams, pasted terminal output.
- **Zines**: printed booklets of such pages on one topic. She insists on the distinction: a single
  drawing is not a zine.
- The first zine (strace) was a conference handout
  ([note](../../raw/static-visual-formats/evans-2016-zines-and-cute-drawings.md)).

## Her account of the method

1. **Content first.** Working out what to say is "80%" of the time on a comic; "The information is
   the main thing, not the art!"
   ([note](../../raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md)).
   This is [finding before form](../concepts/finding-before-form.md) from an illustrator.
2. **Three content types**: the surprising or hidden fact; the list of the most important things
   about X; the relatable story
   ([note](../../raw/static-visual-formats/evans-2020-how-i-write-useful-programming-comics.md)).
   See [one-page explainer formats](../concepts/one-page-explainer-formats.md).
3. **Find the surprise by watching newcomers.** The facts worth drawing are the ones that make
   someone say "wait, you can do that?".
4. **A small kit of page elements**: personified characters, a staged scene, a list, a diagram, a
   joke, plain handwritten text, pasted real output, traced logos
   ([note](../../raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md)).
   See [personification and staged scenes](../concepts/personification-and-staged-scenes.md).
5. **Visible page structure**: lists, grids, numbered panels. Free-form pages are hard to follow.
6. **Only topics she understands well.** Short is harder than long.
7. **Stable concepts only.** A comic costs her about five times as much as prose and is hard to edit,
   so it should not carry details that change.
8. **Test on people who do not know the topic**, not on experts
   ([note](../../raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md)).

## Her list of confusing-explanation patterns

Thirteen patterns with remedies, usable as a review list for any generated explanation: outdated or
inconsistent assumptions about the reader; strained analogies; fun illustrations on dry text;
unrealistic examples; meaningless jargon; missing key information; too many concepts at once;
starting abstract; unsupported statements; no examples; showing the wrong way without saying so;
"what" without "why". Details in the
[note](../../raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md) and in
[limited analogy and visual metaphor](../concepts/limited-analogy-and-visual-metaphor.md) and
[explanatory versus decorative illustration](../concepts/explanatory-versus-decorative-illustration.md).

## Claims about effect

All self-reported: readers grasping in 30 seconds what a post took 15 minutes to convey; readers
using a tool from a zine the next day; list comics being printed and pinned to walls. She explicitly
does not claim that comics are the best way to learn, only that they work for summary and for
lowering the threshold.

## Transferable for generation

- Templates: surprising fact, curated list.
- Budgets: about 50-60 words and about five points per page.
- Tests: removal test, key-idea test, tone-match test, newcomer test.
- Sequence: learn, select, structure, then draw.

## Related

- [Comics grammar](../concepts/comics-grammar-closure-and-transitions.md)
- [Research debt and distillation](../concepts/research-debt-and-distillation.md)

## Feedback process (strand: production-processes)
Beta-reader loop (recruit, specify the feedback wanted, consolidate per page, find patterns, change) and
the five feedback categories of the 2023 feedback site are summarised in
[learner-feedback-loops](../concepts/learner-feedback-loops.md)
([note](../../raw/production-processes/evans-zine-beta-readers-and-feedback-site.md)).

## Debugging guide and debugging puzzles (strand: how-to exemplars, added 2026-12-03)

- *The Pocket Guide to Debugging* (2022): a catalogue of 47 strategies whose table of contents doubles as a printable
  poster for use mid-bug; one artefact for beginners (learning) and experienced programmers (reference). The hardest part
  was specificity: turning "Reproduce the bug! Be rigorous!" into "specific things that you can actually do" took six
  months of daily sessions; 40 beta readers ([note](../../raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md)).
- Debugging mysteries (2021): one real bug per mystery, real tool output that the player interprets in a free-text box
  before the interpretation is revealed and the relevant part highlighted; a wrong choice costs only time; she rejected
  a debugging flowchart ([note](../../raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md)).

Use here: an exemplar for strategy catalogues as job aids and for teaching cue reading
([knowledge-types hub](../concepts/knowledge-types-for-explanation.md), [checklists and job aids](../concepts/checklists-and-job-aids.md),
[generated-explanation failure modes](../concepts/generated-explanation-failure-modes.md#action-knowledge-failure-modes)).
