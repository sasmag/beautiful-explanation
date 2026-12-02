---
title: "2016 Chart Diary" (blog post), with the READMEs of graph-scroll.js and swoopy-drag
author: Adam Pearce (Bloomberg Graphics, then The New York Times graphics desk)
year: 2017 (post dated 2017-01-10; READMEs undated)
url: https://roadtolarissa.com/2016-chart-diary
type: article
accessed: 2026-12-02
fetched: partial
---
Access note: roadtolarissa.com was not reachable; the post source was read from
raw.githubusercontent.com/1wheel/roadtolarissa/master/source/_posts/2017-01-10-2016-chart-diary.md.
About the first half was read closely (entries up to the NBA finals chart), the rest was keyword-skimmed.
The linked graphics and screenshots were not viewed. Also read in full: README of 1wheel/graph-scroll and
README of 1wheel/swoopy-drag. The opening of his "Hurricane How-To" post (2017-09-02) was read as
background on deadline production and is not summarised here.

## Summary
A graphics reporter's year-end notes on each chart he published in 2016 at Bloomberg and the NYT: what the
first version was, what was wrong with it, what changed and why. It is a rare first-hand record of the small
design decisions behind newsroom graphics. Two of his open-source tools document the same practice in code:
graph-scroll.js (scroll-triggered chart states) and swoopy-drag (hand-placed curved annotation arrows).

## Key points
From the diary
- "Cashing in on Crossovers" (Bloomberg): two charts originally transitioned into each other on scroll;
  the interaction "felt a little superfluous", so they became static charts, which also let a colleague
  clean them up in Illustrator.
- "Who Marries Whom?" (Bloomberg): 500+ job titles only fitted in tooltips, so reading the chart meant
  mousing over hundreds of points. He shrank the type until every title fitted on screen and put the data
  (the links) behind the mouse instead: inverting the usual data/tooltip relationship so that the labels
  are all visible and scannable at once.
- LeBron James finals-streak chart (NYT): the first version was a bubble chart where non-fans had to mouse
  over bubbles to read names. Archie Tse suggested changing the y scale to stack players so that there was
  room to label every player directly; a long tail was condensed into a "7+" category.
- "How Far Is Europe Swinging to the Right?" (NYT): per-country charts were squeezed and shrunk until all
  of them fitted on a single screen, including on a phone; a more precise time encoding was dropped as too
  busy.
- Recession piece (Bloomberg): a print spread was simplified for the web; a clever layout was abandoned as
  too tricky across browser sizes.
- Deadline shapes form: several entries end with a simpler chart than first tried because the data arrived
  late or the event was imminent.
- Many charts are made or finished as static graphics in Illustrator, D3 being used to generate the
  starting point.
From the tool READMEs
- graph-scroll.js: takes a selection of explanatory text sections and dispatches an `active` event as each
  scrolls into view; the active section gets a CSS class so inactive text can be dimmed (the README's
  example sets inactive sections to opacity .3); the graph is fixed while its container is in view and
  released at the end.
- swoopy-drag: a helper for placing annotation text and curved arrows by dragging them in the browser, then
  saving the positions. Its README opens with an epigraph attributed to Amanda Cox.

## Short quotes
- Diary: "That interaction felt a little superfluous so we decided to make them static charts"
- swoopy-drag README epigraph, attributed there to Amanda Cox: "The annotation layer is the most important
  thing we do"

## Why it matters for this wiki
Shows the "fewer interactives" rules applied case by case by someone who builds scrollers for a living:
remove a scroll transition that explains nothing; redesign until labels fit rather than hiding them in
tooltips; shrink until the comparison fits one screen. The Cox epigraph is the only locatable written
source for that often-repeated line in this strand; its original context (talk, date) is (unverified).
