---
title: Bartosz Ciechanowski
type: entity
tags: [person, interactive-articles, physics, engineering, webgl, unverified]
sources: [raw/aesthetics/ciechanowski-site-css.md, raw/interactive-articles/ciechanowski-articles-secondary.md, raw/interactive-articles/rose-samwho-visualisations.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/ciechanowski-gps.md]
updated: 2026-12-03
---
# Bartosz Ciechanowski

Author of long interactive articles at https://ciechanow.ski/ on how physical things work, among them
Mechanical Watch (https://ciechanow.ski/mechanical-watch/), Internal Combustion Engine
(https://ciechanow.ski/internal-combustion-engine/) and GPS (https://ciechanow.ski/gps/; URL and date checked 2026-12-03).

**Status of this page: partly checked.** During the first research pass his site could not be reached and
everything rested on third-party descriptions. On 2026-12-03 the three articles and the archive page were
fetched and skimmed (HTML and text; figures not operated). Items marked (checked) below were confirmed against
the pages; the rest stays (unverified). No interview about his process was found. Dates: Internal Combustion
Engine 29 Apr 2021, GPS 18 Jan 2022, Mechanical Watch 4 May 2022 (checked). The archive lists 22 articles
from 2014 to 17 Dec 2024 (checked).
([note](../../raw/interactive-articles/ciechanowski-articles-secondary.md))

## What the articles are reported to do

- **Build the thing from nothing.** Mechanical Watch's sections are, in order: Power, Gears, Escapement,
  Balance, Mainplate, Click, Motion Works, Date, Keyless Works, Automatic Winding (checked). Jewels (synthetic
  ruby) appear inside the escapement and balance sections rather than as a section of their own.
- **Minimal machine first, then repair its shortcomings.** Internal Combustion Engine says it will "build it
  up from first principles", starts with a crank, then a cannon as the force source, observes that the
  cannon ball is gone after a partial turn of the shaft, and replaces it with a piston, rod and crankshaft in
  a cylinder (checked). The part about moving on to a realistic multi-cylinder car engine was not re-read (unverified). An earlier article on
  cameras is described as going from a photon bucket to a pinhole to a lens (unverified). This is the
  pattern this wiki calls [progressive construction](../concepts/progressive-construction.md).
- **A figure for nearly every paragraph.** One reviewer counts more than 100 interactive images in
  Mechanical Watch (unverified; a count of demo containers in the page HTML gives about 92 for the Watch,
  69 for the Engine and 62 for GPS, a rough proxy).
- **Manipulable, physically simulated figures.** The Watch article tells the reader to drag the device to change
  the view, and the page carries many coloured sliders (checked); how many figures have exactly one control
  was not counted. Animations run by default and can be paused globally (checked, Engine article).

## How they are reported to be made

- Page-specific scripts (e.g. /js/watch.js, /js/base.js) are served readable and unminified (checked); that
  there are no libraries and that the code is WebGL was not audited (unverified).
- Cadence from the archive: 5 articles in 2019, 3 each in 2020, 2021 and 2022, then 1 and 2; the earlier "months
  per article" versus "one a year" disagreement is replaced by this count; time per article is unknown
  (checked for the list, unverified for effort). Compare the cost discussion in [cost of interactivity](../concepts/cost-of-interactivity.md).
- No ads, no framework, single page per topic (assumption from general reputation; not checked).

## Influence

Sam Rose reportedly cites him as an inspiration for samwho.dev (unverified; not found in the interview read on 2026-12-03; see
[Sam Rose](sam-rose-samwho.md)).

## Still to check (site is reachable now; answered by the 2026-12-03 teardown below)

1. Exact section order of the three articles and how each new part is motivated.
2. The ratio of figures to paragraphs and the number of controls per figure.
3. Whether controls are mostly a single slider, and what the slider binds to (time, a parameter, an
   exploded-view amount).
4. How colour is used to tie words in the prose to parts in the figure.
5. How each article opens and ends.

## Teardown (2026-12-03)

The three articles were rendered in a real browser (Chromium, 1280x900 and 390x844), measured with computed
styles and partly operated. Notes: [Mechanical Watch](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md),
[Internal Combustion Engine](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md),
[GPS](../../raw/exemplar-teardowns/ciechanowski-gps.md). This answers items 1-5 of "Still to check" above.

- **Counts (checked):** figures / prose paragraphs / sliders: Watch 93 / 155 / 82, Engine 69 / 117 / 42,
  GPS 62 / 170 / 53. One `<canvas>` per figure; no HTML captions in any of the three; no content images.
- **Controls:** one slider per figure dominates in the Watch (77 of 93 figures); the Engine has more
  autoplay and watch-only figures (29 with no slider); GPS has the most multi-slider figures (15 with 2-3)
  and 30 ochre in-prose action links (`rgb(202,152,57)`) that set a figure to the state the sentence names.
  Sliders bind to time, crank angle, assembly amount, a part's turn, or a hidden variable (GPS clock bias).
- **Colour:** prose words, 3D parts and (Watch, GPS) slider knobs share a colour; unrelated parts are pale
  grey. Up to five hues appear at once, so this is multi-accent on grey rather than one reserved accent.
- **Typography (checked):** IBM Plex Sans 19.2px / 1.6 `#444` on `#F8F8F8`, 704px column (about 72
  characters per line), Inter 600 38.4px headings; figures 450px wide by default (about 64% of the column),
  700-704px for plots and side-by-side views; 36.8px / 32px around figures. On mobile the text size is kept
  (about 36 characters per line) and figures scale to the 352px column.
- **Structure:** each article opens with one or two sentences of context and the finished object (or
  live constellation) as a draggable figure, then promises to build it from something much simpler; each
  step is motivated by the previous step's visible failure; the Engine and GPS build a toy version first;
  all three end with further watching/reading and a short reflective close. Figures are announced by a
  sentence ending in a colon and followed by "Notice that..." (Watch 25, GPS 21, Engine 9 times).
- **Absent (checked):** prediction prompts, questions to the reader, recall quizzes, a closing sandbox.

## Related

- [Progressive construction](../concepts/progressive-construction.md)
- [Anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)
- [Interaction vocabulary](../concepts/interaction-vocabulary.md)
- [Strand overview](../syntheses/strand-interactive-articles.md)

## Site design (aesthetics strand, CSS read)
The correct domain is ciechanow.ski (verified: the Mechanical Watch page and its stylesheets loaded). Ground `#F8F8F8`, text `#444`, body IBM Plex Sans at 1.2em / 1.6 line height, headings Inter 600, column 44rem, blue banner `#2052BB`. Inline colour classes (`color_red #E75B55`, `color_blue #4590ce`, `color_violet #ab70b6` ...) and recoloured sliders implement [semantic colour binding](../concepts/semantic-colour-binding.md). Teardown in [design teardowns](../syntheses/explanation-site-design-teardowns.md). Source: [raw note](../../raw/aesthetics/ciechanowski-site-css.md). The earlier sections of this page rely on secondary sources; this one is primary but covers CSS only, not the 3D figures.
