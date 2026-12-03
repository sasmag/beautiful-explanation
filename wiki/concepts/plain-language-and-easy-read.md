---
title: Plain language and easy read (Plain language, Einfache and Leichte Sprache)
type: concept
tags: [accessibility, plain-language, german, leichte-sprache, text]
sources: [raw/accessible-and-inclusive-explanations/netzwerk-leichte-sprache-regelwerk.md, raw/accessible-and-inclusive-explanations/plain-language-sources-digital-gov-iso-din.md, raw/accessible-and-inclusive-explanations/readability-formulas-limits.md, raw/accessible-and-inclusive-explanations/w3c-coga-making-content-usable.md]
updated: 2026-12-02
---
# Plain language and easy read

Three tiers (see [standards](../entities/plain-language-standards.md)): **plain language** for the general public (digital.gov,
ISO 24495-1), **Einfache Sprache** (DIN 8581-1, reported), and **Leichte Sprache** for people with learning difficulties
(Netzwerk Leichte Sprache, DIN SPEC 33429). A generator should expose a *level* parameter, because the rules differ in
strength and some contradict explanation craft.

## Rules a script or LLM judge can apply (all levels, from the rulebooks read)
- One statement per sentence; subject first; split subordinate clauses (weil, obwohl, wenn) into two main clauses (Leichte S1, S4); COGA: paragraphs over about 50 English words should be split.
- Active voice, strong verbs, unpack nominalisations ("make a decision" to "decide") (digital.gov; Leichte W7, W8).
- Same word for the same thing, always (Leichte W4). This also helps explanation: it is the text-side twin of
  [semantic colour binding](semantic-colour-binding.md).
- Define or announce hard terms where they occur, optionally a glossary (Leichte W3; COGA 4.4.1: explanation in
  brackets, pop-up or one click).
- Lists for three or more items; numbered lists for sequences; aim first in each paragraph (COGA).
- Explain or avoid metaphor, idioms, sarcasm (COGA "Do not use metaphors and similes unless you include an explanation"; Leichte W12).
- Numbers: digits not words; round or compare instead of precise high numbers or percentages (Leichte Z3); reinforce
  numbers with a non-numeric cue (COGA 4.4.13: people with dyscalculia may not equate 0.9 m with 900 mm).
- Layout (Leichte G1-G14): plain sans-serif, 14 pt+, line spacing 1.5, left-aligned, never justified, one sentence per
  line, no end-of-line hyphenation, many headings and paragraphs, emphasis by bold only.
- Images must fit the text, be sharp, and never be a background behind text (G15-G17).

## Tensions with explanation craft (recorded, not resolved)
| Plain/easy rule | Explanation craft it collides with |
|---|---|
| No figurative language (W12) | [Conceptual metaphor](conceptual-metaphor.md), analogy, [visual metaphor](limited-analogy-and-visual-metaphor.md). Compromise (COGA): keep the metaphor, explain it adjacent to it. |
| Avoid percentages and high numbers (Z3) | Quantitative explanation, [graphical integrity](graphical-integrity-and-proportional-ink.md). Compromise: say "about one in seven" next to the exact figure. |
| No questions in text (T3) | [Question-driven explanation](contrastive-question-driven-explanation.md), [prediction before reveal](prediction-before-reveal.md). Use as headings or interface prompts, not in running text (assumption). |
| No cross-references (T4) | Details-on-demand and layered pages: repeat the needed sentence instead of pointing back. |
| Short sentences everywhere | Causal chains need connectives; chopping "because" into two sentences with "Deshalb" keeps the logic (S4 example) but lengthens text. |

## Readability formulas: a smoke alarm only
Formulas count word and sentence length, not comprehension. AHRQ: they "do not measure comprehension"; lowering the score
by rewriting reportedly does not raise comprehension, and bullets and white space can worsen the score (secondary
sources; see [raw note](../../raw/accessible-and-inclusive-explanations/readability-formulas-limits.md)). Use as a cheap
flag; [Chartability](../entities/chartability.md)'s critical test uses "above grade 9". Gate on structure instead, and note the rulebook's own
requirement: Leichte Sprache is validated by the target readers (P1); an LLM judge is a proxy.

## German note
The Leichte Sprache rules were written for German; the English plain-language rules overlap but are not the same
(e.g. W9 avoid genitive, W10 avoid subjunctive are German-specific). For DACH output a generator must switch rulebooks, not
translate rules.

## Generating it from text
Parameter: `language_level: standard | plain | easy`. At `plain`: apply the shared rules. At `easy`: also apply the German
or English easy-read rules, render per-sentence lines, and flag for human testing. Check with the
[checks list](accessibility-checks-for-generated-explanations.md).

## Fits
Static, HTML, slides (slides benefit most from the layout rules). Related: [cognitive accessibility](cognitive-accessibility.md),
[segmenting and pre-training](segmenting-and-pre-training.md), [answer-first structures](answer-first-structures.md).
