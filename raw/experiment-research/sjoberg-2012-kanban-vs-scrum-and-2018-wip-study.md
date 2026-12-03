---
title: "Quantifying the Effect of Using Kanban versus Scrum: A Case Study (2012), with An Empirical Study of WIP in Kanban Teams (2018)"
author: Dag I. K. Sjøberg, Anders Johnsen, Jørgen Solberg; Dag I. K. Sjøberg
year: 2012, 2018
url: https://doi.org/10.1109/ms.2012.110
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
**2012:** IEEE Software 29(5), 47-53. Read in full as the preliminary version hosted by the first author
(https://www.mn.uio.no/ifi/personer/vit/dagsj/sjoberg.johnsen.solberg.ieee.sw.pdf, 8 pages, marked "preliminary
version of the article that will appear in a special issue on Lean Software Engineering"). The published version
(https://www.mn.uio.no/ifi/personer/vit/dagsj/ieee_sw_scrum.kanban.si.sjoberg.etal.2012.pdf) returned an HTML page,
not the PDF; numbers below are from the preprint and may differ from print.
**2018:** ESEM 2018, https://doi.org/10.1145/3239235.3239238, abstract only (via OpenAlex; closed access).

## Key points
- **Setting (2012).** Software Innovation, a Scandinavian document-management software company (about 100
  developers and specialists in 10 teams, Oslo and Bangalore). Waterfall 2001-2006, Scrum from 2007, Kanban from
  autumn 2010. Kanban there: no timeboxes, a WIP limit (no new item started until one finishes), no cross-functional
  teams, no estimation meetings.
- **Data.** More than 12,000 work items from Team Foundation Server, 2009-2011 (three years; the published abstract,
  as seen in OpenAlex, says "over two years"). The 10 % longest lead times per quarter and work-item type were
  removed, leaving 10,804 items. Lead time = days from "Next" to "Ready for release" on the board.
- **Lead time.** Average down about 50 % from the Scrum to the Kanban period: bugs 12 to 5 days, product backlog items
  (PBIs) 14 to 7 days; standard deviations 17 to 5 (bugs) and 20 to 9 (PBIs). Adjusted for churn, still about 50 %
  (58 % bugs, 40 % PBIs). **But** the long Scrum lead times are in 2009; in 2010 the Scrum teams were at the Kanban
  level (bugs 4.7 vs 5.4 days, PBIs 8.2 vs 7.4). Two employees attributed the 2009-2010 drop to relaxing Scrum
  rules.
- **Output.** Bugs fixed per quarter about the same (595 vs 580); PBIs finished per quarter more than tripled (190 to
  601) while the PBI staff grew from 34 to 59. Work items per person: bugs 15.3 to 12.1 (-21 %), PBIs 5.9 to 10.2
  (+73 %). Churn per developer: bugs -11 %, PBIs +21 %. (The preprint abstract reports the churn-based figures as
  "productivity".)
- **Quality.** Weighted bugs per quarter 1774 to 1591 (-10 %), with the authors noting this may be independent of
  the method.
- **Authors' caveats.** One company; Kanban followed Scrum, so much of the advantage may be due to order; Kanban does
  not specify what the WIP limit should be; they planned an experiment with different WIP limits.
- **2018 (abstract).** One software company, five teams, more than 8,000 work items over four years. Lower WIP went
  with shorter lead times, as claimed in the literature; WIP also correlated with productivity, i.e. lower WIP went
  with lower productivity, which the author calls inconsistent with the claim that low WIP (above a threshold)
  improves productivity. Conclusion: an optimal WIP limit is hard to indicate, because changing WIP gives contrasting
  results on different performance variables; replication needed; productivity measurement has threats.

## Why it matters for this wiki
Resolves the Kanban plan's "conflicting sample sizes" from snippets: more than 12,000 items collected, 10,804
analysed. The 2012 study is before-after in one company, and its own 2010 figures show Scrum teams at the Kanban
level, so it cannot carry a claim that WIP limits halve lead times. The 2018 abstract is the only field evidence
found on the WIP-output trade-off, and it shows lower WIP with lower productivity: M2 ("a WIP limit makes us deliver
less") is not simply wrong in the field. See
[Kanban and flow misconceptions](../../wiki/concepts/kanban-and-flow-misconceptions.md).
