Status: awaiting owner review - not rendered. Section 3 (comprehension check) revised on 2026-12-03 to the
measurement protocol in [../README.md](../README.md); the revision note is at the top of section 3.

# Plan: Kanban and work-in-progress limits, with Little's law (professional method)

Input: [input.md](input.md) (English Wikipedia, "Kanban (development)" revision 1388245126 and "Little's law"
revision 1388176106, excerpts, CC BY-SA 4.0). Pipeline: steps 1-4 of the
[text-to-explanation pipeline](../../../wiki/processes/text-to-explanation-pipeline.md) (DRAFT). Owner decisions
applied: [owner decisions](../../../wiki/syntheses/owner-decisions.md) 1-4 (single-file HTML, static first, at most
two interactive elements; devices free, new facts sourced or flagged "added"; this plan reviewed before rendering;
comprehension and liking measured separately). Output language: English. Date: 2026-12-03.

Input passages are cited below as **K1-K8** (Kanban) and **L1-L4** (Little's law):

| ID | Input passage |
|---|---|
| K1 | Kanban, para 1: "signboard or billboard"; lean method; balancing demands with available capacity; handling system-level bottlenecks |
| K2 | para 2: work items visualized from start to finish on a kanban board; work is pulled as capacity permits; start only on a clear signal of capacity |
| K3 | Definition of Workflow, six minimum elements: work items; started/finished definitions; states, with "Any work items between a started point and a finished point are considered work in progress (WIP)"; how WIP is controlled; explicit policies; service level expectation (SLE) as a forecast of how long an item should take |
| K4 | The Kanban Method: two primary practices (visualize work, limit WIP) and four additional ones from *Essential Kanban Condensed* (policies explicit, manage flow, feedback loops, improve collaboratively) |
| K5 | Managing workflow, para 1: WIP limits for development steps give teams immediate feedback on workflow issues |
| K6 | para 2: "deployment" has a WIP limit of five and holds five epics; nothing moves in until an epic is delivered; prevents deployment being overwhelmed; feature-acceptance members get stuck, see why on the board, help with deployments |
| K7 | para 3: once the five are delivered, the two epics from the "ready" sub-column of feature acceptance move into deployment; when those two are delivered no other epics can be deployed (assuming none are ready); deployment members are stuck, see why, help with feature acceptance |
| K8 | para 4: works the same for every step; problems are visual and evident immediately; re-planning can be continuous; limiting WIP in a way the team can see at all times |
| L1 | Little's law, para 1: long-term average number of customers L in a stationary system = long-term average effective arrival rate λ x average time in system W; L = λW |
| L2 | para 2: not influenced by arrival distribution, service distribution, service order, "or practically anything else"; in most queueing systems service time is the bottleneck that creates the queue |
| L3 | para 3: applies to any system and to systems within systems; bank branch: the customer line, each teller, and the whole branch |
| L4 | "Finding response time": mean response time = mean number in system / mean throughput; nine jobs waiting + one in service = ten; mean throughput 50 per second; 0.2 seconds = 10 / 50 per second |

---

## 1. Analysis record

### 1.1 Sections and types

| Input section | Explanation type | Reader need | Note |
|---|---|---|---|
| Kanban definition (K1-K2) | conceptual + functional (what it is for: balance demand and capacity, pull) | understanding | "pull" and "capacity signal" are named, not explained |
| Definition of Workflow (K3) | structural (parts of a board) | reference | six-item list; the WIP definition in it is load-bearing, the rest is reference |
| Kanban Method practices (K4) | conceptual (list of practices) | reference | from a second Kanban tradition, see 1.4 |
| Managing workflow example (K5-K8) | procedural + narrative (a board over time) and functional (what the limit is for) | understanding | carries the method's finding; refers to a board image that is not in the input |
| Little's law (L1-L3) | abstract law, quantitative | understanding | the only computable model in the input |
| Finding response time (L4) | worked example (quantitative) | understanding | the one worked calculation |

Reader needs: mostly understanding. The six-element list (K3) and the practice list (K4) are reference content; the
page does not try to teach them as lists (rubric A3) and puts them in one closing details block. "How to set your
first WIP limit" is how-to content that the input does not contain; it is out of scope (scope line).

### 1.2 Core insight

**Sentence.** A team's output is capped by its slowest step, so starting more work does not finish more work; it only
piles up items in progress, and because the average time an item spends in progress equals the number of items in
progress divided by the number finished per week (Little's law), the pile turns directly into waiting. A WIP limit
caps the pile, and the moment it stops someone, the board shows where the bottleneck is.

**Question it answers.** Why does a team that starts less work finish each item sooner without finishing fewer
items, and what should people do when the limit stops them?

**Gate (A1).** Passes, with a caveat. The input contains both halves (WIP limits as a visible stop signal, K5-K8;
L = λW, L1-L4) but **never connects them**: the Kanban part does not mention Little's law and the Little's-law part
does not mention Kanban. The connection (WIP = L, items finished per week = λ, time from started to finished = W) is
the finding this plan makes explicit. It is supported by an outside source (Little's law article, same Wikipedia
page outside the excerpt: "widely used in manufacturing to predict lead time based on the production rate and the
amount of work-in-process") and by the Kanban Guide's flow metrics (WIP, throughput, cycle time); see ledger C17-C21.
The caveat: Little's law is a relation between long-run averages, not a promise that lowering WIP speeds things up;
that holds only while the number finished per week stays the same. The page states this limit (scene 8, 9).

### 1.3 Named reader

**Reader: Mara, 38, leads a six-person software and IT-operations team.** (assumption: invented persona; chosen
because the input's example uses software terms such as epics, feature acceptance and deployment.)
- Prior knowledge: uses a board with columns (To do, In progress, Done) in a ticket tool; knows what an epic,
  acceptance and a deployment are; comfortable with averages and "per week" rates; has heard "limit WIP" in a
  training but sees it as a rule that makes people sit idle. Never met queueing theory or Little's law.
- Situation: about two dozen items "in progress", stakeholders keep asking "when will mine be done?", and her answer
  is a guess.
- Does not know: that waiting items count as WIP; that output is set by one step; L = λW; pull signal; SLE.
- Start level: experienced practitioner with a push habit. Target level: can compute the average cycle time of her
  own board from two counts, explain why starting more does not finish more, read a full column as a signal and say
  what people should do, and name the conditions under which Little's law does and does not support a WIP limit.
- Purpose: understand, so she can argue for (or against) a WIP limit with her team and her manager. Not a setup guide.
- Time: 10-15 minutes, desktop, self-paced.

### 1.4 Unpacked implicit terms, skipped steps and source problems

| Term or gap | What the input leaves implicit | How the page handles it |
|---|---|---|
| work in progress (WIP) | K3 defines it precisely (everything between started and finished), but a reader's everyday sense is "what someone is working on right now" | scene 2: waiting cards are drawn and counted as WIP; the input's own L4 example (nine waiting + one in service = ten in system) is the second instance |
| pull vs push | K2 says "pulled as capacity permits" and never names the alternative | scene 6 names push (start when asked) vs pull (start when a slot frees) in one sentence each |
| throughput | used in L4 without definition; Kanban Guide: "The number of work items finished per unit of time" | glossed at first use as "finished per week" |
| cycle time | not in the input; L1 says "time that a customer spends in the system"; Kanban Guide: "The elapsed time between when a work item started and when a work item finished" | page term "cycle time (time from started to finished)", mapped once onto W |
| arrival rate vs throughput | L1 uses arrival rate λ; L4 uses throughput; they are equal only in a stable system | details box in scene 4: "in a board that is not growing, items start as fast as they finish, so either rate works" (added, sourced: the Little's law article's store example) |
| "long-term average", "stationary" | L1 states them; a practitioner skips them | scene 9 makes them the point (M4) |
| bottleneck | K1 names "system-level bottlenecks", L2 names service time as the bottleneck; neither says that the slowest step caps the output of the whole chain | scene 3, sourced: Wikipedia "Bottleneck (production)" |
| **the hidden link** | WIP limits (K) and L = λW (L) sit side by side without a bridge | scenes 4-5 build the bridge from a picture of a queue |
| systems within systems | L3 says the law applies to parts; the input's WIP limits are per step (K5-K6) | scene 5: the law per column, which is why a per-column limit means something |
| SLE | K3 calls it a forecast; how it relates to Little's average is not said | scene 9: Little gives the average; an SLE is a forecast for a single item (Kanban Guide example, added, sourced) |
| epic, "ready" sub-column | K6-K7; "ready" means done in feature acceptance and waiting to be pulled | gloss in scene 6: "done here, waiting for the next step" |
| **source problem 1** | K6 refers to "the kanban board shown above"; the image is not in the input | the page reconstructs a board consistent with K6-K7 (deployment limit five, five epics, two ready epics); every other column, limit and count is illustrative and tagged |
| **source problem 2** | K3 (Definition of Workflow) comes from the Kanban Guide tradition; K4 (two plus four practices) from the Kanban Method tradition (*Essential Kanban Condensed*); the current Kanban Guide lists three practices instead | the page claims only what both share: make work visible, control WIP (ledger C24); the two lists stay in the closing details block with their origin named |
| **source problem 3** | L2: "In most queuing systems, service time is the bottleneck that creates the queue" is vague and unsourced in the excerpt | not used on the page |
| **source problem 4** | K6: stuck people "help with the current epic deployments" assumes people can work in other steps | stated as the input's example; the page adds "if they can" (added, assumption) and the closing details mention other responses (policy change) only as "beyond this page" |

### 1.5 Likely misconceptions of this reader

| ID | Wrong model (as Mara would say it) | Status | Evidence (RB1, 2026-12-03) | Where it fails | Scene |
|---|---|---|---|---|---|
| M1 | "If we start more, we finish more. Busy people produce." | **documented with source** for the accumulation half (lab, students) and as a practitioner claim for the output half; not measured among board users, so that Mara holds it stays (assumption) | Stock-flow failure: highly educated adults draw a stock with the shape of its flow ("correlation heuristic"); in a make-to-stock task only 44 % of MIT students drew production overshooting orders to rebuild inventory, 89 % violated conservation of material (Booth Sweeney and Sterman 2000, System Dynamics Review 16(4), 249-286 per Crossref, doi 10.1002/sdr.198); on the department store (a queue) 29-30 % put the stock's peak at the net-flow peak (Cronin, Gonzalez and Sterman 2009, OBHDP 108(1), 116-130). Both read in full ([note](../../../raw/experiment-research/booth-sweeney-sterman-2000-bathtub-dynamics.md), [note](../../../raw/experiment-research/cronin-gonzalez-sterman-2009-stock-flow-failure.md)). Practitioner claims: managers facing long cycle times start more work (Vacanti 2018, [note](../../../raw/experiment-research/vacanti-2018-littles-law-for-professional-scrum-with-kanban.md)); "rookie managers" multitask people to raise throughput ([DORA note](../../../raw/experiment-research/dora-wip-limits-capability-page.md)) | starting 6 a week while finishing 4 a week grows the pile by 2 a week; output stays at 4 (bottleneck) | 1, 3 |
| M2 | "A WIP limit makes people sit idle, so the team delivers less." | **documented with source** as a practitioner concern, and **partly true** in field data; prevalence of the belief not measured | DORA: limits "can result in teams sitting idle"; relaxing limits when people are idle listed as a pitfall. Ahmad et al. 2014: "hard to manage WIP limit" rated the second-largest adoption challenge (mean 3.9/5, 21 respondents) ([note](../../../raw/experiment-research/ahmad-2014-kanban-usage-survey-finnish-companies.md)). Sjøberg 2018 (abstract): in one company lower WIP went with shorter lead time **and** lower productivity ([note](../../../raw/experiment-research/sjoberg-2012-kanban-vs-scrum-and-2018-wip-study.md)) | idle people at a non-bottleneck step do not lower output as long as the bottleneck keeps working; they can help there (K6); but a limit set too low does starve the bottleneck and lowers output | 6, 7, 8 |
| M3 | "Work in progress is what people are actively working on; items waiting for review or deployment don't count." | **plausible only** (assumption); no source found that states this belief | Related, not the same: many fail to recognise a stock at all, e.g. people in a store (Cronin et al. 2009); DORA lists "not counting invisible work" (beyond the team's part of the value stream) | K3 counts everything between started and finished; L4 adds the nine waiting jobs to the one in service | 2 |
| M4 | "Little's law proves that halving WIP halves the time for every item." | **documented with source** as a practitioner-reported misuse; prevalence not measured | Vacanti 2018 (scrum.org whitepaper, read in full; replaces the earlier unverified snippet): the law is backward-looking, "not meant to be used to make deterministic predictions", and forecasting from averages is weak. Little and Graves 2008: exact "after the fact", "observing and measuring not forecasting"; a worked "naive application" ([note](../../../raw/experiment-research/little-graves-2008-littles-law-chapter.md)) | the law relates long-term averages over a window in which WIP and its age are not drifting (L1; Little and Graves); it says nothing about one item; it shortens average time only while throughput holds | 8, 9 |
| M5 | "We have a Kanban board, so we do Kanban." | **documented with source** as practice (boards with unused limits), not as a stated belief | Ahmad et al. 2014 interview: teams "don't actually use the WIP limits", which were "set without any planning" (8 interviews); DORA: only limits plus pull "actually create a Kanban board" | both traditions in the input name limiting WIP next to visualising (K4; K3 "how WIP will be controlled"); a board without limits shows the pile but never says stop | 6, 10 |
| M6 (new, not on the page) | "Little's law only works if all items are the same size; our items differ, so the pile tells us nothing." | **documented with source** as a practitioner claim ("Most people assume", Vacanti 2018) | Vacanti 2018 | the law is about averages and needs no equal sizes (L2: "practically anything else") | open-answer coding only |
| M7 (new, measured relative) | "The pile is biggest in the week when starts exceed finishes by the most." | **documented with source** (lab): 29-30 % on the department store (Cronin et al. 2009) | Cronin et al. 2009 | the pile keeps growing as long as starts exceed finishes at all; it peaks when finishes catch up | 3 (candidate reserve item Q7) |

RB1 summary (2026-12-03): the accumulation error behind M1 and M7 is measured, in students, on tasks that are
structurally a board; M2, M4, M5 and M6 are documented only as practitioner claims or practices; M3 was not found.
Details and the field data on WIP limits: [Kanban and flow misconceptions](../../../wiki/concepts/kanban-and-flow-misconceptions.md)
and [stock-flow failure](../../../wiki/concepts/stock-flow-failure.md). Distractor proposals from RB1 are in 3.7.

### 1.6 Extracted model

Simulatable, as a toy. The input gives one exact law and one worked example; the page adds one deterministic toy line
to show the trade-off of a limit.

```
Little's law (L1):           L = λ W           long-run averages, stable system
  rearranged (L4):           W = L / λ          check: 10 / 50 per second = 0.2 s (matches L4)
  on a board (added, C17):   cycle time = items in progress / items finished per week
stock and flow (added, C16): change in WIP per week = started per week - finished per week
bottleneck (added, C15):     finished per week <= capacity of the slowest step
toy line (illustrative, derived; used only in scene 8):
  r_b = 4 items/week (slowest step), T0 = 1.5 weeks of hands-on work per item, w = WIP limit
  finished per week   TH(w) = min(w / T0, r_b)
  cycle time          CT(w) = w / TH(w) = max(T0, w / r_b)
  smallest limit that keeps the slowest step busy: w* = r_b x T0 = 6
  examples: w = 3 -> TH 2, CT 1.5 weeks, slowest step idle half the time
            w = 6 -> TH 4, CT 1.5 weeks
            w = 8 -> TH 4, CT 2 weeks       (board A in scene 1)
            w = 24 -> TH 4, CT 6 weeks      (board B in scene 1)
```

The toy line has no variability: every item needs the same work and nothing waits by chance. It reproduces Little's
law exactly (CT = w / TH) and is the same shape as the "best case" in the *Factory Physics* tradition (Hopp and
Spearman; seen only in search snippets, (unverified)); the page presents it as "a toy team without surprises" and
says that real teams need some slack above w* because work varies (added, assumption). No other quantity on the page
is simulated.

Cause -> effect chain: start more than the slowest step finishes -> pile grows (stock and flow) -> a new item waits
behind the pile (W = L / λ) -> cycle time grows while output stays flat. With a WIP limit: pile capped -> wait capped ->
when a column is full, the people upstream are stopped -> they see the full column (K6) -> they help there or the
team changes the policy -> the bottleneck becomes visible and moves (K7, K8). Limit too low -> the slowest step runs
out of work -> output falls (K7 shows the starving side).

### 1.7 Opportunity scan

| Opportunity | Kind | Use |
|---|---|---|
| two boards, same team, 8 vs 24 items in progress, same output | comparison | prediction hook, two aligned boards (scene 1) |
| waiting vs active cards, both WIP | part-whole, definition boundary | board anatomy with start and finish lines (scene 2) |
| started 6 a week, finished 4 a week, over 8 weeks | stock and flow over time | small multiples of the board at weeks 0, 4, 8 (scene 3) |
| a new card behind a pile; 10 jobs at 50 per second | mechanism behind a law | queue picture, then numbers, then L = λW (scene 4) |
| bank branch: line, tellers, whole branch | nesting | nested brackets on the board (scene 5) |
| deployment limit five: full, then starved | process over time | key-frame panels of the input's own example (scenes 6-7) |
| WIP limit too low vs too high | trade-off with a knee | input-output figure with two small charts (scene 8) |
| average vs single item; SLE | distribution vs mean | dot strip of illustrative cycle times (scene 9) |

---

## 2. Strategy

Lead strategy, combining two rows of the selection guide in the
[pattern catalogue](../../../wiki/patterns/README.md): **Abstract idea** for Little's law (concrete hook, instances
before the rule, concreteness fade, input-output figure on the formula) and **Process** for the board over time
(minimal running example followed through, key-frame panels). The quick rule for content without a simulatable model
does not apply in full: this method has one (Little's law), so the page can use a small model rather than only cases.

### 2.1 Chosen patterns

| Pattern | Why here (one line) |
|---|---|
| [Concrete hook](../../../wiki/patterns/concrete-hook.md) | Opens on Mara's daily question ("when will mine be done?") and two boards, not on a definition of Kanban. |
| [Predict, then reveal](../../../wiki/patterns/predict-then-reveal.md) | The equal output of the two boards is the surprising fact; committing to a guess makes M1 visible to the reader (interaction 1). |
| [Minimal running example](../../../wiki/patterns/minimal-running-example.md) | One team: finishes 4 items a week; board A with 8 items in progress becomes board B with 24 after 8 weeks of over-starting; the same board carries the deployment limit of five from K6. |
| [Wrong model made to fail](../../../wiki/patterns/wrong-model-made-to-fail.md) | M1, M2 and M3 are plausible for a practitioner; each is voiced fairly and fails on the running example or on the input's own numbers (L4 for M3, K7 for M2). |
| [Instances before the rule](../../../wiki/patterns/instances-before-the-rule.md) | Two instances (the card behind the pile, the input's server queue) before L = λW is named. |
| [Concreteness fade](../../../wiki/patterns/concreteness-fade.md) | Scene 4 shows the same relation as a picture of cards, as numbers, and as the formula in one layout. |
| [Find the representation](../../../wiki/patterns/find-the-representation.md) | The representation is the board itself with a start line and a finish line, read as a queue: cards flow left to right, the slowest step is a narrow exit; every figure reuses it. |
| [Small multiples with shared scale](../../../wiki/patterns/small-multiples-shared-scale.md) | Scene 3: the board at weeks 0, 4, 8 on identical frames, so only the pile changes. |
| [Key-frame panels](../../../wiki/patterns/key-frame-panels.md) | Scenes 6-7: the input's deployment example as three stills (full; drained and refilled; starved) with a "what changed" line, no animation. |
| [Input-output figure](../../../wiki/patterns/input-output-figure.md) | Scene 8: one slider (the WIP limit) on the toy line, output finished per week and cycle time, with a goal (interaction 2). |
| [Slider becomes axis](../../../wiki/patterns/slider-becomes-axis.md) | The same figure draws both curves over all limits with the current setting as a dot, so the knee is visible after one drag. |
| [One new thing per step](../../../wiki/patterns/one-new-thing-per-step.md) | Ten scenes, each adding one element to the same board drawing. |
| [But/therefore spine](../../../wiki/patterns/but-therefore-spine.md) | Each transition written as "but" or "therefore" (connectives in the storyboard). |
| [Self-explanation and recall prompts](../../../wiki/patterns/self-explanation-and-recall-prompts.md) | An own-board prompt in scene 4, a why-prompt in scene 7, recall questions instead of a summary in scene 10. |
| [Main line plus details](../../../wiki/patterns/main-line-plus-details.md) | Stable-system conditions, arrival rate vs throughput, the two Kanban traditions, the stock-flow research and the six DoW elements in details boxes; the main line reads alone. |
| System level: [accent on grey](../../../wiki/patterns/accent-on-grey.md), [colour-coded vocabulary](../../../wiki/patterns/colour-coded-vocabulary.md), [annotate the finding](../../../wiki/patterns/annotate-the-finding.md), [flagged simplifications and sources](../../../wiki/patterns/flagged-simplifications-and-sources.md), [layered figure description](../../../wiki/patterns/layered-figure-description.md), [page system from tokens](../../../wiki/patterns/page-system-from-tokens.md), [plan before render](../../../wiki/patterns/plan-before-render.md), [editorial lint pass](../../../wiki/patterns/editorial-lint-pass.md), [render, look, fix loop](../../../wiki/patterns/render-look-fix-loop.md), [test with questions, not ratings](../../../wiki/patterns/test-with-questions-not-ratings.md) | Always applied per the pipeline. |

### 2.2 Considered and rejected

| Pattern | Reason for rejection |
|---|---|
| [Simulation as argument](../../../wiki/patterns/simulation-as-argument.md) | A stochastic board simulation would show variability and queues building at high load, but every run differs, it needs invented arrival and service distributions, and it would be a third interactive element. The deterministic toy (scene 8) shows the knee with honest, checkable arithmetic. Recorded as a later variant (R3). |
| [Branching scenario](../../../wiki/patterns/branching-scenario.md) | Fits "what do you do when the limit stops you?" (the selection guide's choice for judgement), but the input gives only one response (help where the work is stuck, K6-K7); more options with consequences would be invented practice advice. Used as a check question (Q3) instead. |
| [Cast and scene](../../../wiki/patterns/cast-and-scene.md) | Personifying steps (Dev, Acceptance, Deployment) is tempting, but the point is a count and a rate, not motives; characters would be charm without mechanism (rubric D1). Mara stays a reader persona, not a character on the page. |
| [Bounded analogy](../../../wiki/patterns/bounded-analogy.md) | A motorway or a funnel is the usual analogy; the input already supplies real instances (server queue, bank branch, L3-L4), which need no breaking point. |
| [Reactive sentence](../../../wiki/patterns/reactive-sentence.md) | "24 items, 4 a week -> 6 weeks" invites draggable numbers, but the own-board calculation is a better generative act done by the reader with her real board (static prompt in scene 4); a slider is easier to operate by keyboard than draggable prose. |
| [Swimlane and step list](../../../wiki/patterns/swimlane-and-step-list.md) | Who-does-what is not the point; a swimlane would hide the count of items between the lines. |
| [Worked example, then faded twin](../../../wiki/patterns/worked-example-then-faded-twin.md) | The only procedure is one division; a faded twin would be padding. The own-board prompt is the faded case. |
| [Grammar diagram from triples](../../../wiki/patterns/grammar-diagram-from-triples.md) (causal loop) | A loop diagram (more WIP -> longer wait -> more expediting -> more WIP) is plausible but not in the input; it would add an unsourced causal claim. |
| [Unit pictogram chart](../../../wiki/patterns/unit-pictogram-chart.md) | The cards on the board already are unit pictograms (one card = one item); a separate pictogram would duplicate them. |
| [Attempt before instruction](../../../wiki/patterns/attempt-before-instruction.md) | "Estimate when the 25th item will be done" as an open task would be good for a workshop; on a self-paced page the prediction in scene 1 is the cheaper generative act. Candidate for an A/B variant. |
| [Linked dual view](../../../wiki/patterns/linked-dual-view.md) | Linking the board strip to the formula in scene 4 would be a third interactive element; the static concreteness fade does the same job. |

Contested pairs (open question 1.6), decided for this plan only: **tension-first** (prediction, then answer)
rather than answer-first, because the reader holds a working habit (push) and needs to see it fail before she
accepts the rule; **instance-first** (cards, server queue) rather than analogy-first, because the input provides
real instances.

---

## 3. Comprehension check (written before the storyboard; revised 2026-12-03)

Kept out of the page and out of the renderer's context: the renderer receives this plan with section 3 removed.
The format follows the measurement protocol in the [experiment README](../README.md#5-measuring-comprehension),
which applies the [measuring-explanations strand](../../../wiki/syntheses/strand-measuring-explanations.md):
4 transfer items (three-option multiple choice; one predict, one troubleshoot, one apply to a new case, one two-tier
misconception item), 2 retention items, 1 open diagnostic answer. Answered right after reading, with the page
removed. Order: transfer items first, one per screen, no going back, the two-tier item last; then retention; then the
open answer. Option order is shuffled per reader (assumption: enough against position cues). The numbers, teams and
domains of the transfer items differ from the page's.

**Revision note (2026-12-03).** The first version (Q1-Q6, open answers) was revised where the measurement strand
calls an item weak:
- All items were open answers. They are now three-option multiple choice, with one two-tier item (T4) (Rodriguez,
  snippet level; Veselovsky et al.).
- **Q2 nearly repeated the page's own recall prompt.** Scene 10 asks "Your team starts 2 more items a week than it
  finishes. What happens to output and to waiting time?", and Q2 asked the same about a team starting 10 and
  finishing 6. A reader who answered the page prompt would be tested on recall, not transfer. Q2 is replaced by T2,
  which runs the stock-flow logic backwards (a shrinking pile). Q2 is kept as a reserve in case the scene-10 prompt
  is changed. Q2 also had three parts (a, b, c), against the one-point-per-item rule.
- **Q3 had a partly right distractor** ("(C) is a policy change worth discussing ... (D) is acceptable only if she
  cannot help"). A key with partial credit is ambiguous (Haladyna: one best answer). It is now the two-tier item T4
  with three options and an explicit reason tier.
- Q4 (M4, limits of Little's law) is moved to the reserve, because the four-item mix needs a predict item and Q4 is
  an open "name two things" answer. M4 is the misconception the scored set no longer covers; swap Q4 in if T2 hits
  the ceiling in the pilot.
- Q5 lost its second part ("who should help whom"). It asks only where the bottleneck is (T3).
- Two retention items were added (Mayer), and one open "why" answer (W) as a diagnostic that is not scored.
- "Ideally after a delay" became immediate testing, with an optional delayed retest after 3-5 days (README).
- Liking is no longer "clarity 1-5 and beauty 1-5 after the questions". It is now the protocol's instruments,
  collected before the items (3.6).

### 3.1 Transfer items (scored; the primary comprehension score, 0-4)

**T1 (apply to a new case; M3; from Q1).** A support team's board shows 12 tickets being worked on and 24 more in a
"waiting for review" column. All of them have been started and none finished. The team closes about 9 tickets a week,
and the board has looked like this for months. On average, about how long does a ticket take from start to finish?
- A) About 1.3 weeks.
- B) About 4 weeks.
- C) It cannot be estimated without timing each ticket.
- *Key:* B (36 / 9; waiting tickets are WIP, K3; Little's law, L1, L4). *Distractors:* A = M3 (12 / 9, only active
  tickets); C = does not know the law.
- *No-text risk:* medium (assumption): anyone who knows Little's law answers it.

**T2 (predict; M1; new).** A team has 30 items in progress and finishes about 5 a week. From now on it starts a new
item only when one is finished, and it lets the pile shrink to 10 while still finishing about 5 a week. Once things
have settled, how long does a newly started item take on average, compared with before?
- A) About the same, because the team's pace has not changed.
- B) About a third as long: roughly 2 weeks instead of 6.
- C) Somewhat longer, because the team now has less work in hand.
- *Key:* B (Little's law: 30 / 5 = 6 weeks, 10 / 5 = 2 weeks). *Distractors:* A = M1 (time depends on effort, not on
  the pile); C = M2 (less work started means less gets done).
- *No-text risk:* medium (assumption).

**T3 (troubleshoot; M3; from Q5).** A board has three steps with WIP limits. Build (limit 4) holds 4 items, all
finished and waiting to move on. Test (limit 3) holds 3 items, all being tested. Release (limit 3) is empty. Where is
the bottleneck right now?
- A) Build: its column is full.
- B) Test: work stops both before and after it.
- C) Release: nothing is happening there.
- *Key:* B (K6-K7 logic: a full column with blocked work before it and starved work after it). *Distractors:* A = M3
  (a column full of waiting items read as busy); C = an empty column read as the problem.
- *No-text risk:* low to medium (assumption).

**T4 (two-tier misconception item; M2, M1; from Q3).** A design team has a limit of 2 on its review column, and the
column is full. A designer finishes a draft but cannot move it into review.
- *Part 1. What should she do first?*
  - A) Start her next draft, so that she stays productive.
  - B) Help get one of the reviews finished.
  - C) Ask for the review limit to be raised, so that the draft can move.
- *Part 2. Why?*
  - a) A full column shows where work is stuck; finishing work there lets items flow again.
  - b) Every new draft adds to what the team will deliver in the end.
  - c) A limit that stops someone is set too low and costs the team output.
- *Key:* B + a, scored 1 only as a pair; part 1 alone is recorded too. *Distractors:* A and b = M1; C and c = M2.
- *Note:* the first version accepted "wait" if she cannot help; the stem now leaves no reason why she could not.
- *No-text risk:* medium (assumption): "stop starting, start finishing" is a common slogan.

### 3.2 Retention items (scored separately, 0-2)

**R1.** In the page's example, what happened while the deployment column held five epics, its limit?
- A) An urgent sixth epic was let in anyway.
- B) No epic could move into deployment until one was delivered.
- C) Finished epics skipped deployment and went straight to delivered.
- *Key:* B (scene 6; K6).

**R2.** On the page's toy team, what happened when the WIP limit was set below the knee of the curve?
- A) Items were finished faster and output rose.
- B) Output stayed the same and waiting time grew.
- C) Fewer items were finished, because the slowest step ran out of work.
- *Key:* C (scene 8). *Distractors:* A = "lower is always better" (M4-type); B = what happens above the knee.

### 3.3 Open diagnostic answer (not scored)

**W.** A colleague says: "A WIP limit just makes people sit idle, so we'd deliver less." In one or two sentences,
what would you answer? (Paste disabled. Coded for M1-M5 and for misconceptions not on the list.)

### 3.4 Reserve items (swap in if an item fails the pilot)

- **Q4 (M4).** "Little's law proves that if we halve our WIP limit, every item will be finished in half the time."
  Three options: right, that is what the law says (M4); wrong only because the law is about customer queues, not
  work items (misses L3); wrong, because the law is about averages, and the average halves only if the team keeps
  finishing items at the same rate (key).
- **Q2 (M1; original scenario, single part).** Start 10 a week while finishing 6: what happens to the time a new
  item takes? Use it only if the scene-10 recall prompt is changed.
- **Q6 (systems within systems).** 5 items on average in "deployment", 5 leave per week: time spent there. Three
  options: about 1 week (key); about 5 weeks; it cannot be said for one column (misses L3).

### 3.5 Screening status

| Check | Status |
|---|---|
| Haladyna lint (LLM critic) | not run |
| Option lengths balanced, no word echoes between stem and key | checked by hand at writing |
| Leave-one-out | by hand: T1 and T2 both use Little's law with different numbers and test different misconceptions (M3, M1); T2's key states two averages that could hint at T1, so the order is T1, T3, T2, T4 (A) |
| No-text screen, model (novice role-play with a weaker model) | not run |
| Human no-text group | round 2 (README) |

### 3.6 Liking (separate score, never added to comprehension)

Collected after reading and before the items, while the page is still visible: VisAWI-S (4 items, 7-point,
"site" reworded to "page"), 3 extraneous-load items reverse-scored as perceived clarity (Leppink, 0-10), and 1
feeling-of-learning item (5-point). Details and sources in the [README](../README.md#6-measuring-liking).

### 3.7 RB1 proposals for the item freeze (2026-12-03; not yet applied, for the owner)

Statuses refer to the table in 1.5. Items above are unchanged until the owner approves.

| Item | Option | Mapped to | RB1 status | Proposal |
|---|---|---|---|---|
| T1 | A (12 / 9, active only) | M3 | plausible only | keep; it tests the plan's only unsourced misconception, so its pilot share is the check |
| T1 | C ("cannot be estimated without timing each ticket") | "cannot be determined" | measured analogue: 17-27 % gave this answer on the department store (Cronin et al. 2009) | keep; relabel from "does not know the law" to this documented pattern |
| T2 | stem | - | - | fix an inconsistency: "starts a new item only when one is finished" keeps the pile at 30. Proposed: "It stops starting new items until only 10 are in progress, and from then on starts one only when one is finished. Over the following months it still finishes about 5 a week." Stating the later averages also keeps the key inside what Little's law can say (measuring a period, not forecasting; Vacanti 2018, Little and Graves 2008) |
| T2 | C ("somewhat longer, because the team now has less work in hand") | M2 | no source for this form | replace with "It cannot be said in advance; it depends on how long each item takes to work on" (documented relatives: "cannot be determined", Cronin et al.; equal-size assumption M6, Vacanti 2018). It overlaps T1 C in kind; acceptable, since both test the same documented pattern on different numbers |
| T2 | A ("about the same, because the team's pace has not changed") | M1 | practitioner claim | keep |
| T3 | A (full column read as busy) | M3 | plausible only | keep |
| T3 | C (empty column read as the problem) | - | not documented | keep as a plausible distractor; label it so |
| T4 | b ("Every new draft adds to what the team will deliver in the end") | M1 | practitioner claim | reword: as written it is arguably true (the draft will be delivered eventually), which breaks the one-best-answer rule. Proposed: "Starting more drafts makes the team deliver more each week." |
| T4 | C / c (raise the limit; "a limit that stops someone is set too low and costs the team output") | M2 | practitioner concern; partly true in field data (Sjøberg 2018) | keep; the key is supported by documented practice (DORA: do not relax limits when people are idle, help where the work is stuck) and by the input (K6-K7). Code W answers as M2 only when they ignore whether the bottleneck keeps working |
| R2 | A ("lower is always better") | M4-type | not documented as a belief | keep; label plausible only |
| Q4 (reserve) | whole item | M4 | documented practitioner misuse | M4 is now better documented than M3; consider Q4 as the first swap-in, as three-option multiple choice |
| Q7 (new reserve) | whole item | M1, M7 | best-documented distractors in the plan (lab shares) | add: "A team starts 8, 10, 7, 5, 4 and 3 items in six successive weeks and finishes 6 each week. At the end of which week were the most items in progress?" A) week 2, when starts exceeded finishes by the most (M7, about 30 % on the department store); B) week 3, the last week in which starts exceeded finishes (key: net +2, +4, +1, then -1, -2, -3); C) it cannot be determined without the number in progress at the start ("cannot be determined", 17-27 %). Paraphrases the department store task (Cronin et al. 2009) on a board |
| W (open answer) | coding scheme | - | - | add codes M6 (equal sizes needed), M7 (peak at the largest gap) and "cannot be determined" |

---

## 4. Storyboard

**Running example everywhere:** one team, one board, items are epics as in K6. Columns left to right: Ready to
start (not yet WIP) | **start line** | Development | Feature acceptance (doing / ready) | Deployment (limit 5, K6) |
**finish line** | Delivered. The team finishes **4 items a week** (illustrative). Only the deployment limit of five,
the five epics in deployment and the two ready epics come from the input (K6-K7); every other count is illustrative
and the first figure carries an "illustrative numbers" tag.

**Bound colours** (one entity, one colour, in prose, figures and controls):
- **items in progress (WIP, L)** = blue `--c1` (cards: filled = being worked on, outlined = waiting; both blue)
- **finished per week (throughput, λ)** = vermillion `--c2` (the exit arrow at the finish line and its number)
- **cycle time (time from started to finished, W)** = bluish green `--c3` (brackets and clocks measuring time)
- **WIP limit / stop signal** = reddish purple `--c4` (the "n / limit" badge on a column header and the stop bar)
- Everything else grey (`--context`); column frames and lines in `--scaffold`.

**Constant frame (the page's one deliberate variation axis):** every figure is the same board drawn left to right,
with the start line and finish line as two vertical rules; work flows right, time is never on the vertical axis of a
board figure. Charts (scenes 8, 9) are the only non-board figures and are labelled as charts.

Scope line under the title: "Why limiting work in progress shortens the wait, and what the limit tells you. One
team, one board, illustrative numbers unless marked. Not covered: how to choose your first limits, variability in
real work, Kanban's other practices."

### Scene 1. Same team, two boards: which one delivers sooner?
- **New thing:** the puzzle (more started does not mean more finished, but does mean longer waits).
- **Prose gist:** A stakeholder asks Mara when their epic will be done. Imagine her team at two moments: on board A,
  8 epics are in progress; on board B, 24. The team, its skills and its pace are the same: it finishes about 4 epics
  a week either way. Before reading on, guess: on which board does a newly started epic get done sooner, and by how
  much?
- **Figure:** two identical board frames, one above the other (same scale), with the start and finish lines.
  Board A: 8 blue cards between the lines; board B: 24 blue cards (filled and outlined mixed). At the finish line of
  each, a vermillion exit arrow labelled "4 finished per week". Labels on the boards: "A: 8 in progress", "B: 24 in
  progress". Tag: "illustrative numbers". After the reveal, a green bracket appears under each board: "about 2 weeks
  from start to finish" (A), "about 6 weeks" (B). Headline (after reveal): "Same output. Three times the wait."
- **Interaction 1 (prediction):** four buttons in a fieldset: "About the same on both", "A, a little sooner",
  "A, about three times sooner", "B, because more is moving". Answer hidden until a choice is made. What it should
  make the reader think: "if B finishes no more than A, what are the extra 16 epics doing?" Default state (no JS, or
  before choosing): the question plus a "show the answer" disclosure, so the untouched page carries the point. The
  reveal sentence names the choice ("You picked ...") and says that the reason comes in the next three scenes;
  the "B" option is acknowledged fairly ("that is the intuition this page is about").
- **Connective to 2:** But to see why, we first need to be precise about what "in progress" means.

### Scene 2. Everything between start and finish counts, including waiting
- **New thing:** the definition of WIP (started, not finished; waiting included).
- **Prose gist:** A board has a point where work counts as started and a point where it counts as finished, and every
  item between them is work in progress (K3). That includes items nobody is touching: an epic in the "ready"
  sub-column of feature acceptance is done there and waiting for deployment, and its clock is running (M3 voiced:
  "surely waiting items don't count?"). The input's own example counts the same way: nine jobs waiting plus one being
  served make ten in the system (L4).
- **Figure:** board A in detail (column width class "wide"). Start line and finish line labelled "started" and
  "finished" (K3). 8 blue cards: 4 filled ("being worked on"), 4 outlined ("waiting"), two of the outlined ones in
  the "ready" sub-column. A blue brace over everything between the lines: "work in progress: 8 (waiting ones too)".
  Cards left of the start line ("Ready to start") and right of the finish line ("Delivered") in grey, labelled "not
  WIP". Small inset on the right: the L4 queue, 9 outlined + 1 filled job, brace "10 in the system". Headline:
  "Waiting work is still work in progress."
- **Interaction:** none.
- **Details box:** the Kanban Guide's four flow measures in one line each (WIP, throughput, work item age, cycle
  time; added, sourced).
- **Connective to 3:** Therefore the pile on board B is 24 items, whether worked on or waiting. But how did board A
  turn into board B if the team never slowed down?

### Scene 3. Starting faster than you finish only grows the pile
- **New thing:** stock and flow: started per week in, finished per week out, the difference accumulates; output is
  capped by the slowest step.
- **Prose gist:** Starting more feels productive, and the belief that busy people produce more is reasonable (M1
  voiced fairly). Suppose Mara's team starts 6 epics a week while it finishes 4. Finishing is capped by the slowest
  step: a chain of steps cannot deliver more than its narrowest link lets through (added, sourced: Wikipedia
  "Bottleneck (production)"; K1 names bottlenecks). So every week the pile grows by 2: 8 at week 0, 16 at week 4,
  24 at week 8. Board A has become board B, and output never moved.
- **Figure:** small multiples, three board frames side by side on identical scales: "week 0", "week 4", "week 8",
  with 8, 16, 24 blue cards. Above each start line a grey arrow "6 started per week"; at each finish line the
  vermillion arrow "4 finished per week", identical in all three. The slowest step (feature acceptance, illustrative)
  is drawn as a narrower column with the label "slowest step: 4 per week". Annotation on week 8: "+2 a week, piling up
  in front of the slowest step". Headline: "Starting more does not finish more; the difference waits."
- **Interaction:** none.
- **Details box (added, sourced):** "This is a well-documented blind spot. In studies, highly educated adults
  often assumed that a stock follows the pattern of its inflow (the 'correlation heuristic'; Cronin, Gonzalez and
  Sterman 2009; Booth Sweeney and Sterman 2000)." Flag: the studies used bathtubs, inventories and CO2, not work
  boards.
- **Connective to 4:** But the stakeholder's question was about time. What does a pile of 24 mean for the epic
  Mara starts today?

### Scene 4. A new item waits behind the pile: Little's law
- **New thing:** L = λW (average time = items in progress / finished per unit time).
- **Prose gist:** Picture the 24 epics in a line, the team finishing 4 a week. A new epic started today has the pile
  ahead of it, which takes about 6 weeks to clear (24 / 4). The same reasoning measures a server: ten jobs in the
  system, 50 finished per second, 0.2 seconds each (L4). John Little's theorem says this holds for long-run averages
  whatever the order and whatever the timing of arrivals (L1, L2): average number in the system = rate x average
  time, L = λW. On a board: average cycle time = items in progress / items finished per week.
- **Figure (concreteness fade in one layout, three rows, same alignment):**
  1. Picture row: the 24 blue cards in a single row ending at the finish line, a vermillion exit arrow "4 per week",
     a new card entering at the left; a green bracket over the row: "about 6 weeks to reach the finish".
  2. Numbers row: "24 in progress / 4 per week = 6 weeks" and below it "10 in system / 50 per second = 0.2 s (L4)",
     each number in its bound colour.
  3. Symbol row: "L = λ W", with L in blue, λ in vermillion, W in green, and a one-word label under each ("in
     progress", "finished per week", "time each").
  Headline: "Average time = items in progress / items finished per week."
- **Prompt (own board, self-explanation, no JS):** "Count the items between start and finish on your own board,
  waiting ones included. How many did you finish per week over the last month? Divide. Is that close to what you tell
  stakeholders?" With a disclosure: "If your board has grown over that month, the answer is an underestimate; scene 9
  says why."
- **Details box (added, sourced):** "Little's law uses the rate at which items arrive; a board's throughput is the
  rate at which they leave. When the board is not growing, the two are the same" (Little's law article, store
  example). Note that board B in scene 3 was growing, so the 6 weeks is "the pile ahead of you", not yet a long-run
  average; flagged as a simplification.
- **Interaction:** none.
- **Connective to 5:** Therefore the only two levers on the average wait are the pile and the finishing rate. But a
  board has several steps. Does the rule hold for each?

### Scene 5. The law holds for each column too
- **New thing:** systems within systems (the law per column), which gives per-column limits a meaning.
- **Prose gist:** Little's law applies to any part of a system with a clear entry and exit, as well as to the whole:
  a bank's customer line, each teller, and the whole branch (L3). On a board, each column is such a part. If
  deployment holds 5 epics on average and 5 leave it per week, each spends about a week there (illustrative rate).
  Capping the count in a column caps the average time spent in it, at a given rate.
- **Figure:** the board, narrow class, with two nested braces: an outer blue brace "whole board: L, λ, W" and an
  inner brace on the deployment column "deployment only: its own L, λ, W". Beside it a tiny grey schematic of L3's
  bank branch with the same two braces (line, tellers, branch). Annotation: "Same rule, any box with a door in and a
  door out."
- **Interaction:** none.
- **Connective to 6:** Therefore you can put a cap on each column. But what happens on the day a cap is reached?

### Scene 6. The limit says stop: deployment is full
- **New thing:** the WIP limit as a pull signal (push vs pull; key frame 1 of the input's example).
- **Prose gist:** With push, an item starts whenever someone asks; with pull, it moves into a step only when that step
  has room (K2). Deployment has a limit of five and holds five epics, so nothing more can move in until one is
  delivered (K6). That protects deployment from being overwhelmed, and the feature-acceptance people may get stuck,
  because their finished epics cannot move on. They can see why on the board, and help with the deployments, if they
  can (K6; "if they can" added).
- **Figure (key-frame panel 1 of 3, wide):** the board; deployment column header carries a purple badge "5 / 5" and
  a purple stop bar on its left edge; 5 blue cards in deployment (filled); 2 outlined blue cards in the "ready"
  sub-column of feature acceptance (K7) with a short purple label "can't move: deployment is full". Small grey figure
  icons of feature-acceptance people with an arrow towards deployment, labelled "help here". What changed: "deployment
  reached its limit". Headline: "A full column is a signal, not a failure."
- **Interaction:** none.
- **Connective to 7:** But the limit does not only stop people upstream.

### Scene 7. Then the signal moves: deployment runs dry
- **New thing:** the other side of the limit: starving; the bottleneck shows itself and moves.
- **Prose gist:** Once the five are delivered, the two ready epics move into deployment; when those two are delivered
  too and nothing else is ready, the deployment people are the ones stuck. They see why at once and help with feature
  acceptance (K7). The same holds for every step: problems become visible the moment they happen, and the team can
  re-plan continuously (K8).
- **Figure (key-frame panels 2 and 3, same frame as panel 1):** panel 2: deployment holds the 2 former ready epics,
  badge "2 / 5", feature acceptance empty in "ready"; what changed: "five delivered, two pulled in". Panel 3:
  deployment empty, badge "0 / 5", deployment people icons with an arrow back to feature acceptance labelled "help
  here"; what changed: "deployment has nothing to pull". The accent (purple) sits on the stopping column in each
  panel: deployment in panel 1, feature acceptance's empty "ready" in panel 3. Headline: "The stop moves to wherever
  the work is stuck."
- **Prompt (self-explanation):** "In one sentence: in panel 3, why does an empty column point at the step before it?"
  Disclosure with a model answer.
- **Interaction:** none.
- **Connective to 8:** But Mara's team will object: if the limit keeps stopping people, won't they deliver less?

### Scene 8. Too high waits, too low starves
- **New thing:** the limit trade-off (the knee: below it output falls, above it only waiting grows).
- **Prose gist:** The objection is fair, and the input shows people getting stuck (K6, K7) (M2 voiced). What sets
  output is whether the slowest step always has work. People stopped elsewhere cost nothing if they help there; but a
  limit so low that the slowest step runs dry does cost output, as in panel 3. Instruction line: "Drag the limit down
  from 24 and find the smallest limit at which this toy team still finishes 4 a week."
- **Figure (interaction 2, input-output figure plus slider becomes axis):**
  - Input: one slider "WIP limit for the whole board" (1 to 30, step 1, default 24, purple knob).
  - Output A (board strip): the running board with as many blue cards as the limit; below w = 6, the slowest step is
    drawn partly empty with a grey label "slowest step idle x % of the time" (x = 1 - TH / 4).
  - Output B (two small charts, shared horizontal axis "WIP limit", 0-30): top, finished per week (vermillion line,
    0-5), rising to 4 at a limit of 6 then flat; bottom, average cycle time in weeks (green line, 0-8), flat at 1.5
    up to 6 then rising straight to 7.5 at 30. Current setting as a purple dot on both. Labels on the lines, not a
    legend.
  - Reacting sentence (aria-live): "Limit 24: 4 finished per week, about 6 weeks each." At w = 6: "Limit 6: still 4
    per week, about 1.5 weeks each. Lower than this and the slowest step waits for work." Below 6: "Limit 3: only 2
    per week; the slowest step is idle half the time."
  - Computation: TH = min(w / 1.5, 4); CT = max(1.5, w / 4); displayed to one decimal.
  - Default state (untouched): w = 24 with the full curves drawn, so the knee and board B's position on it are visible
    without dragging.
  - Goal: find the smallest limit with 4 per week (answer 6, shown by the curve's knee). What it should make the
    reader think: "there is a right size; above it we only wait longer, below it we lose output."
- **Flag on the figure:** "Toy team without surprises: every epic needs the same 1.5 weeks of hands-on work. Real
  work varies, so real teams need some slack above the knee (added, assumption)."
- **Connective to 9:** But even at the right limit, Little's law promises less than it seems to.

### Scene 9. What Little's law does not promise
- **New thing:** the law's conditions (long-run averages, stable system) and the difference between an average and a
  single item's forecast (SLE).
- **Prose gist:** Little's law speaks about long-term averages in a stable system (L1): a board that is growing, as in
  scene 3, is not stable yet. And an average says nothing about any one epic: some take a week, some take five. That
  is why the Definition of Workflow includes a service level expectation, a forecast of how long one item should take
  (K3), which the Kanban Guide gives with a probability, for example "85% of work items will be finished in eight days
  or less" (added, sourced). Lowering WIP lowers the average only while the finishing rate holds (scene 8) (M4).
- **Figure:** a dot strip (chart, not a board): 20 illustrative cycle times of finished epics from board A (one dot
  each, green, on a weeks axis 0-6); a green tick "average 2 weeks = 8 / 4"; a grey dashed line "85 % finished within
  3 weeks (SLE, illustrative)". Annotation: "Little tells you the average; the SLE is your promise for one item."
  Tag: "illustrative data".
- **Interaction:** none.
- **Connective to 10:** Therefore a WIP limit is not a formula that makes you fast; it is a cap that keeps the wait
  short and a signal that shows where to help.

### Scene 10. A board that can say stop
- **New thing:** the synthesis: visualising without limiting shows the pile but never stops it (M5).
- **Prose gist:** Both versions of Kanban described in the source agree on two things: make the work visible and
  control how much is in progress (K3, K4; ledger C24). A board without limits shows the pile; a board with limits
  stops it from forming and points at the step that needs help. Back to Mara's stakeholder: with 24 in progress and 4
  a week, the honest answer was "about six weeks"; with the pile capped near the knee it is about two.
- **Figure:** the running board, final state: purple limit badges on every column (illustrative values summing to
  8), 8 blue cards, vermillion "4 per week", green bracket "about 2 weeks". Headline: "Visible and limited: the pile
  stays small and the board says where to help."
- **Recall prompts (instead of a summary), each with a disclosure:** "Which items count as work in progress?" and
  "Your team starts 2 more items a week than it finishes. What happens to output and to waiting time?"
- **Closing blocks:** details "What the source lists" (the six Definition of Workflow elements, K3; the two plus four
  practices of the Kanban Method, K4; the Kanban Guide's three practices, with each tradition named); scope and
  simplifications list; sources (claims ledger rendered as a sources section with input passages and URLs);
  attribution and licence line for the Wikipedia excerpts and the Kanban Guide (both CC BY-SA 4.0).

---

## 5. Claims ledger

"Input" = [input.md](input.md). Numbers verbatim from the source. "Added" = not in the input.

| # | Claim on the page | Source | Status |
|---|---|---|---|
| C1 | Kanban means signboard or billboard; a lean method to manage and improve work by balancing demands with available capacity and improving the handling of system-level bottlenecks | K1 | input |
| C2 | Work is pulled as capacity permits; members start an item only on a clear signal that there is capacity | K2 | input |
| C3 | Work items between a started point and a finished point are work in progress (WIP) | K3 | input |
| C4 | The Definition of Workflow's six minimum elements, including an SLE as "a forecast of how long it should take a work item to flow from started to finished" | K3 | input |
| C5 | Two primary practices of the Kanban Method: visualize work, limit WIP; four additional ones from *Essential Kanban Condensed* | K4 | input |
| C6 | WIP limits give teams immediate feedback on workflow issues | K5 | input |
| C7 | "deployment" has "a WIP limit of five"; "five epics" in it; nothing moves in until one or more complete; prevents deployment being overwhelmed; feature-acceptance members might get stuck, see why, help with deployments | K6 | input, verbatim numbers. The board image the passage refers to is missing; the page's board is a reconstruction |
| C8 | Once the five are delivered, "the two epics from the 'ready' sub-column" move into deployment; when those are delivered and none are ready, deployment members are stuck, see why, help with feature acceptance | K7 | input, verbatim numbers |
| C9 | Works similarly for every step; problems visual and evident immediately; re-planning continuous | K8 | input |
| C10 | L = λW: long-term average number in a stationary system = long-term average effective arrival rate x average time in system; theorem by John Little | L1 | input |
| C11 | Not influenced by arrival distribution, service distribution, service order | L2 | input |
| C12 | Applies to systems within systems; bank branch: customer line, each teller, whole branch | L3 | input |
| C13 | mean response time = mean number in system / mean throughput; "nine jobs waiting", "Add one", "ten jobs", "50 per second", "0.2 seconds = 10 / 50 per second" | L4 | input, verbatim numbers |
| C14 | A bottleneck is a process in a chain whose limited capacity reduces the capacity of the whole chain | Wikipedia, "Bottleneck (production)", https://en.wikipedia.org/wiki/Bottleneck_(production) (article carries a "more citations needed" banner) | added, sourced |
| C15 | Output of the team is capped by its slowest step | C14 applied to a board | added, derived from C14 |
| C16 | Change in WIP per week = started per week - finished per week | definition (conservation of items between two lines) | added, derived; no source needed beyond C3 (assumption that items do not vanish or split) |
| C17 | Little's law is widely used in manufacturing to predict lead time from the production rate and the amount of work-in-process | Wikipedia, "Little's law" (outside the excerpt), https://en.wikipedia.org/wiki/Little%27s_law, section "Applications" | added, sourced; supports the board mapping |
| C18 | If items enter at the rate they leave, the system is stable; if arrivals exceed exits, the number inside grows without bound | same Little's law article, "Customers in the store" | added, sourced |
| C19 | WIP: "The number of work items started but not finished"; Throughput: "The number of work items finished per unit of time"; Cycle Time: "The elapsed time between when a work item started and when a work item finished"; Work Item Age: elapsed time from start to now | The Kanban Guide, May 2025 (Coleman, Vacanti et al.), https://kanbanguides.org/english/, "Flow Metrics", CC BY-SA 4.0 | added, sourced |
| C20 | SLE has two parts, a period of elapsed time and a probability, e.g. "85% of work items will be finished in eight days or less" | same Kanban Guide, "Defining and Visualizing the Workflow" | added, sourced; quoted as an example only |
| C21 | "Ideally, the system would operate neither above nor below the agreed upon control" | same Kanban Guide, "Actively Managing Items in a Workflow" | added, sourced; supports scene 8 (both sides of the knee) |
| C22 | Highly educated adults often fail simple stock-flow tasks and assume a stock follows the pattern of its inflow ("correlation heuristic") | Cronin, Gonzalez and Sterman 2009, OBHDP 108(1), 116-130, doi 10.1016/j.obhdp.2008.03.003; Booth Sweeney and Sterman 2000, System Dynamics Review 16(4), 249-286 (Crossref; the MIT page says 249-294), doi 10.1002/sdr.198; pre-final versions read in full (RB1, raw notes linked in 1.5) | added, sourced (full text); details box in scene 3 |
| C23 | The Kanban Guide lists three practices (defining and visualizing a workflow, actively managing items, improving a workflow) | same Kanban Guide, "Definition of Kanban" | added, sourced; closing details block |
| C24 | Both traditions agree on making work visible and controlling WIP | K3 + K4 + C23 | added, interpretation of sourced texts; flagged "our reading" on the page |
| C25 | Real work varies, so real teams need slack above the toy knee | none fetched (*Factory Physics* best/practical-worst-case curves seen only in search snippets) | added (assumption), flagged on the figure |
| C26 | Stuck people can help at the full step "if they can" | K6 + skill caveat | input + added qualifier (assumption) |
| C27 | Team finishes 4 items a week; boards with 8 and 24 items; starts 6 a week; weeks 0/4/8 with 8/16/24; 1.5 weeks hands-on per item; slowest step = feature acceptance; deployment rate 5 a week in scene 5; limits summing to 8 in scene 10; 20 cycle times averaging 2 weeks; SLE "3 weeks" | invented | illustrative numbers (owner decision 3), tagged "illustrative"; all consistent with C10 (checked: 8/4 = 2, 24/4 = 6, 1.5 x 4 = 6) |
| C28 | Toy-line formulas TH = min(w / T0, r_b), CT = max(T0, w / r_b) | derived from C10 and C15 for a line without variability | added, derived; flagged "toy" |
| C29 | Reader persona (Mara), the stakeholder question, wrong-model voices | invented | explanatory devices |

Not used on the page: L2's sentence "In most queuing systems, service time is the bottleneck that creates the queue"
(vague; see 1.4). Field evidence on WIP limits in software teams stays out of the page. RB1 (2026-12-03) checked
Sjøberg, Johnsen and Solberg 2012 (IEEE Software 29(5), 47-53, doi 10.1109/ms.2012.110) against the authors'
preprint: more than 12,000 work items collected 2009-2011, 10,804 analysed after removing the longest 10 % per
quarter; average lead time about halved after the switch from Scrum to Kanban (bugs 12 to 5 days, PBIs 14 to 7), but
Scrum teams were already at the Kanban level in 2010, so the study cannot attribute the drop to WIP limits. Sjøberg
2018 (ESEM, abstract only) found lower WIP with shorter lead times and lower productivity in one company
([note](../../../raw/experiment-research/sjoberg-2012-kanban-vs-scrum-and-2018-wip-study.md)).

---

## 6. Medium and tooling

- **Format:** one self-contained HTML file, no network requests, no libraries. Inline SVG for all figures (board
  frames, cards, braces, small charts), vanilla JS for the two interactions (estimated 150-200 lines). No KaTeX: one
  formula (L = λW and its rearrangement) set as HTML with `<var>`, coloured by role. Fonts: `system-ui` unless the
  owner wants IBM Plex embedded (same question as in the heat-pump plan).
- **Board drawing as a component:** one JS function `board(state)` draws every board figure from data (columns,
  limits, cards with status, braces, labels), so scenes 1-3, 5-8 and 10 are renders of states, not hand-placed SVGs
  ([one step list, many renders](../../../wiki/patterns/one-step-list-many-renders.md) in miniature). Static figures
  are still emitted as inline SVG at build time so the page reads without JS.
- **Page system:** the default token set from [page system from tokens](../../../wiki/patterns/page-system-from-tokens.md)
  unchanged (ground #F8F8F8, ink #444444, measure 35em, leading 1.6, width classes narrow / column / wide). Bound hues:
  `--c1` blue = items in progress, `--c2` vermillion = finished per week, `--c3` bluish green = cycle time, `--c4`
  reddish purple = WIP limit / stop. `--context` grey for not-WIP cards, people icons, the bank schematic; `--scaffold`
  for column frames, gridlines, slider track. At most three bound hues per view (scene 4 uses three: L, λ, W; the
  limit badge does not appear there). Width classes: scenes 1, 3, 6-8 wide; 2, 4, 10 column; 5, 9 narrow.
- **Register and variation axis:** calm, practical register (a colleague explaining at a whiteboard, second person
  "your board"); the one deliberate variation is the constant left-to-right board with two vertical rules in every
  board figure.
- **Banned defaults:** no hero gradient, no card grid layout for the page itself (the only cards are work items), no
  drop shadows, no sticky-note yellow or skeuomorphic board, no emoji, no animated counters, no cards sliding across
  the board, no Inter, no cream-and-terracotta palette.
- **Motion:** none required. Key frames are static panels. If a transition is added in rendering (cards re-laying out
  when the slider moves), only under `prefers-reduced-motion: no-preference`, at most 200 ms.
- **Accessibility:**
  - Every figure is a `<figure>` with SVG `role="img"`, a short `aria-label`, a visible long description in the fixed
    order (type and gist, frame, facts, pattern) in a `<details>` below, and the claim in the caption, kept separate
    ([layered figure description](../../../wiki/patterns/layered-figure-description.md)). Draft short alts:
    S1 "Two boards, 8 and 24 items in progress, both finishing 4 per week"; S2 "Board with start and finish lines:
    8 items in progress, 4 waiting"; S3 "Board at weeks 0, 4, 8: 8, 16, 24 items in progress, output 4 per week each
    time"; S4 "24 cards in a row, 4 leave per week: about 6 weeks for a new card; L = λW"; S6-S7 "Deployment column:
    5 of 5, then 2 of 5, then 0 of 5"; S8 "Charts against WIP limit: output rises to 4 at limit 6 then flat; cycle
    time flat at 1.5 weeks to limit 6 then rising"; S9 "20 cycle times, average 2 weeks, 85 percent within 3 weeks".
  - Data tables for scenes 3 (week, started, finished, in progress), 8 (current values plus a 6-row table at limits
    3, 6, 8, 12, 24, 30) and 9.
  - Card status never by colour alone: filled vs outlined plus the words "working" / "waiting" in the long description;
    the limit badge shows text "5 / 5".
  - Interaction 1: native `<button>`s in a `fieldset` with `legend`; reveal in an `aria-live="polite"` region; works
    without JS via `<details>`.
  - Interaction 2: native `<input type="range">` with `<label>`, `aria-valuetext` ("limit 24 items"), arrow keys step
    1, Page Up/Down step 5; outputs in an `aria-live="polite"` sentence; knob hit area at least 40 px.
  - Contrast: text 4.5:1, marks 3:1 against the ground (token values already computed on the pattern page); outlined
    waiting cards use a 2 px `--c1-mark` stroke to stay above 3:1.
  - Reflow at 320 px: wide boards switch to a vertical stack of columns (start line on top, finish line at the
    bottom) instead of shrinking labels below 12 px; this one exception to the left-to-right axis is stated in the
    long description.

---

## 7. Self-check against the quality rubric (plan stage)

| ID | Criterion | Verdict | Note |
|---|---|---|---|
| A1 (G) | Finding worth showing | pass | one sentence with verbs; the bridge between the two halves of the input is the finding |
| A2 | Named reader | pass | persona invented; owner may want a non-software reader (R2) |
| A3 | Form matches need | pass | understanding only; the reference lists go to one details block; setup how-to excluded in the scope line |
| A4 | Novelty | doubt | Little's law on a Kanban board is common in practitioner talks; novelty is the queue picture plus the starving side from the input's own example (unverified) |
| B1 | Motivating opening | pass | stakeholder question and prediction; no promise of importance |
| B2 | Micro-motivation | pass | each connective states why the next scene is needed |
| B3 | Causal spine | pass | but/therefore connectives for every transition |
| B4 | Concrete before abstract | pass | cards and the server queue before L = λW; key frames before the trade-off chart |
| B5 | One new thing per step | doubt | scene 6 adds push vs pull and the limit together; scene 9 adds stability and SLE together; split if the simulated reader stumbles |
| B6 | Misconception confronted | pass | M1 (1, 3), M2 (6-8), M3 (2), M4 (8-9), M5 (10) |
| B7 | Focused | pass | ten scenes, one running board; scene 5 could merge into 4 if length hurts |
| B8 | Rediscoverable | pass | "a new item waits behind the pile" is a move the reader can make herself before the law is named |
| C1 | Core ideas have figures | pass | every scene has one |
| C2 | One idea per figure | pass | removal test plausible for each; recheck the bank inset in scene 5 (could be prose) |
| C3 | Form fits relation | pass | comparison -> aligned boards; accumulation -> small multiples; mechanism -> queue picture; process -> key frames; trade-off -> two curves; distribution -> dot strip |
| C4 | Emphasis on the point | pass | accent on the limit badge or the changing count per figure; context grey |
| C5 | Words at the parts | pass | direct labels and headlines specified |
| C6 (G) | Graphical integrity | doubt | card counts must equal the numbers exactly (24 cards drawn, not "many"); the toy curve's sharp knee overstates real behaviour, flagged on the figure; dot-strip data illustrative and tagged |
| C7 | Diagram stands alone | pass | typed titles; start/finish rules labelled in every board |
| C8 | Consistent colour vocabulary | pass | four bound hues, at most three per view |
| D1 | No seductive details | pass | people icons only where help moves (scenes 6-7); no decoration |
| D2 | Jargon handled | pass | WIP, throughput, cycle time, pull, SLE glossed at first use; L, λ, W only after the numbers |
| D3 | Bounded analogy | pass (n/a) | no analogy; real instances from the input instead |
| D4 | Realistic examples | doubt | epics finishing 4 a week is fast for epics; R4 asks whether to call them "items" |
| D5 | Personal voice | pass (to check in render) | |
| D6 | Concise | doubt | ten scenes plus prompts may exceed 15 minutes; check in render |
| E1 | Interaction buys thinking | pass | 1 = prediction, 2 = goal; defaults carry the point (answer disclosure; curves drawn at default) |
| E2 | Explanation, not just output | pass | the board strip shows the idle slowest step, not only numbers |
| E3 | Motion only for change | pass | no motion |
| E4 | Generative activity | pass | prediction, own-board prompt, why-prompt, recall prompts |
| F1 (G) | Claims traceable | pass | ledger C1-C29; number match to be checked automatically in step 6 |
| F2 | Simplifications flagged | pass | scope line, "illustrative", "toy", "our reading" tags |
| F3 | Limits stated | pass | scene 9 is about the law's limits; variability excluded and said |
| G1-G5 | Craft and accessibility | not yet checkable | specified in section 6; checked after render |
| H1-H3 | Outcome | not yet checkable | items T1-T4, R1-R2, W ready (section 3, revised 2026-12-03); liking measured separately |

### Questions for the owner's review

- **R1 (research on learning success; per your note "falls wir über Lernerfolg recherchieren müssen").** Proposed
  research block, to run in parallel with rendering, scoped to what this plan rests on:
  (a) ingest the stock-flow literature as `raw/learning-science/` notes (Booth Sweeney and Sterman 2000; Cronin,
  Gonzalez and Sterman 2009; the 2017 follow-up on graphical features by Gonzalez and colleagues found in the same
  search) and add a wiki concept page "stock-flow failure", which the wiki does not have yet. These studies are also a
  ready source of tested question formats for stock-flow items such as T2 and reserve Q2 (their tasks are an inventory).
  (b) look for evidence that M2 and M4 are real among practitioners (surveys of Kanban adopters, practitioner
  research such as Vacanti's on the assumptions of Little's law, of which only snippets were seen).
  (c) check the field study on Kanban vs Scrum lead times (Sjøberg et al. 2012) against the published paper before any
  number is used.
  (d) look for studies of teaching queueing or flow with simulations or classroom games versus text, to test
  whether interaction 2 is worth its cost. The heat-pump plan asks a parallel question (R1 there); one shared research
  task for all four experiments may be cheaper. Approve?
- **R2 Reader.** A software team lead fits the input's vocabulary. If the four experiments should share one reader
  type (for example trainers or learners in DACH organisations), a non-software team (marketing, HR) would need the
  epic/deployment example replaced by an illustrative one, losing traceability to K6-K7. Which do you prefer?
- **R3 Toy model.** Scene 8 uses a deterministic toy line with a sharp knee. Alternatives: (a) keep it, flagged;
  (b) a small stochastic simulation showing the soft real curve, at the cost of invented distributions and a
  re-run button; (c) drop the interaction and show the two curves static. The plan picks (a).
- **R4 Items vs epics.** The input's example uses epics; finishing 4 epics a week is unrealistic for many teams.
  Keep "epics" (faithful to K6-K7) or say "items" throughout and mention once that the source's items were epics?
- **R5 Two Kanban traditions.** The input mixes the Kanban Guide's Definition of Workflow (K3) with the Kanban
  Method's practices (K4). The plan names this only in a closing details block. Should the page say it in the main
  line, or not at all?
- **R6 Stock-flow research on the page.** The details box in scene 3 cites the correlation-heuristic studies to
  reassure the reader that M1 is a common blind spot. Keep it (sourced; full texts read in RB1) or leave research out of the
  reader-facing page?
- **R7 Length.** Ten scenes. Merge scene 5 into scene 4 and scene 7 into scene 6 to reach eight?
