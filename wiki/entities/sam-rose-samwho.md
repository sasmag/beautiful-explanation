---
title: Sam Rose (samwho.dev)
type: entity
tags: [person, interactive-articles, programming, simulation, llm-generation]
sources: [raw/interactive-articles/rose-samwho-visualisations.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md]
updated: 2026-12-03
---
# Sam Rose (samwho.dev)

Sam Rose writes visual, interactive explanations of computing topics at https://samwho.dev/: bloom filters,
hashing, memory allocation, load balancing, turing machines, reservoir sampling, big O. The code is public
at https://github.com/samwho/visualisations ([note](../../raw/interactive-articles/rose-samwho-visualisations.md)).
His site could not be fetched; the repository README and one interview (Feb 2025) were read directly.

## Verified from the README

- The visualisation code is MIT licensed; the post text is deliberately not in the repository, and he asks
  that posts not be republished verbatim.
- The code "was largely rewritten in October 2026 to use Lit" (web components); an older version of the
  site is kept at old.samwho.dev.
- He invites readers to point a coding agent at the repository to build something "samwho style".

## Reported, not verified

From search summaries of interviews and posts (unverified):

- Figures are full simulations of the system under discussion, not recordings.
- He starts from the simplest, most stripped-down example possible.
- Animated components pause when scrolled out of view.
- He defends small details that few readers notice as the source of memorable moments.
- Every post since 2023 drew contradictory feedback; his rule is to listen to all of it and act on some (checked in a Feb 2025 interview, writethatblog.substack.com).
- Playful framing has a cost: dog characters in one post were called infantilising by some early readers; he says later feedback was mostly positive (checked, same interview).
- He names Bartosz Ciechanowski as an inspiration ([Ciechanowski](bartosz-ciechanowski.md)).

## Why he matters here

- He is a living example of the genre moving from one-off pages to a reusable component library, the
  opposite choice to Amit Patel's "many simple one-offs" ([Red Blob Games](red-blob-games.md)). This is a
  real disagreement between practitioners; see the
  [strand overview](../syntheses/strand-interactive-articles.md).
- He draws the line this wiki cares about: components and visual style are shareable and, in his view,
  reproducible by an agent; the prose and sequencing are the authored part.

## Teardown (2026-12-03)
Two posts were rendered and measured in a real browser in their October 2026 Lit version
([load balancing note](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md),
[hashing note](../../raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md)). Shared system: sans body
(Seravek stack) at 18.67px / 28px in a 748px column (about 77-80 characters per line on desktop, 36-45 on a
phone), serif headings (Iowan Old Style stack), links rgb(0,114,178), a light/dark toggle, no captions. Every
figure is a web component at full column width in a hairline-bordered, rounded frame. Load balancing re-runs
one simulation scene 15 times, each with one change, and the simulations are paused until the reader presses
play; Hashing carries a good/bad pair (`murmur3` green, `stringSum` orange) through every figure and starts
its grids in the end state. Both bind prose to figure with inline term chips that carry the object's colour
and icon (77 chips in load balancing). Hashing adds a character, Haskie, who voices the reader's objections in
full-bleed asides. Both end with stated limits or omissions and a playground. This confirms the earlier
unverified claims that figures are full simulations and that he starts from the stripped-down case
(one server, one request per second).

## Related

- [Interaction vocabulary](../concepts/interaction-vocabulary.md)
- [Cost of interactivity](../concepts/cost-of-interactivity.md)
