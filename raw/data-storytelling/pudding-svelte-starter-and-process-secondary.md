---
title: The Pudding's production set-up (svelte-starter README, website README) and its "Making Internet Things" series (search summaries)
author: The Pudding (starter by Russell Samora and colleagues; series by Ilia Blinderman)
year: starter README current as of access date; series years not checked
url: https://github.com/the-pudding/svelte-starter
type: docs
accessed: 2026-12-03
fetched: partial
---
Access note: the svelte-starter README was read in full (raw.githubusercontent.com/the-pudding/
svelte-starter/main/README.md) and the README of the-pudding/website was read via a page summary. The
series parts 1-3 (pudding.cool/process/how-to-make-dope-shit-part-1/ to -3/; the page titles read "Making
Internet Things, Part N" while the headings read "How to Make Dope Shit Part N") were fetched on 2026-12-03 and
the three bullets below were checked against the text (introductions and the relevant sections; not read
end to end). The starter README was re-checked against the current main branch the same day.

## Summary
The starter template is the code skeleton each Pudding story begins from. Its feature list and helper
components show which problems the team solves once and reuses. The website README adds the publishing
workflow. The Blinderman series is the team's public introduction to their craft in three parts: data,
design, storytelling.

## Key points
From the READMEs (read directly)
- Self-description: a SvelteKit project scaffold "designed around data-driven, visual stories".
- Copy lives outside the code: ArchieML "for micro-CMS powered by Google Docs and Sheets"; `npm run gdoc`
  pulls the latest text. Every page on the main site has a copy document in a shared drive.
- Static output: server-side rendered, statically hosted builds by default.
- Design tokens shared between CSS and JavaScript (Style Dictionary).
- Helper components and actions shipped with the starter indicate recurring needs: `Scrolly` (scrollytelling),
  a slider with edge-of-screen tap navigation "especially useful for swipe/slide stories", a motion toggle
  for the reader's motion preference, a dark-mode toggle, a sortable semantic table, a `Figure` wrapper,
  `checkOverlap` (hide chart labels that overlap), `keepWithinBox` (keep an element such as a tooltip inside
  its parent), `inView`, a CSV-download helper, and an `.sr-only` class for screen-reader-only content.
- Chart starters are provided for LayerCake.
- Screenshot guidance for the home page: thumbnails should tease the article without legible text.
From the series by Ilia Blinderman (checked 2026-12-03)
- Part 1 (data): the team relies "exclusively on open-source tools"; he argues the largest barrier to entry
  is time and persistence, rather than tool cost.
- Part 2 (design): section "Think about your message": before visualising, think through the most important
  points to communicate; draft static visualisations in a simple tool first (e.g. Keynote).
- Part 3 (storytelling): starts from "Who is your audience?"; a simple way to translate character-driven prose
  narratives into a visual story is to begin with a single data point (the automation-and-truck-drivers
  example).

## Why it matters for this wiki
The helper list is an inventory of what a production-quality visual essay needs beyond charts: step
scrolling, a swipe alternative, label collision handling, reduced-motion support, screen-reader text.
The copy-in-a-doc convention is the same text-to-page interface seen at the NYT and Reuters.
