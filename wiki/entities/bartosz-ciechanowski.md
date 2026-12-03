---
title: Bartosz Ciechanowski
type: entity
tags: [person, interactive-articles, physics, engineering, webgl, unverified]
sources: [raw/aesthetics/ciechanowski-site-css.md, raw/interactive-articles/ciechanowski-articles-secondary.md, raw/interactive-articles/rose-samwho-visualisations.md]
updated: 2026-12-02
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

## Still to check (site is reachable now)

1. Exact section order of the three articles and how each new part is motivated.
2. The ratio of figures to paragraphs and the number of controls per figure.
3. Whether controls are mostly a single slider, and what the slider binds to (time, a parameter, an
   exploded-view amount).
4. How colour is used to tie words in the prose to parts in the figure.
5. How each article opens and ends.

## Related

- [Progressive construction](../concepts/progressive-construction.md)
- [Anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)
- [Interaction vocabulary](../concepts/interaction-vocabulary.md)
- [Strand overview](../syntheses/strand-interactive-articles.md)

## Site design (aesthetics strand, CSS read)
The correct domain is ciechanow.ski (verified: the Mechanical Watch page and its stylesheets loaded). Ground `#F8F8F8`, text `#444`, body IBM Plex Sans at 1.2em / 1.6 line height, headings Inter 600, column 44rem, blue banner `#2052BB`. Inline colour classes (`color_red #E75B55`, `color_blue #4590ce`, `color_violet #ab70b6` ...) and recoloured sliders implement [semantic colour binding](../concepts/semantic-colour-binding.md). Teardown in [design teardowns](../syntheses/explanation-site-design-teardowns.md). Source: [raw note](../../raw/aesthetics/ciechanowski-site-css.md). The earlier sections of this page rely on secondary sources; this one is primary but covers CSS only, not the 3D figures.
