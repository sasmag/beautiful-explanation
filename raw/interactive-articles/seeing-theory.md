---
title: "Seeing Theory: a visual introduction to probability and statistics (README, index and Basic Probability chapter)"
author: Daniel Kunin, with Jingru Guo, Tyler Devlin, Daniel Xiang (co-creator names from a search result)
year: 2016-2017 (copyright years in README)
url: https://seeing-theory.brown.edu/
type: example
accessed: 2026-12-03
fetched: partial
---
Access note (fact-check 2026-12-03): the live home page is reachable and says "This site is archived for reference". It lists SIX chapters, not five: Basic Probability (Chance Events, Expectation, Variance), Compound Probability (Set Theory, Counting, Conditional Probability), Probability Distributions (Random Variables, Discrete and Continuous, Central Limit Theorem), Frequentist Inference (Point Estimation, Interval Estimation, The Bootstrap), Bayesian Inference (Bayes' Theorem, Likelihood, Prior to Posterior), Regression Analysis (Ordinary Least Square, Correlation, Analysis of Variance). The About text says "created by Daniel Kunin while an undergraduate at Brown University" and credits Jingru Guo, Tyler Dae Devlin and Daniel Xiang; a draft textbook is mentioned. The Brown Daily Herald host is still unreachable, so the origin story stays (unverified). Originally: seeing-theory.brown.edu was unreachable. Read from the public repository
https://raw.githubusercontent.com/danielkunin/Seeing-Theory/master/ : README.md, index.html and
basic-probability/index.html (text only; visuals not run). This repository appears to hold an earlier
version of the site (five units; the README links students.brown.edu/seeing-theory). The current site's
chapter list was not checked. Origin details come from a web-search summary of a 2018 Brown Daily Herald
article (https://www.browndailyherald.com/2018/02/08/brown-risd-grads-craft-online-statistics-resource/),
not fetched, so they are (unverified).

## Summary
An interactive companion to an introductory statistics course, built with D3. Content is organised as a
textbook: units, each with three sections, each section pairing a short text column with one large
visualisation driven by buttons such as "Flip the Coin" and "Roll 100 times".

## Key points
- Stated goal (README): make statistics more accessible through interactive visualisations; positioned as
  an additional resource next to textbook, professor and peers.
- Structure in the version read: five units (Basic Probability, Compound Probability, Distributions,
  Statistical Inference, Linear Regression), three sections each, e.g. Basic Probability = Likelihood,
  Expectation, Estimation.
- Section recipe: two or three sentences defining the concept; a physical random experiment as the
  visualisation (coin, die, dropping points on a square to estimate pi); a "do it once" button and a "do it
  100 times" button; then an instruction to change a parameter (drag the coin's weight; change the die's
  probabilities) and observe.
- Once versus many: single trials make the mechanism visible; batch trials make the law (convergence to
  expected value) visible. The reader watches an observed quantity approach a theoretical one.
- Formulas appear after the experiment framing and next to live numbers (m, n and the estimate of pi update
  as samples drop).
- Each visualisation is embeddable on its own through an iframe URL with unit and section number.
- (unverified) Began as a final project in a web applications class at Brown; a RISD-trained designer
  (Jingru Guo) joined and reshaped the visual design; later expanded with more text and a Bayesian
  inference chapter.

## Short quotes (optional, each < 40 words)
- "Roll the die to see convergence to its expected value."

## Why it matters for this wiki
A course-material exemplar: uniform section template, so quality comes from the template and the choice of
physical metaphor, not from bespoke narrative. The "run once / run 100 times" button pair is a reusable
control for anything stochastic. The per-section iframe shows how to make explanation units reusable in
slides and other pages.
