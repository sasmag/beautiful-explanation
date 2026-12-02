# Beautiful Explanation – schema for agents

## Purpose

Find out how the best visual explanations work and how they are made, so that beautiful explanations
can later be generated ad hoc from plain text. Target outputs: interactive HTML pages, static
visualisations, slides / course material. Topic-agnostic.

This repository is an LLM-maintained wiki in the pattern described by Andrej Karpathy: the agent
writes and maintains the wiki; the human curates sources, asks questions and steers.

## Conventions

- Wiki content, file names, commit messages: **English**. Conversation with the owner: **German**.
- Work on a branch; open a pull request only when asked.
- Read `wiki/index.md` first, then `wiki/log.md` (latest entries) to see the current state.

## Layers

```
raw/                 source notes, one file per source, grouped by research strand. Immutable once written.
wiki/index.md        catalogue of every wiki page with a one-line summary, grouped by type
wiki/log.md          append-only chronological log: ## [YYYY-MM-DD] ingest|query|lint|synthesis | title
wiki/entities/       people, studios, publications, projects, tools
wiki/concepts/       principles, theories, research findings
wiki/patterns/       reusable explanation patterns (the catalogue this repo exists for)
wiki/processes/      how explanations get made: documented workflows and derived playbooks
wiki/syntheses/      cross-cutting answers, comparisons, open questions
```

### raw/ source notes

`raw/<strand>/<slug>.md`. We store notes, not copies: bibliographic record, a faithful outline of the
source, and at most a few short quotes. Never paste full articles.

```
---
title: ...
author: ...
year: ...
url: ...
type: article | paper | talk | book | interview | docs | example
accessed: YYYY-MM-DD
fetched: full | partial | search-snippets-only
---
## Summary
## Key points
## Short quotes (optional, each < 40 words)
## Why it matters for this wiki
```

### wiki pages

Kebab-case file names. Front matter, then prose with relative markdown links to other wiki pages.

```
---
title: ...
type: entity | concept | pattern | process | synthesis
tags: [...]
sources: [raw/<strand>/<slug>.md, ...]
updated: YYYY-MM-DD
---
```

Pattern pages use these sections: **Intent**, **When to use / when not**, **How it works**,
**Exemplars** (with URLs), **Evidence** (learning science or documented practice),
**Generating it from text** (what an LLM needs to extract from the input and what to render),
**Fits** (interactive HTML / static / slides), **Related patterns**.

## Rules

- Every claim about the outside world carries a source (a `raw/` note or a URL) or is marked
  `(assumption)`. A claim that could not be checked against the source is marked `(unverified)`.
- Do not invent quotes, numbers, dates or URLs. If a page could not be fetched, say so in `fetched:`.
- Contradictions between sources are recorded on the page, not silently resolved.
- Before creating a page, check whether one exists; extend it instead of duplicating.

## Operations

- **Ingest**: write the `raw/` note, update or create the affected wiki pages, update `index.md`,
  append to `log.md`.
- **Query**: answer from the wiki; file answers worth keeping under `wiki/syntheses/`.
- **Lint**: find contradictions, orphans, missing cross-links, unsourced claims, duplicate pages,
  concepts mentioned but lacking a page; fix or list them in `wiki/syntheses/open-questions.md`.
