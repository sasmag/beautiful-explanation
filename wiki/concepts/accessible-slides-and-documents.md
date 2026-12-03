---
title: Accessible slides and documents (titles, reading order, assertion-evidence headlines)
type: concept
tags: [accessibility, slides, reading-order, headlines, pdf]
sources: [raw/accessible-and-inclusive-explanations/microsoft-accessible-powerpoint.md, raw/accessible-and-inclusive-explanations/netzwerk-leichte-sprache-regelwerk.md, raw/accessible-and-inclusive-explanations/w3c-wai-complex-images-tutorial.md]
updated: 2026-12-02
---
# Accessible slides and documents

Evidence base is thin: one vendor guide read (Microsoft PowerPoint), no Apple guidance, no accessible-PDF specification, and no
reveal.js accessibility documentation found (the reveal.js landing page does not mention accessibility). Everything below
about HTML slide frameworks is therefore an assumption to verify.

## Rules from Microsoft's guidance
1. A unique, descriptive **title on every slide** (screen-reader users navigate by title; hidden titles allowed).
2. **Reading order** = object creation order; set it explicitly; use built-in layouts.
3. Alt text one or two sentences, no duplication of nearby text, mark decoration decorative, repeat any text embedded in an image.
4. Real lists; avoid tables or keep them simple with a header row; no colour-only meaning; sans serif 18 pt+; left-aligned.
5. Run the built-in Accessibility Checker (it misses some contrast cases, per the page).

## Interaction with assertion-evidence slides
An [assertion-evidence](assertion-evidence-slide.md) slide has a full-sentence headline and one visual. For navigation the
headline works *better* than a topic label because a screen-reader slide list becomes a readable outline of the argument
(assumption: inferred from the title rule; no study read). Conditions: the sentence is unique per slide, the headline is the
real title placeholder (not a text box), the figure comes after it in reading order, and the visual gets the
[short + long description](describing-explanatory-figures.md), with the long form in speaker notes or an appendix slide
because slides have little room. Because the headline states the claim (Level 4) and the description stays factual, the
conflict flagged in the four-level study does not arise.

## Documents and HTML
Use a single heading hierarchy, real `<figure>`/`<figcaption>`, real tables with headers, visible long descriptions
([W3C approach 3](../../raw/accessible-and-inclusive-explanations/w3c-wai-complex-images-tutorial.md)), language attribute set
per passage (assumption; standard practice, not read in this strand). For easy-read output use the Leichte Sprache layout
rules ([plain language](plain-language-and-easy-read.md)).

## Generating it from text
Slide plan: `{title (unique sentence), visual, alt_short, description_long, notes}`. Validate: all titles unique, no empty
placeholders, reading order = title, visual, notes, contrast. Exports: an HTML deck should keep slide titles as headings
and keep non-current slides out of the accessibility tree (assumption; test with a screen reader).

## Fits
Slides, static documents. See [slide-markdown tools](../entities/slide-markdown-tools.md), [slidedocs](slidedocs-and-deck-audience-types.md).
