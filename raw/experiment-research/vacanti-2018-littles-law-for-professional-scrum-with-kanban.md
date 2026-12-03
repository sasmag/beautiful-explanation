---
title: "Little's Law for Professional Scrum with Kanban"
author: Daniel Vacanti
year: 2018
url: https://scrumorg-website-prod.s3.amazonaws.com/drupal/2018-05/Little%E2%80%99s%20Law%20for%20Professional%20Scrum%20with%20Kanban.pdf
type: article
accessed: 2026-12-03
fetched: full
---
## Summary
Three-page scrum.org whitepaper (May 2018) by Daniel Vacanti, co-author of the Kanban Guide and author of
*Actionable Agile Metrics for Predictability* (AAMFP, not read). It states Little's law as average cycle time =
average WIP / average throughput and spends most of its length on pitfalls practitioners fall into when applying it.
This is practitioner writing: the misuses it describes are the author's observations, not measured prevalence.

## Key points
- **What the law is for in Kanban.** The qualitative message is enough: more WIP on average means longer cycle times
  on average. If cycle times are too long, "the first thing you should consider is lowering WIP".
- **Observed counter-intuitive behaviour (practitioner claim).** Managers who see long cycle times start more work so
  that items "finish on time", which makes items take longer still and increases the pressure to start sooner: a
  vicious cycle.
- **Pitfall 1: forecasting.** The law relates averages over a completed period; it is not meant for deterministic
  prediction. Example: a team with average WIP 20, cycle time 5 days, throughput 4 a day cannot double WIP to 40 and
  expect throughput to double to 8 at the same cycle time; the law only says that cycle time, throughput or both will
  change so that the relation still holds. Vacanti attributes to John Little the line that "we are in the measurement
  business, not the forecasting business" (source of the line not given in the paper).
- **Pitfall 2: forecasting from averages.** Even if the law could forecast, a forecast from averages is weak;
  Vacanti recommends Monte Carlo simulation on historical data once the process conforms to the law's assumptions.
  Back-of-the-envelope estimates are fine; commitments, staffing or cost decisions from them alone would be
  "negligent".
- **Pitfall 3: item size.** "Most people assume" that Little's law and WIP limits need all items to be the same size;
  Vacanti says this is not true, because the law is about averages (practitioner claim about prevalence).
- **Assumptions as policies.** Violations named: work arriving faster than it leaves, items ageing because of
  blockages or poor pull policies, work abandoned when partly complete.

## Short quotes (optional, each < 40 words)
- "You cannot assume that Little's Law will make that prediction. It will not."
- "Most people assume that an application of Little's Law specifically—and limiting WIP in general—necessitates that
  all work items be of the same size."

## Why it matters for this wiki
Practitioner-level documentation for the Kanban plan's M4 (Little's law read as a promise about every item or the
future) and a source for M1 (starting more when things are slow). It also names a misconception the plan did not
list (equal item sizes required). It resolves the plan's earlier "(unverified, snippet only)" scrum.org reference.
None of these claims comes with data on how many practitioners hold the belief. See
[Kanban and flow misconceptions](../../wiki/concepts/kanban-and-flow-misconceptions.md).
