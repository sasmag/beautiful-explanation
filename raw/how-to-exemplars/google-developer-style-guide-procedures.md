---
title: "Procedures (Google developer documentation style guide)"
author: Google
year: 2026
url: https://developers.google.com/style/procedures
type: docs
accessed: 2026-12-03
fetched: full
---
## Summary
The procedures page of Google's public developer documentation style guide, read in full (page states "Last
updated 2026-10-27"; year is that date). It is the house rule set behind a large body of how-to documentation
and is often used as a reference by other documentation teams (the last clause is an assumption, not checked).
Licensed CC BY 4.0.

## Key points
**Step anatomy**
- A procedure is "a sequence of numbered steps for accomplishing a task"; one step per action; sub-steps
  lettered (a, b), sub-sub-steps in lowercase roman numerals; single-step procedures may be a sentence or one
  bullet.
- Introduce a procedure with a full sentence that adds context beyond the heading (not a fragment completed by
  the steps; "To customize the buttons, follow these steps:").
- Each step starts with an imperative verb, is a complete sentence, and uses parallel structure.
- **Order inside a step**: location first, then action ("In Google Docs, click File > New > Document"); goal
  before action ("To start a new document, click ..."), or the colon form when the "To ..." form would make a
  required step look optional ("Sort the data by date: ..."); result after the action in the same paragraph
  ("Click Run. The query results appear after the query runs."); justification after the action ("Store the
  private key in a secure location. You need it later.").
- **Order for a complex step**: action, command, placeholder explanation, command explanation, output, then a
  separate paragraph on the result.
- Optional steps start with "Optional:"; repeated procedures are referenced, not repeated; menu sequences are
  combined with ">"; if a step feels long, split it.
- No directional language ("above", "below", "right-hand side") because it fails for accessibility and
  localisation; use a screenshot if an element is hard to find.

**Choice and load**
- **One way only**: if there is more than one way, document one procedure accessible to all readers - prefer
  keyboard-only, the shortest, a language most readers know; separate alternatives into pages, headings or tabs
  if they must be documented. "Giving alternate ways can confuse readers."
- State prerequisites up front: having information in advance "supports task management, executive
  functioning, memory, and emotional regulation".
- "Include as few steps as possible", "Limit interruptions in the path", "Focus on one reader decision at a
  time."

## Short quotes (optional, each < 40 words)
- "When there's more than one way to do something, give only the best way. Giving alternate ways can confuse readers."
- "Focus on one reader decision at a time."

## Why it matters for this wiki
The most precise public grammar for a single step found in this strand: **where -> why (goal) -> what (action)
-> what you should see (result) and why it matters (justification)**. (Verified 2026-12-03: the page orders location, goal,
action explicitly; result and justification both come after the action, but the page does not rank them against each other.) It can be written as a template for an
LLM and linted mechanically. It sits in tension with López-Alt's "route plus map" and with wikiHow's
"Methods" (alternatives as sections): Google's rule is for a reader performing now; teaching for transfer
deliberately shows variants. Recorded as a contradiction to resolve by mode (perform-now vs learn-for-later).
