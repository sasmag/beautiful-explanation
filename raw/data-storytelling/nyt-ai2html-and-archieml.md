---
title: ai2html documentation and the ArchieML home page (two New York Times newsroom tools)
author: The New York Times (ai2html credited to Archie Tse in his Malofiej slides; ArchieML "created at The New York Times")
year: not stated on the pages read
url: http://ai2html.org/ and http://archieml.org/
type: docs
accessed: 2026-12-02
fetched: partial
---
Access note: both sites were unreachable; their sources were read from GitHub
(raw.githubusercontent.com/newsdev/ai2html/gh-pages/index.md and newsdev/archieml.org/gh-pages/index.html).
ai2html: introduction, FAQ, settings overview, "How does ai2html work", "Limitations", "What works well and
what does not" were read; the long settings reference was skimmed. ArchieML: the opening explanation and
the comparison with YAML/JSON were read; the syntax reference was not. Two tools are kept in one note
because both document the same NYT production pipeline.

## Summary
Two small tools that show how the NYT graphics desk actually produces most of its visual stories.
ai2html turns hand-finished Adobe Illustrator artwork into responsive HTML: the art becomes an image, the
labels become real HTML text positioned on top. ArchieML is a forgiving structured-text format so that
reporters and editors can write the words and data of a graphic in a shared Google Doc, which the page then
reads as data.

## Key points
ai2html
- What it does: renders text as absolutely positioned HTML elements; everything else is exported as an
  image placed underneath. Output is an HTML partial to drop into a page.
- Why text is HTML and not part of the image or SVG: text baked into an image scales with it, becoming
  unreadable on small screens or oversized on large ones; HTML text keeps its font size while the art
  scales. Also, editors can change wording in the CMS without touching SVG code.
- Responsiveness by artboards: several artboards of different widths can be drawn for one graphic (the
  docs frame this as reducing the number of versions needed from phone to large desktop); a `dynamic`
  setting scales a version to fill its container.
- Works well for diagrams or maps where labels are placed organically around the artwork; not for long
  wrapped text or things that should be tables.
ArchieML
- Purpose: write and edit structured text on deadline that can be rendered in web pages, specifically in
  interactive graphics.
- Design goals: tag text as data without many special characters; allow notes and draft text in the same
  document that are simply ignored; survive concurrent editing in Google Docs by people who have never
  seen a markup language.
- Differences from YAML/JSON: whitespace is not significant; unstructured text is ignored and there are no
  parse errors; notation (e.g. bullets for lists) is meant to make sense to non-programmers.
- Both The Pudding's starter template and Reuters' Scroller docs use ArchieML in Google Docs as their
  "micro-CMS" (see their notes).

## Short quotes
- ArchieML: "Unstructured text is ignored; there is no such thing as a parsing error"

## Why it matters for this wiki
ai2html documents the technique behind "most visuals are static": a hand-composed picture with a live HTML
annotation layer, redrawn per screen width. That layering (image below, text labels above as real text)
carries over directly to generated SVG/HTML and to slides. ArchieML shows that the newsroom pipeline
already has a text-to-graphic interface: a human-writable document that the page consumes as structured
steps, labels and values. An LLM can write to the same interface.
