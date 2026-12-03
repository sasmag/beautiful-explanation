---
title: Chartability (Frank Elavsky)
type: entity
tags: [accessibility, audit, heuristics, data-visualization]
sources: [raw/accessible-and-inclusive-explanations/chartability-workbook.md]
updated: 2026-12-02
---
# Chartability

A workbook of **50 testable heuristics, 14 of them critical**, for auditing data experiences, by Frank Elavsky with
contributors (Elavsky, Bennett and Moritz, EuroVis 2022; paper not read). Organised as POUR (Perceivable, Operable,
Understandable, Robust) plus CAF (Compromising, Assistive, Flexible). Tests are phrased as failures; "you cannot pass
100%"; a quick audit of the critical tests takes 20-40 minutes for experienced auditors. The authors report low contrast
failing in 88% of their audits (their own audits, not a random sample).

What matters for explanation design is that many heuristics are explanation advice in disguise: a takeaway title versus
a label title; a stated purpose and "how to read this"; one axis per chart; changes easy to follow (object constancy,
250 ms to 2 s, announced to screen readers); navigation by narrative structure (title, description, annotations, then
data); long animations pausable; scrolling experiences optional with a "next" alternative; numbers human-readable.

Usage here: the heuristics are decomposed into automated and LLM-judged checks in
[accessibility checks for generated explanations](../concepts/accessibility-checks-for-generated-explanations.md).
Evidence status: expert heuristics, no validation study read. Source: [raw note](../../raw/accessible-and-inclusive-explanations/chartability-workbook.md).
