---
title: Distill (distill.pub)
type: entity
tags: [publication, interactive-articles, machine-learning, review, editing]
sources: [raw/aesthetics/distill-template-css.md, raw/interactive-articles/olah-carter-2017-research-debt.md, raw/interactive-articles/distill-2021-hiatus.md, raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/distill-reviewer-worksheet.md, raw/production-processes/distill-review-process-and-worksheet.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md]
updated: 2026-12-03
---
# Distill (distill.pub)

Distill was a peer-reviewed web journal for machine-learning research that published articles as
interactive web pages instead of PDFs. It ran for about five years and went on hiatus in 2021
([hiatus note](../../raw/interactive-articles/distill-2021-hiatus.md)). For this wiki it matters in three
ways: as a body of exemplars, as the source of the [research debt](../concepts/research-debt-and-distillation.md)
argument, and as a documented experiment in what it costs to produce explanations at that level.

## What it was

- Founded as "an adapter between traditional and online scientific publishing": if a journal published
  explanations, interactive articles and visualisations, authors could get academic credit for them
  (hiatus note).
- Announced together with a USD 10,000 Distill Prize and open-source infrastructure for "beautiful
  interactive essays" ([Research Debt](../../raw/interactive-articles/olah-carter-2017-research-debt.md)).
- Reviews were public and linked from the article; "Why Momentum Really Works" lists its two reviewers
  and credits one with finding two non-trivial errors
  ([momentum note](../../raw/interactive-articles/goh-2017-why-momentum-really-works.md)).
- Reviewers used a worksheet (v0.3, frozen) with separate 1-5 scores for article structure, writing style,
  diagram/interface style, the impact of diagrams and new abstractions, and readability, plus a block on
  scientific correctness and integrity; the journal page says it reviews for advancing dialogue, outstanding
  communication and scientific integrity (checked against the primary documents, see
  [worksheet note](../../raw/interactive-articles/distill-reviewer-worksheet.md)).
- Each article lives in its own public GitHub repository (`distillpub/post--<name>`), which is how this
  wiki could read them while distill.pub itself was unreachable; the key claims were later re-checked against distill.pub (2026-12-03).

## How the articles got good

The hiatus note is unusually candid about where quality came from:

- Editors gave "more than 50 hours" of help per article on some early pieces, covering diagram design,
  writing style and scientific communication.
- In "Why Momentum Really Works" the acknowledgements say Shan Carter provided complete redesigns of many
  of the author's original widgets and visual coherence across figures, and Chris Olah edited everything
  from structure down to equation alignment.
- The editors' own conclusion: the value came from mentorship, the template, a few people writing
  excellent articles, and community, not from being a journal.

So a Distill article is typically the product of a domain expert plus a designer plus an editor iterating
for a long time. See [cost of interactivity](../concepts/cost-of-interactivity.md).

## Why it stopped

1. The theory of impact failed: publishing in a journal did not change how institutions valued this kind
   of work.
2. The real bottleneck is "the amount of effort it takes to produce these articles and the unusual
   combination of scientific and design expertise required", not the lack of a venue.
3. Mentoring through an editorial role does not work: advice arrives "too late because the article's
   foundation is already set"; the editor is both coach and judge; deep editing becomes co-authorship.
4. Volunteer burnout from conflicting goals and unachievable standards.

The editors expect self-publication with the open template to be the normal route in future.

## Recurring traits of Distill articles

Observed in the sources read (two articles and the survey by Hohman et al.); a wider sample would be
needed to call these universal (assumption):

- A "hero" interactive figure at the very top, before the body text, with a caption that poses the
  article's question (momentum article).
- Figures are numbered, captioned and referred to from the prose like in a paper, but are live.
- Asides are kept out of the main line of prose: the sources of Research Debt and the interactive-articles
  survey contain many short inline notes, which the Distill template presumably renders as margin notes
  or hover footnotes (assumption; the rendered pages were not seen).
- Equations treated as designed objects: annotated, colour-coded, aligned
  ([details on demand](../concepts/details-on-demand.md)).
- Sections alternate between analysis and worked "Example:" sections (momentum article).

## Lessons for generating explanations

- The scarce resource was expert editorial iteration on structure and diagrams. A generation pipeline
  needs an explicit, repeated critique step that plays the role the Distill editors played, and it has to
  act on the outline and choice of representations before anything is rendered.
- A three-part rubric (structure, prose, diagram and interface) plus labelled conjecture is a reasonable
  starting review checklist.
- Keeping every article in a self-contained folder with no server dependency is what kept them readable.

## Related

- [Research debt and distillation](../concepts/research-debt-and-distillation.md)
- [Affordances of interactive articles](../concepts/affordances-of-interactive-articles.md)
- [Cost of interactivity](../concepts/cost-of-interactivity.md)
- [Anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)
- [Strand overview](../syntheses/strand-interactive-articles.md)

## Editorial process and worksheet (strand: production-processes)
Complete submissions, GitHub-issue review, three review stages, "100+ hours" per article (unverified), and the 1-5
Reviewer Worksheet are summarised in [explanation-quality-rubrics](../concepts/explanation-quality-rubrics.md)
([note](../../raw/production-processes/distill-review-process-and-worksheet.md)).

## Visual design tokens (aesthetics strand)
Template stylesheets: 14px/16px root, line-height 1.6, system sans, caption 12-13px at 60% black, link `#004276`, named-line grid with text/page/screen spans. See [page layout](../concepts/page-layout-and-figure-width-ladder.md) and [raw note](../../raw/aesthetics/distill-template-css.md).

## Teardown (2026-12-03)
Two articles were rendered and measured in a real browser
([momentum note](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md),
[Gaussian processes note](../../raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md)). They show two
template generations. Momentum (2017): Georgia body 20px / 31px in a 648px column, Hoefler Text headings (H1
56px), figures 900-984px wide (about 1.5x the column), 13px grey sans captions beside or above figures, custom SVG
sliders, focus terms in equations black and the rest grey; on a 390px screen the figures keep their desktop width
and overflow. Gaussian processes (2019): system sans 16.96px / 28.8px in a 704px column (about 79 characters per
line), figures exactly column width, a full-bleed annotated hero band, captions under figures, native sliders,
radio buttons and checkboxes, and figures that reflow on mobile. This confirms the "hero figure at the top" trait
for both, and that asides are rendered as numbered footnotes and citations (11 and 13 elements); the earlier
statement that the template body is 14-16px holds for Gaussian processes but not for the 20px Georgia of the
momentum article. Both put the operating instruction in the caption or nowhere, not in the sentence above.

