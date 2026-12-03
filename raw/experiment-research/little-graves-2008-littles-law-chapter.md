---
title: "Little's Law (chapter 5 in Building Intuition: Insights from Basic Operations Management Models and Principles)"
author: John D. C. Little, Stephen C. Graves
year: 2008
url: https://www.ic.unicamp.br/~nfonseca/MO648/doc/Little%27s%20Law-Published.pdf
type: book
accessed: 2026-12-03
fetched: full
---
## Summary
Book chapter in D. Chhajed and T. J. Lowe (eds.), Springer 2008 (doi 10.1007/978-0-387-73699-0, as printed on the
chapter's first page). A teaching chapter by the law's originator: statement, examples (a wine rack, a supermarket, a
wafer fab), the conditions under which the law holds, and how operations management restates it as
TH = WIP / CT. Read in full from a course copy hosted at unicamp.br.

## Key points
- **Statement.** Under steady-state conditions, average number in system = average arrival rate x average time in
  system (L = λW). Nothing is assumed about the number of servers, service-time or inter-arrival distributions, or
  service order. Useful for "back of the envelope" calculations when two of the three terms are easy to estimate.
- **Exact but after the fact.** For a finite observation window that starts and ends with an empty system, with no
  lost customers, the law holds exactly even with non-stationary arrivals, but only once the window has closed:
  "we are observing and measuring not forecasting".
- **Operations form.** Hopp and Spearman's TH = WIP / CT uses the output rate rather than the arrival rate. In a
  manufacturing setting, any increase in output requires more WIP, shorter cycle time, or both. The law needs
  conservation of flow (average output = average input) and that every job that enters eventually leaves.
- **When WIP never empties** (including under CONWIP, which releases one unit of work whenever one completes, i.e. a
  WIP cap), the law holds approximately over an interval long enough that (1) WIP is about the same at the start and
  end, and (2) the average age of the WIP is neither growing nor shrinking.
- **Naive application example.** A doll shop keeps 100 dolls and sells about 2 a week; dolls with mauve hats almost
  never sell and slowly accumulate. Concluding W = 100 / 2 = 50 weeks is "a naive application", because the age of
  the stock drifts.

## Short quotes (optional, each < 40 words)
- "Notice that our formula is exact, but after the fact."
- "It merely says that we are observing and measuring not forecasting."

## Why it matters for this wiki
The primary source behind the Kanban plan's scene 9 and M4. It refines the plan's wording: the condition is less
"stationary system" than "WIP about the same at the start and end of the window, nothing lost, and the age of the
WIP not drifting". Items that sit forever on a board (stale cards) break the board version of the law the way the
mauve-hat dolls do. See [Kanban and flow misconceptions](../../wiki/concepts/kanban-and-flow-misconceptions.md).
