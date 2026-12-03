---
title: "Explained Visually (Setosa): project README and source of 'Markov Chains' and 'Image Kernels'"
author: Victor Powell (repository owner vicapow) and collaborators; Markov Chains is "By Victor Powell with text by Lewis Lehe" (page byline, checked)
year: 2014-2015 (index page lists EV 1 on 2014/10/30 to EV 10 on 2015/02/17; checked 2026-12-03)
url: https://setosa.io/ev/
type: example
accessed: 2026-12-02
fetched: partial
---
Access note (fact-check 2026-12-03: setosa.io is reachable now; the index and the Markov Chains page were read in rendered form, confirming the baby example, the "stickyness" passage, the PageRank remark and the "Did you notice" sentence; the playground behaviour was not run): originally setosa.io was unreachable. Read in full: the project README and the page templates for two
explanations, from https://raw.githubusercontent.com/vicapow/explained-visually/master/README.md,
.../client/explanations/markov-chains/index.jade and .../client/explanations/image-kernels/index.jade.
The running visuals were not seen; behaviour is inferred from template markup. Other explanations in the
series were not read. Author names of the individual pages are not in the files read.

## Summary
"Explained Visually is an experiment in making hard ideas intuitive" (README). Each page is short: a few
paragraphs of plain prose interleaved with live figures, ending in a playground. The two pages read share
the same skeleton.

## Key points
- **Markov Chains** skeleton: (1) definition through an everyday example (a baby's states: playing,
  eating, sleeping, crying); (2) a running animation of a two-state chain with only a speed slider;
  (3) the same chain shown next to its transition matrix, with a slider in each matrix cell and
  hover on a cell highlighting the corresponding arrow in the diagram; (4) a motivating use: simulate
  weather. Shows a "real" rainy/sunny sequence, then a sequence from independent 50% draws, and asks
  whether the reader noticed that it does not look alike (missing "stickyness"), then a Markov chain with
  0.9 stay probability that reproduces it; (5) scale-up remark (PageRank); (6) a playground with an
  editable matrix, three presets and a random generator, with invalid input turning red.
- Design details visible in the template: figure 2 has controls disabled (controller named
  "NoControlsCtrl") so the first figure is watch-only; controls are added in the next figure.
- **Image Kernels** skeleton: (1) one-paragraph definition and where it is used; (2) an image shown as
  a matrix of numbers next to the picture; (3) pick a kernel from a dropdown; (4) hover a pixel on either
  image to see exactly how its value is computed from the 3x3 neighbourhood; (5) one caveat (image
  edges); (6) playground: edit the nine kernel values, choose presets, upload an image or use live video.
- Both pages state the instruction to the reader inside the prose directly above the figure ("Hover over
  a pixel on either image to see how its value is computed").
- Built with Angular directives and D3; the README calls the code "quite outdated" and says it needs
  Node v9 to build. The README lists a backlog of topic ideas (logarithms, Taylor series, Bayes' theorem,
  map projections ...).
- Hohman et al. cite "Image Kernels" as an example of details-on-demand for mathematical computation
  (see hohman-2020-communicating-with-interactive-articles.md).

## Short quotes (optional, each < 40 words)
- "Did you notice how the above sequence doesn't look quite like the original?"
- "So, in the matrix, the cells do the same job that the arrows do in the diagram."

## Why it matters for this wiki
The smallest complete template in the strand: about six beats and roughly 450 to 600 words of prose (crude count from the two templates), one concept per
page. It shows three cheap high-value moves: a watch-only figure before a controllable one, two
representations linked by hover, and a contrast of "naive model output vs real data" to motivate the
concept. The build-rot note supports dependency-free output.
