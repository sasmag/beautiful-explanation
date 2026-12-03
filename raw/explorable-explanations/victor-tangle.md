---
title: "Tangle: a JavaScript library for reactive documents (home page and Getting Started guide)"
author: Bret Victor
year: 2011
url: https://worrydream.com/Tangle/
type: docs
accessed: 2026-12-02
fetched: full
---
## Summary
Home page and "Getting Started" guide of Tangle, read in full from the source repository
(github.com/worrydream/Tangle: index.html, guide.html; API reference not read). Tangle is a small
library for "reactive documents": prose in which some numbers are draggable and other numbers are
recomputed immediately. Tagline: "explorable explanations made easy". Year 2011 is confirmed by the Explorable Explanations essay (March 2011), which says "I released Tangle". Re-checked against the live pages (home and guide.html) in the fact-check pass; the three quotes are verbatim (the second is on the home page, the first and third on the guide).

## Key points
- Minimal example: "When you eat [3] cookies, you consume [150] calories." The count is adjustable by
  dragging; calories recompute.
- Rationale from the guide: a static sentence with specific numbers is true but "only applies
  directly to those few readers" whose situation matches; an adjustable sentence lets each reader see
  their own situation and explore alternatives.
- Authoring recipe (guide):
  1. Write the sentence with concrete numbers.
  2. Identify the variables - the parts of the statement that need to change.
  3. Mark them in HTML: `data-var="name"` on a span; a class such as `TKAdjustableNumber` (drag) or
     `TKNumberField` (type) makes a variable an input; `data-format` (printf style) controls display.
  4. Write a model with two functions: `initialize` sets independent variables; `update` computes
     derived variables whenever anything changes.
  5. Give constants descriptive names (caloriesPerCookie, dailyCalories) so they can later be made
     adjustable from the HTML without touching the model.
- Larger examples on the home page: (a) Proposition 21 analysis - adjustable tax, share of payers,
  basis (taxpayers vs vehicle registrations), who gets free admission; derived revenue, budget total,
  and *conditional sentences*: one of four verdict sentences is shown depending on whether the budget
  is insufficient / sufficient to maintain / sufficient to improve / in surplus; (b) a digital filter
  description with coefficient equations and frequency-response plots whose Fc and Q are dragged on
  the plot, with an "Unstable" indicator.
- Beyond numbers: Tangle classes can render charts, switch between alternative phrases, and bind
  several variables to one control.
- Points to "Ten Brighter Ideas" as an extended example and to the Explorable Explanations essay for
  the philosophy.

## Short quotes (optional, each < 40 words)
- "Tangle lets you write documents that change."
- "Your readers can interactively explore possibilities, play with parameters, and see the document
  update immediately."
- "What if the reader could adjust the statement to see information about their own situation?"

## Why it matters for this wiki
The cheapest explorable to generate from plain text: an LLM can do the guide's steps mechanically -
find quantities in a paragraph, classify them as independent or derived, write the update function,
and add conditional phrases whose wording flips at thresholds. The initialize/update split is a
ready-made intermediate representation.
