---
title: "Little's law (English Wikipedia), sections outside the experiment input"
author: Wikipedia contributors
year: 2026
url: https://en.wikipedia.org/wiki/Little%27s_law
type: docs
accessed: 2026-12-03
fetched: full
---
## Summary
Revision 1388176106 (2026-11-26), the same revision as the Kanban experiment's input excerpt. This note records the
parts of the article the Kanban plan uses beyond the excerpt (K/L passages in `input.md`): the "Customers in the
store" example and the "Applications" section. Read as wikitext (CC BY-SA 4.0).

## Key points
- **Customers in the store.** A small store with one counter, where no one leaves without buying. "If the rate at
  which people enter the store (called the arrival rate) is the rate at which they exit (called the exit rate), the
  system is stable." An arrival rate exceeding the exit rate is an unstable system in which the number of waiting
  customers "would gradually increase towards infinity". Worked numbers: 10 arrivals per hour, 0.5 hour each, 5 in the
  store on average; the law applied to the counter and its queue alone (2 customers, 0.2 hours).
- **Arrival rate vs effective arrival rate.** A real store has limited space and turns customers away when full; the
  effective arrival rate is the rate at which customers enter. "in a system with an infinite size and no loss, the two
  are equal."
- **Applications.** "Little's law is widely used in manufacturing to predict lead time based on the production rate
  and the amount of work-in-process." The single citation for this sentence is a practitioner lesson page
  (thesevendeadlywastes.com, 2021), so the sentence is weakly sourced in the article; Little and Graves 2008 support the
  same use with a better source ([note](little-graves-2008-littles-law-chapter.md)).

## Why it matters for this wiki
Supports two added claims on the Kanban page: that a board's output rate can stand in for Little's arrival rate when
the board is not growing (stable store), and that the law is used to relate lead time, output rate and work in
process. Ledger rows C17 and C18 of [the Kanban plan](../../experiments/2026-12-first-four/kanban-wip-limits/plan.md).
