---
title: "Throughput, Work-in-Process, and Cycle Time (IEOR 4000 Production Management lecture notes)"
author: Guillermo Gallego (Columbia University)
year: 2001
url: https://www.columbia.edu/~gmg2/4000/pdfold/throughput.pdf
type: docs
accessed: 2026-12-03
fetched: full
---
## Summary
Three pages of course notes (PDF created 23 October 2001 per its metadata; server date 2003) that teach the
Hopp-and-Spearman (*Factory Physics*) relations between throughput (TH), work in process (WIP) and cycle time (CT) for
a production line: best case, worst case, practical worst case, and push vs pull. The notes do not cite *Factory
Physics* by name, but use its terms and its four-station example (each station 2 hours, the "Penny Fab" numbers).
Read in full.

## Key points
- **Definitions.** TH = average output per unit time; WIP = inventory between the start and end points of the
  production system; CT = average time parts spend as WIP. Bottleneck rate rb = "the rate of the process center having
  least long-term capacity"; raw processing time To = sum of the long-run average processing times of the stations;
  critical WIP Wo = rb To.
- **Best case** (deterministic times, reliable machines): CT = To and TH = w / To for w <= Wo; CT = w / rb and TH = rb
  for w > Wo. "A balance deterministic line is the best we can hope for", so CT >= CTbest and TH <= THbest. For any
  w, TH = w / CT (Little's law).
- **Example:** four stations of 2 hours: rb = 0.5 per hour, To = 8 hours, Wo = 4; CT = 8 for w <= 4, CT = 2w above.
- **Worst case:** CT = w To, TH = 1 / To. "Virtually no real-world line behaves according to either the best or the
  worst case."
- **Practical worst case** (exponential processing times): CT = To + (w - 1) / rb and TH = w / (Wo + w - 1) rb. A line
  performing between best case and practical worst case is "managed effectively".
- **Push vs pull.** "A push system schedules the release of work based on demand forecasts, while a pull system
  authorizes the release of work based on system status." In push one controls the release rate and observes WIP; in
  pull one controls WIP and observes throughput. In the five-station example, push needs 25 % more WIP than a
  constant-WIP pull system for the same throughput.

## Why it matters for this wiki
Source for the Kanban page's toy line (scene 8): the plan's TH(w) = min(w / T0, r_b) and CT(w) = max(T0, w / r_b) are
the best-case formulas here, and the knee w* = r_b T0 is critical WIP. The practical-worst-case formula shows why real
lines need WIP above the knee: at w = Wo with random times, TH = Wo / (2 Wo - 1) rb, about half the bottleneck rate
for large Wo (our arithmetic). Also the push/pull distinction used in scene 6. Ledger rows C15, C25, C28, C30 of
[the Kanban plan](../../experiments/2026-12-first-four/kanban-wip-limits/plan.md).
