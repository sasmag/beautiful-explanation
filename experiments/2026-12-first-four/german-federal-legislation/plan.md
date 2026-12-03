Status: awaiting owner review - not rendered. Section 3 (comprehension check) revised on 2026-12-03 to the
measurement protocol in [../README.md](../README.md); the revision note is at the top of section 3.

# Plan: Who can stop a German federal law? (Bundestag, Bundesrat, mediation committee)

Pipeline steps 1-4 of the [text-to-explanation pipeline (DRAFT)](../../../wiki/processes/text-to-explanation-pipeline.md),
applied to [input.md](input.md) (English Wikipedia, "German Bundesrat", section "Tasks > Legislative process",
revision 1388741912, 582 words, CC BY-SA 4.0). Planned 2026-12-03 under the
[owner decisions](../../../wiki/syntheses/owner-decisions.md): single-file HTML, static first, at most one or two
interactive elements; explanatory devices may be invented, new facts are sourced or visibly flagged "added"; the
owner reviews this plan before anything is rendered; comprehension and liking are scored separately.

Sources fetched for this plan in addition to the input (all on 2026-12-03, fetched in full unless stated):

| Key | Source | Used for |
|---|---|---|
| IN | [input.md](input.md) = https://en.wikipedia.org/wiki/German_Bundesrat, section "Legislative process". The Wikipedia section carries a "one source" maintenance tag (seen in the wikitext). | the main line |
| GG | Basic Law, official English translation, version including the amendment of 22 March 2025: https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html (Art. 51, 52, 76, 77, 78, 79, 82, 121) | checking the input; added facts |
| BR | Bundesrat, "Distribution of votes", effective 2026.11.16: https://www.bundesrat.de/EN/organisation-en/stimmenverteilung-en/stimmenverteilung-en-node.html | 69 votes, 35 and 46 |
| WP | Same Wikipedia article outside the input section (table "Current distribution of votes"; section on voting): https://en.wikipedia.org/wiki/German_Bundesrat | votes per state; en-bloc voting |
| WPde | German Wikipedia, "Vermittlungsausschuss": https://de.wikipedia.org/wiki/Vermittlungsausschuss (the joint rules of procedure it cites could not be fetched: connection reset on gesetze-im-internet.de/vermag) | 16 + 16 members |

No `raw/` notes were written for GG, BR, WP and WPde when the plan was written. Research block RB1 (2026-12-03) added
them under `raw/experiment-research/`: [GG](../../../raw/experiment-research/basic-law-english-translation-2025.md),
[BR](../../../raw/experiment-research/bundesrat-de-votes-and-voting-pages-2026.md),
[WP](../../../raw/experiment-research/wikipedia-en-german-bundesrat-outside-input.md),
[WPde](../../../raw/experiment-research/wikipedia-de-vermittlungsausschuss.md), and the joint rules of procedure of
the mediation committee, which RB1 could fetch ([GO-VA](../../../raw/experiment-research/vermittlungsausschuss-joint-rules-of-procedure-1951.md),
https://www.gesetze-im-internet.de/btbrggo/BJNR301030951.html, § 1: 16 members from each chamber).

---

## 1. Analysis record

### 1.1 Sections and explanation types

| Input passage | Type | Reader need |
|---|---|---|
| P1 "The Bundesrat is one of three constitutional bodies ... before the Bundestag can deal with it." (initiative, statement deadlines) | procedural, several actors | understanding (who hands what to whom), with a reference layer (deadlines) |
| P2 "If the Bundestag adopts a bill ... two-thirds majority." (approval bill vs objection bill, override) | contrastive + procedural | understanding: which path, and why the paths differ |
| P3 "The two variants differ significantly ... no majority is formed against them." (voting rule, abstention) | mechanistic / justificatory (a rule system that produces an asymmetry) | understanding; this is the finding |
| P4 "Under no circumstances can the Bundesrat amend a bill ... abbreviated legislative procedure)." (mediation committee) | procedural | understanding |
| P5 "One important difference ... majority in the chamber has changed in the meantime." (contrast with an upper house) | contrastive (why P rather than Q) | understanding; addresses a misconception |

No how-to or tutorial content: nobody reading this page will introduce a bill. Reference details (deadlines in weeks,
who may call the committee) go into a details layer ([main line plus details](../../../wiki/patterns/main-line-plus-details.md)).

### 1.2 Core insight (so-what gate: passed)

**Question:** Once the Bundestag has passed a bill, who can still stop it, and how?

**Core insight (one sentence):** The Bundesrat can never rewrite a bill, but because every Bundesrat decision needs
35 of all 69 votes and split state coalitions must abstain, it *kills* an approval bill merely by failing to find
35 votes in favour, while it *cannot even object* to an objection bill unless 35 votes actively oppose it, and even
then the Bundestag can overrule it.

Short form for the page headline: *For some bills, silence in the Bundesrat means no; for the rest, silence means yes.*

This is more than a restatement of the topic: it is the non-obvious consequence of a counting rule, and the input
itself names it as the point ("for approval bills, a majority must be present in the Bundesrat, while for objection
laws, it is sufficient if no majority is formed against them").

### 1.3 Named reader

- **Who:** an English-speaking adult who follows news about Germany but did not grow up with its institutions: an
  international student, an expat professional, a journalist or analyst new to the German beat (assumption: a
  plausible audience for an English page on this topic).
- **Prior knowledge:** knows what a parliament, a majority, a coalition government and a federal state are; carries
  a two-chamber model from the US Congress or the UK Parliament; has seen "Bundestag" and probably "Bundesrat" in
  headlines; does not know the Basic Law. Start level 2/10.
- **Goal:** read a headline such as "Bundesrat blocks law" or "bill goes to the mediation committee" and say what can
  still happen next and who can still stop it. Target level 6/10.
- **Time:** 10-15 minutes, on desktop or phone.
- **Why they care:** German news routinely reports Bundesrat votes as decisive; without the counting rule these
  headlines are unreadable (assumption).

### 1.4 Unpacked implicit terms (curse of knowledge)

| Term in the input | What the expert leaves implicit | Page treatment |
|---|---|---|
| Bundestag | the directly elected federal parliament | defined at first use (added; general knowledge, flag not needed? see owner question 7) |
| Bundesrat | not elected; members of the 16 state governments; a state "delegation" = that government's members (BR, GG Art. 51(1)) | defined at first use, scene 2 and 5 |
| federal government | chancellor and ministers | one clause |
| state / Land, "states" | 16 states; the input never says how many | scene 5 |
| statement | a non-binding comment, not a vote | one clause, scene 2 |
| urgent bill | the government declares it urgent; shortens the waiting time | details layer |
| approval bill / approval law | the input uses both words for one thing | page uses **approval bill** only; German term *Zustimmungsgesetz* once in brackets |
| objection bill / objection law | same | page uses **objection bill** only; *Einspruchsgesetz* once |
| "majority of all possible votes (currently 35 out of 69)" | the threshold is counted against all 69, not against votes cast; this is why abstaining equals no | scene 5, the key move |
| delegation must abstain | a state's votes are cast as one block (GG Art. 51(3)); coalition practice decides yes/no/abstain (WP) | scene 5 |
| "majority of its members (Chancellor majority)" | more than half of *all* members of the Bundestag, not of those present (GG Art. 121) | scene 8 |
| two-thirds majority (Bundesrat) | 46 of 69 votes (BR) | scene 8 |
| two-thirds majority (Bundestag override) | of votes cast, and at least a majority of all members (GG Art. 77(4)) | scene 8, flagged added |
| mediation committee | equal numbers from both chambers (input); 16 + 16 (WPde) | scene 7 |
| "abbreviated legislative procedure" | the amended version is voted on again without a full new procedure | details layer |
| bicameral legislature / upper house | a second chamber that can shape bills (the reader's model) | scene 3, voiced as the reader's expectation |

### 1.5 Likely misconceptions of this reader

Status column added on 2026-12-03 by research block RB1 (README section 4). Values: **documented** (with source and
population), **plausible only** (no study of the belief found; related evidence named), **not found** (searched,
nothing found). Evidence is summarised in
[Bundesrat and second-chamber misconceptions](../../../wiki/concepts/bundesrat-and-second-chamber-misconceptions.md);
the search is recorded in [this note](../../../raw/experiment-research/second-chamber-misconceptions-search-2026-12-03.md).
**No misconception on this list is documented as a measured belief**: no study with belief data on the Bundesrat or
on second chambers was found for any population. "FAQ Qn" refers to the Bundesrat's list of the 35 questions it is
asked most ([note](../../../raw/experiment-research/bundesrat-35-questions-faq.md)), which shows what people ask, not
what they believe. Row M6 was added by RB1 as a candidate for the open-answer codes, not as a new scene.

| ID | Wrong model (as the reader would say it) | RB1 status | Evidence (RB1, 2026-12-03) | Where it fails | Scene |
|---|---|---|---|---|---|
| M1 | "The Bundesrat is a senate: it debates and amends bills and sends its version back." | **plausible only** | No belief data. Expert contrast: the Bundesrat is a deliberate alternative to the US "Senatsmodell", chosen again against it in 1949 ([Lehmbruch 2009](../../../raw/experiment-research/lehmbruch-2009-der-bundesrat.md)); English Wikipedia's lead calls it only a "distant resemblance to an upper house" and its unreferenced "Criticism" section reports "frequent suggestions" of a US-style elected senate ([WP note](../../../raw/experiment-research/wikipedia-en-german-bundesrat-outside-input.md)). The input itself contrasts it with "an upper house in a true bicameral legislature" | the Bundesrat votes only on the Bundestag's text (IN P5); the text changes only through the mediation committee (GG Art. 77(2); GO-VA § 10) | 3, 7 |
| M2 | "Abstaining is neutral; 31 yes and 0 no should pass." | **plausible only** | No belief data. The Bundesrat pre-empts it: "it is not possible to adopt a 'neutral stance' by abstaining", and the effect "depends on the wording of a particular point put to the vote" ([BR note](../../../raw/experiment-research/bundesrat-de-votes-and-voting-pages-2026.md)); FAQ Q15 ("Gegenstimmen und Enthaltungen ... die gleiche Wirkung"). That the institution warns against it suggests it meets the error (assumption) | 35 of all 69 votes are needed (GG Art. 52(3); BR) | 1, 5, 6 |
| M3 | "The Bundesrat has one kind of power": it can veto any law, or it is only advisory. | **plausible only** (asked frequently) | FAQ Q7 "Kann der Bundesrat Gesetze verhindern?" is among the 35 most frequent questions; the answer is "Das kommt darauf an". No belief data on which of the two wrong forms people hold | the bill type decides (IN P2; GG Art. 77, 78) | 4, 6 |
| M4 | "Majority means majority of those voting." | **not found** | Nothing found on this rule for any population. US civics surveys (Annenberg) ask how a veto is overridden, i.e. the two-thirds threshold, not members versus present; seen as search snippets only, no figures used | GG Art. 77(4), 121: a majority of all Members | 8 |
| M5 | "Delegates vote individually, by party; a split state's votes cancel out." | **plausible only** (asked frequently) | FAQ Q18 "Dürfen die Länder ihre Stimmen in Ja und Nein aufteilen?" and Q3 (is the state opposition represented?) are among the most frequent questions. A real split vote: Brandenburg 2002, after which the Constitutional Court held its votes were not consent ([note](../../../raw/experiment-research/bverfg-2002-immigration-act-split-vote.md)); that is conduct of politicians, not a lay belief | GG Art. 51(3): votes only as a unit; a split coalition abstains (WP; IN) | 5 |
| M6 | "The Bundesrat is elected" or "its members are chosen like MPs." (added by RB1) | **plausible only** (asked frequently) | FAQ Q1 "Wer sitzt eigentlich im Bundesrat?" is the first of the 35; bundesrat.de: "'Elections to the Bundesrat' simply do not exist" | GG Art. 51(1): members of the state governments | 2, 9 |

The transfer of any of this to the named reader (an English-speaking newcomer) remains (assumption): the FAQ comes
from German-speaking enquirers, and no source speaks about readers with a US or UK model. The human no-text group
and the open answer W (section 3.3) are the first test of these misconceptions for this reader. Distractor
consequences are proposed in section 3.7.

### 1.6 Extracted model: simulatable (a small rule system)

The voting part is a set of counting rules that can be computed exactly; the process part is a fixed route with
branches. Rules, with source:

```
Bundesrat
  states s = 1..16, weight w(s) in {3,4,5,6}, sum w = 69               (WP table; BR total; GG 51(2))
  each state casts its w(s) votes as one block: for / against / abstain (GG 51(3))
  practice: a state votes for or against only if its governing coalition agrees, else abstains (WP; IN)
  any Bundesrat decision passes iff votes FOR THE MOTION >= 35          (GG 52(3); BR "35 votes"; IN)
  position of state s on the bill: supports | opposes | split

Approval bill
  motion = "consent";  consent iff sum w(supports) >= 35                 (IN; GG 52(3))
  no consent -> mediation committee may be called (Bundesrat, Bundestag or government) (GG 77(2); IN "often")
             -> amended version must pass Bundestag, then Bundesrat (>= 35) (IN; GG 77(2))
             -> otherwise the bill fails

Objection bill
  Bundesrat may call mediation committee within 3 weeks; may object only after that, within 2 weeks (GG 77(2),(3))
  motion = "object";   objection iff sum w(opposes) >= 35                 (IN; GG 52(3))
  no objection -> becomes law                                            (IN; GG 78)
  objection with 35..45 votes -> Bundestag overrides with > 1/2 of ALL its members              (IN; GG 77(4), 121)
  objection with >= 46 votes  -> override needs 2/3 of votes cast AND > 1/2 of all members      (IN "two-thirds"; GG 77(4) adds the second part)

Split coalitions (abstain) therefore count AGAINST the bill in an approval vote and AGAINST the objection in an
objection vote.
```

The bill-type criterion ("directly affects the states or they would have to participate in its enforcement") is
taken from the input as a rule of thumb; the precise legal test was not checked and is flagged as a simplification.

### 1.7 Checking the input against the Basic Law: differences found

Recorded here, not silently resolved; each becomes a flag on the page or an owner question.

| # | Input says | GG says | Plan |
|---|---|---|---|
| D1 | Bundesrat may respond "within six weeks or within three weeks if the government considers the bill to be urgent" | the comment period is six weeks; for a bill declared "particularly urgent" the government "may submit the bill to the Bundestag after three weeks ... even if it has not yet received the Bundesrat's comments" (Art. 76(2)) | details layer phrased so both are true: "the Bundestag can take the bill up after six weeks, or after three if the government declares it urgent"; footnote to GG |
| D2 | an objection bill "becomes a law if the Bundesrat does not object to it within 14 days" | the Bundesrat may object "once proceedings under paragraph (2) of this Article are completed" (the mediation committee, demanded within three weeks), then "within two weeks" (Art. 77(2),(3)); Art. 78 lists both failures to act | **owner question 1**: draw the GG route (mediation committee before any objection) with an "added" flag, recommended |
| D3 | "the matter is often referred to the so-called mediation committee" (passive) | the Bundesrat may demand it for any bill; for bills needing consent the Bundestag and the federal government may too (Art. 77(2)) | added, flagged |
| D4 | override of a two-thirds objection needs "a two-thirds majority" | "a two-thirds majority, including at least a majority of the Members of the Bundestag" (Art. 77(4)) | added, flagged, details layer |
| D5 | (no number of members of the mediation committee) | not in GG; WPde: 16 from each chamber | added, flagged, sourced to WPde (secondary) |

### 1.8 Opportunity scan (what needs a figure)

- **Process with several actors** (P1, P2, P4): who hands the bill to whom, in which order, with branches and one
  loop. -> a swimlane that is built up scene by scene.
- **Comparison** (P2, P3): the same Bundesrat vote read under two bill types. -> two verdicts side by side over one
  vote picture; the place for the interaction.
- **Quantity** (P3): 69 votes, 16 blocks, a line at 35 (and 46). -> unit chart of 69 vote dots grouped by state.
- **Contrast with the reader's model** (P5, P4 "cannot amend"): -> two aligned panels, "what you might expect" vs
  "what the Bundesrat can do".
- **Threshold arithmetic** (override, majority of members): -> a seat strip where absent members visibly count
  against.
- Not needing a figure: the deadlines in weeks (reference; a timeline would give them more weight than they have).

---

## 2. Strategy

Content type: **process with several actors** whose decisive step is a **rule-based comparison**. The selection guide
row "Process" (minimal running example followed through, one new thing per step, swimlane when actors matter) is
combined with the "Comparison" row (contrasting cases, predict then reveal) for the core scene, and the cross-cutting
rule "a known misconception trumps most other openings".

### 2.1 Chosen patterns

| Pattern | Where | Why (one line) |
|---|---|---|
| [Concrete hook](../../../wiki/patterns/concrete-hook.md) | scene 1 | a bill that fails although no state voted against it is a puzzle that needs no prior knowledge |
| [Minimal running example](../../../wiki/patterns/minimal-running-example.md) | all scenes | one invented bill (the "Heat Protection Act") and one vote configuration, followed through every figure, so nothing has to be re-learned |
| [Swimlane and step list](../../../wiki/patterns/swimlane-and-step-list.md) | scenes 2, 3, 4, 7, 9 | "who does what in which order" with hand-offs is exactly the swimlane question; Passera's measured advantage for re-laid procedures |
| [One new thing per step](../../../wiki/patterns/one-new-thing-per-step.md) | storyboard | the swimlane grows by one element per scene over a constant frame; older elements turn grey |
| [But/therefore spine](../../../wiki/patterns/but-therefore-spine.md) | transitions | process content invites "and then"; each scene is linked by why the next step exists |
| [Wrong model made to fail](../../../wiki/patterns/wrong-model-made-to-fail.md) | scenes 3, 5 | M1 (senate) and M2 (abstention neutral) are voiced, shown to predict wrongly on the running example, then repaired |
| [Contrasting cases](../../../wiki/patterns/contrasting-cases.md) | scenes 4, 6 | two versions of the same bill differing in one line (state enforcement), and the same vote read under two rules |
| [Predict, then reveal](../../../wiki/patterns/predict-then-reveal.md) | scene 6 | the objection-bill outcome is definite and counter-intuitive after scene 5; committing first fights the fluency of a clean diagram |
| [Input-output figure](../../../wiki/patterns/input-output-figure.md) | scene 6 | after the reveal the reader changes state positions and watches both verdicts; informative default, instruction line, two goals |
| [Unit pictogram chart](../../../wiki/patterns/unit-pictogram-chart.md) | scenes 5, 6, 8 | 69 same-size vote dots make "35 of all 69" countable and make abstentions visible as dots that are not "for" |
| [Colour-coded vocabulary](../../../wiki/patterns/colour-coded-vocabulary.md) | page-wide | four actors recur in prose and every figure |
| [Accent on grey](../../../wiki/patterns/accent-on-grey.md) | every figure | the new element of each scene at full weight; the threshold line and verdict in the one accent |
| [Annotate the finding](../../../wiki/patterns/annotate-the-finding.md) | every figure | each figure has a sentence title and direct labels; no legends to decode |
| [Main line plus details](../../../wiki/patterns/main-line-plus-details.md) | scenes 2, 7, 8 | deadlines, who may call the committee and the two-thirds fine print are reference, kept in expandable notes |
| [Flagged simplifications and sources](../../../wiki/patterns/flagged-simplifications-and-sources.md) | page-wide | invented bill and votes, the bill-type rule of thumb and every GG addition carry visible flags; sources section from the ledger |
| [Self-explanation and recall prompts](../../../wiki/patterns/self-explanation-and-recall-prompts.md) | scene 9 | recall questions instead of a summary; different from the check questions |
| [Layered figure description](../../../wiki/patterns/layered-figure-description.md) | every figure | short alt, visible long description, data table for the vote chart |
| [Page system from tokens](../../../wiki/patterns/page-system-from-tokens.md) | section 6 | the default token set, one variation axis |
| [Plan before render](../../../wiki/patterns/plan-before-render.md), [test with questions, not ratings](../../../wiki/patterns/test-with-questions-not-ratings.md) | this document | plan reviewed as text; check questions written before the storyboard |

### 2.2 Considered and rejected

| Pattern | Reason for rejecting |
|---|---|
| [Branching scenario](../../../wiki/patterns/branching-scenario.md) | the reader is not an actor making judgement calls; the branches are fixed by rules, which the swimlane shows completely |
| [Simulation as argument](../../../wiki/patterns/simulation-as-argument.md) | the rule system is small; one prediction plus a sandbox gets the self-derived surprise without a multi-round simulation |
| [Uniform-scale timeline](../../../wiki/patterns/uniform-scale-timeline.md) | durations (3, 6, 9 weeks; 14 days) are reference, not the finding; a timeline would make them the visual subject |
| [Slider becomes axis](../../../wiki/patterns/slider-becomes-axis.md), [reactive sentence](../../../wiki/patterns/reactive-sentence.md) | no continuous parameter: inputs are 16 discrete state positions with fixed weights |
| [Black-box zoom](../../../wiki/patterns/black-box-zoom.md) | the content is a route between actors, not a system with nested levels |
| [Flaw-and-fix path](../../../wiki/patterns/flaw-and-fix-path.md) | would need a sourced design history of why the rules are as they are; only the vote weighting has one (BR) |
| [Bounded analogy](../../../wiki/patterns/bounded-analogy.md) | a candidate ("a co-signature that is required vs. a notice period anyone can let pass") was weighed; the contrasting cases on the real rule are more direct, and an analogy adds load. Kept as owner question 5 |
| [Grammar diagram from triples](../../../wiki/patterns/grammar-diagram-from-triples.md) | a concept map of bodies and powers would show structure, not the order and the counting rule that make the point |
| [Worked example, then faded twin](../../../wiki/patterns/worked-example-then-faded-twin.md) | a skill pattern; the page builds understanding, and practice would overlap the held-out check questions |
| [Key-frame panels](../../../wiki/patterns/key-frame-panels.md) as a separate form | the progressive swimlane already gives one still per state; no motion is needed |
| [One-page explainer](../../../wiki/patterns/one-page-explainer.md) | possible later render of the final swimlane (scene 9) as a cheat sheet; not the first format |

---

## 3. Comprehension check (written before the storyboard; revised 2026-12-03)

To be answered right after reading, with the page removed. Not to be passed to the renderer: the renderer receives
this plan with section 3 removed, and the page must not contain these scenarios or numbers. The format follows the
measurement protocol in the [experiment README](../README.md#5-measuring-comprehension), which applies the
[measuring-explanations strand](../../../wiki/syntheses/strand-measuring-explanations.md): 4 transfer items
(three-option multiple choice; one predict, one why, one apply to a new case, one two-tier misconception item),
2 retention items, 1 open diagnostic answer. Order: transfer items first, one per screen, no going back, the two-tier item
last; then retention; then the open answer. Option order is shuffled per reader (assumption: enough against position cues).

**Revision note (2026-12-03).** The first version (Q1-Q5) was revised where the measurement strand calls an item
weak:
- **Four of five items had two parts (a/b).** Each part tested a different point, against the one-point-per-item
  rule (Haladyna). Each item now asks one question. The dropped parts are kept as reserves (3.4).
- **The scoring rule (right outcome and a reason naming the rule) was a two-tier item in disguise.** It is now an
  explicit two-tier item (T4) with written reasons, so it can be scored by machine, plus three single-answer items.
- Q2 had four options. It now has three: one of the two amendment-by-the-Bundesrat distractors was dropped, as
  three options do about as well as four (Rodriguez 2005, snippet level).
- Q3 (M4, override thresholds) became retention item R1, because the page states the rule (scene 8). Two retention
  items were added in total. Transfer and retention are reported separately (Mayer).
- One open "why" answer (W) was added as a diagnostic, read for misconceptions and not scored.
- "Ideally after a delay" became immediate testing, with an optional delayed retest after 3-5 days (README).
- Liking is no longer "clarity and beauty 1-5". It is now the protocol's instruments, collected before the items
  (3.6).

### 3.1 Transfer items (scored; the primary comprehension score, 0-4)

**T1 (predict; M2; from Q1a).** The Bundesrat votes on an approval bill. States holding 33 votes support it, states
holding 6 votes oppose it, and the other 30 votes belong to states whose governing coalitions disagree about it. What
is the result?
- A) Consent: 33 for and 6 against is a clear majority.
- B) No consent: 33 votes are fewer than the 35 needed out of all 69.
- C) No result yet: the Bundestag must first confirm it with a majority of all its members.
- *Key:* B. *Distractors:* A = M2 (abstentions do not count); C = override rule applied to the wrong bill type
  (M3-type confusion).
- *No-text risk:* medium (assumption): a reader who knows the 35-of-69 rule from elsewhere answers it.

**T2 (why; M1; from Q2).** Most states in the Bundesrat like an approval bill that the Bundestag has passed, except
for one clause. Which route can remove that clause?
- A) The Bundesrat passes the bill without the clause, and the Bundestag then votes on that version.
- B) The mediation committee proposes a version without the clause, and both chambers vote again.
- C) The Bundesrat consents to the bill but excludes that one clause from its consent.
- *Key:* B. *Distractors:* A and C = M1 (the Bundesrat amends like a senate).
- *No-text risk:* medium (assumption).

**T3 (apply to a new case; M3; from Q4).** A party in opposition in the Bundestag sits in the coalition governments
of states that together hold 37 of the 69 Bundesrat votes. It governs no state alone. By refusing to agree inside
those coalitions, which bills can it stop on its own?
- A) Approval bills only.
- B) Objection bills only.
- C) Both approval and objection bills.
- *Key:* A. Forced abstentions leave at most 69 - 37 = 32 votes for consent, fewer than 35; but abstentions produce
  no objection votes, and an objection needs 35 votes actively against. *Distractors:* B = the rule reversed; C = M3
  ("it can veto any law").
- *No-text risk:* low to medium (assumption).

**T4 (two-tier misconception item; M5, M2; from Q5).** A state with 4 votes is governed by a coalition of two
parties. One party supports a bill, the other opposes it.
- *Part 1. What does this state's vote do to the bill's chances?*
  - A) It hurts the bill if it is an approval bill and helps it if it is an objection bill.
  - B) It helps the bill if it is an approval bill and hurts it if it is an objection bill.
  - C) Nothing either way: the state's votes cancel out or are not counted.
- *Part 2. Why?*
  - a) The state casts 2 votes for and 2 against, so the outcome rests on the other states.
  - b) Every Bundesrat decision needs 35 votes for it out of all 69, so a state that abstains works against whatever
    is being decided.
  - c) An abstaining state's votes are left out, so the threshold falls to a majority of the remaining votes.
- *Key:* A + b, scored 1 only as a pair; part 1 alone is recorded too. *Distractors:* C and a = M5 (votes split by
  party); C and c = M2; B = the rule reversed.
- *No-text risk:* low (assumption).

### 3.2 Retention items (scored separately, 0-2)

**R1 (M4; from Q3a).** The Bundesrat objects to an objection bill with 38 of its 69 votes. What does the Bundestag
need to overrule the objection?
- A) More than half of the members present at the vote.
- B) More than half of all its members.
- C) Two thirds of the members present at the vote.
- *Key:* B (scene 8; GG Art. 77(4), added). *Distractors:* A = M4; C = the threshold for objections with 46 or more
  votes.

**R2.** By the page's rule of thumb, what makes a bill one that needs the Bundesrat's consent?
- A) The states have to carry it out.
- B) The Bundesrat proposed it in the first place.
- C) It passed the Bundestag with less than two thirds.
- *Key:* A (scene 4; the input's rule of thumb, flagged as simplified on the page).

### 3.3 Open diagnostic answer (not scored)

**W.** In one or two sentences: why can the very same Bundesrat vote stop one bill and let another become law?
(Paste disabled. Coded for M1-M5 and for misconceptions not on the list.)

### 3.4 Reserve items (swap in if an item fails the pilot)

- **Q1b (overgeneralised "abstention = no").** The same 33/6/30 vote on an objection bill: does the Bundesrat
  object? Options: yes, the 30 abstentions count against the bill, so 36 oppose it (the page's rule applied to the
  wrong motion, a plausible error the page itself could cause; assumption); no, an objection needs 35 votes for
  objecting and only 6 want it (key); only if the mediation committee agrees (confusion of routes). Note: an M2
  reader also answers "no", so this item does not separate M2; it tests whether the reader knows which motion is
  voted on (the predicted hotspot of scene 6).
- **Q3a as a transfer item (M4).** The original scenario with ill coalition members and an absent opposition. Use
  it if R1 hits the ceiling in the pilot.
- **Q3b (two-thirds tier).** An objection with 50 votes; the coalition holds 52 % of seats. Can it override?
  Options: yes, it holds a majority of all members; no, an objection with 46 or more votes needs two thirds (key);
  only if the Bundesrat agrees.

### 3.5 Screening status

| Check | Status |
|---|---|
| Haladyna lint (LLM critic) | not run |
| Option lengths balanced, no word echoes between stem and key | checked by hand at writing |
| Leave-one-out | by hand: R1 and T4 part 2 state rules that T1 and T3 need, so retention comes after transfer, with no going back; T4 part 2 (b) states the 35-of-69 rule, so T4 is shown last among the transfer items |
| No-text screen, model (novice role-play with a weaker model) | not run |
| Human no-text group | round 2 (README) |

### 3.6 Liking (separate score, never added to comprehension)

Collected after reading and before the items, while the page is still visible: VisAWI-S (4 items, 7-point,
"site" reworded to "page"), 3 extraneous-load items reverse-scored as perceived clarity (Leppink, 0-10), and 1
feeling-of-learning item (5-point). Details and sources in the [README](../README.md#6-measuring-liking).

### 3.7 RB1 implications for distractors (proposed 2026-12-03; apply at the item freeze)

Research block RB1 (section 1.5) found no measured belief for any of M1-M5, so no distractor can yet be called
"documented". The proposals below keep every distractor for the pilot, record what each rests on, and let the pilot's
choice rates decide. Not yet applied to the items above.

| Item | Option | RB1 finding | Proposal |
|---|---|---|---|
| T1 | A (33 for, 6 against is a majority) | M2 plausible only; the Bundesrat itself warns that abstaining is not neutral (BR voting page; FAQ Q15) | keep; note "M2, plausible only, pre-empted by the institution" |
| T1 | C (Bundestag must confirm first) | no evidence either way | keep |
| T2 | A (Bundesrat passes its own version), C (consent minus one clause) | M1 plausible only (expert contrast with the senate model; no belief data) | keep both for the pilot; replace the weaker one if fewer than one in five pilot readers choose it (threshold (assumption), as in the heat-pump plan) |
| T3 | C (both bill types) | M3 asked frequently (FAQ Q7 "Kann der Bundesrat Gesetze verhindern?") | keep; the key's logic is confirmed independently by English Wikipedia, "Party vetoes" (a party with access to 35 votes "can block approval bills at any time") |
| T3 | B (objection bills only) | rule reversed; no evidence | keep |
| T4 | part 2 a (2 for, 2 against) | M5 asked frequently (FAQ Q18 asks exactly whether a state may split yes and no); a real split happened in 2002 (Brandenburg; Constitutional Court) | keep; now the best-grounded option of the item |
| T4 | part 1 C, part 2 c | M2 / M5 plausible only | keep |
| R1 | A (half of those present) | M4 not found | keep (retention item); if almost nobody chooses A in the pilot, swap in reserve Q3b |
| R2 | key A (the states have to carry it out) | the Bundesrat's FAQ Q8 gives a wider list: constitutional amendments, laws touching state finances, laws interfering with state administration; "regelt das Grundgesetz abschließend" | keep the item; widen the scene 4 flag to name the other cases, sourced to FAQ Q8 |
| Q1b (reserve) | the motion confusion | the Bundesrat's own wording ties the effect of an abstention to "the wording of a particular point put to the vote" | keep as reserve; the hotspot is now sourced, not only predicted |
| W (open answer) | coding scheme | M6 (Bundesrat elected) and "the state opposition sits in the Bundesrat" (FAQ Q3) were not in the scheme | add both as codes |

No item is added: M6 is not part of the core insight.

**Other RB1 findings for this plan (proposed, not applied):**
- **Ledger row 26 (16 + 16):** the primary source could now be fetched: joint rules of procedure, § 1
  ([GO-VA note](../../../raw/experiment-research/vermittlungsausschuss-joint-rules-of-procedure-1951.md)); the
  Bundesrat's FAQ Q14 says the same. Replace WPde as the source and keep the "added" flag.
- **Scene 7, invented compromise ("adds federal money for the inspections"):** German Wikipedia, summarising the
  Constitutional Court, says the committee has no right of initiative and its result must stay within disagreements
  already visible in the procedure ([WPde note](../../../raw/experiment-research/wikipedia-de-vermittlungsausschuss.md);
  judgments not read). Make the invented story consistent with that: let the Bundesrat's statement in scene 2 already
  ask for federal money, or pick a compromise on a point the states raised.
- **Scene 2, "a statement, not a vote":** the statement is itself a Bundesrat decision, so it needs 35 votes too (GG
  Art. 52(3) covers all decisions; English Wikipedia: "every procedural or substantive motion") (inference). Say "a
  non-binding comment" instead, so the page does not teach that the Bundesrat does not vote at that stage.
- **Scene 3, "never edits the text":** true for the text the Bundestag adopted. The page should not imply the states
  have no influence on content: they comment on government drafts first and work through the mediation committee
  (FAQ Q9, Q14, Q24).
- **Owner question 2 / rubric D4 (real cases):** a sourced real case exists for M5: Brandenburg's split vote on the
  Immigration Act (2002) and the court's ruling
  ([note](../../../raw/experiment-research/bverfg-2002-immigration-act-split-vote.md)). Candidate for a details box
  in scene 5; not needed for the main line.

---

## 4. Storyboard

**Running example (invented, flagged on the page):** the *Heat Protection Act*. Version A: every state's health
offices must check care homes for a heat plan (states enforce it -> approval bill under the input's rule of thumb).
Version B: only federal agencies must keep heat plans for their own buildings (no state role -> objection bill).
**Running vote (invented):** supports: Baden-Württemberg 6, Bavaria 6, North Rhine-Westphalia 6, Hesse 5, Berlin 4,
Saxony 4 = 31. Split coalitions: Lower Saxony 6, Brandenburg 4, Rhineland-Palatinate 4, Saxony-Anhalt 4,
Schleswig-Holstein 4, Thuringia 4, Bremen 3, Hamburg 3, Mecklenburg-Vorpommern 3, Saarland 3 = 38. Opposes: none.
Total 69. State names and vote weights are real (WP, BR); the positions are made up (owner question 2).

**Entities and colours** (bound hues from the default token set; no party colours are used for parties, and no party
appears on the page):
- Federal government: `--c5` orange, icon: a building with a flag.
- Bundestag: `--c1` blue, icon: a semicircle of seats.
- Bundesrat: `--c4` reddish purple, icon: a row of 16 small blocks.
- Mediation committee: `--c3` bluish green, icon: a table with two halves (one edge blue, one edge purple).
- Accent `--c2` vermillion: reserved for the threshold lines (35, 46, half of members) and the verdict of each figure.
- Vote positions are not hues: *supports* = solid ink dot with a check mark on the state tile; *opposes* = ink ring
  with a cross; *split / abstains* = `--context` grey hollow dot with a dash. Each position is also written as a word.

**The swimlane frame (constant across scenes 2-4, 7, 9):** three horizontal lanes top to bottom: Federal government,
Bundestag, Bundesrat (lane labels at the left in the bound colour, lane fill `--cN-tint`). Time runs left to right
without a scale (order only, stated in the caption). Steps are rounded boxes in the lane of the actor; hand-offs are
arrows crossing lanes, drawn heavier. The mediation committee appears in scene 7 as a box straddling the Bundestag and
Bundesrat lanes. On screens narrower than 30em the frame becomes a vertical step list with a coloured lane tag on each
step (same order, same colours).

### Scene 1. The puzzle
- **New thing:** the question: a bill can fail although nobody voted against it.
- **Prose gist:** The Bundestag passes the Heat Protection Act with a comfortable majority. A few weeks later the
  Bundesrat votes on it: 31 votes for, none against. The act fails. By the end of this page you will see why that
  result is not a glitch but the rule, and why the same vote would have let a slightly different bill through.
- **Figure:** a scoreboard strip, two cells. Left cell, blue edge: "Bundestag: passed". Right cell, purple edge:
  "Bundesrat: 31 for, 0 against", with the remaining 38 votes shown as a grey bracket labelled "not counted as for".
  Verdict word under it in vermillion: "Failed". Title (sentence): "31 to 0, and the bill still failed." Flag at the
  corner: "Invented example".
- **Interaction:** none.
- **Connective to next:** *But* to see why, we first need to know how a bill reaches the Bundesrat at all.

### Scene 2. Three ways in, one place to decide
- **New thing:** three bodies can start a bill (government, Bundestag, Bundesrat), but every bill is decided in the
  Bundestag first; government bills detour through the Bundesrat for a comment, Bundesrat bills through the government.
- **Prose gist:** Our act starts with the federal government. Before the Bundestag may debate it, the Bundesrat gets
  to comment: a statement, not a vote. A bill the Bundesrat starts itself makes the mirror detour through the government.
  Either way, the first real vote happens in the Bundestag.
- **Figure:** swimlane frame. Three start dots, one per lane, labelled "can start a bill". The government route is
  drawn at full weight: government box "Drafts the bill" -> arrow down to Bundesrat box "Comments (statement)" ->
  arrow up to Bundestag box "Debates and votes". The Bundestag-start and Bundesrat-start routes are thin grey arrows
  converging on the same Bundestag box (the Bundesrat route via a small grey government box "adds its view").
  Annotation by the Bundestag box: "Every route ends here." Caption: "Order only; the lanes have no time scale."
- **Details layer (collapsed):** "The Bundestag can take the bill up after six weeks, or after three if the government
  declares it urgent; the Bundesrat can ask for nine weeks (six for urgent bills)." Footnote to IN and GG Art. 76(2)
  (difference D1).
- **Interaction:** none.
- **Connective:** *Therefore* the Bundesrat always meets a bill a second time, after the Bundestag has voted. *But*
  what can it do then?

### Scene 3. The Bundesrat can say yes or no, never "yes, but"
- **New thing:** the Bundesrat votes only after the Bundestag and only on the Bundestag's exact text; it cannot amend.
- **Prose gist:** If you know the US Senate or the House of Lords, you might expect a second chamber to rewrite the
  bill and send it back. That is the picture to drop: the Bundesrat receives the text as the Bundestag passed it and
  can only respond to it as it stands, even when it started the bill itself.
- **Figure:** two aligned panels, identical layout, same bill card (a page with five grey lines, line 3 highlighted).
  Left panel titled "What you might expect from a second chamber" (marked with a hollow "expectation" tag): a pen
  edits line 3, a return arrow goes back to the Bundestag. Right panel titled "What the Bundesrat can do": the same
  card, no pen, two stamps beside it ("consent" / "object", greyed until scene 4 says which applies). Purple only on
  the Bundesrat label; the edited line in the left panel in `--context` grey with a strike-through marker "not
  possible". Title: "The Bundesrat never edits the text."
- **Interaction:** none.
- **Connective:** *But* the two stamps are not the same kind of power, and which one the Bundesrat holds depends on the bill.

### Scene 4. Two kinds of bill
- **New thing:** approval bill vs objection bill, and the rule of thumb that sorts them.
- **Prose gist:** Version A of our act makes state health offices do the checking, so the states must enforce it:
  an approval bill, which needs the Bundesrat's consent. Version B leaves the states out: an objection bill, which
  becomes law unless the Bundesrat objects. One line of the bill decides which game is played.
- **Figure:** contrasting cases. Two bill cards side by side, identical except the highlighted line ("checked by state
  health offices" / "applies to federal agencies only"), difference marked in purple. Below each, the swimlane's
  Bundesrat lane forks: left branch "Approval bill: needs consent", right branch "Objection bill: law unless the
  Bundesrat objects". Flag under the cards: "Rule of thumb from the source; the legal test is more detailed
  (simplified)." Title: "Whether the states have to carry it out decides what the Bundesrat may do."
- **Interaction:** none.
- **Connective:** *So* version A, our failed act, needed consent. *But* 31 to 0 sounds like consent. Why not?

### Scene 5. How the Bundesrat counts (the answer to the puzzle)
- **New thing:** states vote as blocks; a split coalition abstains; any decision needs 35 of *all* 69 votes, so an
  abstention works like a no.
- **Prose gist:** The Bundesrat is made of the 16 state governments, each with 3 to 6 votes, 69 in all. A state casts
  its votes as one block, and a coalition that disagrees abstains. A decision needs 35 votes for it, counted against
  all 69: the 38 abstentions in our vote are 38 votes that are not "for". 31 is short of 35, so there was no consent.
  If you expected the abstentions not to count, that is how many parliaments work, and here it predicts the wrong result.
- **Figure:** unit chart. 16 state tiles in one row (wrapping to two rows on a phone), each holding as many dots as
  the state has votes, labelled with the state name and number (real weights). Running-vote positions: 31 solid
  ink dots, 38 grey hollow dots. Under the tiles, a single 69-unit bar filled left to right with the "for" dots, and a
  vermillion line at 35 labelled "35: needed for any decision". Annotation at the gap: "4 short". A faint ghost bar
  above, marked "If abstentions did not count: 31 to 0 -> passes (not the rule)", in `--context` grey, crossed out.
  Title: "Abstaining counts like voting no." Data table (visible, collapsed on phone): state, votes, position.
- **Interaction:** none (the same chart becomes interactive in scene 6).
- **Connective:** *But* what happens to the very same vote if the bill is version B?

### Scene 6. Same vote, other bill (the interactive element)
- **New thing:** for an objection bill the same rule cuts the other way: an objection also needs 35 votes, so silence
  and split coalitions now help the bill.
- **Prose gist (before the reveal):** Keep every state where it was. Now the bill is version B, an objection bill.
  Make your call before you look. (After the reveal:) Nobody can collect 35 votes to object, so version B becomes law
  with exactly the vote that killed version A. The same abstentions that blocked the first bill let the second through.
- **Figure:** the scene-5 unit chart on top (same tiles, same positions). Below it, two verdict panels side by side,
  same layout: left "Version A, approval bill: votes for consent" with a 69-unit bar filled by *supports* dots and the
  35 line; right "Version B, objection bill: votes to object" with a 69-unit bar filled by *opposes* dots and the 35
  line (and a second line at 46, labelled "46: two thirds"). Each panel ends in a verdict sentence: left "No consent:
  fails (unless the mediation committee finds a version that wins 35)", right "No objection: becomes law".
- **Interaction:**
  - *What the reader does:* (1) Prediction gate: "Version B, same vote: does it become law?" Three buttons: "Yes, it
    becomes law" / "No, it fails like version A" / "It depends on the Bundestag". The right verdict panel stays
    covered until a choice is made; then the reader's choice is shown next to the result with one sentence on the
    gap, friendly either way. (2) Then the 16 state tiles become controls: each cycles supports -> split -> opposes
    (click, or keyboard on the matching row of the data table). Both bars and verdicts recompute at once.
  - *Goals offered in an instruction line:* "Find the smallest change that lets version A pass." (one 4-vote state from
    split to supports is enough) and "Make an objection to version B succeed. How many states must actively oppose?"
    When the objection reaches 35, the right verdict changes to "Objection: the Bundestag can overrule it with a
    majority of all its members"; at 46 to "... with two thirds, including a majority of all members".
  - *What it should make them think:* the bill type, not the vote, decides; abstentions switch sides between the two
    panels.
  - *Default state:* the running vote, with the left verdict visible and the right verdict covered by the prediction
    prompt. Without JavaScript (static first): the prompt is followed by a visual break and then the static result for
    the running vote, and the data table shows the positions; nothing is lost but the sandbox. A "Reset to the example"
    button restores the default.
- **Connective:** *But* "fails" and "objection" are not the end of the road in either case.

### Scene 7. The only place where the text can change: the mediation committee
- **New thing:** the mediation committee (equal members from both chambers, 16 each) can propose amendments; an
  amended bill must pass both chambers again.
- **Prose gist:** When the Bundesrat withholds consent, the bill often goes to the mediation committee, where members
  of both chambers bargain over changes. If they agree on an amended version, the Bundestag votes again, then the
  Bundesrat. Suppose the committee adds federal money for the inspections, and two states whose coalitions were split
  (Lower Saxony 6, Bremen 3) now agree: 40 votes, consent. (Added from the Basic Law: for an objection bill, the
  Bundesrat must call the committee before it may object at all.)
- **Figure:** swimlane frame, earlier steps grey. New in full colour: a green committee box straddling the Bundestag
  and Bundesrat lanes, its two halves edged blue and purple, labelled "Mediation committee: 16 + 16 members, proposes
  changes". A loop arrow: Bundesrat "no consent" -> committee -> Bundestag "votes again" -> Bundesrat "votes again:
  40 for -> consent" with the 35 line as a small inline gauge. Flags: "Invented outcome" on the 40; "added (GG Art. 77)"
  on the objection-bill note; "16 + 16: added (WPde)".
- **Details layer:** who may call the committee (Bundesrat for any bill; for approval bills also the Bundestag and the
  government; GG Art. 77(2)); "the amended version goes through an abbreviated procedure" (IN).
- **Interaction:** none.
- **Connective:** *And if* the Bundesrat does object to an objection bill, *then* the last word goes back to the
  Bundestag.

### Scene 8. When the Bundesrat objects, the Bundestag can overrule it
- **New thing:** the override, its two thresholds, and "majority of all members" (absentees count against).
- **Prose gist:** Suppose states with 40 votes oppose version B and object. The Bundestag can overrule them, but it
  needs more than half of *all* its members, not just of those in the room. If the Bundesrat objects with two thirds
  (46 votes or more), the Bundestag needs two thirds too. So an objection can delay and raise the bar; it cannot by
  itself stop the bill.
- **Figure:** two parts. (a) A two-step ladder in the Bundesrat lane colour: "Objection with 35-45 votes" -> arrow to
  Bundestag "needs a majority of all members"; "Objection with 46-69 votes" -> "needs two thirds (and a majority of
  all members)", the second clause flagged "added (GG Art. 77(4))". The example objection (40) is marked on the lower
  step. (b) A seat strip of 100 squares, "each square = 1% of seats (schematic)": 54 coalition squares, 6 of them
  hollow labelled "absent", a vermillion line after square 50 labelled "majority of all members". Verdict: "48 present
  coalition members are not enough, even with nobody voting against." Flag: "Invented numbers". Title: "Absent members
  count against an override."
- **Interaction:** none (the scene-6 sandbox already shows the 35 and 46 switches).
- **Connective:** *Therefore* we can now draw the whole route, and one odd consequence.

### Scene 9. The whole route, and one odd consequence
- **New thing:** consolidation; plus the consequence that the Bundesrat can start a bill and later reject it.
- **Prose gist:** All paths on one map: three starts, one Bundestag vote, the fork by bill type, the committee loop,
  the override. Because the Bundesrat votes after the Bundestag and its members are whoever governs the states at that
  moment, it can even propose a bill and then reject it once a state election has changed the majority. Recall prompts
  close the page.
- **Figure:** the full swimlane, all elements in their actor colours at reduced weight, the two end states "Law" and
  "Fails" labelled; the route of version A (fail -> committee -> law) traced in vermillion. A small inset annotation on
  the Bundesrat lane: "Who sits here changes with every state election."
- **Recall prompts (self-explanation, not the check questions):** "In one sentence: why does a split coalition hurt an
  approval bill but help an objection bill?"; "Which body can change a bill's text after the Bundestag has voted?";
  "Trace version B if states with 50 votes object." Answers behind a fold.
- **Scope line (visible):** "Not covered: the Bundestag's internal readings, the Federal President's certification and
  promulgation (GG Art. 82), constitutional amendments (two thirds in both chambers, GG Art. 79(2)), and the exact legal
  test for which bills need consent."
- **Sources section:** generated from the claims ledger; flags explained in one line ("Invented: made up to explain.
  Added: not in the source text; source given.").

### Plan review notes (lint on the outline, simulated naive reader)

- Motivating question: yes (scene 1). Concrete before abstract: the vote precedes the rule (scene 5), the bill
  versions precede the bill-type rule (scene 4). One new thing per step: yes; scene 5 carries three linked facts
  (blocks, split -> abstain, 35 of 69), which is the densest step (doubt; could split into 5a block vote, 5b threshold).
  Connectives are but/therefore throughout.
- Simulated naive reader (one pass, by the planner, so of limited value): scene 2 "statement" may read as a vote ->
  the prose says "a comment, not a vote". Scene 4 "why does enforcement matter?" -> no reason is given in the input;
  leave as stated rule, do not invent a rationale. Scene 6 "why can an objection bill not be objected to with 31 vs 0?"
  -> confusion likely about which motion is voted on; verdict panels must name the motion ("votes *to object*").
  Scene 8 "why 100 squares if the Bundestag has more members?" -> schematic flag covers it.

---

## 5. Claims ledger

Status codes: **IN** = in the input (quoted passage); **ADD** = added from outside the input, source given, flagged
"added" on the page; **INV** = invented explanatory device (allowed), flagged "invented"; **ASM** = added
(assumption), flagged. Numbers verbatim from the source.

| # | Claim as it will appear | Status | Source and passage |
|---|---|---|---|
| 1 | The federal government, the Bundestag and the Bundesrat can start a bill. | IN | "one of three constitutional bodies (along with the Bundestag and the federal government) that have the right of initiative" |
| 2 | Government bills go to the Bundesrat for a statement first. | IN | "Legislative initiatives by the federal government must be formally brought to the attention of the Bundesrat, which may respond to them with a statement" |
| 3 | Comment period "six weeks", "three weeks" if urgent; extension to "nine weeks" or "six weeks" for urgent bills. | IN, checked against GG (D1) | IN P1; GG Art. 76(2) |
| 4 | The Bundestag can debate a government bill only after the statement or the deadline. | IN | "The bill can only be discussed in the Bundestag once this statement has been made or the deadline runs out." |
| 5 | Bundesrat bills go to the federal government for a statement first. | IN | "it must first be submitted to the Federal Government for a statement before the Bundestag can deal with it" |
| 6 | A bill adopted by the Bundestag is forwarded to the Bundesrat. | IN | "If the Bundestag adopts a bill, it must be forwarded to the Bundesrat." |
| 7 | Approval bill: affects the states directly or they must take part in enforcing it; needs the Bundesrat's consent by majority. | IN (rule of thumb, flagged as simplified) | "If a proposed law directly affects the states or if they would have to participate in its enforcement, it is called an 'approval bill'" |
| 8 | Objection bill: becomes law unless the Bundesrat objects within "14 days". | IN, amended by GG (D2) | IN P2; GG Art. 77(3) "within two weeks" after mediation proceedings |
| 9 | The Bundesrat may object only after the mediation committee has been called and finished (objection bills). | ADD | GG Art. 77(2),(3): "once proceedings under paragraph (2) of this Article are completed, may within two weeks object" |
| 10 | Bundestag can overrule an objection with a majority of its members. | IN | "the Bundestag can overrule the objection with a majority of its members (Chancellor majority)" |
| 11 | "Majority of members" means of all members, not those present. | ADD | GG Art. 121: "a majority of the number of their members specified by a law" |
| 12 | Objection with two thirds -> override needs two thirds. | IN | "If the Bundesrat lodges an objection with a two-thirds majority, the Bundestag can only overrule it with a two-thirds majority." |
| 13 | ... "including at least a majority of the Members of the Bundestag". | ADD | GG Art. 77(4) |
| 14 | Two thirds of the Bundesrat = 46 votes. | ADD | BR: "46 votes constitute the two-thirds majority that is required in some cases" |
| 15 | Any Bundesrat decision needs a majority of all possible votes, "35 out of 69". | IN, confirmed | IN P3; BR "35 votes are therefore needed to achieve an absolute majority"; GG Art. 52(3) |
| 16 | 69 votes in total. | IN, confirmed | IN "35 out of 69"; BR "The Bundesrat has a total of 69 votes" |
| 17 | Each state has 3 to 6 votes by population. | ADD | GG Art. 51(2): "at least three votes ... more than seven million inhabitants six votes" |
| 18 | Votes per state: Baden-Württemberg 6, Bavaria 6, Berlin 4, Brandenburg 4, Bremen 3, Hamburg 3, Hesse 5, Lower Saxony 6, Mecklenburg-Vorpommern 3, North Rhine-Westphalia 6, Rhineland-Palatinate 4, Saarland 3, Saxony 4, Saxony-Anhalt 4, Schleswig-Holstein 4, Thuringia 4 (sum 69). | ADD | WP table "Current distribution of votes" (consistent with the GG 51(2) rule and BR total; the per-state list on bundesrat.de is an image, not checked) |
| 19 | A state's votes are cast as one block. | ADD | GG Art. 51(3): "The votes of each Land may be cast only as a unit" |
| 20 | A delegation votes yes only with consensus in its government; otherwise it abstains, which has the effect of a no. | IN | "A delegation can only vote yes on a motion if there is a consensus in the respective state government. If such a consensus does not exist ... the delegation must abstain, which in effect has the same result as a no vote." |
| 21 | Most state governments are multi-party coalitions. | IN | "(which is often the case, as most state governments are multi-party coalitions)" |
| 22 | For approval bills a majority must be present; for objection bills it suffices that no majority forms against. | IN | "In short, for approval bills, a majority must be present in the Bundesrat, while for objection laws, it is sufficient if no majority is formed against them." |
| 23 | An objection needs 35 votes (implied by 15 and 22). | IN (inference), confirmed | GG Art. 52(3) "Decisions of the Bundesrat shall require at least a majority of its votes." |
| 24 | The Bundesrat can never amend a bill. | IN | "Under no circumstances can the Bundesrat amend a bill." |
| 25 | After a rejection, especially of approval bills, the bill often goes to the mediation committee of equal numbers from both chambers. | IN | "the matter is often referred to the so-called mediation committee, a body made up of an equal number of members of the Bundestag and Bundesrat" |
| 26 | 16 members from each chamber. | ADD | WPde: "Der Ausschuss besteht aus jeweils 16 Mitgliedern des Bundestages und des Bundesrates" (primary rules not fetched) |
| 27 | Bundesrat may call the committee for any bill; for consent bills also the Bundestag and the government. | ADD | GG Art. 77(2) |
| 28 | An amended version must pass both chambers again (abbreviated procedure). | IN | "A version amended in this way must then be passed again by a majority in both chambers ... abbreviated legislative procedure" |
| 29 | The Bundesrat decides only after the Bundestag and only on the Bundestag's text, even for its own bills. | IN | "the Bundesrat always decides on a bill only after the Bundestag and can adopt it only in the form adopted by the Bundestag – even if the bill originated in the Bundesrat itself" |
| 30 | The Bundesrat can propose a bill and later reject it after its majority changed. | IN | "It is even possible for the Bundesrat to first propose a bill and then reject it after the law has been passed in the Bundestag because the majority in the chamber has changed in the meantime." |
| 31 | The Bundesrat's members are members of the state governments; there are no Bundesrat elections; its make-up changes with state elections. | ADD | GG Art. 51(1); BR "'Elections to the Bundesrat' simply do not exist" |
| 32 | The Bundestag is the directly elected federal parliament. | ASM (general knowledge, flag not shown?) | owner question 7 |
| 33 | Out of scope: certification and promulgation; constitutional amendments need two thirds of both. | ADD (scope line) | GG Art. 82(1); Art. 79(2) "two thirds of the Members of the Bundestag and two thirds of the votes of the Bundesrat" |
| 34 | The Heat Protection Act, its two versions, the running vote (31 / 38 / 0), the committee outcome (40), the objection with 40 votes, the 100-seat strip (54 / 6 absent). | INV | invented explanatory devices, flagged on the page |
| 35 | "If you know the US Senate or the House of Lords, you might expect a second chamber to rewrite the bill." | INV (the reader's expectation, voiced as such; no claim about those chambers' powers) | misconception M1 |

---

## 6. Medium and tooling

- **Format:** one self-contained HTML file, static first ([static-first visual storytelling](../../../wiki/concepts/static-first-visual-storytelling.md)):
  text plus inline SVG figures, nine sections in one scrolling column. One interactive element (scene 6); everything
  else is static and complete without JavaScript.
- **Libraries:** none. Hand-written inline SVG per figure, authored from the specs above as relations (lanes, boxes,
  arrows between named boxes), not free coordinates; a small vanilla JS module (estimated under 200 lines) for scene 6
  only. The 69-dot unit chart and both verdict bars are generated by that JS from one data array
  `{state, votes, position}`, with a server-side-equivalent static copy of the default state baked into the HTML for
  the no-JS path. All numbers on the page come from that array or the ledger (lint: number match).
- **Page system:** the default token set from [page system from tokens](../../../wiki/patterns/page-system-from-tokens.md)
  unchanged: ground `#F8F8F8`, ink `#444`, sans body, `--size` clamp 18-19.2 px, leading 1.6, measure 35em.
  **Variation axis:** hue order: Bundestag `--c1` blue, Bundesrat `--c4` reddish purple, government `--c5` orange,
  mediation committee `--c3` bluish green, accent `--c2` vermillion only for thresholds and verdicts. Five hues at
  most per view (scene 7 shows four actors plus the accent: the limit). Party colours are a risk in German politics
  (owner question 4). Width classes: swimlanes `--w-wide` (fall back to the vertical step list under 30em); unit chart
  `--w-column`; scene 3 and 4 panel pairs `--w-wide`; nothing full-bleed. Fonts: system fallback in v1 (no embedded
  font files) until the Plex reserved-name question is settled; this costs some distinctiveness (G5 doubt).
- **Register:** precise vector throughout (the content is rules, not a model of uncertain fidelity); the "expectation"
  panel in scene 3 and the ghost bar in scene 5 use a dashed outline to read as "not real".
- **Accessibility:**
  - Every SVG: `role="img"`, `<title>` = short alt (the figure's claim), `<desc>` plus a visible long description
    in fixed order (what is drawn, how it is encoded, what it shows), per [layered figure description](../../../wiki/patterns/layered-figure-description.md).
  - Vote positions are coded by shape and word, not colour alone; dots have a text table twin.
  - Scene 6 controls: the data table *is* the control surface: one row per state with a radio group
    (supports / split / opposes), native inputs, reachable by Tab and arrow keys; the dot tiles are pointer shortcuts
    to the same inputs. Prediction buttons are native `<button>`s; the reveal moves focus to the result heading.
    An `aria-live="polite"` region announces "Consent: 31 of 35 needed. Objection: 0 of 35 needed."
  - Reduced motion: no animation at all except a 150 ms opacity change on reveal, removed under
    `prefers-reduced-motion: reduce`.
  - Contrast per the token set (text at least 4.5:1, marks at least 3:1); vermillion threshold lines get a 2 px
    stroke and a text label; reflow checked at 200% and 390 px width.
- **Hold-out:** the renderer receives sections 1, 2, 4, 5 and 6 of this plan, not section 3.

---

## 7. Self-check against the quality rubric, and questions for the owner

### 7.1 Rubric self-check (on the plan; render-dependent items marked as such)

| ID | Criterion | Verdict | Note |
|---|---|---|---|
| A1 (G) | Finding worth showing | pass | one sentence with verbs; non-obvious consequence of a counting rule |
| A2 | Named reader who cares | pass | reason to care is an (assumption) |
| A3 | Form matches need | pass | understanding only; deadlines in details |
| A4 | Novelty | doubt | "same vote, two bills" is the angle; not checked whether existing explainers do this |
| B1 | Motivating opening | pass | 31-0 and still failed |
| B2 | Micro-motivation | pass | each scene opens from the previous scene's "but" |
| B3 | Causal spine | pass | connectives written; scene 2 risks reading as a list (watch at render) |
| B4 | Concrete before abstract | pass | |
| B5 | One new thing per step | doubt | scene 5 carries three linked facts; split if the owner prefers |
| B6 | Misconception confronted | pass | M1 (scene 3), M2 (scene 5), M4 (scene 8); M3 and M5 only implicitly (M5 by the block tiles) |
| B7 | Focused | pass | 9 scenes for 582 words of input; scope line names what is left out |
| B8 | Rediscoverable steps | doubt | the bill-type criterion is stated, not derived; the input gives no rationale and none is invented |
| C1 | Core ideas have figures | pass | every scene has one |
| C2 | One idea per figure | pass | scene 6 has two verdict panels, but they are one comparison |
| C3 | Form fits relation | pass | swimlane for hand-offs, unit chart for threshold counts, aligned panels for contrasts |
| C4 | Emphasis on the point | pass (plan) | new element in colour, old in grey; threshold in accent |
| C5 | Words at the parts | pass (plan) | direct labels everywhere; verify at render |
| C6 (G) | Graphical integrity | pass | equal-size dots; seat strip flagged schematic; no time scale implied on swimlane |
| C7 | Diagram stands alone | pass (plan) | sentence titles, labelled arrows; the position key must sit on the unit chart itself |
| C8 | Consistent colour vocabulary | doubt | five hues in scene 7; party-colour associations (owner question 4) |
| D1 | No seductive details | pass | no ornament planned; icons are identity markers only |
| D2 | Jargon handled | pass | one term per thing; German terms once |
| D3 | Bounded analogy | n/a | no analogy (owner question 5) |
| D4 | Realistic examples | doubt | invented bill and vote are plausible but not real; real cases would need sourcing |
| D5 | Personal voice | pass (plan) | "you might expect" |
| D6 | Concise | doubt | judge at render; target about 1,300-1,600 words of prose |
| E1 | Interaction buys thinking | pass | prediction plus two goals; default state shows the finding (left verdict) and static fallback shows both |
| E2 | Explanation, not just output | pass | verdicts state the rule and the count against 35 |
| E3 | Motion only for change | pass | none |
| E4 | Generative activity | pass | prediction (scene 6), recall prompts (scene 9) |
| F1 (G) | Claims traceable | pass | ledger complete for planned claims; renderer must not add facts |
| F2 | Simplifications flagged | pass | bill-type rule, schematic seats, invented example, GG additions |
| F3 | Limits stated | pass | scope line |
| G1-G5 | Craft, accessibility, description, reading system, not default look | not yet checkable | specified in section 6; G5 doubt (system fonts) |
| H1 | Readers can answer | not yet | items T1-T4, R1-R2, W written (section 3, revised 2026-12-03); to run per the experiment README (machine screen, 5-reader pilot, crowd round) |
| H2, H3 | Confusion hotspots, memorability | not yet | predicted hotspot: scene 6 (which motion is voted on) |

### 7.2 Questions for the owner

1. **Correct the input's objection-bill route (D2)?** The input says an objection bill becomes law unless the
   Bundesrat objects within 14 days; the Basic Law requires the mediation committee first. Recommended: draw the GG
   route with an "added" flag. Alternative: keep the input's simpler route and footnote the difference.
2. **Real state names with invented positions, or anonymous states ("State A, 6 votes")?** Real names and real weights
   are more concrete and transferable to the news; invented positions next to real names could be misread as real
   politics. Recommended: real names, with "invented vote" flags on every figure that uses them.
3. **Prediction gate:** required before the right-hand verdict shows (as planned), or optional? This page could also
   serve as the own test in [exemplar teardowns, section 7](../../../wiki/syntheses/exemplar-teardowns.md#7-research-to-plan-learning-success)
   item 5: render it twice, with and without the gate, and score both with the section 3 items. Should that A/B be part of this
   experiment, and should the literature reading listed there (items 1-2, e.g. Kim, Reinecke and Hullman 2017 in full)
   be scheduled before the render, so that the prediction design rests on more than snippets?
4. **Colours:** Okabe-Ito blue, orange, green and vermillion overlap with German party colours. Acceptable (no party
   is shown), or switch the actors to a neutral scheme (e.g. two hues plus grey shapes)?
5. **Analogy:** add a bounded analogy for the two bill types ("a required co-signature vs. a notice period anyone can
   let pass"), or keep the page analogy-free as planned?
6. **Scene 5 density:** keep as one scene or split into "states vote as blocks" and "35 of all 69"?
7. **General knowledge as facts:** must statements like "the Bundestag is the directly elected federal parliament"
   carry an "added" flag, or is a definitional gloss exempt? (Affects how many flags the page shows.)
8. **Reader:** is the English-speaking newcomer the right reader, or should the page target German civics students
   (which would change misconceptions M1 and M4 and, under the project conventions, the language)?
