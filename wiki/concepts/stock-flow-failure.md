---
title: Stock-flow failure and the correlation heuristic
type: concept
tags: [misconceptions, stock-and-flow, accumulation, queueing, kanban, learning-science, evidence, comprehension-items]
sources: [raw/experiment-research/booth-sweeney-sterman-2000-bathtub-dynamics.md, raw/experiment-research/cronin-gonzalez-sterman-2009-stock-flow-failure.md, raw/experiment-research/stock-flow-failure-follow-ups-2013-2017.md, raw/experiment-research/stock-flow-training-and-queueing-simulation-abstracts.md, raw/experiment-research/dutt-gonzalez-2012-and-kumar-dutt-2018-climate-microworld.md]
updated: 2026-12-03
---
# Stock-flow failure and the correlation heuristic

**Stock-flow (SF) failure** is the documented inability of many well-educated adults to infer how a stock (water in a
tub, cash in an account, people in a store, items in progress on a board) behaves from its inflow and outflow, even
in tasks with one stock, no feedback, no delay and round numbers. The term comes from Cronin, Gonzalez and Sterman
2009; the first systematic results are Booth Sweeney and Sterman 2000. It is the best-measured misconception behind
any explanation of queues, backlogs, inventories or work in progress, and so the evidence base for the
[Kanban plan](../../experiments/2026-12-first-four/kanban-wip-limits/plan.md) (see
[Kanban and flow misconceptions](kanban-and-flow-misconceptions.md)).

## What is documented

| Finding | Population | Evidence |
|---|---|---|
| Stocks are drawn with the shape of their (net) flow | MIT Sloan students, no prior system dynamics, n = 143-225 per task | Bathtub/cash-flow task 1: 11 % drew the stock jumping with the net flow, about one fifth did not show it rising when inflow exceeded outflow, mean score 77 %; sawtooth task 2: mean 48 %, 28 % related net rate to slope ([Booth Sweeney and Sterman 2000](../../raw/experiment-research/booth-sweeney-sterman-2000-bathtub-dynamics.md)) |
| Rebuilding a stock is not seen to need inflow above outflow | same, manufacturing case, n = 225 | only 44 % drew production overshooting orders; 89 % violated conservation of material (same note) |
| The stock's peak is put where the net inflow peaks | MIT graduate students, n = 173 | department store: 29 % chose the minute of greatest net inflow for "most people in the store", 30 % the minute of greatest net outflow for "fewest"; only 44 % and 31 % correct ([Cronin et al. 2009](../../raw/experiment-research/cronin-gonzalez-sterman-2009-stock-flow-failure.md)) |
| "It cannot be determined" | same, and a second cohort | 17 % and 25 % (baseline), 21 % and 27 % (simplified graph) said the stock's extremes cannot be determined from the flows (same note) |
| The net flow is taken for the stock | George Mason undergraduates, n = 37 | 18 of 37 failed a priming task with constant flows, most writing 5, 5, 5, 5, 5 instead of 5, 10, 15, 20, 25 (same note) |
| People verbalise "biggest gap = biggest pile" | department store, think-aloud | the correlation heuristic was voiced, alongside other wrong strategies ([Korzilius et al. 2013](../../raw/experiment-research/stock-flow-failure-follow-ups-2013-2017.md), abstract) |
| Confidence stays high | George Mason undergraduates | many expressed disbelief when told they were wrong; with repeated right/wrong feedback, correct answers reached about 80 % only by the sixth attempt (Cronin et al. 2009) |

The authors call the pattern the **correlation heuristic**: people assume that the output of a system (the stock)
"looks like" its input (the inflow or net flow). Cronin et al. name two separate problems: failing to recognise that
something is a stock at all (the number of people in a store accumulates arrivals less departures), and not knowing
the rule of accumulation (a stock rises while inflow exceeds outflow, whatever the inflow's own shape).

## What does and does not change it

- **Not explained by** graph reading (Q1/Q2 on flows were 94-97 % correct throughout), data volume, line vs bar vs
  table vs text, cover story (store, bathtub, cars), or motivation on the first attempt (Cronin et al. 2009, five
  experiments). Training in calculus or a technical degree helped little (Booth Sweeney and Sterman 2000).
- **Contradiction, unresolved:** Fischer, Degen and Funke 2015 (abstract only) report that most participants solved
  SF problems when posed verbally and that failure is partly an artefact of graph formats. Gonzalez et al. 2017
  vary the graphical features of the flows; snippets suggest the failure rate did not change when the stock's
  behaviour was held constant (unverified) ([follow-ups note](../../raw/experiment-research/stock-flow-failure-follow-ups-2013-2017.md)).
- **Helps somewhat:** a system dynamics course (Sterman 2010), practice in a simulator before a paper task (Dutt and
  Gonzalez 2012; Kumar and Dutt 2018), a financial analogy (Kary et al. 2017), an analytic warm-up question (Baghaei
  Lakeh and Ghaffarzadegan 2015, marginal), a priming task (Cronin et al. Experiment 5, partial); see
  [teaching flow and accumulation with simulations](teaching-flow-and-accumulation-with-simulations.md).

## Limits of the evidence

All populations are students, most of them graduate business students at elite universities. The tasks are graph
drawing or reading questions about bathtubs, cash, stores, inventory and CO2, never a work board. That practitioners
who run boards make the same errors about work in progress is an **(assumption)**; it is plausible because the
department store is structurally the board between its start and finish lines, and because practitioner authors
report the matching behaviour (managers starting more work when things are slow; see
[Kanban and flow misconceptions](kanban-and-flow-misconceptions.md)).

## Implications for generated explanations and items

- **Name the stock and draw it.** Since recognising the stock is half the failure, an explanation of any queue should
  show the pile itself (cards between two lines) next to the in and out rates, not only rates over time. This is
  the case for [small multiples](small-multiples.md) of the stock at several moments.
- **Confront the heuristic with a case where flow and stock diverge**: the stock keeps rising while the inflow falls,
  or peaks exactly when the flows cross. A [prediction before the reveal](prediction-before-reveal.md) on such a case
  makes the heuristic visible to the reader ([refutation text](refutation-text-and-conceptual-change.md)).
- **Ready-made distractors with known prevalence** for [comprehension items](comprehension-test-design.md):
  "the pile is largest when starts exceed finishes by the most" (about 30 % of graduate students), "cannot be
  determined" (17-27 %), and the net flow given as the stock. No other topic in the first experiment has distractors
  with measured response shares this close to the item.
- **Expect confident wrong answers.** Feedback alone corrected slowly; a page should explain why the stock behaves as
  it does, not only show the right curve.

Related: [misconceptions first](misconceptions-first.md), [causal loop diagram](causal-loop-diagram.md),
[two-tier and multi-tier items](two-tier-and-multi-tier-items.md).
