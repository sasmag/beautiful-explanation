---
title: Chartability (website and POUR-CAF audit workbook)
author: Frank Elavsky (with Fizz Studio and community contributors)
year: workbook continuously updated; research paper Elavsky, Bennett, Moritz, EuroVis 2022
url: https://chartability.fizz.studio/ ; https://github.com/Chartability/POUR-CAF (README fetched via raw.githubusercontent.com)
type: docs
accessed: 2026-12-02
fetched: full
---
## Summary
Read the website and the full README of the POUR-CAF repository, which its authors call the single source of truth
for the workbook (the README contains every heuristic's name and description; the expandable notes were read for the
Perceivable and first Operable heuristics only). The EuroVis 2022 paper was not read. Chartability is a set of 50
heuristics ("testable questions") for auditing data experiences, 14 marked critical, grouped in seven principles:
Perceivable, Operable, Understandable, Robust (POUR) plus Compromising, Assistive, Flexible (CAF).

## Key points
- Framing: tests are written as **failures**; accessibility is "a scale rather than a state"; "You cannot 'pass'
  Chartability 100%". Inconclusive tests count as failures. Not a substitute for a compliance audit.
- Quick audit: the 14 critical tests in 20-40 minutes (site); new auditors need 2-8 hours for a full pass (README).
- Five-step fast audit: visual testing (contrast), keyboard probing, screen-reader inspecting, checking cognitive
  barriers, evaluating context (high-contrast mode, zoom, settings).
- **Critical heuristics** (14): low contrast (marks and large text >3:1, regular text >4.5:1; failed in 88% of
  their audits); content is only visual; small text (nothing under 9pt/12px); seizure risk; only one input
  type (focus should mirror hover, Enter/Space mirror click); no interaction cues or instructions; custom
  controls override assistive-technology controls; no explanation of purpose or how to read; no title, summary
  or caption; reading level above grade 9; no table; data density inappropriate; navigation tedious; user style
  changes not respected.
- Other heuristics relevant to explanations: colour used alone (use textures, shapes, dash patterns); meaningful
  elements obscured (1px white space between touching marks); focus indicator at least 2px with 4.5:1;
  inappropriate tab stops (one stop at the chart root, then a way in, rather than one per mark); complex actions
  (brush, zoom) need standard UI alternatives; targets at least 24x24px; interactive context changes announced
  programmatically; more than one y or x axis or a fake 3D axis is a complexity failure; **changes are not easy to
  follow** (meaningful data changes animate for object constancy, no faster than 250ms and no longer than 2s, and are
  announced to screen readers); undefined metrics; uncertainty not explained in text; unclear axis labels;
  irrelevant controls; **information cannot be navigated according to narrative or structure** (title, description,
  annotations, then data, in that order; grouped data navigable between levels and laterally); visually apparent
  features not described in text; numbers not human-readable (6500000000 shown as 6.5b and read as words);
  **long animations cannot be controlled** (over 2s or looping: pause/stop; data transitions over 2s: start over);
  **scrolling experiences cannot be altered** (scrollytelling, parallax: must be optional, with "next" or "load more"
  instead for keyboard users); zoom and reflow; text spacing respected; consistent defaults across charts; textures
  toggleable; difficult chart types need an alternative.
- Figure captions in README: a takeaway title ("New Product Launch a Success") versus a label title ("Client
  Registration Chart"); a chart plus a table "can satisfy conflicting accessibility needs for different audiences";
  in a dense scatterplot, navigating point by point is tedious, so expose an annotation of the outlier cluster.
- Tooling named: WebAIM contrast checker, Viz Palette, Chroma, PEAT (seizure), axe-core, WAVE, HTML CodeSniffer,
  Accessibility Insights; screen readers JAWS+Chrome, NVDA+Firefox, VoiceOver+Safari (macOS and iOS).

## Short quotes (optional, each < 40 words)
- "A good audit is not about measuring sucess: a good audit finds evidence of risk and failure." (spelling as in source)
- "Chart must provide a way to be navigated according to its data or narrative structure."

## Why it matters for this wiki
The closest thing to a ready-made check list for generated explanatory figures; most heuristics translate into either
an automated check or an LLM-judged check. Several coincide with explanation-craft advice already in the wiki
(takeaway titles, annotations, density, one axis per chart). Used in
[Chartability](../../wiki/entities/chartability.md) and
[accessibility checks for generated explanations](../../wiki/concepts/accessibility-checks-for-generated-explanations.md).
