---
title: One-page explainer formats (single comic, curated list, cheat sheet, zine page, sketchnote)
type: concept
tags: [static-visual-formats, one-pager, cheat-sheet, zine, sketchnote, summary, constraint]
sources: [raw/static-visual-formats/evans-2020-how-i-write-useful-programming-comics.md, raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md, raw/static-visual-formats/evans-2016-zines-and-cute-drawings.md, raw/static-visual-formats/wang-2020-cheat-sheets-for-data-visualization-techniques.md, raw/static-visual-formats/sketchnoting-rohde-and-wikipedia.md, raw/static-visual-formats/munroe-what-if-and-thing-explainer.md]
updated: 2026-12-03
---
# One-page explainer formats

A family of static formats shares one hard constraint: everything must fit on a single page or
screen. The constraint is the mechanism. It forces the author to select, and selection is where the
explanatory value is created.

## What the page is for

[Julia Evans](../entities/julia-evans.md) is explicit about the job
([note](../../raw/static-visual-formats/evans-2016-zines-and-cute-drawings.md)):

- **Summary**: readers told her a 1200-word post took 15 minutes to understand and the comic of its
  main ideas 30 seconds - enough to decide whether to read on.
- **Threshold**: small and friendly packaging gets people to pick up topics labelled advanced.
- **Existence**: telling people that a useful thing exists at all; they then go to the reference.

She does not claim a page teaches a topic completely. A one-pager pairs naturally with a longer text
or an interactive piece: it is the overview in
[overview first, details on demand](visual-information-seeking-mantra.md).

## Capacity

- About five points and about 50 words for a single promotional comic
  ([note](../../raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md)).
- About 60 words for a comic explaining one mechanism (mutexes)
  ([note](../../raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md)).
- Nine items for a list of grep options, each explained "in just a few words"
  ([note](../../raw/static-visual-formats/evans-2020-how-i-write-useful-programming-comics.md)).

These are one practitioner's numbers, not measurements, but they give an order of magnitude: tens of
words, under ten items.

## Five page templates

### 1. The surprising fact
One non-obvious fact that reorganises the reader's picture: "SELECT queries are not executed in the
order they are written", "a git branch is a pointer to a commit". Two subtypes: something you can
*do*, and something that explains *why* a thing behaves as it does. Page structure (assumption,
inferred from her examples): the fact as headline, one concrete scene or diagram that shows it, one
line on why it matters. Related: [misconceptions first](misconceptions-first.md).

Where to find such facts: explain the topic to someone new and watch where they react. Evans calls
facts she has long known but newcomers find surprising the "hard mode".

### 2. The curated list
"The most important X about Y": the nine grep options she actually uses, the HTTP headers that
matter. Evans reports that the pages people print and pin up are mostly lists. A list is easy to
read, makes no claim to completeness, and lets a reader skip what they know. The work is the
selection: "anyone can make a list".

### 3. The cheat sheet with fixed slots
A research project on cheat sheets for visualization techniques proposes components that transfer to
any "thing with parts that must be read correctly"
([note](../../raw/static-visual-formats/wang-2020-cheat-sheets-for-data-visualization-techniques.md)):

| Slot | Question it answers |
|---|---|
| Anatomy | What are the parts called, and what does each stand for? |
| Construction (build-up) | How does it come about, step by step? |
| Visual patterns | What do typical configurations mean? |
| Pitfalls | How is it commonly misread? |
| Well-known relative | What familiar thing is it like? |
| False friends | What looks similar but is different? (site examples: boxplot vs candlestick chart; parallel coordinates vs line chart) |
| Variations | What versions exist? |

The project reports design iterations with teachers and students and subjective feedback; the text
read claims no measured learning effect.

### 4. The labelled anatomy
One large drawing of the thing with a label on every part saying what the part *does*.
[Randall Munroe](../entities/randall-munroe-xkcd.md)'s "Up Goer Five" and Thing Explainer push this
to a limit by allowing only the thousand most common words, so "the boosters" become where "lots of
fire comes out"
([note](../../raw/static-visual-formats/munroe-what-if-and-thing-explainer.md)).

### 5. The sketchnote
A personal one-page record of a talk or text: headings, containers, connectors, icons, a few
sketches. Mike Rohde attributes its value to constraint: a small page and a pen that cannot be
erased force listening and choosing
([note](../../raw/static-visual-formats/sketchnoting-rohde-and-wikipedia.md)). The sources read
present it as a tool for the note-taker; evidence that someone else's sketchnote explains well to a
new reader was not found.

Element kit shared by all five (from the sketchnote literature): plain text; emphasis text;
containers to group; connectors to relate; icons; small sketches; plus numbered panels for order.

## Page structures

Evans shows five layouts and ranks them by legibility: plain list; grid of many small items; numbered
step panels; comic grid; free-form. She judges the free-form page hardest to follow. Default to a
visible structure.

## Failure modes

- **Making it before understanding the topic.** Evans only makes comics on topics she knows well,
  because naming the three most important facts is impossible while still confused.
- **Completeness.** A page that tries to cover everything is a small-print reference, not an
  explainer.
- **Unselected list.** A list of all options has no value beyond the manual.
- **Volatile content.** Details that change (flags, versions) age the page; choose stable concepts.
- **Decoration in place of information.** See
  [explanatory versus decorative illustration](explanatory-versus-decorative-illustration.md).
- **Missing the key idea.** A charming page that omits the one fact needed (Evans's etcd example).
  Only a reviewer who knows the subject will notice.

## Generating one from text

1. Decide the page's job: summary, threshold or pointer.
2. Pick the template from the content: one reorganising fact; a set of parallel items; a thing with
   parts; a talk to condense.
3. Select under budget: at most about seven items or five points, about 60 to 100 words (budget
   extrapolated from the capacity figures above (assumption)).
4. For each item write the few-word explanation first; if it cannot be said in a few words, it does
   not belong on this page.
5. Choose a visible structure (list, grid, numbered panels).
6. Check for the missing key idea: ask "what single fact, if absent, would leave a newcomer unable
   to use the rest?" and confirm it is on the page.

## Related

- [Research debt and distillation](research-debt-and-distillation.md).
- [Comics grammar](comics-grammar-closure-and-transitions.md).
- [Finding before form](finding-before-form.md).

## Addendum: procedure and norm one-pagers

Question-per-diagram guides (swimlane, flowchart, timeline) and GOV.UK-style step lists are one-page
formats for professional content; see [process and procedure diagrams](process-and-procedure-diagrams.md)
and [legal and policy design](legal-and-policy-design.md).
