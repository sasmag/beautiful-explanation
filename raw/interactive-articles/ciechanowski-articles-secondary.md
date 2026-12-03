---
title: Bartosz Ciechanowski's interactive articles (Mechanical Watch, Internal Combustion Engine, GPS), secondary descriptions
author: Bartosz Ciechanowski (subject); various commentators
year: 2021-2022 (ICE 29 Apr 2021, GPS 18 Jan 2022, Mechanical Watch 4 May 2022; verified from the pages)
url: https://ciechanow.ski/mechanical-watch/
type: example
accessed: 2026-12-03
fetched: partial
---
Access note: the original research pass could not reach ciechanow.ski or any commentary page; the paragraph below and the sections after the "Primary-source check" block date from that pass and are superseded where the check block says so. Originally: nothing
below was read in the primary source. All points come from web-search summaries of third-party pages and of
snippets from the articles; all are (unverified). No interview with Ciechanowski about his process was
found. No verbatim quotes are recorded.

Pages named in search results, not fetched:
- https://ciechanow.ski/mechanical-watch/ , https://ciechanow.ski/internal-combustion-engine/
- https://news.ycombinator.com/item?id=31261533 (Mechanical Watch discussion)
- https://kottke.org/21/05/how-internal-combustion-engines-work
- https://www.rescapement.com/blog/this-is-the-coolest-explainer-on-how-a-mechanical-watch-works-ive-ever-seen
- https://mkalvas.com/notes/202412181227 , https://ryanorban.com/notes/mechanical-watch-ciechanowski/

## Primary-source check (2026-12-03, fact-check pass)
The three articles and the archive page were fetched and their HTML and text skimmed (not every figure was
operated; the figures were not run in a browser). Findings that supersede the snippet-based notes below:
- Dates on the pages: Internal Combustion Engine 29 Apr 2021; GPS 18 Jan 2022; Mechanical Watch 4 May 2022. The GPS URL https://ciechanow.ski/gps/ is valid.
- The archive page lists 22 articles (5 in 2014, then 2019: 5, 2020: 3, 2021: 3, 2022: 3, 2023: 1, 2024: 2, latest Moon, 17 Dec 2024). Cadence is therefore 1-5 a year, not "months per article" or "one a year" as sources said; the first 2014 batch was shorter pieces.
- Mechanical Watch section headings: Power, Gears, Escapement, Balance, Mainplate, Click, Motion Works, Date, Keyless Works, Automatic Winding, The Size of it All, Further Watching and Reading, Final Words. Jewels are explained inside the escapement/balance sections, not as a section; the text names jewels made from synthetic ruby.
- Figure count: the Watch HTML holds about 92 "drawer_container" demo blocks (84 + 6 + 2 by ratio class), the GPS page 62 and the Engine page 69 (counts of that class string; a proxy, not a verified figure count). The "more than 100 interactive images" claim from a review is not confirmed.
- Controls: coloured sliders exist (e.g. about 31 "slider_assembly" elements and sliders coloured red/blue/green/violet in the Watch page); drag-to-rotate is stated in the article text ("You can drag the device around to change your view").
- Internal Combustion Engine: the text says "we will build it up from first principles" and starts "with a significantly simpler way of generating a rotational motion": a crank; then a cannon as the force source, noting it only turns the shaft partially; then the cannon ball is replaced by a piston and rod on a crankshaft inside a cylinder. Headings: Crank, Engine Block, Crankshaft, Pistons, Closing the Lid, Combustion, Further Watching, Final Words. The "toy that works once" description is thus confirmed in substance (the toy is a cannon, not a bespoke machine).
- Implementation: /js/base.js and /js/watch.js load from the site and are readable (http 200, unminified); whether any library is used was not audited, so "no dependencies" stays unverified.
- Animation is on by default with a global pause control (stated in the Engine article).
- Still unverified: the Cameras and Lenses "photon bucket" description, the Sam Rose inspiration link, third-party commentary.

## Summary
Long single-page articles that explain a physical device or phenomenon by building it up from first
principles, with a dedicated interactive 3D or 2D demonstration after almost every paragraph.

## Key points (all unverified)
- Mechanical Watch covers, in order of build-up: mainspring and barrel, going train, escapement, balance
  and hairspring, jewels, motion works, keyless works, date mechanism, automatic winding. One review says
  it builds a watch from the ground up with more than 100 interactive images.
- Internal Combustion Engine starts from a deliberately minimal machine that does useful work only once,
  notes what is unsatisfying about it, adds what is missing to repeat the cycle, and only then moves to a
  realistic car engine (multiple cylinders, cooling). Each addition is motivated by a shortcoming of the
  previous version.
- A commenter describes an earlier article (cameras and lenses) as building the mental model from a
  simple photon bucket to a pinhole to a lens system.
- Interaction: readers drag to rotate mechanisms and adjust parameters, with the physics responding in
  real time, per a third-party summary. Sliders under figures are widely reported but were not confirmed
  by the search results.
- Implementation: commenters say everything is hand-coded in WebGL/JavaScript with no dependencies and
  that the scripts are readable and public (e.g. /js/watch.js).
- Cadence: sources disagree; one says each post takes months, another that he publishes about once a
  year. One profile counts twenty-two articles since 2014.
- Sam Rose (samwho.dev) names Ciechanowski as an inspiration (see rose-samwho-visualisations.md).

## Why it matters for this wiki
By reputation the quality ceiling of the genre, and the clearest case of "need-driven construction": never
show a part before the reader has felt the problem it solves. Because nothing here is verified, the wiki
page built on this note must stay tentative until the three articles are read directly.
