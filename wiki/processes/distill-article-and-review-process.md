---
title: Distill article and review process
type: process
tags: [process, journal, peer-review, rubric, interactive-article, mentoring]
sources: [raw/production-processes/distill-review-process-and-worksheet.md, raw/interactive-articles/distill-reviewer-worksheet.md, raw/interactive-articles/distill-2021-hiatus.md, raw/interactive-articles/olah-carter-2017-research-debt.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/aesthetics/distill-template-css.md]
updated: 2026-12-02
---
# Distill article and review process

How an article reached publication at [Distill](../entities/distill-pub.md), the machine-learning journal
(2016-2021, on hiatus since 2021-07-02) that treated clear communication as a reviewed criterion. Unlike the
other process pages, this one documents mostly the **editorial and review** side; the authors' own making
process is visible only through the template, the FAQ and the hiatus essay.

**Source quality: good for review, thin for authoring.** Journal page, FAQ and the Reviewer Worksheet v0.3
(Google Docs text export) read in full; the hiatus essay read in full. The "100+ hours" figure could not be
re-found in a fact-check (unverified).

## Steps and artefacts

| # | Step | What happens | Artefact | Source |
|---|---|---|---|---|
| 1 | Team | At least one collaborator "very enthusiastic about explaining things well" (FAQ) | team | [review note](../../raw/production-processes/distill-review-process-and-worksheet.md) |
| 2 | Write and illustrate | Static diagrams in Illustrator/Sketch/Inkscape, dynamic ones in D3.js; the open-source Distill template gives the page system | article in a GitHub repository | review note; [template CSS](../../raw/aesthetics/distill-template-css.md) |
| 3 | Self-evaluation | Authors are encouraged to score their own draft with the reviewer worksheet | self-review | [worksheet](../../raw/interactive-articles/distill-reviewer-worksheet.md) |
| 4 | Submission | Only complete submissions | complete draft | review note |
| 5 | Review stages 1-2 | Editor-led with external peer reviewers; reviews and edits as GitHub issues | issues; scored worksheets | review note |
| 6 | Stage 3 | Open reader issues; significant ones may be shown in the margin | public issues | review note |
| 7 | Publication | Reviews of published work are public (e.g. "Why Momentum Really Works" credits reviewers and links the discussion) | article + public reviews | worksheet note |

## The review rubric (Worksheet v0.3)
Three blocks: **Advancing the dialogue** (explanations, conceptual progress and new interfaces count, not only new
results); **Outstanding communication**, each 1-5: article structure, writing style (needless jargon), diagram and
interface style, impact of diagrams / interfaces / tools for thought ("visual way of thinking, new abstraction,
better notation, analogy"), readability relative to topic difficulty; **Scientific correctness and integrity**,
each 1-5: claims supported, limitations evaluated, replicability, citations, intellectual honesty; conjecture
welcome if labelled. "Rambling is an easy failure mode"; there is no word limit. Reused in
[quality rubric](quality-rubric.md) and [explanation quality rubrics](../concepts/explanation-quality-rubrics.md).

## Iteration and testing points
- **Mentoring, not only reviewing.** For some early articles editors gave "more than 50 hours" of help with
  diagram design, writing style and scientific communication, unpaid ([hiatus](../../raw/interactive-articles/distill-2021-hiatus.md)).
- The editors' diagnosis of where that help failed: it arrived **too late**, when the foundation was set; authors
  underestimated the effort; the editor was both champion and judge.
- Public, issue-based review makes the critique itself an artefact.

## Hardest part
The hiatus essay: "the primary bottleneck is the amount of effort it takes to produce these articles and the
unusual combination of scientific and design expertise required." The earlier Research Debt essay had argued that
distillation needs as much understanding as research itself ([research debt and distillation](../concepts/research-debt-and-distillation.md)).

## What transfers to generating explanations (assumption)
- **Separate scores** for structure, prose, diagrams, diagram impact and integrity become separate critic passes
  ([editorial lint pass](../patterns/editorial-lint-pass.md)); "impact of diagrams" is the question whether a figure
  carries an idea ([explanatory versus decorative illustration](../concepts/explanatory-versus-decorative-illustration.md)).
- **Critique early**: the editors' own lesson is that feedback at the end is too late; a pipeline should review the
  plan, not only the render ([plan before render](../patterns/plan-before-render.md)).
- **Labelled conjecture** maps to [flagged simplifications and sources](../patterns/flagged-simplifications-and-sources.md).
- The open question is the one the editors raise themselves: whether the design-plus-science skill mix can be supplied
  by a model ([strand: interactive articles](../syntheses/strand-interactive-articles.md)).

## Related
[Common shape](common-shape.md) · [Quality rubric](quality-rubric.md) ·
[Interactive article anatomy](../concepts/interactive-article-anatomy.md) · [Page system from tokens](../patterns/page-system-from-tokens.md)
