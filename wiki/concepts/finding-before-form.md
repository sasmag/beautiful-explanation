---
title: Finding before form (the editorial gate)
type: concept
tags: [data-storytelling, editorial, story, process, pitch]
sources: [raw/data-storytelling/davis-2020-pitching-a-visual-essay.md, raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md, raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md, raw/data-storytelling/propublica-data-style-guide.md, raw/data-storytelling/sarma-kay-2018-tell-dont-just-show.md, raw/data-storytelling/pearce-2016-chart-diary-and-tools.md, raw/data-storytelling/rosling-presentation-technique-secondary.md, raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md, raw/static-visual-formats/isotype-wikipedia.md]
updated: 2026-12-02
---
# Finding before form (the editorial gate)

Before any visual decision, the publishers in this strand ask whether there is a **finding**: a claim that
can be stated in a sentence and that a reader would care about. Visual craft is applied to a finding; it
does not produce one.

## The documented case

Erin Davis's account of two pitches to [The Pudding](../entities/the-pudding.md)
([note](../../raw/data-storytelling/davis-2020-pitching-a-visual-essay.md)):

| | Rejected: Trader Joe's parking lots | Accepted: gendered body descriptions in books |
|---|---|---|
| Start | Collect data first, "figure out the story later" | A sharp question from a book-club complaint |
| Effort before pitch | About 40 hours of manual mapping | Prototype on a few pages, then a full dataset |
| Result | No clear difference between chains | A clear pattern |
| Either-way test | Interesting only if the data confirmed the hunch | Interesting whichever way it came out |
| Editors' reply | Great topic and hook; "we'd like to see a stronger narrative coming out of the data" | Accepted |

Her conclusions: "I mistook hard work and unusual data for an interesting article"; "Hard work != good
work"; be clear, first to yourself, what the piece is trying to achieve.

## The tests

1. **One-sentence test.** Can the finding be said as a sentence with a verb? That sentence becomes the
   headline ([Annotation layer](annotation-layer.md)).
2. **Either-way test.** Would the answer be interesting whichever way it came out? If only one outcome is
   interesting and the data shows the other, there is no piece.
3. **Hook and narrative are separate.** The Pudding's editors accepted the hook and rejected the piece: a
   good question without an answer in the data is not enough.
4. **Reader's question.** What does the reader want to know by the second paragraph? The Pudding's editors
   suggested a reframing in exactly this form: assuming the lots are bad, *why*?
5. **Top-matter test** (ProPublica): can the purpose be explained in four or five lines above the graphic?

Tests 1, 2 and 4 are our formulation of what the sources show (assumption); 3 and 5 are documented.

## Supporting practice

- **More words, not fewer.** Tse lists as a consequence of going static: "We are writing and editing a lot
  more text." The static-first desk is a writing desk.
- **Think before drawing.** The Pudding's design primer advises thinking through the most important points
  before visualising (search summary, unverified).
- **Many sketches, few survivors.** Davis's group generated many chart ideas, most "bad", and stripped away
  until a tight draft remained; Pearce's diary records the discarded first version for many of his published charts.
- **One concrete case.** Following a specific data point makes the general point easier to grasp (The
  Pudding's storytelling primer, search summary, unverified); Rosling zooms from the cloud of countries
  into single ones (secondary, unverified). See [Concrete before abstract](concrete-before-abstract.md).
- **Evidence.** The measurable gain in Sarma and Kay's experiment came from the authored message and
  sequence, i.e. from having decided what the finding is.

## Applying it when generating from text

The input text plays the role of the dataset. Before choosing any pattern:

- Extract the single main claim. If the text has several, split it into several explanations or pick one
  and demote the rest.
- State the reader's question that the claim answers.
- List the two to six sub-claims needed to get there; these become steps
  ([Steps as data](steps-as-data.md)).
- If no claim can be extracted (the text is a list of facts), say so and produce a reference layout
  (table, glossary, annotated overview) instead of forcing a narrative (assumption).
- Refuse decoration: a step or graphic that supports no sub-claim is cut.

## The same gate in illustrated formats

Makers of static illustrated explainers state the same rule independently. [Julia Evans](../entities/julia-evans.md): working out
what information to convey is "80%" of the time spent on a comic, and "The information is the main
thing, not the art!"
([note](../../raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md)).
[Tim Urban](../entities/tim-urban-wait-but-why.md): understanding the topic and conceiving the presentation is "80% of the work", done before
any word or drawing
([note](../../raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md)). The
Isotype team of the 1920s gave the step a job title, the *transformer*, who turned source material
into a sketch for a self-explanatory chart before the artist drew it
([Isotype](../entities/isotype.md)). See also
[one-page explainer formats](one-page-explainer-formats.md).

## Related

- [Motivation, macro and micro](motivation-macro-and-micro.md)
- [Research debt and distillation](research-debt-and-distillation.md)
- [Static first](static-first-visual-storytelling.md)
