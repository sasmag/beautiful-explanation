---
title: Answer-first structures (inverted pyramid, Minto pyramid, SCQA)
type: concept
tags: [explanation-structure, structure, minto, inverted-pyramid, scqa, headings]
sources: [raw/explanation-structure/minto-pyramid-principle.md, raw/explanation-structure/nng-inverted-pyramid-and-progressive-disclosure.md, raw/explanation-structure/zinsser-on-writing-well.md]
updated: 2026-12-02
---
# Answer-first structures

Two traditions, journalism and consulting, arrive at the same rule: say the most important thing
first and let everything else hang beneath it. They differ in how strictly they organise what
follows. Both were seen through summaries only.

## Inverted pyramid

The news structure: the conclusion or most important fact first, then supporting detail in
decreasing order of importance. Nielsen Norman Group recommend it for web writing: readers get the
point from the first lines, can stop at any time with the essentials, and the piece can be cut from
the bottom. Their test users said conclusions up front were useful and saved time (unverified)
([note](../../raw/explanation-structure/nng-inverted-pyramid-and-progressive-disclosure.md)).

It orders by *importance* only. It says nothing about how the later parts relate to each other.

## Minto pyramid

[Barbara Minto](../entities/barbara-minto.md)'s Pyramid Principle makes the whole document a tree
([note](../../raw/explanation-structure/minto-pyramid-principle.md)):

- one **governing thought** at the top - the answer;
- beneath it a small group of supporting ideas, each supported in turn;
- three rules: (1) an idea at any level summarises the ideas grouped below it; (2) ideas in a group
  are the same kind of idea; (3) ideas in a group are in a logical order.
- **Vertical**: each idea provokes a question in the reader - *why?*, *how?*, *which?* - and the
  level below answers exactly that question.
- **Horizontal**: a group answers either *inductively* (parallel items of one kind: three reasons,
  four steps, two types) or *deductively* (a chain: premise, premise, therefore).
- Groups should be MECE - no overlaps, no gaps - and small (two to four in most guides).

The introduction earns the right to state the answer: **Situation** (what the reader already
agrees with), **Complication** (what changed or is wrong), **Question** (what that raises),
**Answer**. SCQ is a compressed story; compare [And, But, Therefore](and-but-therefore.md), where
And = situation, But = complication, Therefore = answer.

## Why this matters for visual explanation

A Minto tree is not only a writing plan; it *is* the page (assumption, applying the rules):

| Pyramid element | Becomes |
|---|---|
| governing thought | page title / first screen / the one-sentence summary |
| key line (second level) | section headings or slide titles, written as full statements, readable on their own as a summary |
| the question each node raises | the transition into the section ([question-driven explanation](contrastive-question-driven-explanation.md)) |
| inductive group | parallel visual items: small multiples, columns, cards |
| deductive chain | a sequence: numbered steps, flow, [progressive construction](progressive-construction.md) |
| the tree itself | the overview diagram or table of contents; levels beyond the second go behind [progressive disclosure](progressive-disclosure.md) |

Rule 2 is a strong lint for generated outlines: a group whose members cannot be given one plural
noun ("reasons", "steps", "parts", "cases") is not a group.

The **title test** (common consulting practice, unverified as Minto's own): reading only the
headings should give the whole argument.

## When answer-first is the wrong order

- **When the reader would not understand or believe the answer yet.** If the statement uses
  distinctions the reader lacks, it is noise until they are built
  ([contrasting cases](contrasting-cases.md), [concrete before abstract](concrete-before-abstract.md),
  [problem before instruction](problem-before-instruction.md)).
- **When the reader holds a contrary belief.** Leading with the answer provokes rejection;
  [misconceptions first](misconceptions-first.md) leads with the wrong model.
- **When the path is the content** - a derivation meant to be rediscovered
  ([rediscovery path](rediscovery-path.md)).
- **When suspense is the motivation** ([And, But, Therefore](and-but-therefore.md)).

A reconciliation that most good explainers seem to use (assumption): put the *question and the
promise* first, not necessarily the full answer - "by the end you will see why X" - then build.
For reference-style and decision-support content, put the actual answer first. Summaries of Minto
also stress that the pyramid is for communicating finished thinking, not for teaching a way of
thinking.

Zinsser's advice for science writing - one step per sentence in strict order, starting from one
fact the reader knows and widening (recalled, unverified;
[note](../../raw/explanation-structure/zinsser-on-writing-well.md)) - is the bottom-up
counterpart.

## Generating it from text

1. Extract the governing thought as one sentence. If two candidates remain, the input is two
   explanations.
2. Build the key line; name the question it answers and the plural noun of the group.
3. Check the three rules and MECE per group; regroup until they pass.
4. Choose the order: answer-first for decision/reference readers; question-first with the answer
   after the build-up for learners.
5. Emit headings as statements; map groups to visual forms per the table.

Strand context: [strand overview: explanation structure](../syntheses/strand-explanation-structure.md).
