---
title: "Step by step navigation (GOV.UK component guide) and 'Learn to drive a car: step by step'"
author: Government Digital Service (GOV.UK)
year: 2026 (component guide v72.0.1 as served)
url: https://components.publishing.service.gov.uk/component-guide/step_by_step_nav
type: example
accessed: 2026-12-02
fetched: full
---
## Summary
The component documentation for GOV.UK's step-by-step navigation, plus the live exemplar
https://www.gov.uk/learn-to-drive-a-car (read in full). A government pattern for explaining a
multi-stage bureaucratic procedure that spans many separate pages and services.

## Key points
- Purpose: "a sequence of steps towards a specific goal, such as 'learning to drive'". Each step
  has a title, an optional short paragraph and links to the pages/services that do the work.
- Steps are **collapsed by default** because user research suggested users were overwhelmed
  otherwise; with JavaScript off, all expand.
- **Logic labels**: the number beside a step can be replaced by the word "and" (do in parallel) or
  "or" (alternatives). Optional steps once had a dotted line, which "was removed as it confused
  users"; optionality must now be said in the step's text.
- Links can carry context such as cost (e.g. "£34 to £43"); link lists can be styled as "choice".
- Sidebar mode highlights the active step on each linked page ("you are here" across pages); a
  script solves the case of one page appearing in two steps.
- Learn-to-drive exemplar: 6 steps - check you are allowed; provisional licence (with fee);
  lessons and practice **and** prepare for theory test (parallel); book theory test; book driving
  test (with the prerequisite stated: must pass theory first); when you pass. Each step states its
  precondition in one sentence.
- Research background referenced to an internal "Modelling Services" wiki (2017/18), not public.

## Short quotes (optional, each < 40 words)
- "Optional steps used to have a dotted line down the side but this was removed as it confused
  users"

## Why it matters for this wiki
A tested, minimal grammar for procedures in which the reader is the only actor: numbered steps,
explicit "and"/"or" words instead of graphical branching, the precondition sentence, costs on links,
progressive disclosure per step, and a persistent "you are here". Its one documented design
reversal (dotted line -> words) is evidence that graphical conventions for optionality are not
self-explanatory to the public.
