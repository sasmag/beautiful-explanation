---
title: Why Momentum Really Works
author: Gabriel Goh
year: 2017
url: https://distill.pub/2017/momentum/
type: example
accessed: 2026-12-02
fetched: partial
---
Access note: read from the public source
(https://raw.githubusercontent.com/distillpub/post--momentum/master/public/index.html), markup stripped.
Read in full: introduction, "First Steps: Gradient Descent", closing section, acknowledgements. Other
sections: headings only. The interactive figures themselves were not run.

Fact-check note: Fact-check 2026-12-03: the rendered article (published 4 Apr 2017) confirms the hero caption "What is going on?", the quoted sentence, "short-term memory" phrase, reviewers Matt Hoffman and Anonymous Reviewer B and the two non-trivial errors, and Shan Carter's redesign credit. Section headings in the rendered page differ slightly from the list below (not every heading was extracted).

## Summary
The Distill article most often cited as the model of the form (the hiatus post names it first). It explains
momentum in optimisation by replacing the usual "heavy ball rolling downhill" story with an exact analysis
on the simplest non-trivial model, the convex quadratic, with interactive figures controlled by sliders
for step-size and momentum.

## Key points
- Opens with an interactive "hero" figure before any body text: sliders for step-size alpha and momentum
  beta, and a caption that ends in a question ("What is going on?").
- Second move: state the popular story, grant that it is not wrong, then show what it fails to explain.
  The article is motivated by the gap in the reader's existing mental model.
- Third move: choose a model "rich enough" to reproduce the real behaviour "yet simple enough to be
  understood in closed form", and stay with it.
- Section order: First Steps: Gradient Descent; Decomposing the Error; Choosing A Step-size; Example:
  Polynomial Regression; The Dynamics of Momentum; The Critical Damping Coefficient; Optimal parameters;
  Example: The Colorization Problem; Adventures in Algorithmic Space; The Resisting Oracle; Momentum with
  Stochastic Gradients; Onwards and Downwards. Theory sections alternate with worked "Example:" sections.
- Simplest case first: gradient descent is analysed before momentum is added to it.
- The page source contains 48 occurrences of "figure" (counted by text search; not a count of distinct
  figures).
- Production: acknowledgements say Shan Carter provided complete redesigns of many of the author's
  original widgets, visual coherence across figures and performance optimisation; Chris Olah gave
  editorial feedback from content structure down to equation alignment; a reviewer found two non-trivial
  errors; readers fixed more through GitHub issues and pull requests.
- Ends with a "where to go next" section pointing to other interpretations, then public reviews.

## Short quotes (optional, each < 40 words)
- "This standard story isn't wrong, but it fails to explain many important behaviors of momentum."
- "This model is rich enough to reproduce momentum's local dynamics in real problems, and yet simple enough
  to be understood in closed form."

## Why it matters for this wiki
A compact exemplar of three reusable moves: hero interactive plus question as opening; "the cartoon you
know is incomplete" as motivation; one well-chosen toy model carried through the whole piece. The
acknowledgements document that the visual quality came from a designer redesigning the author's widgets,
which is evidence for separating content design from visual design in a generation pipeline.
