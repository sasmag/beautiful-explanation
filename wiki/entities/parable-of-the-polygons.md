---
title: Parable of the Polygons
type: entity
tags: [project, exemplar, simulation, explorable-explanations, teardown]
sources: [raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/explorable-explanations/case-i-do-and-i-understand.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md]
updated: 2026-12-03
---
# Parable of the Polygons

"A playable post on the shape of society" by [Vi Hart](vi-hart.md) and [Nicky Case](nicky-case.md)
(https://ncase.me/polygons/, source https://github.com/ncase/polygons). Released December 2014 (Wikipedia via a
search summary; a MetaFilter post of December 8, 2014 links to it). It turns Thomas Schelling's
1971 segregation model into a sequence of small interactive boards. Hohman et al. call it a
"critically acclaimed explorable explanation" that "puts play at the center of the story". The page
text was read in full; the interactive panels were not run.

## Teardown: the sequence

| # | Panel | New element introduced | Reader's job |
|---|---|---|---|
| 0 | One-line premise | the question: how can harmless choices make a harmful world? | read |
| 1 | Two characters, one rule | "I wanna move if less than 1/3 of my neighbors are like me" | move one shape |
| 2 | Manual board | the whole population | drag unhappy shapes until none is unhappy |
| 3 | Automatic simulation + line graph | automation; an aggregate measure over time | run it several times |
| 4 | Bias slider | one parameter | vary individual bias; try 50% |
| 5 | Segregated starting world | a different initial condition | lower bias; observe that nothing changes |
| 6 | Second rule (move if *all* neighbours are alike) | one new rule | observe mixing |
| 7 | Two sliders, larger board | bias and anti-bias together | explore |
| 8 | Sandbox | everything | free play |
| 9 | "Wrapping up" | three numbered takeaways, sources, limits of the model | read |

## Techniques to take from it
- **The reader executes the algorithm by hand before the computer does** (panel 2 -> 3). The rule is
  understood in the fingers before it is automated; the automated run is then trusted.
- **One new element per panel.** Automation, a parameter, an initial condition, a rule: never two at
  once. This is "start small, build big" in practice
  ([Explorable narrative structure](../concepts/explorable-narrative-structure.md)).
- **Three "mechanical plot twists"**, each a BUT: tolerant individuals BUT segregated society; remove
  the bias BUT nothing changes; a tiny demand for diversity AND the society mixes
  ([Proving it to yourself](../concepts/proving-it-to-yourself.md)).
- **An instruction line above every panel** says exactly what to do or look for ("run this simulation
  a few times. what happens?"). The reader is never left guessing what the widget is for.
- **Prose reacts to what was just seen**, in one to four short lines per gap.
- **Aggregate view alongside the concrete one**: the board (individuals) plus a graph of segregation
  over time - one rung up the [ladder of abstraction](../concepts/ladder-of-abstraction.md).
- **Sandbox last**, when every control in it has already been met.
- **Explicit takeaways and honest limits** at the end: what the model shows, that "real life is more
  nuanced", and where to find real-world tests.
- **Characters and tone**: abstract agents become "slightly shapist" triangles and squares; the
  framing pre-empts a defensive reading ("They're not attacking you personally").

## Why it works as a template
Any topic of the form *simple local rule -> surprising global outcome -> lever that changes the
outcome* fits the same ten-step skeleton. Topics without an executable rule set do not.

## Teardown (2026-12-03)
Rendered and measured in a real browser; the panels were inspected, not played through
([note](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)). 14 paragraphs and 19 embedded
canvases, no headings. Body text is the generic sans-serif at 22px / 30px in an 800px column (about 72
characters per line). Small rule panels sit inside the column; the six experiments sit on full-bleed dark
bands, each preceded by a bold, centred instruction line ("run this simulation a few times. what happens?").
The bias slider's label is a live sentence with the number in red. The page has no viewport meta, so phones
show the desktop layout scaled to about 0.375x.
