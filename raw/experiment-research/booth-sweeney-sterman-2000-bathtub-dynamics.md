---
title: "Bathtub Dynamics: Initial Results of a Systems Thinking Inventory"
author: Linda Booth Sweeney, John D. Sterman
year: 2000
url: https://doi.org/10.1002/sdr.198
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
System Dynamics Review 16(4). Read in full as the authors' pre-final version 1.2 (September 2000), linked from
https://mitmgmtfaculty.mit.edu/jsterman/bathtubdynamics/ (PDF at http://mitsloan.mit.edu/shared/ods/documents/?DocumentID=4330).
Page range: Crossref gives 249-286; the MIT page and the preprint's cover line give 249-294.

The paper reports the first items of a "systems thinking inventory": short paper tasks in which MIT Sloan students
with essentially no prior system dynamics draw the behaviour of a stock over time. Performance was poor on tasks
that need only the basic rules of accumulation, and it did not vary systematically with education, age or origin.

## Key points
- **Participants.** Students of the introductory system dynamics course at MIT Sloan, tested on the first day(s) of
  class, about 10 minutes per task, not paid or graded. Group 1: n = 225 (manufacturing case), n = 143 (bathtub /
  cash flow task 1); group 2: n = 150 (task 2). More than half had undergraduate degrees in engineering, computer
  science, mathematics or science; all had taken calculus (Table 1).
- **Bathtub / cash flow (BT/CF) tasks.** Inflow and outflow graphs are given (a bathtub in seconds, or a firm's
  cash account in weeks, same numbers); subjects sketch the stock. No feedback, no delays, round numbers.
  - Task 1 (square-wave inflow, N = 182): mean 77 % of coding criteria met. About one fifth did not show the stock
    rising when inflow exceeded outflow (criterion 1: 80 % correct); 63 % related the net flow over an interval to
    the change in the stock; 11 % drew the stock jumping up and down in phase with the net flow. Bathtub cover story
    better than cash flow (0.83 vs 0.69, t = 2.94, p < 0.004).
  - Task 2 (sawtooth inflow, N = 150): mean 48 %. Fewer than half showed the stock rising when inflow exceeded
    outflow; 40 % placed peaks and troughs correctly; 28 % related the net rate to the slope of the stock. 72 of 150
    drew stock paths with kinks where the net rate had kinks.
  - Typical errors: stock drawn with the shape of the net flow; "spreadsheet thinking" (stock changing only at
    period ends, mostly with the cash-flow story); a physics PhD wrote the correct equations and drew an unrelated
    curve.
- **Manufacturing case (N = 225).** A firm's orders step up from 10,000 to 11,000 widgets a week; production follows
  after a four-week lag; inventory must be rebuilt. Mean 41 %. Only 44 % showed production overshooting orders; most
  drew production rising with a lag to the new order rate and stopping there, missing that rebuilding a stock needs
  the inflow to exceed the outflow. 89 % drew production paths that violate conservation of material; among those
  asked to draw inventory too, 68 % showed it falling first, 56 % showed it recovering. Asking for the inventory graph
  lowered performance (0.32 vs 0.50, t = 5.11, p < 0.0001). Prior play of the beer game raised scores, apparently as
  an artefact of drawing oscillations.
- **Interpretation by the authors.** Errors are systematic and conceptual, not arithmetic. They conjecture that
  subjects with weak understanding match the shape of the output (stock) to the shape of the input (flow); the name
  "correlation heuristic" comes later (Cronin, Gonzalez and Sterman 2009). Incentives and more time are named as
  untested alternative explanations.

## Short quotes (optional, each < 40 words)
- "We conjecture that subjects with weak understanding rely on a heuristic that matches the shape of the output of
  the system to the shape of the input." (section 5)

## Why it matters for this wiki
The base evidence for the Kanban plan's M1 and for its stock-flow scene: highly educated adults, including people
with operations training, mis-draw a stock whose inflow and outflow are given. The manufacturing case is the closest
task to a work board (a stock of inventory between production and shipments). The population is MIT business
students, not team leads, and the tasks are drawings, not multiple choice. See
[stock-flow failure](../../wiki/concepts/stock-flow-failure.md).
