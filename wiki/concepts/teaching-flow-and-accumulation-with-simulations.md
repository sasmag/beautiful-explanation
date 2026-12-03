---
title: Teaching flow, queues and accumulation with simulations and games
type: concept
tags: [learning-science, simulation, games, stock-and-flow, queueing, kanban, evidence]
sources: [raw/experiment-research/heikkila-2016-kanban-board-game.md, raw/experiment-research/dutt-gonzalez-2012-and-kumar-dutt-2018-climate-microworld.md, raw/experiment-research/stock-flow-training-and-queueing-simulation-abstracts.md, raw/experiment-research/poe-simulations-and-inquiry-guidance-search.md]
updated: 2026-12-03
---
# Teaching flow, queues and accumulation with simulations and games

Flow topics (Kanban, Little's law, queues, any stock with an inflow and an outflow) are a classic case for an
interactive model: the behaviour unfolds over time and people's intuitions about it are wrong in documented ways.
This page collects what research block RB2 of the
[first experiment](../../experiments/2026-12-first-four/README.md) found on whether simulations
and games teach these topics better than text. Short answer: they help compared with no practice; nothing found
compares them with an equally good static explanation.

## What was found

| Study | What was compared | Result | Limits |
|---|---|---|---|
| Dutt and Gonzalez 2012 ([note](../../raw/experiment-research/dutt-gonzalez-2012-and-kumar-dutt-2018-climate-microworld.md)) | CO2 stock-flow task with vs without prior practice in a climate simulator | fewer misconceptions (correlation heuristic, mass balance) after the simulator | control had no instruction at all |
| Kumar and Dutt 2018 (same note) | three experiments, N = 100, 90, 60 | the simulator reduced misconceptions in the later paper task | same kind of control |
| Sterman 2010 ([note](../../raw/experiment-research/stock-flow-training-and-queueing-simulation-abstracts.md)) | MIT graduate students before and after a system dynamics course | large gains on stock-flow tasks; a minority still reasoned by correlation | a whole course; no control course |
| Baghaei Lakeh and Ghaffarzadegan 2015 (same note) | an analytical question just before a stock-flow task, N = 400 | marginal increase in correct answers | prompt, not teaching |
| Kary et al. 2017 (same note) | climate vs financial framing, and finance as an analogy | fewer correlation-heuristic answers with the financial framing or analogy | reanalysis |
| Dobson and Shumsky 2006 (same note) | web simulations of a queue and of Little's law, MBA teaching | 74 students' exercise answers summarised | no control |
| Heikkilä et al. 2016 ([note](../../raw/experiment-research/heikkila-2016-kanban-board-game.md)) | a collaborative Kanban board game in a university course | students felt they learned a lot and liked the game; measured learning only partly met the goals | no control described |

Around these, the general simulation evidence: guidance in inquiry learning d = 0.50 on learning outcomes
(Lazonder and Harmsen 2016) and simulation-based learning of complex skills g = 0.85 (Chernikova et al. 2020)
([note](../../raw/experiment-research/poe-simulations-and-inquiry-guidance-search.md); search-snippet level, so both figures are unverified). Both compare against
unguided or non-simulation teaching, not against a matched explanation.

## What it suggests

- **Practice with the stock moving helps against the correlation heuristic** more than doing nothing. Whether
  watching a WIP slider on a page counts as such practice is open: the studies had people make decisions in a
  simulator, which is closer to a game than to a slider with a fixed goal (assumption).
- **Liking will run ahead of learning** in this topic. The Kanban game study saw exactly that, which matches the
  general gap on [perceived versus actual learning](perceived-versus-actual-learning.md).
- **Cheap verbal levers exist.** A framing analogy (finance for climate) and an analytic warm-up question reduced
  errors a little; a prediction prompt is the same kind of lever
  ([prediction before reveal](prediction-before-reveal.md)).
- **Gap.** No study was found that compares a queueing or flow simulation with a text or static figure set teaching
  the same content to adult novices. A page-level A/B (WIP slider vs the same page with small multiples) would be the
  first such test; with the expected small effect it needs a few hundred readers (see
  [learning gain and study design](learning-gain-and-study-design.md)).

## Implications for the generator

For flow topics, keep one manipulable model only if it comes with a goal or a question
([learner control and interactivity evidence](learner-control-and-interactivity-evidence.md)), and make the static
fallback carry the point with two or three states side by side ([small multiples](small-multiples.md)). The
better-supported interaction on such a page is the prediction before the reveal, not the slider.

Related: [stock-flow failure](stock-flow-failure.md) (what the errors are),
[Kanban and flow misconceptions](kanban-and-flow-misconceptions.md),
[misconceptions first](misconceptions-first.md), [causal loop diagram](causal-loop-diagram.md),
[explaining without a simulatable model](explaining-without-a-simulatable-model.md).
