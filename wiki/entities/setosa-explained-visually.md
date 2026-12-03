---
title: Setosa "Explained Visually"
type: entity
tags: [project, interactive-articles, short-form, statistics, linear-algebra, playground]
sources: [raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md]
updated: 2026-12-03
---
# Setosa "Explained Visually"

A series of short interactive explanations of mathematical and statistical ideas at https://setosa.io/ev/
(Markov chains and image kernels were read for this wiki; the index of 2026-12-03 lists ten entries dated 30 Oct 2014 to 17 Feb 2015: conditional probability, Markov chains, exponentiation, sine and cosine, pi, eigenvectors and eigenvalues, image kernels, PCA, ordinary least squares), led by Victor
Powell (Markov Chains: "By Victor Powell with text by Lewis Lehe"); source at https://github.com/vicapow/explained-visually. The project describes itself as "an
experiment in making hard ideas intuitive"
([note](../../raw/interactive-articles/setosa-explained-visually.md)). Authorship of the other pages was not checked.

It is the **short form** of the genre: one concept, a handful of paragraphs, three to five figures, done
in a few minutes of reading.

## The page skeleton

Derived from the templates of two pages (Markov Chains, Image Kernels); other pages not checked.

| Beat | Markov Chains | Image Kernels |
|---|---|---|
| 1. Plain definition with an everyday anchor | a baby's states: playing, eating, sleeping, crying | effects "you might find in Photoshop" |
| 2. Simplest instance, watch only | two-state chain animating, only a speed slider | a face image shown as a grid of numbers |
| 3. Second representation, linked | transition matrix beside the diagram; hover a cell to highlight its arrow; slider per cell | choose a kernel; hover a pixel to see how its value is computed |
| 4. Why you would want this | real weather sequence vs independent coin flips vs a "sticky" chain | (caveat about image edges) |
| 5. Scale-up remark | PageRank is a Markov chain | used for feature extraction in machine learning |
| 6. Playground | editable matrix, three presets, random generator, invalid input turns red | editable 3x3 kernel, presets, upload an image or use live video |

## Techniques to reuse

- **Watch before touch.** The first figure has its controls disabled; the reader sees the behaviour before
  being asked to change it.
- **Two representations side by side, linked by hover** (diagram and matrix; picture and numbers). See
  [linked representations](../concepts/linked-representations.md).
- **"Did you notice?" contrast.** Show real data, then the output of a naive model, and ask the reader to
  spot the difference. The concept is then introduced as the fix.
- **Instruction in the sentence above the figure**: "Hover over a pixel on either image to see how its
  value is computed."
- **Playground with presets** as the last beat, so the open-ended part is never a blank slate.
- **Validation as feedback**: invalid playground input turns red.

Hohman et al. cite Image Kernels as an example of details-on-demand for computation: the hover replaces a
long written sum ([survey note](../../raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md)).

## Caveat: longevity

The README says the code is "quite outdated" and needs an old Node version to build. The pages depend on
Angular (the version, 1.x, is our inference from directive-style templates; assumption) and a build pipeline. Compare Amit Patel's reduce-build-steps rule
([Red Blob Games](red-blob-games.md)) and [cost of interactivity](../concepts/cost-of-interactivity.md).

## Teardown (2026-12-03)
Markov Chains was rendered and measured
([note](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md)). Lato 300 at 18px with
line-height `normal` in a 1000px column (about 104 characters per line), a 96px title, red links, no section
headings, three 1000px SVG figures without captions. The watch-before-touch first figure and the hover link
between matrix cell and arrow are confirmed. One colour per state (d3 blue and orange) runs through diagram,
matrix and the weather letter sequences. The playground iframe is loaded over `http://` and stayed blank in
the test, and the mobile viewport is fixed at 1100px. The page date on the index is 2014-11-07.

## Related

- [Anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)
- [Interaction vocabulary](../concepts/interaction-vocabulary.md)
- [Seeing Theory](seeing-theory.md)
