---
title: "Parable of the Polygons: a playable post on the shape of society"
author: Vi Hart and Nicky Case
year: 2014
url: https://ncase.me/polygons/
type: example
accessed: 2026-12-02
fetched: partial
---
## Summary
Explorable based on Thomas Schelling's segregation model. All page text was read from the source
repository (github.com/ncase/polygons, index.html); the interactive panels themselves were not run,
so their behaviour is inferred from the surrounding text and from Case's own descriptions
(`case-i-do-and-i-understand.md`, `case-how-i-make-explorable-explanations.md`). Year 2014 is confirmed by secondary sources found in the fact-check pass: Wikipedia (via a search summary) gives December 2014, with development from September 2014, and a MetaFilter post dated December 8, 2014 links to it; the page text itself carries no date. Quote check: the premise, the 1/3 rule, "slightly shapist", Schelling 1971, Clark 1991, "real life is more nuanced" and "Thank you for playing this blog post!" were re-verified on the rendered page.

## Key points
Sequence of the piece, as text + interactive panels:
1. One-line premise: "This is a story of how harmless choices can make a harmful world."
2. Characters and one rule: triangles and squares, "slightly shapist"; each wants to move if fewer
   than 1/3 of its neighbours are like it. A tiny panel lets the reader move one unhappy shape.
3. Manual run: the reader drags unhappy shapes to empty spots until nobody is unhappy - the reader
   executes the algorithm by hand and sees segregation emerge.
4. Automatic run with a segregation-over-time graph: "run this simulation a few times. what happens?"
5. First parameter: a slider for individual bias ("what if the threshold was at 50%?").
6. Twist: start from a segregated world and lower the bias - nothing changes.
7. New rule (shapes also move if all neighbours are alike) -> mixing; then two sliders (bias and
   anti-bias) on a larger board starting segregated.
8. A light interlude mini-game, then "finally, a big ol' sandbox to play around in".
9. "WRAPPING UP" - three numbered takeaways (small individual bias -> large collective bias; the past
   haunts the present; demand diversity near you), then sources (Schelling 1971; W.A.V. Clark 1991 as
   real-world test), credits to Bret Victor's Explorable Explanations and Ian Bogost's procedural
   rhetoric, thanks to named beta-readers, and a list of translations.
Observations:
- Every panel is introduced by a one-line imperative instruction telling the reader exactly what to
  do or what to look for.
- Each panel adds exactly one new element (manual -> automatic+graph -> one slider -> changed initial
  state -> new rule -> two sliders -> everything).
- Prose between panels is one to four short lines, written as a reaction to what the reader just saw
  ("And... our shape society becomes super segregated.").
- The model's limits are stated at the end ("real life is more nuanced") with a pointer to data.

## Short quotes (optional, each < 40 words)
- "drag & drop unhappy polygons until nobody is unhappy"
- "world starts segregated. what happens when you lower the bias?"
- "Thank you for playing this blog post!"

## Why it matters for this wiki
Canonical worked example of: concrete-first, one-new-thing-per-panel, mechanical plot twists,
sandbox at the end, explicit takeaways, stated model limits. Its skeleton is reusable for any
"simple local rule -> surprising global outcome" topic.
