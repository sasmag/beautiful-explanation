---
title: "How Stripe builds interactive docs with Markdoc"
author: Ryan Paul (Stripe)
year: 2022
url: https://stripe.com/blog/markdoc
type: article
accessed: 2026-12-03
fetched: full
---
## Summary
Stripe engineering blog post (13 September 2022; also at stripe.dev/blog/markdoc) explaining the authoring
format behind Stripe's product documentation, which is widely cited as a model developer documentation (that
reputation is asserted by third-party write-ups seen only as search excerpts, e.g. Moesif and Mintlify; not
verified). Read in full. The author byline describes Ryan Paul as "an engineer at Stripe who works on Docs
Product"; a search summary called him Stripe's "Head of Docs" (unverified; recorded as a discrepancy).
Stripe's writing guidelines and the docs pages themselves were not read.

## Key points
- **Docs as an application, not a manual**: code samples include the reader's own API test key so that copied
  code works with their account; client-side checklists and collapsible sections; content tailored to the
  reader's location or the Stripe features they use (conditional content).
- **Problem with the old system**: content mixed HTML, Markdown, Ruby and ERB; with hundreds of pages,
  "content authoring effectively became software development". An earlier interactive format ("integration
  builder") was a React app with content in JSON and became easier for writers once moved to Markdoc.
- **Markdoc**: Markdown plus a small set of composable custom tags (`{% callout %}`, `{% if $condition %}`,
  content inclusion, variables). **Deliberate omissions**: no loops (no procedural content generation inside a
  document) and no variable assignment (documents stay stateless).
- **Diagrams as declarative tags**: writers compose sequence diagrams from `{% diagram %}`, `{% node %}` and
  `{% edge %}` tags rendered with React Flow, giving interactive, linkable, localisable, centrally restylable
  diagrams instead of static images.
- **Documentation as data**: documents parse to an AST; schemas define allowed attributes and nesting;
  validation runs in CI and in an editor extension (e.g. every internal link resolves; heading levels follow
  rules); planned AST-based refactoring.
- Rendering is decoupled from content (React, static React, HTML; the author made a conference slide deck in
  Markdoc).
- Writer quotes in the post stress staying focused on content while engineers build new components.

## Short quotes (optional, each < 40 words)
- "At Stripe, our product docs are designed to feel like an application rather than a traditional user manual."
- "Content authoring effectively became software development"

## Why it matters for this wiki
The making-of behind an admired how-to genre is mostly about **constraints on the author**: a small vocabulary
of tags, conditional content instead of code, diagrams as declarative data, and machine validation. That is a
close match to what an LLM generator needs: emit how-to content in a constrained, validated markup with
conditional blocks for different reader situations (assumption; extends [steps as data](../../wiki/concepts/steps-as-data.md)
and [content-style separation](../../wiki/concepts/content-style-separation.md)). Personalising the example to
the reader's own data (their API key) is the documentation counterpart of practising on one's own case.
