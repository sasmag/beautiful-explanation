Status: approved by owner with changes (2026-12-03) - ready to render

**Change log**
- 2026-12-03, owner review applied (details and reasons in section 8). Variant: **with prediction prompt**
  (predict-then-reveal), as planned (owner answer G11: one of the two prompted pages). All four prompts kept (scene-1
  prediction, scene-3 self-explanation, scene-5 faded twin, scene-8 recall); the scene-1 reveal gains one "why is it
  different?" line for every pick (RB2). Unanswered questions as pre-filled: Mira, net convention in the main line with
  the dispute in a details box, economists' data as the hook, dollars, own-numbers fields kept, one definition shown.
  Font: Literata from the shared page system (G3).
- 2026-12-03, every added claim sourced before rendering (owner answer "Zusatzbehauptungen"): C12 and C18 now also
  sourced to Wikipedia "Sunk cost" and CORE's *The Economy*; C13's premises sourced, its last step stays a flagged
  explanation; new C33-C35 (the "gross" reading, brand spending as a sunk cost, the random-guess line); scene-1 wording
  corrected to the source ("PhD economists and PhD students", not "annual meetings"). Two new `raw/` notes (section 5).
- 2026-12-03, RB1 results applied: misconception table with evidence status (section 1.5); the comprehension items
  were frozen with the RB1 proposals (former section 3.7) and the RB2/RB3 item proposals and moved to
  [items.md](items.md), which the renderer does not get.
- 2026-12-03, earlier the same day: section 3 revised to the measurement protocol; RB1 rows and ledger C31-C32 added.

# Plan: Opportunity cost (abstract concept)

Input: [input.md](input.md) (English Wikipedia, "Opportunity cost", lead and core sections, retrieved 2026-12-03,
revision id not captured, CC BY-SA 4.0).
Pipeline: steps 1-4 of the [text-to-explanation pipeline](../../../wiki/processes/text-to-explanation-pipeline.md)
(DRAFT). Owner decisions applied: [owner decisions](../../../wiki/syntheses/owner-decisions.md) 1-4 (single-file
HTML, static first, at most two interactive elements; devices free, new facts sourced or flagged "added"; this plan
reviewed before rendering; comprehension and liking measured separately) and the plan review of 2026-12-03
([review sheet](../review-sheet.md#entscheidungen-des-owners-2026-12-03): G2 English, G3 one embedded freely licensed
font, G11 this page with a prediction prompt, added claims sourced before rendering; unanswered questions as
pre-filled). Output language: English. Date: 2026-12-03.

Per the owner's note on question 1 ("falls wir über Lernerfolg recherchieren müssen, dann plane da Recherche ein"),
a short research pass on what readers get wrong about opportunity cost was run before writing this plan, and research
block RB1 completed it (section 1.5, ledger C20-C32, concept page
[opportunity-cost misconceptions](../../../wiki/concepts/opportunity-cost-misconceptions.md)).

Input passages are cited below as **P1-P12**:

| ID | Input passage |
|---|---|
| P1 | Lead, s1: OC = "the value of the best alternative forgone"; limited resources; choice between "several mutually exclusive alternatives" |
| P2 | Lead, s2: assuming the best choice is made, the "cost" of not enjoying the benefit of the second-best choice |
| P3 | Lead, s3: New Oxford American Dictionary: "the loss of potential gain from other alternatives when one alternative is chosen" |
| P4 | Lead, s4: relationship between scarcity and choice; objective "to ensure efficient use of scarce resources" |
| P5 | Lead, s5-6: "incorporates all associated costs of a decision, both explicit and implicit"; not restricted to money: "output forgone, lost time, pleasure, or any other benefit that provides utility" |
| P6 | "Explicit and implicit costs", para 1: explicit = direct costs, cash or physical transfer, out-of-pocket, "always have a dollar value", e.g. paying employees; appear on income statement and balance sheet |
| P7 | Explicit scenarios: leaving work for an hour and spending $200 on office supplies -> explicit cost $200; printer malfunction -> amount paid to the repair technician |
| P8 | Implicit para: OC of using resources the firm owns; "often hidden"; intangibles; "cannot be clearly identified, defined or reported"; "costs that have already occurred within a project, without exchanging cash"; small business owner not taking a salary; not recorded for accounting; depreciation sentence |
| P9 | Implicit scenarios: same hour, hourly rate $25 -> implicit cost $25 "that they could have earned instead"; printer -> production time that could have been used |
| P10 | "Sunk costs": incurred already, cannot be recovered; "should not influence present or future actions or decisions" |
| P11 | "Economic profit versus accounting profit", para 1: accounting reports fiscal performance (quarterly, annually), tangible factors such as wages and rent, does not "infer anything about relative economic profitability"; OC not considered |
| P12 | para 2: economic profit includes OC to aid decisions: is the allocation cost-effective, should resources be reallocated |

---

## 1. Analysis record

### 1.1 Sections and types

| Input section | Explanation type | Reader need | Note |
|---|---|---|---|
| Lead (P1-P5) | conceptual (definition) + justificatory (why the idea exists: scarcity, efficient use) | understanding | carries the finding; two definitions sit side by side (P1 "best alternative", P5 "all associated costs, explicit and implicit"), see 1.4 |
| Explicit and implicit costs (P6-P9) | conceptual, contrastive (two categories) with instances | understanding, some application | the only numbers in the input ($200, $25) |
| Sunk costs (P10) | conceptual + normative rule | understanding, application | a rule stated without a reason; the reason is what the page must supply |
| Economic vs accounting profit (P11-P12) | contrastive (two measures, two purposes) | understanding, decision interest for owners | no numbers in the input |

No how-to or reference content beyond small applied prompts; the page is understanding content (rubric A3).

### 1.2 Core insight

**Sentence.** A choice costs you the best thing you could have done instead, so a free ticket can be expensive,
an owner's unpaid hours are a real cost that no account records, and money already spent and unrecoverable costs
nothing in any choice still open.

**Question it answers.** What does a choice really cost, if not the price you pay for it, and which costs belong in
the decision?

**Gate (A1).** Passes: the text has a finding beyond its topic. The input states the parts (best alternative, explicit
plus implicit, sunk costs excluded, economic profit) but not the single picture that makes them one idea: a choice is
a fork, the cost of one branch is the best other branch, and anything that is the same on every branch (a sunk cost)
cannot change which branch wins. That picture is what this plan adds (see 1.6).

### 1.3 Named reader

**Reader: Mira, 31, freelance UX designer, self-employed for three years, no economics training.** (assumption:
invented persona; chosen because the input's later half speaks to a small business owner, P8, P11-P12.)
- Prior knowledge: reads her own annual statement (revenue, expenses, profit); thinks of "cost" as money that leaves
  her account; has met "opportunity cost" as a buzzword meaning roughly "what else you could do"; makes choices by
  asking "is it worth the money?".
- Does not know: that opportunity cost is a comparison between options and not a price; explicit vs implicit; why
  sunk costs drop out; the difference between accounting and economic profit.
- Start level: everyday intuition. Target level: can price a choice fully (cash on the branch, the best road not
  taken, nothing from behind the fork), explain why a free thing can be costly, and judge whether her studio "really"
  earns money against a salaried job.
- Purpose: understand, so she can make and defend her own choices (take a job? accept an underpaid project? keep
  using a tool she already paid for?). Not a course in microeconomics.
- Time: about 10 minutes, desktop or phone, self-paced.

### 1.4 Unpacked implicit terms, skipped steps and source inconsistencies

| Term or gap | What the expert text leaves implicit | How the page handles it |
|---|---|---|
| **choice as a comparison** | P1 says "value of the best alternative", but never says that the cost is therefore not a property of the option itself: the same option has a different cost when the alternatives change | the fork representation (scenes 2-3); tested by a frozen item ([items.md](items.md), not given to the renderer) |
| "value" / "benefit" | P1 "value", P2 "benefit", P3 "potential gain": gross or net of what the alternative would have cost you? The input does not say | page uses **net value** (what the alternative would give you minus what it would cost you), the convention of Ferraro and Taylor (C21) and of CORE's textbook glossary (C18); the dispute goes to a details box (scene 4) |
| **source inconsistency 1: two definitions** | P1 defines OC as the value of the best alternative; P5 says it "incorporates all associated costs ... both explicit and implicit", i.e. a total cost of the chosen option. These are two bookkeeping conventions, not one | main line: P1 definition; P5's "explicit plus implicit" appears as the full cost of the chosen branch in scene 5. CORE names the two quantities separately: opportunity cost (net benefit of the forgone alternative) and "economic cost" (out-of-pocket cost plus opportunity cost) (C10, C18). Both reach the same decision when each item is counted once (O'Donnell, C25); recorded in the ledger |
| **source inconsistency 2: implicit = "already occurred"** | P8 says implicit costs "are costs that have already occurred within a project, without exchanging cash"; read literally this describes sunk costs, which P10 says must not influence decisions | page does not repeat the phrase; an implicit cost is defined forward-looking: what you give up by using something you own instead of its best other use. Recorded in the ledger |
| **source inconsistency 3: "cannot be identified"** | P8 says implicit costs "cannot be clearly identified, defined or reported"; P9 then puts an exact figure on one ($25) | page: "not on any receipt or account, but often estimable" |
| "depreciation" sentence | P8, last sentence, is unclear ("implicit opportunity costs allow for depreciation of goods ...") | omitted from the page; noted in the ledger |
| "historical costs" | P10 gives it as an alias of sunk costs | not used on the page (one word for one thing, rubric D2) |
| "utility" | P5 | glossed once: "anything you value, money or not" |
| mutually exclusive alternatives | P1 | shown, not named: one evening, one ticket, one branch can be taken |
| why sunk costs drop out | P10 states the rule, not the reason | scene 7: a sunk cost is on every branch, so it cannot change which branch is best (C12; the "cancellation" reason in Wikipedia "Sunk cost") |
| "assuming the best choice is made" | P2: if you choose badly, the forgone alternative is worth more than what you took | scene 3 decision rule: choose a branch only if it beats the best other branch; reserve item Q5 ([items.md](items.md)) |
| economic profit as a formula | P11-P12 give the purpose but no numbers | scene 6 with illustrative numbers (flagged) |
| implicit cost of the $200 trip | P7 and P9 give the two parts but never add them | scene 5: $200 + $25 = $225 full cost |

### 1.5 Likely misconceptions of this reader

**RB1 update (2026-12-03).** The research block ingested the sources as `raw/experiment-research/` notes and a concept
page, [opportunity-cost misconceptions](../../../wiki/concepts/opportunity-cost-misconceptions.md). The table now has
an **evidence status** column with three values: *documented with source* (a measured answer share, choice or
behaviour, with the source named), *plausible only* (an argument, anecdote or inference; no measurement found) and
*not found* (looked for, nothing found). Status refers to the evidence, not to Mira: every documented share below is
for economists, students or consumers, and transfer to Mira is (assumption).

The first three are the documented wrong answers to a textbook opportunity-cost question put to 199 economists at the
2005 ASSA meetings (Ferraro and Taylor 2005, C20-C22); their interpretation of why people chose each answer is from
their conversations with respondents.

| ID | Wrong model (as Mira would say it) | Evidence status | Evidence | Where it fails | Scene |
|---|---|---|---|---|---|
| M1 | "It was free, so it cost me nothing." | **documented with source** (economists) | $0 chosen by 25.1 %; "many decided there must be no opportunity cost if the Clapton concert was free" (Ferraro and Taylor 2005, p. 4; authors "less certain" here than for $40 and $50). Rationale offered by O'Donnell 2009 (argument) | going to the free concert means not going to the other one, which was worth $10 net to you | 1, 3 |
| M2 | "What I give up is the price of the other option." | **documented with source** (economists); contested as a convention | $40 chosen by 25.6 %; respondents "seemed to conflate the cost of the ticket to see Dylan with the opportunity cost" (same source). Potter and Sanders 2012 (abstract only) call every answer defensible under some accounting (C24) | by not going to Dylan you keep the $40; a price you do not pay is not something you lose | 4 |
| M3 | "What I give up is the full enjoyment of the other option." | **documented with source** (economists); **contested** as a convention | $50 chosen by 27.6 %, the most chosen; respondents "erroneously believed that only the willingness to pay to see Dylan was relevant" (same source). Some economists call $50 the "gross" opportunity cost (same source, p. 7, C33); a referee suggested some treated the $40 as sunk (footnote 5, plausible only); one-dimensional textbook examples (forgone wages) in 7 of 9 textbooks may feed it (authors' inference) | counting Dylan's $50 but not his $40 ticket counts half the branch; the page's rule "count each piece once" makes either bookkeeping reach the same decision | 4 |
| M4 | "A cost is money leaving my account; my own unpaid time and my savings cost nothing." | **documented with source** for consumers (cash vs forgone alternatives); **plausible only** for the business form (unpaid owner salary, capital tied up) | consumers "often fail" to generate the alternatives a purchase displaces (Frederick et al. 2009, abstract and press release, C26); out-of-pocket costs weigh more than forgone gains (Thaler 1980, via the 2017 Nobel background, C31; Mr. H mows his own lawn rather than pay $8); a standard test item offers "money cost" as an option (Shanahan, Foster and Meyer, no response shares). No study of owners ignoring their unpaid salary found | the $25 hour (P9); the unpaid salary turns an accounting profit into an economic loss (scene 6) | 5, 6 |
| M5 | "I've already paid for it, so I should use it / keep going, or the money is wasted." | **documented with source** (students, theater-goers) | sunk cost effect: full-price season-ticket buyers attended more plays than discount buyers; "over half" chose the dearer, less enjoyable ski trip; motive "not to appear to be wasteful" (Arkes and Blumer 1985, as described in Arkes and Ayton 1999, read in full, C28). Original not fetched; "economics courses did not reduce it" (unverified) | the money is gone on every branch; it cannot make one branch better than another (P10) | 7 |
| (reserve) | "The opportunity cost is the sum of all the alternatives I gave up." | **not found** | no study found; Frank's NYT definition "the total value of everything you must sacrifice" shows the phrasing in expert writing (assumption that it misleads) | covered by the "only the best other branch" rule in scene 3; at the freeze kept out of the scored distractors and coded in the open answer only ([items.md](items.md)) | 3 |
| (reserve) | "I can't price the free concert without knowing what it is worth to me." | **plausible only** (anecdote) | "a couple" of two dozen pre-test colleagues (Ferraro and Taylor 2005, p. 6) | the cost is about the other branch; Clapton's own value only enters the decision, not the cost (scene 2 draws it as "?"); coded in the open answer | 2, 3 |
| (dropped) | "Only the part of a prepaid fee that covers what is left should decide." (a former item distractor) | **not found** | no study found; a pro-rated variant of M5 (assumption) | removed from the items at the freeze | 7 |

Related evidence on difficulty (not misconceptions as such): opportunity cost is treated as a "threshold concept"
in economics education (Shanahan, Foster and Meyer, C29); O'Donnell (2009) argues it is "not a simple concept but a
difficult one" (C25). Ferraro and Taylor report that undergraduates who had taken an economics course answered their
question correctly less often (7.4 %) than those who had not (17.2 %) (C23). **Framing:** asked for the minimum value
of Clapton that makes his concert the better choice instead of "the opportunity cost", 15 of 34 economists (44 %)
answered correctly, against 21.6 % (Ferraro and Taylor, pp. 7-8, C32). **Items:** the RB1 proposals were applied at
the item freeze ([items.md](items.md), change log; not given to the renderer): scored distractors now stand only for
documented models (M1-M5); where an item tests M4's business form, which is plausible only, its error rate is new
evidence; the two undocumented ideas are coded in the open answer.

### 1.6 Extracted model

Simulatable as a toy decision model; the valuations that feed it are personal and not simulatable.

```
options i = 1..n, mutually exclusive (P1)
net(i)            = value_to_you(i) - explicit_cost(i)                     (value incl. non-money benefits, P5)
OC(choose i)      = max over j != i of net(j)                               (P1: best alternative forgone; net convention, C21)
choose i  iff     net(i) > OC(i)                                            (P2: assuming the best choice is made)
economic profit(i)= net(i) - OC(i)                                          (P12, for a firm: revenue - explicit costs - implicit costs)
accounting profit = revenue - explicit costs                                (P6, P11)
sunk cost S       : already paid, unrecoverable (P10); appears as -S on every branch, so
                    argmax over i of (net(i) - S) = argmax over i of net(i)  -> S never changes the choice
```

Checks on the input and sources:
- Concert (C20): net(Dylan) = 50 - 40 = 10; Clapton's ticket is free, so OC(Clapton) = 10; go to Clapton iff Clapton
  is worth more than $10 to you.
- The other convention: count the $50 forgone as a cost and the $40 not paid as a gain; Clapton wins iff
  value(Clapton) + 40 > 50, i.e. value(Clapton) > 10. Same decision (O'Donnell's point, C25).
- Supply run (P7, P9): full cost = 200 explicit + 25 implicit = 225 (sum computed; the input gives the parts only).

Cause -> effect chain the page follows: scarce resource (one evening, one hour, one working life) -> only one branch
can be taken -> taking it means losing the best other branch -> that loss is the cost, whether or not cash moves ->
what is already spent sits before the fork and is the same on every branch -> it drops out.

### 1.7 Opportunity scan

| Opportunity | Kind | Use |
|---|---|---|
| economists' four answers: 25.1 / 21.6 / 25.6 / 27.6 % | surprising numbers, comparison | prediction, then bar chart with the reader's pick (scene 1) |
| one evening, three possible uses | comparison of options | the fork with net-value bars on one money axis (scenes 2-3) |
| three wrong answers, one right | contrasting cases | four small forks, identical encoding (scene 4) |
| $200 + $25 | part-whole | one stacked bar plus a receipt / no-receipt sorting table (scene 5) |
| accounting vs economic profit | part-whole, change along a calculation | waterfall with an input-output control (scene 6) |
| sunk cost behind the fork | invariance under a shift | two aligned forks, with and without the sunk block (scene 7) |
| the whole idea | structure | annotated fork map (scene 8) |

---

## 2. Strategy

Lead strategy per the selection guide rows "Abstract idea" and "Concept" in the
[pattern catalogue](../../../wiki/patterns/README.md): concrete hook with a documented puzzle, instances before the
rule, one expert-style representation found for the idea (the fork), contrasting cases for the wrong answers, and one
input-output figure on the reader's own kind of decision. The cross-cutting rule "a known misconception trumps most
openings" applies: three of the five misconceptions are documented as answers to one question, so that question opens.

### 2.1 Chosen patterns

| Pattern | Why here (one line) |
|---|---|
| [Concrete hook](../../../wiki/patterns/concrete-hook.md) | Opens on a free concert ticket, a puzzle that needs no prior knowledge, not on a promise that the concept matters. |
| [Predict, then reveal](../../../wiki/patterns/predict-then-reveal.md) | The Ferraro-Taylor question has four options whose three wrong answers are documented misconceptions (M1-M3); the reader commits before seeing how 199 economists answered (interaction 1). |
| [Find the representation](../../../wiki/patterns/find-the-representation.md) | The fork (decision point, branches, net-value bars on one money axis) turns "value of the best alternative forgone" into something seen: the cost of a branch is the best other branch's bar, and a sunk cost sits before the fork. Used in every figure from scene 2 on. |
| [Instances before the rule](../../../wiki/patterns/instances-before-the-rule.md) | The concert, the supply run and the printer come before the words "opportunity cost", "explicit" and "implicit" are defined. |
| [Contrasting cases](../../../wiki/patterns/contrasting-cases.md) | Scene 4: the same fork read four ways ($0, $10, $40, $50), identical encoding; scene 7: the same fork with and without a sunk cost. |
| [Wrong model made to fail](../../../wiki/patterns/wrong-model-made-to-fail.md) | Each documented wrong answer gets a fair statement (why it is tempting) and the piece of the fork it drops or double-counts; M4 and M5 fail on Mira's own numbers. |
| [Worked example, then faded twin](../../../wiki/patterns/worked-example-then-faded-twin.md) | The supply run ($200 + $25 = $225) is worked; a faded twin (a cheaper shop further away) is left for the reader in a disclosure (scene 5). |
| [Input-output figure](../../../wiki/patterns/input-output-figure.md) | Mira's studio vs a salaried job: two sliders (salary in the best alternative job, what independence is worth to her), economic profit and a verdict sentence as output, a goal (interaction 2). |
| [Concreteness fade](../../../wiki/patterns/concreteness-fade.md) | Light use: concert numbers -> fork picture -> the rule as one sentence; the symbolic form (max over other branches) only in a details box. |
| [Self-explanation and recall prompts](../../../wiki/patterns/self-explanation-and-recall-prompts.md) | One why-prompt in scene 3, the faded twin in scene 5, two recall questions instead of a summary in scene 8. |
| [Main line plus details](../../../wiki/patterns/main-line-plus-details.md) | The convention dispute, the formula, the "historical cost" alias and the resale nuance go to details boxes; the main line reads alone. |
| [But/therefore spine](../../../wiki/patterns/but-therefore-spine.md) | Every transition written as "but" or "therefore" (storyboard connectives). |
| [One new thing per step](../../../wiki/patterns/one-new-thing-per-step.md) | Eight scenes, one new element each, over the constant fork. |
| System level: [accent on grey](../../../wiki/patterns/accent-on-grey.md), [colour-coded vocabulary](../../../wiki/patterns/colour-coded-vocabulary.md), [annotate the finding](../../../wiki/patterns/annotate-the-finding.md), [flagged simplifications and sources](../../../wiki/patterns/flagged-simplifications-and-sources.md), [layered figure description](../../../wiki/patterns/layered-figure-description.md), [page system from tokens](../../../wiki/patterns/page-system-from-tokens.md), [plan before render](../../../wiki/patterns/plan-before-render.md), [editorial lint pass](../../../wiki/patterns/editorial-lint-pass.md), [render, look, fix loop](../../../wiki/patterns/render-look-fix-loop.md), [test with questions, not ratings](../../../wiki/patterns/test-with-questions-not-ratings.md) | Always applied per the pipeline. |

### 2.2 Considered and rejected

| Pattern | Reason for rejection |
|---|---|
| [Minimal running example](../../../wiki/patterns/minimal-running-example.md) (one example throughout) | The input's own examples span a personal choice and a firm's books, and the documented hook is a concert. Instead the **fork** is the constant scene and Mira carries scenes 5-8. Risk: three examples instead of one (see B5/B7 doubts). |
| [Bounded analogy](../../../wiki/patterns/bounded-analogy.md) | No outside analogy needed; the fork is the representation, not an analogy. Its one limit is stated in scene 8: the values on branches not taken are estimates, never observed. |
| [Flaw-and-fix path](../../../wiki/patterns/flaw-and-fix-path.md) | The idea was not invented as a sequence of repairs in the input; the wrong answers in scene 4 already give the "naive attempt, failure, repair" shape without inventing a history. |
| [Simulation as argument](../../../wiki/patterns/simulation-as-argument.md) | Nothing evolves; the model is one comparison. A simulation would add motion without a mechanism. |
| [Slider becomes axis](../../../wiki/patterns/slider-becomes-axis.md) | The studio verdict flips at one number (the break-even salary); a sentence carries it better than a curve. |
| [Reactive sentence](../../../wiki/patterns/reactive-sentence.md) | Would suit "if the job pays [55,000] ...", but draggable numbers in prose are harder to operate by keyboard and touch than native sliders, and the waterfall needs a figure anyway. Candidate variant for a later A/B. |
| [Branching scenario](../../../wiki/patterns/branching-scenario.md) | A run of Mira's decisions with consequences would fit the content, but it is a third interactive element and longer than 10 minutes. Candidate for a course version. |
| [Linked dual view](../../../wiki/patterns/linked-dual-view.md) | Linking the fork and the waterfall would add an interaction; the owner capped interaction at one or two. |
| [Attempt before instruction](../../../wiki/patterns/attempt-before-instruction.md) | The prediction in scene 1 is the cheaper generative act for a 10-minute reader. |
| [Grammar diagram from triples](../../../wiki/patterns/grammar-diagram-from-triples.md) (concept map) | Four terms (explicit, implicit, sunk, opportunity) do not need a concept map; the fork places them. |
| [Cast and scene](../../../wiki/patterns/cast-and-scene.md) | No interacting agents; personified costs would be charm without mechanism (rubric D1). |
| [Key-frame panels](../../../wiki/patterns/key-frame-panels.md), [black-box zoom](../../../wiki/patterns/black-box-zoom.md), [swimlane and step list](../../../wiki/patterns/swimlane-and-step-list.md), [uniform-scale timeline](../../../wiki/patterns/uniform-scale-timeline.md) | No process, mechanism, actors or time line in the content. |
| [Unit pictogram chart](../../../wiki/patterns/unit-pictogram-chart.md) | Dollar amounts of very different size ($25 vs $200; $48,000) make unit icons impractical; bars on one axis instead. |
| [Small multiples with shared scale](../../../wiki/patterns/small-multiples-shared-scale.md) | Used implicitly inside contrasting cases (scene 4 panels share one axis); not a separate device. |

Contested pairs (open question 1.6), decided for this plan only: **tension-first** (prediction, then answer), because
the reader arrives with an intuition, not a question; **instance-first** (concert numbers before the definition),
with no analogy; **worked example first** for the explicit/implicit sum, with the prediction in scene 1 as the only
attempt-first element.

---

## 3. Comprehension check

**Frozen on 2026-12-03 in [items.md](items.md)** (item freeze, README step 2). The renderer and the rubric reviewer
receive this plan **with section 3 removed** and never see `items.md`.

Summary of what was frozen (details, keys and evidence per option in `items.md`): 4 transfer items (T1 predict, in
decision wording: the cinema raises its price, what happens to the least the free museum evening must be worth; T2
why: the second day of a useless prepaid course against a client job; T3 apply: a baker's books against a salaried job
and her savings' return; T4 two-tier: a free ticket with a resale value and a better concert elsewhere), 2 retention
items (R1 the definition, R2 an implicit cost of Mira's trip), 1 open "why" answer W (coded for M1-M5 and the two
undocumented ideas), 2 reserves (Q2 tax return, Q5 sum vs best). T1 and T4 are tagged prediction-near, T2 and T3
prediction-far (RB2). The RB1 proposals of the former section 3.7 and the RB2 and RB3 item proposals were applied at
the freeze; the changes are listed in the change log of `items.md`.

The constraints the freeze puts on the page are listed at the top of section 4, which the renderer does get; they
say what the page must not show, not what the items ask.

**Liking** (separate score, never added to comprehension): collected after reading and before the items, while the
page is still visible: VisAWI-S (4 items, 7-point, "site" reworded to "page"), 3 extraneous-load items
reverse-scored as perceived clarity (Leppink, 0-10), and 1 feeling-of-learning item (5-point). Details and sources in
the [README](../README.md#6-measuring-liking).

History of this section: first version Q1-Q6 as open answers; revised on 2026-12-03 to the measurement protocol
(T1-T4, R1-R2, W, reserves; revision note in the earlier version of this plan); RB1 proposals (section 3.7) written
the same day; frozen and moved to `items.md` at the owner review.

---

## 4. Storyboard

**Constant scene: the fork.** A small decision point on the left ("one evening", "one hour", "your working year"),
branches fanning right, each ending in a horizontal bar on one shared money axis. The bar of a branch is its **net
value**: a blue bar for what it gives you, with a purple bite taken out for what it costs in cash; the remaining
length is marked with a short ink tick. Bound colours (one entity, one colour, in prose, figures and controls):
**value an option gives you** = blue (`--c1`), **cash paid (explicit cost)** = reddish purple (`--c4`), **value given
up (opportunity / implicit cost)** = vermillion (`--c2`, the page's accent concept). **Sunk cost** = grey hatched
block, always before the decision point. Branches not under discussion are grey. Prose colours the four terms with
the same hues (text ladder `--cN-text`) and never by colour alone (each also has its word).

Scope line under the title: "What a choice really costs. Opportunity cost from one definition, with the bookkeeping
used here (net values); other bookkeeping reaches the same decisions. Personal values and Mira's figures are
illustrative."

**Constraints from the item freeze (2026-12-03).** So that the page teaches the idea and not the test's answers:
- No example in which an alternative's price changes, and no control on the concert prices.
- No free ticket with a resale value in numbers; the scene-7 callback ("this is why the puzzle said the ticket has no
  resale value") stays one sentence without numbers.
- No prepaid course, trip or event in scene 7; the sunk example stays Mira's website and branding.
- Mira's studio figures contain no savings, capital or interest; scene 5 may name "your savings" in words only.
- Add no worked numerical example beyond those in this storyboard (concert $0/$10/$40/$50, supply run $200/$25, faded twin
  $150 and 4 hours, Mira's studio figures and slider ranges, $6,000 website).

### Scene 1. A free ticket: what does it cost?
- **New thing:** the puzzle (a free thing can have a cost).
- **Prose gist:** One short paragraph, then the question exactly as Ferraro and Taylor posed it (C19): free Clapton
  ticket with no resale value, Dylan the same night, Dylan ticket $40, you would pay up to $50 to see Dylan, no other
  costs; what is the opportunity cost of seeing Clapton? "Pick an answer before reading on." After the pick: 199 PhD
  economists and PhD students at the 2005 ASSA meetings in Philadelphia answered this (C20); the answer the authors
  intended, $10, was the least chosen.
  The rest of the page shows why $10, and why each other answer is tempting.
- **Figure (after the pick):** horizontal bars, one per answer, in answer order ($0, $10, $40, $50), axis 0-30 %:
  25.1, 21.6, 25.6, 27.6 % (C20). $10 bar vermillion, labelled "intended answer: least chosen"; others grey. A dashed
  vertical reference at 25 % labelled "if everyone had guessed at random" (C35). The reader's choice marked by an ink ring
  "your answer". Headline annotation: "Most economists missed it too." Caption: "199 economists and PhD students at the
  2005 ASSA meetings (Ferraro and Taylor 2005)."
- **Interaction 1 (prediction):** four native buttons ($0, $10, $40, $50) in a fieldset. Answer and chart hidden
  until a button is pressed. Reveal sentence ties back to the choice: "$0 is tempting because the ticket is free; see
  scene 3" / "$40: see scene 4" / "$50: see scene 4" / "$10: you are in the 21.6 %. Can you say why the others are
  wrong? Scene 4." For the three other picks the reveal adds one "why is it different?" line before the pointer: "The
  intended answer is not yours. Before reading on: what does going to Clapton make you give up?" (RB2: the gap is
  shown in the figure, the reader's pick ringed, and named in one line, the conditions under which predicting helped in
  Kim et al. 2017; no answer field, the line is a thought prompt only.) What it should make the reader think: "if it's
  free, why is it not zero?" The pick is logged by the test-time hook (README section 8). Default state without JS:
  question plus a `<details>` "show how economists answered", so the untouched page carries the point.
- **Details:** "This is hard for students too: undergraduates who had taken an economics course got it right less
  often (7.4 %) than those who had not (17.2 %)" (C23).
- **Connective to 2:** But to see why $10, draw what you are actually choosing between.

### Scene 2. A choice is a fork
- **New thing:** the fork representation; each branch has a net value.
- **Prose gist:** You have one evening and can spend it only one way (P1: limited resources, mutually exclusive
  alternatives). Each road has what it gives you and what it costs you to take it: Dylan gives you $50 of enjoyment
  for a $40 ticket, so taking that road leaves you $10 better off; staying home leaves you where you are, $0
  (illustrative third branch, added). Clapton's road costs no cash; what it is worth to you, only you know.
- **Figure:** the fork, narrow width. Decision point "one evening". Three branches: "Dylan": blue bar to 50, purple
  bite from 50 back to 10, ink tick at 10 labelled "net: $10"; "stay home": tick at 0, "net: $0"; "Clapton": open,
  hatched-outline blue bar with a "?" and the label "worth to you: ?", no purple bite, label "ticket: free".
  Money axis $0-60 below. Annotation: "Each road: what it gives you, minus what it costs to take it."
- **Interaction:** none.
- **Connective to 3:** Therefore, taking Clapton's road means losing what the best other road would have left you.

### Scene 3. The cost of a road is the best road you don't take
- **New thing:** the definition of opportunity cost and the decision rule.
- **Prose gist:** Choosing Clapton costs no cash, but it costs you the Dylan evening, which would have left you $10
  better off. That is the opportunity cost: "the value of the best alternative forgone" (P1). Only the best other
  road counts, because you could only have taken one; staying home ($0) is not added on top. So the free ticket is
  worth using only if Clapton is worth more than $10 to you. "Free" said nothing about the cost (M1 fails).
- **Figure:** same fork. Clapton branch ink (chosen). From the Dylan tick at 10, a dashed vermillion line runs across
  to the Clapton branch and becomes a vermillion bar segment of length 10 labelled "cost of choosing Clapton: $10".
  Stay-home branch grey with a small note "not counted: only the best alternative". On Clapton's bar a threshold mark
  at 10: "worth it if Clapton is worth more than this". Headline: "A free ticket still costs the best evening you give
  up."
- **Prompt (self-explanation):** "In one sentence: why does staying home not add to the cost of choosing Clapton?"
  Disclosure with a model answer.
- **Details (concreteness fade, symbolic form):** "cost of choosing a road = the largest net value among the other
  roads"; and P2's caveat: if you choose badly, what you gave up is worth more than what you took.
- **Interaction:** none.
- **Connective to 4:** But three quarters of the economists answered something else, and each wrong answer is
  tempting for a reason.

### Scene 4. Three ways to miscount
- **New thing:** each wrong answer drops or double-counts one piece of the fork.
- **Prose gist:** $0 looks only at Clapton's price (M1). $40 counts Dylan's ticket as the thing you lose, but by not
  going you keep that $40 (M2). $50 counts Dylan's enjoyment but forgets you would have paid $40 for it (M3). The
  authors' reading of why people chose each answer is quoted, not guessed (C22). Granting what is right: $50 is a
  real number in the problem, and some economists call it the "gross" cost (C33); what matters is that every piece is
  counted once.
- **Figure (contrasting cases):** four small forks in a row (two by two on a phone), same axis and encoding as scene
  3, all grey except the one piece each answer looks at, in ink, with the answer as panel title: "$0: only Clapton's
  price"; "$40: Dylan's ticket, which you keep"; "$50: Dylan's enjoyment, without his ticket"; "$10: Dylan's road,
  both parts" (vermillion, the only accent). Annotation under the row: "Each wrong answer drops or double-counts one
  piece."
- **Details box ("Is $10 the only right answer?"):** Some economists argue the question is ambiguous: Potter and
  Sanders (2012) show that every answer can be defended under some bookkeeping (C24). Whatever the labels, any
  bookkeeping that counts each piece once gives the same decision: Clapton must be worth more than $10 to you
  (computed, 1.6; O'Donnell 2009, C25). This page uses the net convention of the question's authors.
- **Interaction:** none.
- **Connective to 5:** But cash and lost value are mixed up even more often when only one of them leaves a receipt.

### Scene 5. Two kinds of cost: on the receipt and on no receipt
- **New thing:** explicit vs implicit cost; full cost = both.
- **Prose gist:** Mira leaves work for an hour and spends $200 on office supplies (P7). The $200 is on the receipt:
  an explicit cost, cash out (P6). The hour she could have billed at $25 is on no receipt: an implicit cost, value
  given up (P9). The trip costs her $225 (computed, C10). Implicit costs are opportunity costs of using something you
  already own, your time, your equipment, your savings, instead of its best other use (P8, wording adapted, see 1.4);
  they are not on any account, but they can often be estimated. The broken printer has both kinds: the technician's
  bill and the work that could not be printed (P7, P9). The $10 Dylan evening was an implicit cost too.
- **Figure:** column width. Top: one stacked horizontal bar on a $0-250 axis: purple segment 200 "on the receipt:
  supplies (explicit)" + vermillion segment 25 "on no receipt: an hour of pay (implicit)", total label "full cost
  $225". Below: a two-column sorting table "on a receipt / on no receipt" with the items: $200 supplies | $25 hour;
  repair technician's bill | printing time lost; Dylan ticket you'd pay ($40) | Dylan evening you give up ($10 net);
  "salary Mira pays herself: none" | "salary she could earn elsewhere" (forward hook to scene 6). Purple and vermillion
  only on the column heads and the bar. Headline: "Every choice has a cost; only some of it leaves a receipt."
- **Faded twin (prompt):** "Another shop sells the same supplies for $150, but the trip takes 4 hours instead of one.
  Cheaper?" Disclosure: "No: $150 + 4 x $25 = $250, against $225."
- **Interaction:** none.
- **Connective to 6:** Therefore an account that lists only receipts can show a profit where there is none.

### Scene 6. The books say profit; the comparison may not
- **New thing:** accounting profit vs economic profit.
- **Prose gist:** Mira's studio (illustrative figures, flagged): revenue $70,000, expenses $22,000, so the books show
  $48,000 profit (P11: accounts list tangible, measurable items such as wages and rent). She pays herself no salary
  (the input's small-business-owner case, P8). Her best alternative is a salaried job at $55,000 (illustrative).
  Economic profit subtracts that road not taken: $48,000 - $55,000 = -$7,000 (P12, computed). The books are not wrong;
  they answer a different question (how did the year go?) than the decision (is this the best use of my time?). Value
  is not only money (P5): if being her own boss is worth more than $7,000 a year to her, the studio is still her best
  road. Instruction line before the figure: "Set what the job would pay and what independence is worth to you, and
  watch the verdict:".
- **Figure (interaction 2, input-output figure):** a horizontal waterfall on one $ axis with a bold zero line:
  revenue (blue, 70,000) -> minus expenses (purple, 22,000) -> marker "accounting profit: $48,000" (ink) -> plus
  "independence" (blue, default 0, hidden at 0) -> minus "salary in best other job" (vermillion, default 55,000) ->
  marker "economic profit" (vermillion if negative, ink if positive), value printed. Bars proportional, zero baseline.
  - Inputs: slider "best other job pays" ($30,000-$80,000, step $1,000, default $55,000, vermillion knob); slider
    "being your own boss is worth, per year" ($0-$20,000, step $1,000, default $0, blue knob).
  - Output: economic profit recomputed; verdict sentence in a live region: "Keeping the studio leaves Mira $X better
    off than the job" / "The job would leave Mira $X better off" / "It's a tie: either road".
  - Computation: economic profit = 70,000 - 22,000 + independence - salary.
  - Default state: $55,000 / $0 -> "-$7,000: the job would leave Mira $7,000 better off". Shows the finding untouched.
  - Goal: "Find the job salary at which keeping the studio and taking the job are equally good." (Answer at
    independence $0: $48,000; the reacting line says: "That's the accounting profit: the books show what she'd need to
    earn elsewhere to break even.")
  - What it should make the reader think: the same books support either decision depending on the road not taken and
    on what she values; a profit on paper is not a reason to stay.
- **Details:** "Use your own numbers": two number fields (revenue, expenses) that replace 70,000 and 22,000. Noted:
  taxes, risk, and the job's own non-money pros and cons are left out (flagged simplification).
- **Connective to 7:** But Mira objects: "I've put $6,000 into this studio. I can't walk away from that."

### Scene 7. Money already spent sits before the fork
- **New thing:** why sunk costs drop out.
- **Prose gist:** Last year Mira spent $6,000 on her website and branding (illustrative). It cannot be recovered
  (P10; brand promotion is a standard example of a cost that cannot be recovered, C34). Voice M5 fairly: walking away
  feels like wasting it (the documented motive, C28; not cited on the page). But the $6,000 is gone on every road: if she keeps the
  studio, it is spent; if she takes the job, it is spent. Something that is the same on every road cannot make one
  road better than another (C12), which is why sunk costs "should not influence present or future ... decisions"
  (P10). Whatever she could still sell is not sunk: if her equipment would fetch money, keeping it costs her that
  amount, an implicit cost (C13: its premises are sourced, the step is reasoning; the prose says "it follows that",
  so the reader sees it as an inference, not a quoted fact). Callback in one sentence, no numbers: this is why the
  puzzle said the ticket "has no resale value".
- **Figure (contrasting cases):** two forks side by side, same $ axis, branches "keep the studio" and "take the job",
  drawn with the scene-6 default values (fixed, not linked to the sliders, so the picture is stable). Left, "counting
  only this year": studio branch ends at $48,000, job branch at $55,000; gap bracket "$7,000" in vermillion. Right,
  identical, with a grey hatched block "$6,000 already spent, can't be recovered" drawn before the decision point and
  both branch ends shifted left by $6,000 (studio $42,000, job $49,000); the gap bracket still "$7,000". Headline:
  "Already spent is on every road, so it cannot tip the choice."
- **Interaction:** none.
- **Connective to 8:** Therefore every cost question reduces to the same three checks.

### Scene 8. Price a choice by the road you don't take
- **New thing:** the synthesis and its limits.
- **Prose gist:** Cash on the road you take counts (explicit). The best road you don't take counts, once, whether
  cash moves or not (implicit, opportunity cost). Money behind the fork does not count (sunk). That is what the input
  means by efficient use of scarce resources (P4): an evening, an hour or a working life goes to its best use only if
  you compare it with the next best. Limit, stated: the values on roads not taken are estimates; you never get to see
  them, and they are your values, not market prices (P5). Opportunity cost is a way of comparing, not a number printed
  on anything.
- **Figure:** the fork as a labelled map, column width, no numbers: grey hatched block before the decision point
  "sunk: leave out"; purple bite on the chosen branch "cash you pay: count"; vermillion bar from the best other branch
  "best road not taken: count once"; other branches grey "the rest: ignore". Headline: "Price a choice by the best
  road you don't take."
- **Recall prompts (instead of a summary):** "Why is the cost of a free ticket not zero?" and "Why does money you
  have already spent not belong in the cost of a choice still open?" Each with a disclosure.
- **Closing blocks:** scope and simplifications list; sources (claims ledger rendered as a sources section with
  input passages and URLs); attribution and licence line for the Wikipedia excerpt (CC BY-SA 4.0); note that the
  quoted question is from Ferraro and Taylor (2005), adapted by them from Frank and Bernanke's textbook.

---

## 5. Claims ledger

"Input" = [input.md](input.md). Numbers verbatim from the source. "Added" = not in the input. Every added claim used on
the page was checked against its source on 2026-12-03 (Ferraro and Taylor re-read for C19-C22, C32-C33, C35); each
source has a `raw/` note in `raw/experiment-research/`. Status of the owner's rule "added claims sourced before
rendering, else flagged or dropped": all added factual claims on the page sourced; one reasoning step (C13) stays
visibly flagged as an inference in the prose; nothing dropped. Rows marked "analysis only" or "not used" are not on the
page.

| # | Claim on the page | Source | Status |
|---|---|---|---|
| C1 | OC is the value of the best alternative forgone; limited resources; mutually exclusive alternatives | P1 | input |
| C2 | Assuming the best choice is made, OC is the benefit of the second-best choice not enjoyed | P2 | input |
| C3 | "the loss of potential gain from other alternatives when one alternative is chosen" (NOAD) | P3 | input; not shown on the page (R7 default: one definition only) |
| C4 | OC relates scarcity and choice; aim: efficient use of scarce resources | P4 | input (page: "the point of thinking this way") |
| C5 | OC includes explicit and implicit costs; not only money: output forgone, lost time, pleasure, any benefit that provides utility | P5 | input |
| C6 | Explicit costs: direct, cash or physical transfer, out-of-pocket, have a dollar value; listed in a firm's accounts | P6 | input |
| C7 | Leaving work for an hour and spending $200 on office supplies: explicit cost $200; printer: amount paid to the repair technician | P7 | input, verbatim numbers |
| C8 | Implicit costs: OC of using resources one owns; hidden; not recorded for accounting; small business owner not taking a salary | P8 | input. Page omits "already occurred within a project" (conflicts with P10) and the depreciation sentence (unclear); "cannot be clearly identified" softened to "not on any account, often estimable" because P9 quantifies one. Inconsistencies recorded in 1.4 |
| C9 | Hourly rate $25: implicit cost $25 "that they could have earned instead"; printer: production time lost | P9 | input, verbatim numbers |
| C10 | Full cost of the supply run $225 | computed from C7 + C9; the summing of cash paid and value given up matches CORE's "economic cost", "The out-of-pocket cost of an action, plus the opportunity cost" (The Economy 1.0, glossary and section 3.3, https://books.core-econ.org/the-economy-v1/book/text/03.html#33-opportunity-costs, [note](../../../raw/experiment-research/core-econ-the-economy-3-3-opportunity-costs-and-glossary.md)) | added, computed; the summing rule sourced |
| C11 | Sunk costs: already incurred, cannot be recovered, should not influence present or future decisions | P10 | input |
| C12 | A sunk cost is the same on every branch, so it cannot change which branch is best | derived from C11 and the model in 1.6; stated as a principle in Wikipedia, "Sunk cost" (revision 1380727336), section "Bygones principle": costs incurred before a decision "have already been incurred no matter what decision is made", and by "cancellation" it is rational to disregard any state that "yields the same outcome regardless of one's choice", https://en.wikipedia.org/wiki/Sunk_cost ([note](../../../raw/experiment-research/wikipedia-en-sunk-cost.md)) | added, sourced (tertiary source; the article's primary references are not read). The article also records exceptions (reputation, private information); not relevant to Mira's personal choice, not on the page |
| C13 | Anything still recoverable (resale value) is not sunk; keeping it costs its resale value | premises sourced: a sunk cost is one that "cannot be recovered" (P10; Wikipedia "Sunk cost", lead, [note](../../../raw/experiment-research/wikipedia-en-sunk-cost.md)); implicit cost = opportunity cost of using what you own (P8); keeping and selling a good are alternative actions (CORE glossary, "reservation price": "keeping the good is the potential seller's reservation option", [note](../../../raw/experiment-research/core-econ-the-economy-3-3-opportunity-costs-and-glossary.md)). No source states the conclusion in these words | added explanation, **flagged** in prose as an inference ("it follows that"); not dropped because it carries the scene-7 callback to the puzzle's "no resale value" |
| C14 | Accounting profit reports fiscal performance from tangible, measurable items (wages, rent); OC not considered; does not "infer anything about relative economic profitability" | P11 | input |
| C15 | Economic profit includes OC to support decisions about allocation and reallocation | P12 | input |
| C16 | Mira, her studio figures ($70,000 revenue, $22,000 expenses, $48,000 accounting profit, $55,000 job, $6,000 website, independence value) | invented | illustrative numbers and persona (owner decision 3), tagged "illustrative" on the page; arithmetic computed |
| C17 | "Stay home" branch worth $0 net | invented | explanatory device, tagged in the figure |
| C18 | Net-value bookkeeping (value minus cash cost) for each branch | Ferraro and Taylor (C21); CORE glossary: opportunity cost is "the net benefit of the foregone alternative", https://books.core-econ.org/the-economy-v1/book/text/50-02-glossary.html ([note](../../../raw/experiment-research/core-econ-the-economy-3-3-opportunity-costs-and-glossary.md)) | added, sourced; convention, named on the page; contested (C24) |
| C19 | The concert question text (free Clapton ticket, no resale value; Dylan $40; willing to pay up to $50; no other costs; options $0/$10/$40/$50) | Ferraro and Taylor 2005, "Do Economists Recognize an Opportunity Cost When They See One? A Dismal Performance from the Dismal Science", Contributions in Economic Analysis & Policy, https://doi.org/10.2202/1538-0645.1469; full text read from https://mirror.explodie.org/ferrarotaylorbep.pdf (manuscript version); adapted by the authors from Frank and Bernanke's textbook | added, sourced (verbatim question) |
| C20 | 199 respondents, PhD economists and PhD students, at the 2005 ASSA meetings in Philadelphia; $0: 50 (25.1 %), $10: 43 (21.6 %), $40: 51 (25.6 %), $50: 55 (27.6 %); "The correct answer, $10, was the least popular" | same, survey design section and Table 2 (re-read 2026-12-03). Robert H. Frank, "The Opportunity Cost of Economics Education", New York Times, 1 September 2005 (copy at https://www.viet-studies.com/kinhte/Econ_OpCost_NYT.pdf, read in full in RB1; the copy returned an empty file on 2026-12-03) reports the same 21.6 % and "almost 200" respondents | added, sourced, verbatim numbers. Scene 1 wording corrected at the owner review: "PhD economists and PhD students at the 2005 ASSA meetings", not "their 2005 annual meetings" (the source does not say "annual") |
| C21 | $10 is the net benefit forgone: $50 benefit minus $40 cost of the Dylan concert | same, p. 3 ("the net benefit forgone") | added, sourced |
| C22 | Reasons per wrong answer: $50 "only the willingness to pay to see Dylan was relevant"; $40 "conflate the cost of the ticket to see Dylan with the opportunity cost"; $0 "no opportunity cost if the Clapton concert was free" | same, p. 4 | added, sourced; the authors' interpretation from conversations, said so on the page |
| C23 | Undergraduates: 7.4 % correct with a prior economics course, 17.2 % without (358 students, first week of an introductory course); 7 of 9 introductory textbooks do not give enough to answer the question | same, pp. 9-10 | added, sourced (details box and analysis only) |
| C24 | Some economists argue the question is ambiguous: Potter and Sanders show "every answer to the multiple-choice question is defensible" under alternative accounting methods | Potter and Sanders 2012, Southern Economic Journal 79(2), 248-256, https://doi.org/10.4284/0038-4038-2011.218; **abstract only** (via OpenAlex; no open copy found in RB1); context: Journal of Economic Education 47(1) 2016 symposium (Parkin and comments), read only via a secondary summary; [raw note](../../../raw/experiment-research/potter-sanders-2012-and-jee-2016-opportunity-cost-definition-dispute.md) | added, sourced (abstract level); contradiction with C20-C21 recorded on the page, not resolved |
| C25 | The same optimal decision follows "either on the basis of explicit costs alone, or on the more standard procedure of combining explicit costs and implicit (or opportunity) costs"; OC "not a simple concept but a difficult one" | O'Donnell 2009, "The Concept of Opportunity Cost: Is It Simple, Fundamental or Necessary?", Australasian Journal of Economics Education 6(1), 21-37, https://opus.lib.uts.edu.au/bitstream/10453/17209/1/2010006302OK.pdf | added, sourced (full text read); supports the "count each piece once" rule |
| C26 | Consumers often fail to generate the alternatives a purchase displaces; cues to consider OC reduce purchase rates | Frederick, Novemsky, Wang, Dhar and Nowlis 2009, "Opportunity Cost Neglect", Journal of Consumer Research 36(4), 553-561, https://doi.org/10.1086/599764; **abstract** (via OpenAlex) and press release (ScienceDaily, 12 May 2009, https://www.sciencedaily.com/releases/2009/05/090512102558.htm); full paper not read (repository copy blocked in RB1); [raw note](../../../raw/experiment-research/frederick-2009-opportunity-cost-neglect-and-thaler-1980-out-of-pocket.md) | added, sourced (analysis only; not on the page: R4 default keeps the economists' hook) |
| C27 | Stereo anecdote ($1,000 vs $700 and "$300 worth of CDs") | Yale SOM news post, 9 December 2009, https://som.yale.edu/news/2009/12/another-shopping-tip-consider-opportunity-costs (secondary) | not used on the page (R4 default) |
| C28 | Sunk cost effect: people continue or choose because of money already spent; motive: not wanting to appear wasteful | Arkes and Blumer 1985, "The psychology of sunk cost", Organizational Behavior and Human Decision Processes 35(1), 124-140, https://doi.org/10.1016/0749-5978(85)90049-4; original **not fetched** (host failed in RB1); theater and ski-trip studies read as described in Arkes and Ayton 1999, Psychological Bulletin 125(5), 591-600 (full text); [raw note](../../../raw/experiment-research/arkes-blumer-1985-sunk-cost-via-arkes-ayton-1999.md) | analysis only (M5 status); share and sample details of the 1985 studies (unverified); not shown on page |
| C29 | Opportunity cost treated as a threshold concept in economics education; OC scores barely changed over a semester (3.58 to 3.68 of 5); a TEL item offers "money cost" as an option | Shanahan, Foster and Meyer, "Operationalising a Threshold Concept in Economics: A Pilot Study Using Multiple Choice Questions on Opportunity Cost", International Review of Economics Education 5(2), https://www.economicsnetwork.ac.uk/iree/v5n2/shanahan.pdf (full text read; year not printed in the PDF); [raw note](../../../raw/experiment-research/shanahan-foster-meyer-opportunity-cost-threshold-concept-mcq.md) | analysis only |
| C30 | Reader persona, wrong-model voices, the fork metaphor, "receipt / no receipt" framing, faded-twin shop (4 hours, $150) | invented | explanatory devices |
| C31 | Out-of-pocket costs are felt as losses and weigh more than opportunity costs, felt as forgone gains (Mr. H mows his own lawn rather than pay $8, would not mow a neighbour's for $20) | Thaler 1980, "Toward a positive theory of consumer choice", Journal of Economic Behavior & Organization 1(1), 39-60, **not read**; account and quotation in the Scientific Background on the 2017 Economics Nobel, https://www.kva.se/app/uploads/2017/10/scibackeken17.pdf; [raw note](../../../raw/experiment-research/frederick-2009-opportunity-cost-neglect-and-thaler-1980-out-of-pocket.md) | analysis only (M4 status); not on the page |
| C32 | Reworded as "what is the minimum amount (in dollars) you would have to value seeing Eric Clapton for you to choose his concert?", 15 of 34 respondents (44 %) answered correctly, significantly more than 21.6 % (chi-square 7.87, p = 0.005); a little over half of the 34 were ASSA participants, the rest from economics departments at three PhD-granting universities in Georgia | Ferraro and Taylor 2005, pp. 7-8 (re-read 2026-12-03); [note](../../../raw/experiment-research/ferraro-taylor-2005-and-frank-2005-clapton-dylan-survey.md) | analysis only (item framing, see [items.md](items.md)); not on the page |
| C33 | Some economists call $50 the "gross" opportunity cost (as opposed to the "net" $10) | Ferraro and Taylor 2005, p. 7: colleagues proposed that $50 choosers "were focused on the 'gross' opportunity cost as opposed to the 'net' opportunity cost"; the authors reply that this cannot explain the $40 and $0 answers (re-read 2026-12-03); [note](../../../raw/experiment-research/ferraro-taylor-2005-and-frank-2005-clapton-dylan-survey.md) | added, sourced (scene 4 prose); was in the storyboard without a ledger row |
| C34 | Spending on a brand (Mira's website and branding) is a standard example of a cost that cannot be recovered, i.e. sunk | Wikipedia, "Sunk cost" (revision 1380727336): "A common example of a sunk cost for a business is the promotion of a brand name"; such marketing costs "cannot normally be recovered", https://en.wikipedia.org/wiki/Sunk_cost ([note](../../../raw/experiment-research/wikipedia-en-sunk-cost.md)) | added, sourced (scene 7); the $6,000 itself stays illustrative (C16) |
| C35 | Reference line at 25 %: what four options would each get if everyone had guessed at random | computed (1 in 4); the authors write that the economists' answers "appear to be randomly distributed across possible answers" (Ferraro and Taylor 2005, p. 3, re-read 2026-12-03); [note](../../../raw/experiment-research/ferraro-taylor-2005-and-frank-2005-clapton-dylan-survey.md) | added, computed; the label says "if everyone had guessed", not that they guessed (the pre-test respondents said they had not guessed, p. 6) |

---

## 6. Medium and tooling

- **Format:** one self-contained HTML file, no network requests, no libraries. Inline SVG for all figures, vanilla JS
  for the two interactions and the optional own-numbers fields (about 120 lines expected). No KaTeX: the one formula
  (max over other branches) sits in a details box as HTML with `<var>`. Numbers formatted with `Intl.NumberFormat`
  (en-US, $).
- **Page system:** the shared experiment page system, `../shared/page-system.css` and `../shared/fonts.css`, inlined
  with `../shared/inline.py`, starting from `../shared/template.html` (see `../shared/README.md`; it has the prediction
  panel component). Font: **Literata, embedded** (owner answer G3; SIL OFL, credited in the template footer). Tokens
  unchanged from the shared file (ground #F8F8F8, ink #444444, `--measure` 33rem, leading 1.6). Bound hues: `--c1` blue = value an option
  gives you; `--c4` reddish purple = cash paid (explicit); `--c2` vermillion = value given up (opportunity / implicit),
  also `--accent`; `--context` grey for unchosen branches, sunk block (hatched) and context bars; `--scaffold` for axes
  and slider tracks. At most three bound hues per view. Width classes: scenes 2, 3 narrow; 1, 5, 8 column; 4, 6, 7 wide.
- **Register and variation axis:** precise vector register (these are bookkeeping figures). The page's one deliberate
  variation: **every figure is the same fork**, decision point left, branches right, values on one horizontal money
  axis, so the reader learns one picture and reads every scene through it.
- **Banned defaults:** no hero gradient, no card grid, no drop shadows, no emoji, no coin or dollar-bill clip art, no
  animated counters, no pie charts, no cream-and-terracotta palette, no Inter.
- **Reader prompts (owner answer G11: this page keeps them):** the scene-1 prediction (interaction 1), the scene-3
  self-explanation prompt, the scene-5 faded twin and the two scene-8 recall prompts, each answered in a disclosure. No
  other quiz or "check yourself" element. None of them may break the freeze constraints at the top of section 4.
- **Motion:** none required. Slider updates redraw instantly. Any added transition only under
  `prefers-reduced-motion: no-preference`.
- **Accessibility:**
  - Every figure is a `<figure>` with SVG `role="img"`, short `aria-label`, a visible long description in a
    `<details>` in fixed order (type and gist, frame, facts, pattern), and the claim in the caption, kept separate
    ([layered figure description](../../../wiki/patterns/layered-figure-description.md)). Draft short alts: S1 "Bar
    chart: economists' answers, $0 25.1 %, $10 21.6 %, $40 25.6 %, $50 27.6 %"; S2 "Decision fork for one evening:
    Dylan nets $10, staying home $0, Clapton's value unknown"; S3 "Same fork: choosing Clapton costs the $10 Dylan
    would have left you"; S4 "Four forks, each answer's reading of the problem"; S5 "Stacked bar: $200 paid plus $25
    not earned, $225 in total"; S6 "Waterfall: revenue to accounting profit $48,000 to economic profit"; S7 "Two forks,
    with and without $6,000 already spent; the gap between studio and job stays $7,000"; S8 "Fork map of what counts".
  - Data tables for scenes 1, 5 and 6 (current values).
  - Interaction 1: native `<button>`s in a `fieldset` with `legend`; reveal in an `aria-live="polite"` region;
    works without JS via `<details>`.
  - Interaction 2: native `<input type="range">` with `<label>`, `aria-valuetext` ("55,000 dollars"), arrow-key
    steps of $1,000; verdict sentence in an empty-at-load `role="status"` region with `aria-atomic="true"`. Hit area
    at least 40 px. Own-numbers fields: `<input type="number" inputmode="numeric">` with labels.
  - Colour never the only cue: every coloured segment carries its text label ("paid", "given up", "already spent");
    sunk block also hatched.
  - Contrast: text 4.5:1, marks 3:1 (token values on the pattern page).
  - Reflow at 320 px: scene 4 panels stack two by two; waterfall labels move above bars instead of shrinking below 12 px.

---

## 7. Self-check against the quality rubric (plan stage)

| ID | Criterion | Verdict | Note |
|---|---|---|---|
| A1 (G) | Finding worth showing | pass | one sentence with verbs; adds the fork picture the input lacks |
| A2 | Named reader | pass | persona invented; kept by the owner (G1 and question 1, defaults) |
| A3 | Form matches need | pass | understanding content; applied prompts stay small |
| A4 | Novelty | doubt | decision trees and "road not taken" framings are common (unverified); novelty is the sunk-cost-before-the-fork picture and the use of documented wrong answers as structure |
| B1 | Motivating opening | pass | prediction on a free ticket |
| B2 | Micro-motivation | pass | connectives state why each scene follows |
| B3 | Causal spine | pass | but/therefore written for every transition |
| B4 | Concrete before abstract | pass | concert numbers before definition; supply run before explicit/implicit; formula only in details |
| B5 | One new thing per step | doubt | scene 4 treats three wrong answers at once (one idea: miscounting, three cases); scene 6 brings accounting vs economic profit and non-money value together |
| B6 | Misconception confronted | pass | M1 (1, 3), M2 and M3 (4), M4 (5, 6), M5 (7) |
| B7 | Focused | doubt | three example worlds (concert, supply run, studio); the fork is meant to hold them together; check with the simulated reader |
| B8 | Rediscoverable | pass | "you can only take one road, so you lose the best other one" is a move the reader can make |
| C1 | Core ideas have figures | pass | every scene |
| C2 | One idea per figure | pass | removal test plausible; recheck the scene 5 sorting table (could be prose) |
| C3 | Form fits relation | pass | shares -> bars; options -> fork with bars on one axis; part-whole -> stacked bar, waterfall; invariance -> aligned pair |
| C4 | Emphasis on the point | pass | vermillion reserved for the value given up in every figure |
| C5 | Words at the parts | pass | direct labels, finding headlines |
| C6 (G) | Graphical integrity | doubt | Clapton's unknown value must not be drawn as a length (hatched outline with "?", no scale); waterfall needs a visible zero; scene 1 reference line at 25 % is "random guessing", which the source states ("appear to be randomly distributed") |
| C7 | Diagram stands alone | pass | typed titles, labelled segments, one level per figure |
| C8 | Consistent colour vocabulary | pass | three bound hues, fixed roles, also in prose |
| D1 | No seductive details | doubt | "most economists missed it" could read as gloating or as trivia; it is kept because the wrong answers are the content; the undergraduate figures go to a details box |
| D2 | Jargon handled | pass | four terms, each defined at first use; "historical cost", "utility" avoided or glossed |
| D3 | Bounded analogy | pass | no analogy; the fork's limit (values on untaken roads are estimates) stated in scene 8 |
| D4 | Realistic examples | doubt | the concert question is admittedly "contrived" (Ferraro and Taylor's own word); Mira's figures are illustrative; the supply run is from the input |
| D5 | Personal voice | pass (to check in render) | |
| D6 | Concise | pass | eight scenes, about 10 minutes |
| E1 | Interaction buys thinking | pass | 1 = prediction, 2 = goal and own case; both defaults carry the point |
| E2 | Explanation, not just output | pass | the waterfall shows where the gap comes from, not only the verdict |
| E3 | Motion only for change | pass | no motion |
| E4 | Generative activity | pass | prediction, self-explanation prompt, faded twin, recall prompts |
| F1 (G) | Claims traceable | pass | ledger C1-C35, every added claim on the page sourced or flagged (C13); numbers to be matched automatically in step 6 |
| F2 | Simplifications flagged | pass | scope line, "illustrative", convention named, simplifications in scene 6 details |
| F3 | Limits stated | pass | convention dispute (scene 4), estimates and personal values (scene 8), taxes and risk left out (scene 6) |
| G1-G5 | Craft and accessibility | not yet checkable | specified in section 6 |
| H1-H3 | Outcome | not yet checkable | items frozen in `items.md` (2026-12-03); liking measured separately |

### Questions for the owner's review (all answered or defaulted, 2026-12-03)

- **R1 Research on learning success.** Answered (G8): RB1-RB3 as planned. RB1 done: six notes under
  `raw/experiment-research/` and the concept page
  [opportunity-cost misconceptions](../../../wiki/concepts/opportunity-cost-misconceptions.md); full texts of Potter and
  Sanders 2012, Frederick et al. 2009 and Arkes and Blumer 1985 still not obtained; the Test of Economic Literacy has
  opportunity-cost items but no response shares were found; no teaching comparison on the net/gross confusion found;
  no pre/post on the same item (section 3 history). Results in section 1.5 and `items.md`.
- **R2 Reader.** Default (G1 and question 1): Mira, studio against a salaried job.
- **R3 Convention.** Default (question 2): the main line teaches the net convention ($10); the dispute stays in the
  scene-4 details box.
- **R4 Hook.** Default (question 3): the economists' answers (2005) open the page; the stereo anecdote (C27) stays
  unused.
- **R5 Currency.** Default (question 4): dollars.
- **R6 Own-numbers fields.** Default (question 5): kept, as part of interaction 2.
- **R7 Definitions shown.** Default ("wie im Plan"): one definition (P1) only; NOAD (P3) not shown.
- **R8 Font.** Answered (G3): one freely licensed text font embedded; Literata from the shared page system.
- **Added claims.** Answered ("Zusatzbehauptungen vor dem Rendern belegen"): sourced; C13 stays flagged as an
  inference; see section 5.

---

## 8. Owner review (2026-12-03): changes and reasons

Each change is a training case for the automatic plan critic (README section 1, purpose 3; category as in README
section 8). Source of the answers: [review sheet](../review-sheet.md#entscheidungen-des-owners-2026-12-03) and the
summary in [owner decisions](../../../wiki/syntheses/owner-decisions.md#first-experiment-plan-review-2026-12-03).

| # | Change | Owner answer | Category | Reason |
|---|---|---|---|---|
| 1 | Variant confirmed: with prediction prompt; scene-1 prediction, scene-3 self-explanation prompt, scene-5 faded twin and scene-8 recall prompts all kept; a "reader prompts" rule added to section 6 | G11 | pattern choice | this is one of the two prompted pages; keeping every prompt keeps the two variants cleanly apart (the no-prompt pages drop all prompts, not only the prediction) |
| 2 | Scene-1 reveal: one "why is it different?" line for each wrong pick; the reader's pick stays ringed in the chart; the pick is logged | G8 (RB2 results) | pattern choice | RB2: predicting helped when the gap between guess and data was shown in the figure (Kim et al. 2017), not as text alone |
| 3 | Scene-1 wording "199 economists at their 2005 annual meetings" corrected to "199 PhD economists and PhD students at the 2005 ASSA meetings in Philadelphia" | "Zusatzbehauptungen" | factual error | re-read of the source: it says neither "annual" nor that all were economists with a PhD |
| 4 | Added claims sourced: C12 (Wikipedia "Sunk cost"), C18 and the summing rule of C10 (CORE *The Economy*); new rows C33 ("gross", in the storyboard without a row), C34 (brand spending as sunk), C35 (the 25 % line); two new `raw/` notes | "Zusatzbehauptungen" | factual error (prevention) | owner rule; the plan had three explanation claims without an outside source and two storyboard claims without a ledger row |
| 5 | C13 (keeping something saleable costs its sale value) kept but worded on the page as an inference ("it follows that"), with its premises sourced | same | factual error (prevention) | no source states the conclusion in these words; dropping it would cut the scene-7 callback to the puzzle |
| 6 | Misconception table with evidence status; the pro-rated-fee model dropped; the sum and "needs own value" ideas coded in the open answer only | G8 (RB1 results) | wrong finding (misconception list) | RB1: only M1-M5 documented; scored distractors should stand for documented models |
| 7 | Items frozen and moved to `items.md` with the RB1 distractor proposals (former section 3.7), the RB2 proposals (new numbers where an item repeated the prediction's numbers; prompt-proximity tags) and the RB3 proposals (pilot free-text reason tier, crowd confidence rating, specification grid); item-level details in its change log, kept out of this plan because the renderer gets it | G8, G10 (default "passt") | other | RB1-RB3 proposals; the item rule "numbers and cases differ from the page's", which one item broke |
| 8 | Freeze constraints on the page (top of section 4, so the renderer gets them): no alternative-price change, no resale numbers, no prepaid event, no savings in Mira's figures | none (freeze consequence) | other | each would teach an item's answer directly |
| 9 | Font: system fonts / IBM Plex replaced by the shared page system with Literata embedded | G3 | other | owner answer; shared system already built for all four pages |
| 10 | Defaults kept, no change: Mira (question 1), net convention with dispute in a details box (2), economists' hook (3), dollars (4), own-numbers fields (5), one definition (R7), baseline in page layout (G5), add-on not run (G6) | defaults | - | unanswered questions count as pre-filled |
| 11 | Measurement scope: pilot with 5 readers from the owner's circle plus simulated readers; crowd round and its no-text group decided after the pilot | G4/G7, G9 | other | the items' no-text checks depend on the crowd round; until then the pilot ceiling rule applies (`items.md`) |

Open items for the owner (do not block rendering): the CORE textbook (C10, C13, C18) is CC BY-NC-ND and the Wikipedia
"Sunk cost" article CC BY-SA; the `raw/` notes hold facts and short quotes only, and no text from either goes into the
generator's context beyond the facts in this plan. Full texts of Potter and Sanders 2012 and Arkes and Blumer 1985 are
still missing (C24, C28; both analysis or details-box level).
