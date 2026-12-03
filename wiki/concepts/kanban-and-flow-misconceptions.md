---
title: Kanban, WIP-limit and Little's-law misconceptions (what is documented, for whom)
type: concept
tags: [misconceptions, kanban, wip-limits, littles-law, queueing, stock-and-flow, evidence, comprehension-items, experiment]
sources: [raw/experiment-research/booth-sweeney-sterman-2000-bathtub-dynamics.md, raw/experiment-research/cronin-gonzalez-sterman-2009-stock-flow-failure.md, raw/experiment-research/stock-flow-failure-follow-ups-2013-2017.md, raw/experiment-research/vacanti-2018-littles-law-for-professional-scrum-with-kanban.md, raw/experiment-research/little-graves-2008-littles-law-chapter.md, raw/experiment-research/sjoberg-2012-kanban-vs-scrum-and-2018-wip-study.md, raw/experiment-research/ahmad-2014-kanban-usage-survey-finnish-companies.md, raw/experiment-research/dora-wip-limits-capability-page.md, raw/experiment-research/heikkila-2016-kanban-board-game.md, raw/experiment-research/gallego-ieor4000-throughput-wip-cycle-time-notes.md, raw/experiment-research/kanban-guide-2025.md, raw/experiment-research/pound-bell-spearman-2014-factory-physics-for-managers-excerpt.md, raw/experiment-research/wikipedia-en-bottleneck-production.md, raw/experiment-research/wikipedia-en-littles-law-outside-input.md]
updated: 2026-12-03
---
# Kanban, WIP-limit and Little's-law misconceptions

What research block RB1 of the [first experiment](../../experiments/2026-12-first-four/README.md) found about the
wrong models the [Kanban plan](../../experiments/2026-12-first-four/kanban-wip-limits/plan.md) predicts for its
reader (a team lead with a push habit). Short answer: the **underlying accumulation error is well measured in
students** ([stock-flow failure](stock-flow-failure.md)); the **Kanban-specific beliefs are documented only as
practitioner claims** (consultants' and guidance writers' reports of what people do) and as **adoption difficulties**
in one small survey; **no study measures what share of practitioners holds any of them**. One of them (M2, "a limit
makes us deliver less") has partial support in field data and is not simply wrong.

## Four kinds of evidence, not to be mixed

1. **Measured beliefs (lab).** Response shares on stock-flow tasks in student samples (Booth Sweeney and Sterman
   2000; Cronin, Gonzalez and Sterman 2009). Structurally the same as items on a board, but never posed about work.
2. **Practitioner claims.** Experienced authors state that "most people assume" or that managers do X (Vacanti 2018;
   the DORA capability page). These document that the belief circulates and is worth addressing, not how common it is.
3. **Adoption difficulties.** Ahmad et al. 2014: 21 managers in 10 Finnish companies rate "hard to manage WIP limit"
   as the second-largest challenge (mean 3.9 of 5); interviews report limits set without planning and not used.
4. **Field outcome data.** Sjøberg et al. 2012 (one company, before-after) and Sjøberg 2018 (one company, five teams,
   abstract only). These test claims about WIP, not beliefs.

## Status of the plan's misconceptions

| Plan ID | Wrong model | Status | Evidence | Note |
|---|---|---|---|---|
| M1 | Starting more finishes more | **documented relative (lab) + practitioner claim** | stock-flow failure: stocks drawn like their flows; 44 % of MIT students drew production overshooting orders when inventory had to be rebuilt; 29-30 % place a stock's peak at the net-flow peak. Vacanti 2018: managers facing long cycle times start more work; DORA: "rookie managers" multitask people to raise throughput | the belief "output follows starts" (ignoring the bottleneck) is reported, not measured; the accumulation half (the difference piles up) is measured in students |
| M2 | A WIP limit makes people idle, so the team delivers less | **documented as a practitioner concern; partly true in field data** | DORA: limits "can result in teams sitting idle", relaxing them when people are idle is a pitfall; Ahmad et al. 2014: limits hard to manage. Sjøberg 2018 (abstract): lower WIP went with shorter lead times **and** lower productivity in one company | the plan already calls M2 "partly true"; an item must not key "less output" as wrong in general, only in the case where the bottleneck keeps working |
| M3 | Waiting items are not work in progress | **plausible only** | no source states this belief. Related: Cronin et al. find that many fail to recognise a stock (people in a store); DORA lists "not counting invisible work" (work outside the team's part of the value stream) as a pitfall | keep as a prediction; check in the pilot's open answers |
| M4 | Little's law proves that halving WIP halves the time of every item | **documented as practitioner-reported misuse** | Vacanti 2018: the law is not a deterministic forecast ("You cannot assume that Little's Law will make that prediction"), and forecasting from averages is weak; Little and Graves 2008: the law is exact "after the fact", "observing and measuring not forecasting", with a worked "naive application" | no prevalence data; the source of the scrum.org snippet the plan cited is now read |
| M5 | A board is Kanban, limits optional | **documented as practice, not as belief** | Ahmad et al. 2014 interview: teams "don't actually use the WIP limits", set "without any planning"; DORA: only limits plus pull "actually create a Kanban board" | n = 8 interviews; guidance text |

## Candidates the plan did not list

| Wrong model | Status | Evidence | Use |
|---|---|---|---|
| Little's law and WIP limits need equally sized items | practitioner claim | Vacanti 2018: "Most people assume" this; the law is about averages | coding category for open answers; possible distractor ("it depends on item size, not on the pile") |
| The pile is largest when starts exceed finishes by the most | measured (lab) | Cronin et al. 2009: 29 % and 30 % on the department store | best-documented distractor available for a stock item |
| "It cannot be determined" from counts and rates | measured (lab) | Cronin et al. 2009: 17-27 % | supports the plan's T1 option C |
| Lower WIP is always better | **not documented as a belief**; DORA advises reducing limits whenever they are easy, with single-piece flow as "true north" | Sjøberg 2018 found lower WIP with lower productivity | the plan's R2 distractor A; label as plausible only |

## Conditions of Little's law, stated more precisely

The plan's scene 9 says the law needs a "stable system". Little and Graves 2008 give conditions that fit a board
better: over the observation window, nothing is lost (every started item finishes or is counted), WIP is about the
same at the start and the end, and **the average age of the WIP is not drifting**. Cards that sit on a board for
months break the law the way the mauve-hat dolls in their example do (a "naive application" gives W = 50 weeks for a
stock whose age keeps rising). Within a closed window that starts and ends empty, the law holds exactly even with
irregular arrivals.

## What field data say about WIP limits

- **Sjøberg, Johnsen and Solberg 2012** (preprint read): after a switch from Scrum to Kanban, average lead time fell
  about 50 % (bugs 12 to 5 days, PBIs 14 to 7), but Scrum teams in 2010 were already at the Kanban level, so the
  study cannot attribute the drop to WIP limits. More than 12,000 items collected, 10,804 analysed.
- **Sjøberg 2018** (abstract): lower WIP, shorter lead time; lower WIP, lower productivity. An optimal limit could not
  be indicated.
- No controlled study of WIP limits in knowledge work was found.

## Implications for the Kanban plan

- **Rely on the lab-measured error for the stock part.** The board's "start 6, finish 4, the pile grows" scene and any
  stock item rest on the best evidence; the practitioner beliefs (M1 output half, M2, M4, M5) are reasonable
  predictions, worth testing with the pilot's open answers (S4 in the README).
- **Treat M2 as a trade-off, not a misconception.** The page already does this (scene 8); items must key it the same
  way.
- **Use Little's own words for the limits.** "After the fact" and "measuring, not forecasting" are sourced and make
  scene 9's point without overclaiming.
- **Do not cite Sjøberg 2012 as evidence that limits halve lead times.**

## Fact sources for the Kanban page

These notes bind the facts of the experiment's Kanban text (definitions, the throughput-WIP-cycle-time relations,
bottlenecks); they hold no misconception evidence, which is above.

- Definition of Kanban and the flow metrics: [The Kanban Guide (May 2025)](../../raw/experiment-research/kanban-guide-2025.md).
- Throughput, WIP and cycle time on a line: [IEOR 4000 lecture notes](../../raw/experiment-research/gallego-ieor4000-throughput-wip-cycle-time-notes.md) and the [Factory Physics for Managers excerpt (partial)](../../raw/experiment-research/pound-bell-spearman-2014-factory-physics-for-managers-excerpt.md).
- Little's law beyond the experiment's input excerpt: [Wikipedia, Little's law, outside sections](../../raw/experiment-research/wikipedia-en-littles-law-outside-input.md).
- Bottlenecks: [Wikipedia, Bottleneck (production)](../../raw/experiment-research/wikipedia-en-bottleneck-production.md); the article carries a "more citations needed" banner.

Related: [stock-flow failure](stock-flow-failure.md),
[teaching flow and accumulation with simulations](teaching-flow-and-accumulation-with-simulations.md),
[misconceptions first](misconceptions-first.md), [comprehension test design](comprehension-test-design.md).
