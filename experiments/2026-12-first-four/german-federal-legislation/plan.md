Status: approved by owner with changes (2026-12-03) - ready to render

**Change log (owner review, 2026-12-03).** Answers from the [review sheet](../review-sheet.md#entscheidungen-des-owners-2026-12-03)
("Entscheidungen des Owners"; unanswered items as pre-filled there) and research blocks RB1-RB3 applied. Each change
and its reason (README step 1):

- **No prediction prompt** (owner G11: legislation is one of the two pages in the exemplars' style). The scene-6
  prediction gate is removed; the 16-state sandbox with its two goals stays and opens with both verdicts visible. The
  scene-9 recall prompts are removed too, because the [teardowns](../../../wiki/syntheses/exemplar-teardowns.md) found
  no prediction, recall or self-explanation prompt on any exemplar (agent's reading of G11; same choice as the
  heat-pump plan). Scene 9 ends on the full route figure and the headline sentence. Patterns table (2.1, 2.2) updated.
- **Exemplar style made explicit:** a swimlane route figure grown scene by scene; the four actors bound to one hue each
  across prose (coloured names), lane labels, icons and every figure (section 4, "Entities and colours"); the scene-3
  and scene-5 wrong models made to fail stay.
- **Route drawn per Art. 77 Basic Law** (owner F1): for an objection bill the mediation committee comes before any
  objection, and the bill becomes law if the Bundesrat lets three weeks pass without calling it. Deviation from the
  input flagged "added" (scenes 7, 9; ledger rows 9, 41; model 1.6).
- **Defaults confirmed** (unanswered, pre-filled): real state names and weights with invented positions, flagged on
  every vote figure (F2); Okabe-Ito actor hues kept (F3); no analogy (F4); scene 5 stays one scene (F5); one persona,
  this page's English-speaking newcomer (G1, plan question 8); English (G2).
- **Font:** Literata embedded through the [shared page system](../shared/README.md) (owner G3); section 6 updated.
- **Misconceptions (1.5):** RB1 status kept (none documented); scene column updated; M5 gets a sourced real case
  (Brandenburg 2002) in a scene-5 details box (RB1 proposal; rubric D4).
- **Added claims sourced before rendering** (owner decision): every "added" ledger row now carries a URL and a
  `raw/` note; per-state votes now from the Bundesrat's state pages (row 18), 16 + 16 from the committee's rules of
  procedure (row 26). Nine claims added at review (rows 36-44), all sourced. Two claims dropped: scene 2 "a statement,
  not a vote" (the statement is itself a Bundesrat decision) and scene 5 "that is how many parliaments work"
  (unsourced; replaced by the Bundestag's own rule, row 36). No added claim is left unsourced.
- **Scene changes from RB1 (proposed in the former section 3.7, now applied):** scene 2 calls the statement a
  comment that goes to the Bundestag with the bill; scene 3 adds that a bill is accepted or rejected only as a whole and that the states shape content
  earlier (their comment) and later (the committee), never by editing; scene 4's flag names the other consent cases;
  scene 7's invented compromise picks up a point the Bundesrat raised in scene 2 (the committee has no right of
  initiative).
- **General-knowledge glosses** (plan question 7, unanswered): sourced in the ledger and listed in the sources
  section, no inline flag (owner decision 3 asks for a source *or* a flag); rows 32, 43.
- **Comprehension items frozen** in [items.md](items.md) (README step 2), with RB1's distractor proposals, RB2's
  prompt-near/far tags and RB3's pilot free-text tier, confidence rating and specification grid. Section 3 of this
  plan is now a pointer only; the items file is not given to the renderer or the rubric reviewer.
- **Measurement scope** (owner G4/G7, G6, G9): pilot with 5 readers from the owner's circle plus simulated readers;
  crowd round decided after the pilot; no prompt A/B add-on in this experiment.

# Plan: Who can stop a German federal law? (Bundestag, Bundesrat, mediation committee)

Pipeline steps 1-4 of the [text-to-explanation pipeline (DRAFT)](../../../wiki/processes/text-to-explanation-pipeline.md),
applied to [input.md](input.md) (English Wikipedia, "German Bundesrat", section "Tasks > Legislative process",
revision 1388741912, 582 words, CC BY-SA 4.0). Planned 2026-12-03 under the
[owner decisions](../../../wiki/syntheses/owner-decisions.md): single-file HTML, static first, at most one or two
interactive elements; explanatory devices may be invented, new facts are sourced or visibly flagged "added"; the
owner reviewed this plan before rendering (change log above); comprehension and liking are scored separately.
Output language: English.

Sources used in addition to the input (all read on 2026-12-03, in full unless stated; each has a `raw/` note):

| Key | Source | Used for |
|---|---|---|
| IN | [input.md](input.md) = https://en.wikipedia.org/wiki/German_Bundesrat, section "Legislative process". The Wikipedia section carries a "one source" maintenance tag (seen in the wikitext). | the main line |
| GG | Basic Law, official English translation, version including the amendment of 22 March 2025: https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html. Notes: [Art. 50-53, 76-79, 82, 121](../../../raw/experiment-research/basic-law-english-translation-2025.md); [Art. 38, 42, 62](../../../raw/experiment-research/basic-law-english-translation-2025-articles-38-42-62.md) | checking the input; the route per Art. 77; added facts |
| BR | Bundesrat, "Distribution of votes" (effective 2026.11.16) and "Plenary Session Voting": https://www.bundesrat.de/EN/organisation-en/stimmenverteilung-en/stimmenverteilung-en-node.html, https://www.bundesrat.de/EN/funktionen-en/plenarsitzung-en/abstimmung-en/abstimmung-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-votes-and-voting-pages-2026.md)) | 69, 35, 46; no elections; counting; abstention |
| BRproc | Bundesrat, "Legislation", "The legislative procedure", "Consent and objection bills" (English): https://www.bundesrat.de/EN/funktionen-en/gesetzgebung-en/verfahren-en/verfahren-en-node.html, https://www.bundesrat.de/EN/funktionen-en/gesetzgebung-en/zust-einspr-en/zust-einspr-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-legislative-procedure-pages-en.md)) | route, committee's role, whole-bill rule, consent cases |
| BRstates | Bundesrat, "Die Länder im Bundesrat" and the 16 state pages ("N Stimmen im Bundesrat"): https://www.bundesrat.de/DE/bundesrat/laender/laender-node.html ([note](../../../raw/experiment-research/bundesrat-de-composition-and-state-pages-2026.md)) | votes per state |
| FAQ | Bundesrat, "35 Fragen - 35 Antworten": https://www.bundesrat.de/DE/homepage/zeitstrahl-fragen/zeitstrahl-node.html ([note](../../../raw/experiment-research/bundesrat-35-questions-faq.md)) | consent cases (Q8), 16 + 16 (Q14), counting (Q15); what people ask (1.5) |
| GO-VA | Joint rules of procedure of the mediation committee (1951, as amended 2003): https://www.gesetze-im-internet.de/btbrggo/BJNR301030951.html ([note](../../../raw/experiment-research/vermittlungsausschuss-joint-rules-of-procedure-1951.md)) | 16 + 16 (§ 1); Bundestag votes on the proposal only (§ 10) |
| BVerfG | Federal Constitutional Court, press release on the judgment of 18 December 2002 (Immigration Act): https://www.bundesverfassungsgericht.de/SharedDocs/Pressemitteilungen/DE/2002/bvg02-113.html ([note](../../../raw/experiment-research/bverfg-2002-immigration-act-split-vote.md); judgment itself not read) | scene-5 details box |
| WP | Same Wikipedia article outside the input section: https://en.wikipedia.org/wiki/German_Bundesrat ([note](../../../raw/experiment-research/wikipedia-en-german-bundesrat-outside-input.md)) | en-bloc practice; cross-check of the vote table |
| WPde | German Wikipedia, "Vermittlungsausschuss": https://de.wikipedia.org/wiki/Vermittlungsausschuss ([note](../../../raw/experiment-research/wikipedia-de-vermittlungsausschuss.md)) | the committee's limits (constraint on the invented scene-7 story; not stated on the page) |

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
  plausible audience for an English page on this topic). Confirmed as the reader at owner review (G1, G2).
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
| Bundestag | the directly elected federal parliament (GG Art. 38(1)) | defined at first use; sourced gloss, no inline flag (ledger 32) |
| Bundesrat | not elected; members of the 16 state governments; a state "delegation" = that government's members (BR, GG Art. 51(1)) | defined at first use, scenes 2 and 5 |
| federal government | the chancellor and the federal ministers (GG Art. 62) | one clause; sourced gloss (ledger 43) |
| state / Land, "states" | 16 states; the input never says how many | scene 5 |
| statement | the Bundesrat's comment on a government draft, sent to the Bundestag with the bill (BRproc); not the Bundesrat's decision on the bill, which comes after the Bundestag's vote | one clause, scene 2; do **not** say "not a vote" (the comment is itself adopted by a Bundesrat vote) |
| urgent bill | the government declares it urgent; shortens the waiting time | details layer |
| approval bill / approval law | the input uses both words for one thing | page uses **approval bill** only; German term *Zustimmungsgesetz* once in brackets |
| objection bill / objection law | same | page uses **objection bill** only; *Einspruchsgesetz* once |
| "majority of all possible votes (currently 35 out of 69)" | the threshold is counted against all 69, not against votes cast; this is why abstaining equals no | scene 5, the key move |
| delegation must abstain | a state's votes are cast as one block (GG Art. 51(3)); coalition practice decides yes/no/abstain (WP) | scene 5 |
| "majority of its members (Chancellor majority)" | more than half of *all* members of the Bundestag, not of those present (GG Art. 121) | scene 8 |
| two-thirds majority (Bundesrat) | 46 of 69 votes (BR) | scene 8 |
| two-thirds majority (Bundestag override) | of votes cast, and at least a majority of all members (GG Art. 77(4)) | scene 8, flagged added |
| mediation committee | equal numbers from both chambers (input); 16 + 16 (GO-VA § 1) | scene 7 |
| "abbreviated legislative procedure" | the amended version is voted on again without a full new procedure | details layer |
| bicameral legislature / upper house | a second chamber that can shape bills (the reader's model) | scene 3, voiced as the reader's expectation |

### 1.5 Likely misconceptions of this reader

Status column added on 2026-12-03 by research block RB1 (README section 4) and unchanged at the item freeze. Values:
**documented** (with source and population), **plausible only** (no study of the belief found; related evidence
named), **not found** (searched, nothing found). Evidence is summarised in
[Bundesrat and second-chamber misconceptions](../../../wiki/concepts/bundesrat-and-second-chamber-misconceptions.md);
the search is recorded in [this note](../../../raw/experiment-research/second-chamber-misconceptions-search-2026-12-03.md).
**No misconception on this list is documented as a measured belief**: no study with belief data on the Bundesrat or
on second chambers was found for any population. "FAQ Qn" refers to the Bundesrat's list of the 35 questions it is
asked most ([note](../../../raw/experiment-research/bundesrat-35-questions-faq.md)), which shows what people ask, not
what they believe. Row M6 was added by RB1 as a code for the open answer, not as a new scene.

| ID | Wrong model (as the reader would say it) | RB1 status | Evidence (RB1, 2026-12-03) | Where it fails | Scene |
|---|---|---|---|---|---|
| M1 | "The Bundesrat is a senate: it debates and amends bills and sends its version back." | **plausible only** | No belief data. Expert contrast: the Bundesrat is a deliberate alternative to the US "Senatsmodell", chosen again against it in 1949 ([Lehmbruch 2009](../../../raw/experiment-research/lehmbruch-2009-der-bundesrat.md)); English Wikipedia's lead calls it only a "distant resemblance to an upper house" and its unreferenced "Criticism" section reports "frequent suggestions" of a US-style elected senate ([WP note](../../../raw/experiment-research/wikipedia-en-german-bundesrat-outside-input.md)). The input itself contrasts it with "an upper house in a true bicameral legislature" | the Bundesrat votes only on the Bundestag's text (IN P5), and only on the bill as a whole (BRproc); the text changes only through the mediation committee (GG Art. 77(2); GO-VA § 10) | 3, 7 |
| M2 | "Abstaining is neutral; 31 yes and 0 no should pass." | **plausible only** | No belief data. The Bundesrat pre-empts it: "it is not possible to adopt a 'neutral stance' by abstaining", and the effect "depends on the wording of a particular point put to the vote" ([BR note](../../../raw/experiment-research/bundesrat-de-votes-and-voting-pages-2026.md)); FAQ Q15 ("Gegenstimmen und Enthaltungen ... die gleiche Wirkung"). That the institution warns against it suggests it meets the error (assumption) | 35 of all 69 votes are needed (GG Art. 52(3); BR); the President counts only the votes for the motion (BR; FAQ Q15) | 1, 5, 6 |
| M3 | "The Bundesrat has one kind of power": it can veto any law, or it is only advisory. | **plausible only** (asked frequently) | FAQ Q7 "Kann der Bundesrat Gesetze verhindern?" is among the 35 most frequent questions; the answer is "Das kommt darauf an". No belief data on which of the two wrong forms people hold | the bill type decides (IN P2; GG Art. 77, 78) | 4, 6 |
| M4 | "Majority means majority of those voting." | **not found** | Nothing found on this rule for any population. US civics surveys (Annenberg) ask how a veto is overridden, i.e. the two-thirds threshold, not members versus present; seen as search snippets only, no figures used | GG Art. 77(4), 121: a majority of all Members (while ordinary Bundestag decisions do count votes cast, GG Art. 42(2)) | 8 |
| M5 | "Delegates vote individually, by party; a split state's votes cancel out." | **plausible only** (asked frequently) | FAQ Q18 "Dürfen die Länder ihre Stimmen in Ja und Nein aufteilen?" and Q3 (is the state opposition represented?) are among the most frequent questions. A real split vote: Brandenburg 2002, after which the Constitutional Court held its votes were not consent ([note](../../../raw/experiment-research/bverfg-2002-immigration-act-split-vote.md)); that is conduct of politicians, not a lay belief | GG Art. 51(3): votes only as a unit; a split coalition abstains (WP; IN); a split delegation's votes are invalid (BR; WP; BVerfG) | 5 (main line and details box) |
| M6 | "The Bundesrat is elected" or "its members are chosen like MPs." (added by RB1) | **plausible only** (asked frequently) | FAQ Q1 "Wer sitzt eigentlich im Bundesrat?" is the first of the 35; bundesrat.de: "'Elections to the Bundesrat' simply do not exist" | GG Art. 51(1): members of the state governments | 2, 5, 9 (inset) |

The transfer of any of this to the named reader (an English-speaking newcomer) remains (assumption): the FAQ comes
from German-speaking enquirers, and no source speaks about readers with a US or UK model. The pilot readers, the
simulated readers and the open "why" answer are the first test of these misconceptions for this reader. The
distractor consequences of RB1 are applied in the frozen item set, which is kept out of the renderer's input.

### 1.6 Extracted model: simulatable (a small rule system)

The voting part is a set of counting rules that can be computed exactly; the process part is a fixed route with
branches, drawn per Art. 77 of the Basic Law (owner F1). Rules, with source:

```
Bundesrat
  states s = 1..16, weight w(s) in {3,4,5,6}, sum w = 69               (BRstates; BR total; GG 51(2); WP table agrees)
  each state casts its w(s) votes as one block: for / against / abstain (GG 51(3)); a split block is invalid (BR; WP)
  practice: a state votes for or against only if its governing coalition agrees, else abstains (WP; IN)
  any Bundesrat decision passes iff votes FOR THE MOTION >= 35          (GG 52(3); BR "35 votes"; IN)
  the President counts only the votes for the motion                    (BR; FAQ Q15)
  a bill is accepted or rejected only as a whole                        (BRproc)
  position of state s on the bill: supports | opposes | split

Approval bill
  Bundesrat: consent / refuse / call the mediation committee            (BRproc; GG 77(2))
  motion = "consent";  consent iff sum w(supports) >= 35                 (IN; GG 52(3))
  no consent -> committee may be called by the Bundesrat, the Bundestag or the government (GG 77(2); BRproc: the
                latter two once consent is refused); IN "often"
             -> committee proposes; if it proposes changes, the Bundestag votes again, then the Bundesrat (>= 35)
                (GG 77(2); BRproc; GO-VA § 10; IN)
             -> otherwise the bill fails                                 (BRproc "cannot be adopted")

Objection bill (route per GG; the input skips the committee step, difference D2, flagged "added")
  within 3 weeks the Bundesrat may call the committee; if it does not -> becomes law   (GG 77(2), 78)
  committee proposes; if it proposes changes, the Bundestag votes again                 (GG 77(2); BRproc)
  then, within 2 weeks, the Bundesrat may object                                        (GG 77(3); BRproc)
  motion = "object";   objection iff sum w(opposes) >= 35                 (IN; GG 52(3))
  no objection -> becomes law                                            (IN; GG 78)
  objection with 35..45 votes -> Bundestag overrides with > 1/2 of ALL its members              (IN; GG 77(4), 121)
  objection with >= 46 votes  -> override needs 2/3 of votes cast AND > 1/2 of all members      (IN "two-thirds"; GG 77(4) adds the second part)
  overridden -> becomes law; not overridden -> fails                    (GG 78)

Split coalitions (abstain) therefore count AGAINST the bill in an approval vote and AGAINST the objection in an
objection vote.
```

The bill-type criterion ("directly affects the states or they would have to participate in its enforcement") is
taken from the input as a rule of thumb and flagged as a simplification; the Basic Law lists the consent cases
exhaustively (constitutional amendments, bills touching state finances, bills fixing how the states administer;
BRproc; FAQ Q8). The page names these in the scene-4 flag; the precise legal tests are not explained.

### 1.7 Checking the input against the Basic Law: differences found

Recorded here, not silently resolved; each becomes a flag on the page.

| # | Input says | GG (or other source) says | Plan |
|---|---|---|---|
| D1 | Bundesrat may respond "within six weeks or within three weeks if the government considers the bill to be urgent" | the comment period is six weeks; for a bill declared "particularly urgent" the government "may submit the bill to the Bundestag after three weeks ... even if it has not yet received the Bundesrat's comments" (Art. 76(2)) | details layer phrased so both are true: "the Bundestag can take the bill up after six weeks, or after three if the government declares it urgent"; footnote to GG |
| D2 | an objection bill "becomes a law if the Bundesrat does not object to it within 14 days" | the Bundesrat may object "once proceedings under paragraph (2) of this Article are completed" (the mediation committee, demanded within three weeks), then "within two weeks" (Art. 77(2),(3)); Art. 78 lists both failures to act; BRproc says the same | **decided (owner F1):** the GG route is drawn (committee before any objection; three weeks without a call -> law), flagged "added", with one line saying the source text simplifies it |
| D3 | "the matter is often referred to the so-called mediation committee" (passive) | the Bundesrat may demand it for any bill; for bills needing consent the Bundestag and the federal government may too (Art. 77(2)); BRproc: the latter two only once consent is refused | added, flagged, details layer |
| D4 | override of a two-thirds objection needs "a two-thirds majority" | "a two-thirds majority, including at least a majority of the Members of the Bundestag" (Art. 77(4)) | added, flagged, details layer |
| D5 | (no number of members of the mediation committee) | not in GG; GO-VA § 1: 16 from each chamber (FAQ Q14 and WPde agree) | added, flagged, sourced to GO-VA |
| D6 | (not in the input) | the Bundesrat's English page words the two-thirds override as "Two-thirds of the votes cast in the Bundestag or at least the votes of half of all members" (BRproc), which reads differently from Art. 77(4) ("including") | the page follows the Basic Law; the discrepancy is recorded in the BRproc note, not shown to readers |

### 1.8 Opportunity scan (what needs a figure)

- **Process with several actors** (P1, P2, P4): who hands the bill to whom, in which order, with branches and one
  loop. -> a swimlane route figure that is built up scene by scene.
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
combined with the "Comparison" row (contrasting cases) for the core scene, and the cross-cutting rule "a known
misconception trumps most other openings". Per owner decision G11 the page follows the exemplars' style: no
prediction, recall or self-explanation prompts; the reader's activity is the sandbox with two goals; colour binds the
actors across prose and figures ([semantic colour binding](../../../wiki/concepts/semantic-colour-binding.md)).

### 2.1 Chosen patterns

| Pattern | Where | Why (one line) |
|---|---|---|
| [Concrete hook](../../../wiki/patterns/concrete-hook.md) | scene 1 | a bill that fails although no state voted against it is a puzzle that needs no prior knowledge (stated, not asked: the reader is not asked to commit to an answer) |
| [Minimal running example](../../../wiki/patterns/minimal-running-example.md) | all scenes | one invented bill (the "Heat Protection Act") and one vote configuration, followed through every figure, so nothing has to be re-learned |
| [Swimlane and step list](../../../wiki/patterns/swimlane-and-step-list.md) | scenes 2, 3, 4, 7, 9 | "who does what in which order" with hand-offs is exactly the swimlane question; Passera's measured advantage for re-laid procedures |
| [One new thing per step](../../../wiki/patterns/one-new-thing-per-step.md) | storyboard | the swimlane grows by one element per scene over a constant frame; older elements turn grey |
| [But/therefore spine](../../../wiki/patterns/but-therefore-spine.md) | transitions | process content invites "and then"; each scene is linked by why the next step exists |
| [Wrong model made to fail](../../../wiki/patterns/wrong-model-made-to-fail.md) | scenes 3, 5 | M1 (senate) and M2 (abstention neutral) are voiced, shown to predict wrongly on the running example, then repaired |
| [Contrasting cases](../../../wiki/patterns/contrasting-cases.md) | scenes 4, 6 | two versions of the same bill differing in one line (state enforcement), and the same vote read under two rules |
| [Input-output figure](../../../wiki/patterns/input-output-figure.md) | scene 6 | the reader changes state positions and watches both verdicts; informative default (both verdicts shown), instruction line, two goals |
| [Unit pictogram chart](../../../wiki/patterns/unit-pictogram-chart.md) | scenes 5, 6, 8 | 69 same-size vote dots make "35 of all 69" countable and make abstentions visible as dots that are not "for" |
| [Colour-coded vocabulary](../../../wiki/patterns/colour-coded-vocabulary.md) | page-wide | four actors bound to one hue each, in prose names, lane labels, icons and every figure (exemplar style) |
| [Accent on grey](../../../wiki/patterns/accent-on-grey.md) | every figure | the new element of each scene at full weight; the threshold line and verdict in the one accent |
| [Annotate the finding](../../../wiki/patterns/annotate-the-finding.md) | every figure | each figure has a sentence title and direct labels; no legends to decode |
| [Main line plus details](../../../wiki/patterns/main-line-plus-details.md) | scenes 2, 4, 5, 7, 8 | deadlines, the full list of consent cases, the Brandenburg case, who may call the committee and the two-thirds fine print are reference, kept in expandable notes |
| [Flagged simplifications and sources](../../../wiki/patterns/flagged-simplifications-and-sources.md) | page-wide | invented bill and votes, the bill-type rule of thumb and every GG addition carry visible flags; sources section from the ledger |
| [Layered figure description](../../../wiki/patterns/layered-figure-description.md) | every figure | short alt, collapsed long description, data table for the vote chart |
| [Page system from tokens](../../../wiki/patterns/page-system-from-tokens.md) | section 6 | the shared page system of the experiment, one hue order for this page |
| [Plan before render](../../../wiki/patterns/plan-before-render.md), [test with questions, not ratings](../../../wiki/patterns/test-with-questions-not-ratings.md) | this document | plan reviewed as text; items written before the storyboard and frozen in a separate file |

### 2.2 Considered and rejected

| Pattern | Reason for rejecting |
|---|---|
| [Predict, then reveal](../../../wiki/patterns/predict-then-reveal.md) | planned for scene 6 until the owner review; removed by owner decision G11 (two pages with prompts, two in the exemplars' style without). RB2 adds that a prompt acts as a prequestion and would favour prompt-near items ([prompt-item overlap](../../../wiki/concepts/prompt-item-overlap.md)) |
| [Self-explanation and recall prompts](../../../wiki/patterns/self-explanation-and-recall-prompts.md) | planned for scene 9; removed with the prediction prompt, because no exemplar uses them ([teardowns, section 3 item 10](../../../wiki/syntheses/exemplar-teardowns.md)) and two of the three overlapped the test items |
| [Bounded analogy](../../../wiki/patterns/bounded-analogy.md) | a candidate ("a co-signature that is required vs. a notice period anyone can let pass") was weighed; the contrasting cases on the real rule are more direct, and an analogy adds load. Owner F4: no analogy |
| [Branching scenario](../../../wiki/patterns/branching-scenario.md) | the reader is not an actor making judgement calls; the branches are fixed by rules, which the swimlane shows completely |
| [Simulation as argument](../../../wiki/patterns/simulation-as-argument.md) | the rule system is small; the sandbox gets the self-derived result without a multi-round simulation |
| [Uniform-scale timeline](../../../wiki/patterns/uniform-scale-timeline.md) | durations (3, 6, 9 weeks; 14 days) are reference, not the finding; a timeline would make them the visual subject |
| [Slider becomes axis](../../../wiki/patterns/slider-becomes-axis.md), [reactive sentence](../../../wiki/patterns/reactive-sentence.md) | no continuous parameter: inputs are 16 discrete state positions with fixed weights |
| [Black-box zoom](../../../wiki/patterns/black-box-zoom.md) | the content is a route between actors, not a system with nested levels |
| [Flaw-and-fix path](../../../wiki/patterns/flaw-and-fix-path.md) | would need a sourced design history of why the rules are as they are; only the vote weighting has one (BR) |
| [Grammar diagram from triples](../../../wiki/patterns/grammar-diagram-from-triples.md) | a concept map of bodies and powers would show structure, not the order and the counting rule that make the point |
| [Worked example, then faded twin](../../../wiki/patterns/worked-example-then-faded-twin.md) | a skill pattern; the page builds understanding, and practice would overlap the held-out items |
| [Key-frame panels](../../../wiki/patterns/key-frame-panels.md) as a separate form | the progressive swimlane already gives one still per state; no motion is needed |
| [One-page explainer](../../../wiki/patterns/one-page-explainer.md) | possible later render of the final swimlane (scene 9) as a cheat sheet; not the first format |

---

## 3. Comprehension check (frozen 2026-12-03; held out)

The items (4 transfer, 2 retention, 1 open "why" answer, reserves, specification grid) are frozen in
[items.md](items.md). **That file is not given to the renderer or to the rubric reviewer, and this section is removed
from the plan the renderer receives** (README steps 3 and 5). Constraint for the renderer: the page must not add
worked scenarios, vote counts or override cases beyond those in section 4; every number on the page comes from the
running example, the ledger or the scene-6 data array.

Liking (separate score, never added to comprehension): collected after reading and before the items, while the page
is still visible: VisAWI-S, 3 reverse-scored extraneous-load items as perceived clarity, 1 feeling-of-learning item
([README section 6](../README.md#6-measuring-liking)).

---

## 4. Storyboard

**Running example (invented, flagged on the page):** the *Heat Protection Act*. Version A: every state's health
offices must check care homes for a heat plan (states enforce it -> approval bill under the input's rule of thumb).
Version B: only federal agencies must keep heat plans for their own buildings (no state role -> objection bill).
In its comment on the government's draft (scene 2) the Bundesrat asks the federal government to pay for the
inspections; the government does not take this up. This plants the point the mediation committee later settles
(scene 7), because the committee can only work on disagreements already raised (WPde, summarising the Constitutional
Court; constraint on the invented story, not a claim on the page).
**Running vote (invented):** supports: Baden-Württemberg 6, Bavaria 6, North Rhine-Westphalia 6, Hesse 5, Berlin 4,
Saxony 4 = 31. Split coalitions: Lower Saxony 6, Brandenburg 4, Rhineland-Palatinate 4, Saxony-Anhalt 4,
Schleswig-Holstein 4, Thuringia 4, Bremen 3, Hamburg 3, Mecklenburg-Vorpommern 3, Saarland 3 = 38. Opposes: none.
Total 69. State names and vote weights are real (BRstates); the positions are made up and every figure that shows
them carries an "invented vote" flag (owner F2).

**Entities and colours** (bound hues from the shared page system; no party appears on the page, and the hues are
not used for parties; owner F3 keeps them):
- Federal government: `c5` orange, icon: a building with a flag.
- Bundestag: `c1` blue, icon: a semicircle of seats.
- Bundesrat: `c4` reddish purple, icon: a row of 16 small blocks.
- Mediation committee: `c3` bluish green, icon: a table with two halves (one edge blue, one edge purple).
- Accent `c2` vermillion: reserved for the threshold lines (35, 46, half of members) and the verdict of each figure.
- **Binding across prose and figures (exemplar style):** every mention of an actor in the prose is set in its hue's
  text shade (`<span class="c1">Bundestag</span>` etc.), the same hue marks its lane label, its icon and its boxes in
  every figure, and nothing else on the page uses these four hues. The accent is never used for an actor.
- Vote positions are not hues: *supports* = solid ink dot, and a tick drawn as an SVG path on the state tile;
  *opposes* = ink ring with a drawn cross; *split / abstains* = `--context` grey hollow dot with a dash. Each position
  is also written as a word. (Tick and cross are paths: the embedded font subset has no check-mark glyphs.)

**The swimlane frame (constant across scenes 2-4, 7, 9):** three horizontal lanes top to bottom: Federal government,
Bundestag, Bundesrat (lane labels at the left in the bound text shade, lane fill the hue's tint). Time runs left to
right without a scale (order only, stated in the caption). Steps are rounded boxes in the lane of the actor; hand-offs
are arrows crossing lanes, drawn heavier. The mediation committee appears in scene 7 as a box straddling the
Bundestag and Bundesrat lanes. On screens narrower than 36em the frame becomes a vertical step list with a coloured
lane tag on each step (same order, same colours; the shared system's phone twin).

**The route, drawn per Art. 77 Basic Law (owner F1; complete in scene 9):** government drafts -> Bundesrat comments
-> Bundestag adopts -> Bundesrat, forked by bill type. *Approval bill:* consent -> law; no consent -> mediation
committee (called by the Bundesrat, the Bundestag or the government) -> if it proposes changes, Bundestag votes again
-> Bundesrat votes again: consent -> law, no consent -> fails; no committee or no agreement -> fails. *Objection
bill:* three weeks pass without a call for the committee -> law (flag "added"); committee called -> if it proposes
changes, Bundestag votes again -> Bundesrat may object within two weeks (flag "added": the committee comes first) ->
no objection -> law; objection -> Bundestag override -> law, or no override -> fails. One small note at the objection
branch: "The source text skips the committee step for objection bills; drawn here per Art. 77 of the Basic Law."
End states "Law" (then certification and promulgation, a grey stub marked "not covered") and "Fails".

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
- **New thing:** three bodies can start a bill (government, Bundestag, Bundesrat), but every bill is adopted in the
  Bundestag first; government bills detour through the Bundesrat for a comment, Bundesrat bills through the
  government.
- **Prose gist:** Our act starts with the federal government (the chancellor and the federal ministers). Before the
  Bundestag, the directly elected federal parliament, may debate it, the Bundesrat gets to comment on the draft. Its
  comment goes to the Bundestag together with the bill; in our example it asks the federal government to pay for the
  inspections, and the government says no. A bill the Bundesrat starts itself makes the mirror detour through the
  government. Either way, the bill is adopted or rejected in the Bundestag; the Bundesrat's decision on the bill
  comes after that.
- **Figure:** swimlane frame. Three start dots, one per lane, labelled "can start a bill". The government route is
  drawn at full weight: government box "Drafts the bill" -> arrow down to Bundesrat box "Comments on the draft" ->
  arrow up to Bundestag box "Debates and votes" (the comment rides along on the arrow as a small note card, flag
  "invented" on its content "asks for federal money"). The Bundestag-start and Bundesrat-start routes are thin grey
  arrows converging on the same Bundestag box (the Bundesrat route via a small grey government box "adds its view").
  Annotation by the Bundestag box: "Every route passes here." Caption: "Order only; the lanes have no time scale."
- **Details layer (collapsed):** "The Bundestag can take the bill up after six weeks, or after three if the government
  declares it urgent; the Bundesrat can ask for nine weeks (six for urgent bills)." Footnote to IN and GG Art. 76(2)
  (difference D1).
- **Interaction:** none.
- **Connective:** *Therefore* the Bundesrat always meets a bill a second time, after the Bundestag has voted. *But*
  what can it do then?

### Scene 3. The Bundesrat can say yes or no, never "yes, but"
- **New thing:** the Bundesrat decides only after the Bundestag, only on the Bundestag's exact text, and only on the
  bill as a whole; it cannot amend.
- **Prose gist:** If you know the US Senate or the House of Lords, you might expect a second chamber to rewrite the
  bill and send it back. That is the picture to drop: the Bundesrat receives the text as the Bundestag passed it and
  can only accept or reject it as it stands, as a whole, never part of it, even when it started the bill itself. The
  states do try to shape the content, but at other points: through their comment on the draft (scene 2) and, later,
  through the mediation committee (scene 7). They never edit the adopted text.
- **Figure:** two aligned panels, identical layout, same bill card (a page with five grey lines, line 3 highlighted).
  Left panel titled "What you might expect from a second chamber" (marked with a dashed outline and an "expectation"
  tag): a pen edits line 3, a return arrow goes back to the Bundestag. Right panel titled "What the Bundesrat can do":
  the same card, no pen, the whole card inside one bracket, two stamps beside it ("consent" / "object", greyed until
  scene 4 says which applies). Purple only on the Bundesrat label; the edited line in the left panel in `--context`
  grey with a strike-through marker "not possible". Title: "The Bundesrat never edits the text it receives."
  Flag "added" on "as a whole" (ledger 38).
- **Interaction:** none.
- **Connective:** *But* the two stamps are not the same kind of power, and which one the Bundesrat holds depends on
  the bill.

### Scene 4. Two kinds of bill
- **New thing:** approval bill vs objection bill, and the rule of thumb that sorts them.
- **Prose gist:** Version A of our act makes state health offices do the checking, so the states must enforce it:
  an approval bill, which needs the Bundesrat's consent. Version B leaves the states out: an objection bill, which
  becomes law unless the Bundesrat objects. One line of the bill decides which game is played.
- **Figure:** contrasting cases. Two bill cards side by side, identical except the highlighted line ("checked by state
  health offices" / "applies to federal agencies only"), difference marked in purple. Below each, the swimlane's
  Bundesrat lane forks: left branch "Approval bill: needs consent", right branch "Objection bill: law unless the
  Bundesrat objects". Flag under the cards: "Rule of thumb from the source; simplified." Title: "Whether the states
  have to carry it out decides what the Bundesrat may do."
- **Details layer (collapsed), flagged "added" (ledger 39):** "The Basic Law lists exactly which bills need consent.
  Besides bills that fix how the states must carry out a law, they include constitutional amendments and bills that
  touch the states' finances, such as taxes whose revenue goes wholly or partly to the states. Every other bill is an objection bill."
- **Interaction:** none.
- **Connective:** *So* version A, our failed act, needed consent. *But* 31 to 0 sounds like consent. Why not?

### Scene 5. How the Bundesrat counts (the answer to the puzzle)
- **New thing:** states vote as blocks; a split coalition abstains; any decision needs 35 of *all* 69 votes, so an
  abstention works like a no.
- **Prose gist:** The Bundesrat is made of the 16 state governments, each with 3 to 6 votes, 69 in all; nobody is
  elected to it. A state casts its votes as one block, and a coalition that disagrees abstains. A decision needs 35
  votes for it, counted against all 69: in the chamber, the President usually counts only the votes for the motion, so the 38
  abstentions in our vote are simply 38 votes that are not "for". 31 is short of 35, so there was no consent. If you
  expected the abstentions not to count, you were using the Bundestag's rule: its ordinary decisions need a majority
  of the votes cast (flag "added", ledger 36). The Bundesrat's rule is different, and here it predicts the result.
- **Figure:** unit chart. 16 state tiles in one row (wrapping to two rows on a phone), each holding as many dots as
  the state has votes, labelled with the state name and number (real weights). Running-vote positions: 31 solid
  ink dots, 38 grey hollow dots. Under the tiles, a single 69-unit bar filled left to right with the "for" dots, and a
  vermillion line at 35 labelled "35: needed for any decision". Annotation at the gap: "4 short". A faint ghost bar
  above, marked "If abstentions did not count: 31 to 0 -> passes (not the rule)", in `--context` grey, dashed,
  crossed out. Title: "Abstaining counts like voting no." Flag: "Invented vote; real vote weights". Data table
  (collapsed on phone): state, votes, position.
- **Details layer (collapsed), real case, flagged "added" (ledger 40):** "What if a coalition does not abstain but
  splits its vote? It happened in 2002, on the Immigration Act: members of Brandenburg's government cast the state's
  four votes differently. The Bundesrat's President asked again and counted Brandenburg as yes. The Federal
  Constitutional Court ruled in December 2002 that Brandenburg had not given its consent, so the act was void. A split
  vote does not count as half yes; the state's votes are not valid as a yes at all."
- **Interaction:** none (the same chart becomes interactive in scene 6).
- **Connective:** *But* what happens to the very same vote if the bill is version B?

### Scene 6. Same vote, other bill (the interactive element)
- **New thing:** for an objection bill the same rule cuts the other way: an objection also needs 35 votes, so silence
  and split coalitions now help the bill.
- **Prose gist:** Keep every state where it was. Now the bill is version B, an objection bill. To stop it, the
  Bundesrat would have to adopt an objection, and an objection, like every Bundesrat decision, needs 35 votes for it.
  Nobody in our vote opposes the bill, so nobody votes to object: version B becomes law with exactly the vote that
  killed version A. The same abstentions that blocked the first bill let the second through. (Strictly, an objection
  vote comes only after the mediation committee, scene 7; the count is the same.)
- **Figure:** the scene-5 unit chart on top (same tiles, same positions). Below it, two verdict panels side by side,
  same layout: left "Version A, approval bill: votes for consent" with a 69-unit bar filled by *supports* dots and the
  35 line; right "Version B, objection bill: votes to object" with a 69-unit bar filled by *opposes* dots and the 35
  line (and a second line at 46, labelled "46: two thirds"). Each panel ends in a verdict sentence: left "No consent:
  fails (unless the mediation committee finds a version that wins 35)", right "No objection: becomes law". Both
  panels are visible from the start. Flag: "Invented vote".
- **Interaction (no prediction prompt, owner G11):**
  - *What the reader does:* the 16 state tiles are controls: each cycles supports -> split -> opposes (click, or
    keyboard on the matching row of the data table). Both bars and verdicts recompute at once.
  - *Goals offered in an instruction line above the figure:* "Find the smallest change that lets version A pass."
    (one state with 4 or more votes from split to supports is enough; a 3-vote state is not) and "Make an objection to
    version B succeed. How few states can do it?" (seven; no six states together reach 35:
    for example the four 6-vote states, Hesse, one 4-vote and one 3-vote state make 36). When the objection reaches
    35, the right verdict changes to "Objection: the Bundestag can overrule it with a majority of all its members"; at
    46 to "... with two thirds of the votes cast, including a majority of all members". When consent reaches 35, the
    left verdict changes to "Consent: becomes law".
  - *What it should make them think:* the bill type, not the vote, decides; abstentions switch sides between the two
    panels.
  - *Default state:* the running vote with both verdicts visible (the finding is on screen before any click).
    Without JavaScript (static first): the same two panels for the running vote, the data table shows the positions,
    and the goal line is replaced by two static sentences giving the goals' answers; nothing is lost but the sandbox.
    A "Reset to the example" button restores the default.
- **Connective:** *But* "fails" and "objection" are not the end of the road in either case.

### Scene 7. The only place where the text can change: the mediation committee
- **New thing:** the mediation committee (16 members from each chamber) can propose changes; a changed bill must
  pass the Bundestag again and then the Bundesrat; for an objection bill the committee must come before any
  objection.
- **Prose gist:** When the Bundesrat withholds consent, the bill often goes to the mediation committee, where 16
  members of the Bundestag and 16 of the Bundesrat bargain over changes. The committee cannot change the law itself;
  it can only propose. If it proposes an amended version, the Bundestag votes again, then the Bundesrat. Suppose the
  committee takes up the point the Bundesrat raised in its first comment and proposes federal money for the
  inspections, and two states whose coalitions were split (Lower Saxony 6, Bremen 3) now agree: 40 votes, consent.
  (Added from the Basic Law: for an objection bill, the Bundesrat must call the committee within three weeks if it
  wants to object at all; if it lets the three weeks pass, the bill becomes law.)
- **Figure:** swimlane frame, earlier steps grey. New in full colour: a green committee box straddling the Bundestag
  and Bundesrat lanes, its two halves edged blue and purple, labelled "Mediation committee: 16 + 16 members, proposes
  changes". A loop arrow: Bundesrat "no consent" -> committee -> Bundestag "votes again" -> Bundesrat "votes again:
  40 for -> consent" with the 35 line as a small inline gauge. On the objection branch (grey, thinner): "3 weeks, no
  committee called -> law" and "committee first, then objection possible", both flagged "added (GG Art. 77)". Flags:
  "Invented outcome" on the 40; "16 + 16: added" (ledger 26).
- **Details layer:** who may call the committee (the Bundesrat for any bill; for approval bills also the Bundestag and
  the government, once consent is refused; GG Art. 77(2), BRproc); "the amended version goes through an abbreviated
  procedure" (IN).
- **Interaction:** none.
- **Connective:** *And if* the Bundesrat does object to an objection bill, *then* the last word goes back to the
  Bundestag.

### Scene 8. When the Bundesrat objects, the Bundestag can overrule it
- **New thing:** the override, its two thresholds, and "majority of all members" (absentees count against).
- **Prose gist:** Suppose states with 40 votes oppose version B and object. The Bundestag can overrule them, but it
  needs more than half of *all* its members, not just of those in the room; this is one of the cases where the
  Bundestag's usual "majority of votes cast" does not apply. If the Bundesrat objects with two thirds (46 votes or
  more), the Bundestag needs two thirds too. So an objection can delay and raise the bar; it cannot by itself stop
  the bill.
- **Figure:** two parts. (a) A two-step ladder in the Bundesrat lane colour: "Objection with 35-45 votes" -> arrow to
  Bundestag "needs a majority of all members"; "Objection with 46-69 votes" -> "needs two thirds of the votes cast
  (and a majority of all members)", the second clause flagged "added (GG Art. 77(4))". The example objection (40) is
  marked on the lower step. (b) A seat strip of 100 squares, "each square = 1% of seats (schematic)": 54 coalition
  squares, 6 of them hollow labelled "absent", a vermillion line after square 50 labelled "majority of all members".
  Verdict: "48 present coalition members are not enough, even with nobody voting against." Flag: "Invented numbers".
  Title: "Absent members count against an override."
- **Interaction:** none (the scene-6 sandbox already shows the 35 and 46 switches).
- **Connective:** *Therefore* we can now draw the whole route, and one odd consequence.

### Scene 9. The whole route, and one odd consequence
- **New thing:** consolidation; plus the consequence that the Bundesrat can start a bill and later reject it.
- **Prose gist:** All paths on one map: three starts, one Bundestag vote, the fork by bill type, the committee loop,
  the override. Because the Bundesrat decides after the Bundestag and its members are whoever governs the states at
  that moment, it can even propose a bill and then reject it once a state election has changed the majority. The page
  closes on the headline sentence: for some bills, silence in the Bundesrat means no; for the rest, silence means
  yes.
- **Figure:** the full swimlane route per Art. 77 (section 4, "The route"), all elements in their actor colours at
  reduced weight, the end states "Law" and "Fails" labelled; the route of version A (no consent -> committee -> law)
  traced as a thick vermillion line labelled "Version A's route" (labelled, so that it is not told apart from the
  orange government lane by colour alone). A small inset annotation on the Bundesrat lane: "Who sits here changes
  with every state election." Flags "added (GG Art. 77)" on the objection branch's committee step and on "3 weeks,
  no committee -> law".
- **No recall or self-explanation prompts** (owner G11; change log).
- **Scope line (visible):** "Not covered: the Bundestag's internal readings, the Federal President's certification and
  promulgation (GG Art. 82), constitutional amendments (two thirds in both chambers, GG Art. 79(2)), and the exact legal
  tests for which bills need consent."
- **Sources section:** generated from the claims ledger; flags explained in one line ("Invented: made up to explain.
  Added: not in the source text; source given."). Definitional glosses (ledger 32, 43) appear in the sources section
  without an inline flag.

### Plan review notes (lint on the outline, simulated naive reader)

- Motivating question: yes (scene 1). Concrete before abstract: the vote precedes the rule (scene 5), the bill
  versions precede the bill-type rule (scene 4). One new thing per step: yes; scene 5 carries three linked facts
  (blocks, split -> abstain, 35 of 69), which is the densest step; kept as one scene (owner F5). The Brandenburg case
  sits in a collapsed details box so that it adds no load to the main line. Connectives are but/therefore
  throughout.
- Simulated naive reader (one pass, by the planner, so of limited value): scene 2 "comment" may read as a decision on
  the bill -> the prose says the decision comes after the Bundestag. Scene 4 "why does enforcement matter?" -> no
  reason is given in the input; leave as stated rule, do not invent a rationale. Scene 6 "why can an objection bill
  not be objected to with 31 vs 0?" -> confusion likely about which motion is voted on; verdict panels must name the
  motion ("votes *to object*"), and the prose says it in words (the Bundesrat's own voting page ties the effect of an
  abstention to "the wording of a particular point put to the vote"). Scene 8 "why 100 squares if the Bundestag has
  more members?" -> schematic flag covers it.

---

## 5. Claims ledger

Status codes: **IN** = in the input (quoted passage); **ADD** = added from outside the input, source given, flagged
"added" on the page; **ADD-G** = added definitional gloss, source given, listed in the sources section without an
inline flag (plan question 7, resolved at review); **INV** = invented explanatory device (allowed), flagged
"invented"; **ASM** = added (assumption), flagged. Numbers verbatim from the source. Every ADD and ADD-G row names
its URL and `raw/` note (owner decision: added claims sourced before rendering). Short keys refer to the sources
table at the top.

| # | Claim as it will appear | Status | Source and passage |
|---|---|---|---|
| 1 | The federal government, the Bundestag and the Bundesrat can start a bill. | IN | "one of three constitutional bodies (along with the Bundestag and the federal government) that have the right of initiative" |
| 2 | Government bills go to the Bundesrat for a statement (comment) first. | IN | "Legislative initiatives by the federal government must be formally brought to the attention of the Bundesrat, which may respond to them with a statement" |
| 3 | Comment period "six weeks", "three weeks" if urgent; extension to "nine weeks" or "six weeks" for urgent bills. | IN, checked against GG (D1) | IN P1; GG Art. 76(2), https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)) |
| 4 | The Bundestag can debate a government bill only after the statement or the deadline. | IN | "The bill can only be discussed in the Bundestag once this statement has been made or the deadline runs out." |
| 5 | Bundesrat bills go to the federal government for a statement first. | IN | "it must first be submitted to the Federal Government for a statement before the Bundestag can deal with it" |
| 6 | A bill adopted by the Bundestag is forwarded to the Bundesrat. | IN | "If the Bundestag adopts a bill, it must be forwarded to the Bundesrat." |
| 7 | Approval bill: affects the states directly or they must take part in enforcing it; needs the Bundesrat's consent by majority. | IN (rule of thumb, flagged as simplified; see 39) | "If a proposed law directly affects the states or if they would have to participate in its enforcement, it is called an 'approval bill'" |
| 8 | Objection bill: becomes law unless the Bundesrat objects within "14 days". | IN, amended by GG (D2) | IN P2; GG Art. 77(3) "within two weeks" after mediation proceedings; the page uses the GG route (rows 9, 41) |
| 9 | The Bundesrat may object only after the mediation committee has been called and has finished (objection bills). | ADD | GG Art. 77(2),(3): "once proceedings under paragraph (2) of this Article are completed, may within two weeks object", https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)); BRproc: "A mediation procedure must be concluded before the Bundesrat can submit an objection to a bill.", https://www.bundesrat.de/EN/funktionen-en/gesetzgebung-en/verfahren-en/verfahren-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-legislative-procedure-pages-en.md)) |
| 10 | Bundestag can overrule an objection with a majority of its members. | IN | "the Bundestag can overrule the objection with a majority of its members (Chancellor majority)" |
| 11 | "Majority of members" means of all members, not those present. | ADD | GG Art. 121: "a majority of the number of their members specified by a law", https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)) |
| 12 | Objection with two thirds -> override needs two thirds. | IN | "If the Bundesrat lodges an objection with a two-thirds majority, the Bundestag can only overrule it with a two-thirds majority." |
| 13 | ... "including at least a majority of the Members of the Bundestag". | ADD | GG Art. 77(4), https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)). BRproc words it differently (D6); the page follows the GG |
| 14 | Two thirds of the Bundesrat = 46 votes. | ADD | BR: "46 votes constitute the two-thirds majority that is required in some cases", https://www.bundesrat.de/EN/organisation-en/stimmenverteilung-en/stimmenverteilung-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-votes-and-voting-pages-2026.md)) |
| 15 | Any Bundesrat decision needs a majority of all possible votes, "35 out of 69". | IN, confirmed | IN P3; BR "35 votes are therefore needed to achieve an absolute majority"; GG Art. 52(3) |
| 16 | 69 votes in total. | IN, confirmed | IN "35 out of 69"; BR "The Bundesrat has a total of 69 votes" |
| 17 | Each state has 3 to 6 votes by population. | ADD | GG Art. 51(2): "at least three votes ... more than seven million inhabitants six votes", https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)) |
| 18 | Votes per state: Baden-Württemberg 6, Bavaria 6, Berlin 4, Brandenburg 4, Bremen 3, Hamburg 3, Hesse 5, Lower Saxony 6, Mecklenburg-Vorpommern 3, North Rhine-Westphalia 6, Rhineland-Palatinate 4, Saarland 3, Saxony 4, Saxony-Anhalt 4, Schleswig-Holstein 4, Thuringia 4 (sum 69). | ADD | BRstates: each state page gives "N Stimmen im Bundesrat", https://www.bundesrat.de/DE/bundesrat/laender/laender-node.html and `.../laender/<code>/<code>-node.html` ([note](../../../raw/experiment-research/bundesrat-de-composition-and-state-pages-2026.md)); agrees with GG Art. 51(2) applied to the inhabitants on the same pages and with the WP table |
| 19 | A state's votes are cast as one block. | ADD | GG Art. 51(3): "The votes of each Land may be cast only as a unit", https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)) |
| 20 | A delegation votes yes only with consensus in its government; otherwise it abstains, which has the effect of a no. | IN | "A delegation can only vote yes on a motion if there is a consensus in the respective state government. If such a consensus does not exist ... the delegation must abstain, which in effect has the same result as a no vote." |
| 21 | Most state governments are multi-party coalitions. | IN | "(which is often the case, as most state governments are multi-party coalitions)" |
| 22 | For approval bills a majority must be present; for objection bills it suffices that no majority forms against. | IN | "In short, for approval bills, a majority must be present in the Bundesrat, while for objection laws, it is sufficient if no majority is formed against them." |
| 23 | An objection needs 35 votes (implied by 15 and 22). | IN (inference), confirmed | GG Art. 52(3) "Decisions of the Bundesrat shall require at least a majority of its votes." |
| 24 | The Bundesrat can never amend a bill. | IN | "Under no circumstances can the Bundesrat amend a bill." |
| 25 | After a rejection, especially of approval bills, the bill often goes to the mediation committee of equal numbers from both chambers. | IN | "the matter is often referred to the so-called mediation committee, a body made up of an equal number of members of the Bundestag and Bundesrat" |
| 26 | 16 members from each chamber. | ADD | GO-VA § 1: "Bundestag und Bundesrat entsenden je 16 ihrer Mitglieder", https://www.gesetze-im-internet.de/btbrggo/BJNR301030951.html ([note](../../../raw/experiment-research/vermittlungsausschuss-joint-rules-of-procedure-1951.md)); FAQ Q14 and WPde agree |
| 27 | The Bundesrat may call the committee for any bill; for consent bills also the Bundestag and the government (once consent is refused). | ADD | GG Art. 77(2), https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)); BRproc "only possible for the Bundestag and the Federal Government ... if the Bundesrat has refused to consent", https://www.bundesrat.de/EN/funktionen-en/gesetzgebung-en/verfahren-en/verfahren-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-legislative-procedure-pages-en.md)) |
| 28 | An amended version must pass both chambers again (abbreviated procedure). | IN | "A version amended in this way must then be passed again by a majority in both chambers ... abbreviated legislative procedure" |
| 29 | The Bundesrat decides only after the Bundestag and only on the Bundestag's text, even for its own bills. | IN | "the Bundesrat always decides on a bill only after the Bundestag and can adopt it only in the form adopted by the Bundestag – even if the bill originated in the Bundesrat itself" |
| 30 | The Bundesrat can propose a bill and later reject it after its majority changed. | IN | "It is even possible for the Bundesrat to first propose a bill and then reject it after the law has been passed in the Bundestag because the majority in the chamber has changed in the meantime." |
| 31 | The Bundesrat's members are members of the state governments; nobody is elected to it; its make-up changes with state elections. | ADD | GG Art. 51(1), https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)); BR "'Elections to the Bundesrat' simply do not exist", https://www.bundesrat.de/EN/organisation-en/stimmenverteilung-en/stimmenverteilung-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-votes-and-voting-pages-2026.md)); BRstates composition page, https://www.bundesrat.de/DE/bundesrat/verteilung/verteilung-node.html ([note](../../../raw/experiment-research/bundesrat-de-composition-and-state-pages-2026.md)) |
| 32 | The Bundestag is the directly elected federal parliament. | ADD-G | GG Art. 38(1): "Members of the German Bundestag shall be elected in general, direct, free, equal and secret elections.", https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025-articles-38-42-62.md)). Was ASM before review |
| 33 | Out of scope: certification and promulgation; constitutional amendments need two thirds of both. | ADD (scope line) | GG Art. 82(1); Art. 79(2) "two thirds of the Members of the Bundestag and two thirds of the votes of the Bundesrat", https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)) |
| 34 | The Heat Protection Act, its two versions, the Bundesrat's comment asking for federal money and the government's refusal, the running vote (31 / 38 / 0), the committee's proposal (federal money) and outcome (40), the objection with 40 votes, the 100-seat strip (54 / 6 absent). | INV | invented explanatory devices, flagged on the page. Constraint: the committee's proposal picks up a point raised earlier, because the committee has no right of initiative (WPde, summarising the Constitutional Court; judgments not read; [note](../../../raw/experiment-research/wikipedia-de-vermittlungsausschuss.md)); not stated on the page |
| 35 | "If you know the US Senate or the House of Lords, you might expect a second chamber to rewrite the bill." | INV (the reader's expectation, voiced as such; no claim about those chambers' powers) | misconception M1 |
| 36 | Ordinary Bundestag decisions need a majority of the votes cast. | ADD | GG Art. 42(2): "Decisions of the Bundestag shall require a majority of the votes cast unless this Basic Law otherwise provides.", https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025-articles-38-42-62.md)). Replaces the dropped "that is how many parliaments work" |
| 37 | In the chamber, the Bundesrat's President counts only the votes for the motion. | ADD | BR (voting page): the President "generally counts only the votes in favour", https://www.bundesrat.de/EN/funktionen-en/plenarsitzung-en/abstimmung-en/abstimmung-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-votes-and-voting-pages-2026.md)); FAQ Q15, https://www.bundesrat.de/DE/homepage/zeitstrahl-fragen/zeitstrahl-node.html ([note](../../../raw/experiment-research/bundesrat-35-questions-faq.md)). Page wording without "always" ("generally" in the source) |
| 38 | The Bundesrat can only accept or reject a bill as a whole, not part of it. | ADD | BRproc: "A bill may only be accepted or rejected in its entirety; it is not possible to reject just part of a bill.", https://www.bundesrat.de/EN/funktionen-en/gesetzgebung-en/zust-einspr-en/zust-einspr-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-legislative-procedure-pages-en.md)) |
| 39 | The Basic Law lists exactly which bills need consent: besides bills fixing how the states administer a law, constitutional amendments and bills touching the states' finances (e.g. taxes whose revenue goes wholly or partly to the states or local authorities); all others are objection bills. | ADD | BRproc ("Consent and objection bills": three groups, Art. 79(2), 105(3), 104a(4), 84(1); "All bills that do not fall into one of the categories ... are therefore classified as objection bills"), https://www.bundesrat.de/EN/funktionen-en/gesetzgebung-en/zust-einspr-en/zust-einspr-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-legislative-procedure-pages-en.md)); FAQ Q8 ([note](../../../raw/experiment-research/bundesrat-35-questions-faq.md)) |
| 40 | 2002, Immigration Act: members of Brandenburg's government cast its four votes differently; the President asked again and counted Brandenburg as yes; the Federal Constitutional Court ruled in December 2002 that Brandenburg's consent was missing and the act void; a split delegation's votes are not valid. | ADD (details box) | BVerfG press release on 2 BvF 1/02, judgment of 18 December 2002, https://www.bundesverfassungsgericht.de/SharedDocs/Pressemitteilungen/DE/2002/bvg02-113.html ([note](../../../raw/experiment-research/bverfg-2002-immigration-act-split-vote.md)); BR voting page (split votes not valid, with reference to the 2002 ruling, [note](../../../raw/experiment-research/bundesrat-de-votes-and-voting-pages-2026.md)); WP "all of that delegation's votes are invalid" ([note](../../../raw/experiment-research/wikipedia-en-german-bundesrat-outside-input.md)). The page gives no date of the Bundesrat vote (not in the notes) |
| 41 | For an objection bill, if the Bundesrat does not call the committee within three weeks, the bill becomes law. | ADD | GG Art. 77(2) ("Within three weeks ...") and Art. 78 ("fails to make a demand pursuant to paragraph (2) of Article 77"), https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025.md)) |
| 42 | The committee only proposes; if it proposes changes, the Bundestag votes again, then the Bundesrat decides. | ADD | GG Art. 77(2) "the Bundestag shall vote on it a second time"; BRproc: the committee "is not empowered to adopt amendments to legislation", https://www.bundesrat.de/EN/funktionen-en/gesetzgebung-en/verfahren-en/verfahren-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-legislative-procedure-pages-en.md)); GO-VA § 10 ([note](../../../raw/experiment-research/vermittlungsausschuss-joint-rules-of-procedure-1951.md)) |
| 43 | The federal government is the chancellor and the federal ministers. | ADD-G | GG Art. 62, https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html ([note](../../../raw/experiment-research/basic-law-english-translation-2025-articles-38-42-62.md)) |
| 44 | The Bundesrat's comment goes to the Bundestag together with the bill. | ADD | BRproc: "The draft bill is then submitted to the Bundestag, along with the Bundesrat opinion and the government counter-statement.", https://www.bundesrat.de/EN/funktionen-en/gesetzgebung-en/verfahren-en/verfahren-en-node.html ([note](../../../raw/experiment-research/bundesrat-de-legislative-procedure-pages-en.md)) |

**Dropped at review (not on the page):**
- Scene 2 "a statement, not a vote": wrong in its implication; the statement is itself adopted by a Bundesrat vote
  (GG Art. 52(3) covers all decisions; inference flagged by RB1). Replaced by rows 2 and 44.
- Scene 5 "that is how many parliaments work": a claim about parliaments in general with no source. Replaced by
  row 36 (the Bundestag's own rule).

**Still flagged without a source:** none. Visible flags that remain are "invented" (rows 34, 35), "simplified"
(row 7, the seat strip) and "added" on sourced rows.

---

## 6. Medium and tooling

- **Format:** one self-contained HTML file, static first ([static-first visual storytelling](../../../wiki/concepts/static-first-visual-storytelling.md)):
  text plus inline SVG figures, nine sections in one scrolling column. One interactive element (scene 6), with no
  prediction prompt; everything else is static and complete without JavaScript.
- **Libraries:** none. Hand-written inline SVG per figure, authored from the specs above as relations (lanes, boxes,
  arrows between named boxes), not free coordinates; a small vanilla JS module (estimated under 200 lines) for scene 6
  only. The 69-dot unit chart and both verdict bars are generated by that JS from one data array
  `{state, votes, position}`, with a static copy of the default state baked into the HTML for the no-JS path. All
  numbers on the page come from that array or the ledger (lint: number match).
- **Page system:** the experiment's [shared page system](../shared/README.md): start from `shared/template.html`,
  inline with `shared/inline.py`, tokens only. Literata embedded as the one text family (owner G3); ground `#F8F8F8`,
  ink `#444`, body 17-19 px, leading 1.6, measure 33rem. **Hue order for this page:** Bundestag `c1` blue, Bundesrat
  `c4` reddish purple, government `c5` orange, mediation committee `c3` bluish green, accent `c2` vermillion only for
  thresholds, verdicts and the scene-9 route trace. Actor words in prose use the `-text` shades (4.5:1). Five hues at
  most per view (scenes 7 and 9 show four actors plus the accent: the limit). Colour-vision note from the shared
  README: `c2` and `c5` nearly merge for deuteranopes, so the government is always a labelled lane or icon and every
  threshold and the route trace carry text labels; `c3` and `c4` sit near the grey context for deuteranopes, so the
  committee box and the Bundesrat lane are always labelled. Width classes: swimlanes `w-wide` with a phone twin (the
  vertical step list); unit chart `w-column`; scene 3 and 4 panel pairs `w-wide` with phone twins; nothing
  full-bleed.
- **Register:** precise vector throughout (the content is rules, not a model of uncertain fidelity); the "expectation"
  panel in scene 3 and the ghost bar in scene 5 use the `dashed` class to read as "not real".
- **Accessibility:**
  - Every SVG: `role="img"`, `<title>` = short alt (the figure's claim), caption, and a collapsed
    `figure-description` in fixed order (type, frame, facts, pattern, data table, author's claim), per
    [layered figure description](../../../wiki/patterns/layered-figure-description.md) and the shared README rule 7.
  - Vote positions are coded by shape and word, not colour alone; dots have a text table twin.
  - Scene 6 controls: the data table *is* the control surface: one row per state with a radio group
    (supports / split / opposes), native inputs, reachable by Tab and arrow keys; the dot tiles are pointer shortcuts
    to the same inputs. An `aria-live="polite"` region announces "Consent: 31 of 35 needed. Objection: 0 of 35
    needed." The reset button is a native `<button class="action">`.
  - Reduced motion: no animation at all except a 150 ms opacity change when a verdict changes, removed under
    `prefers-reduced-motion: reduce`.
  - Contrast per the token set (text at least 4.5:1, marks at least 3:1); vermillion threshold lines get a 2 px
    stroke and a text label; reflow checked at 200% and 390 px width.
- **Hold-out:** the renderer receives sections 1, 2, 4, 5 and 6 of this plan (and the change log), not section 3 and
  not [items.md](items.md).

---

## 7. Self-check against the quality rubric, and owner answers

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
| B5 | One new thing per step | doubt | scene 5 carries three linked facts; kept as one scene by the owner (F5) |
| B6 | Misconception confronted | pass | M1 (scene 3), M2 (scene 5), M4 (scene 8), M5 (scene 5 and its details box), M6 (scenes 2, 5); M3 implicitly (scenes 4, 6) |
| B7 | Focused | pass | 9 scenes for 582 words of input; scope line names what is left out |
| B8 | Rediscoverable steps | doubt | the bill-type criterion is stated, not derived; the input gives no rationale and none is invented |
| C1 | Core ideas have figures | pass | every scene has one |
| C2 | One idea per figure | pass | scene 6 has two verdict panels, but they are one comparison |
| C3 | Form fits relation | pass | swimlane for hand-offs, unit chart for threshold counts, aligned panels for contrasts |
| C4 | Emphasis on the point | pass (plan) | new element in colour, old in grey; threshold in accent |
| C5 | Words at the parts | pass (plan) | direct labels everywhere; verify at render |
| C6 (G) | Graphical integrity | pass | equal-size dots; seat strip flagged schematic; no time scale implied on swimlane |
| C7 | Diagram stands alone | pass (plan) | sentence titles, labelled arrows; the position key must sit on the unit chart itself |
| C8 | Consistent colour vocabulary | pass (plan) | four actor hues bound across prose and figures; five hues in scenes 7 and 9 (the limit); c2/c5 deuteranope risk handled by labels; party-colour associations accepted (owner F3) |
| D1 | No seductive details | pass | no ornament planned; icons are identity markers only |
| D2 | Jargon handled | pass | one term per thing; German terms once |
| D3 | Bounded analogy | n/a | no analogy (owner F4) |
| D4 | Realistic examples | pass | invented bill and vote, plus one sourced real case (Brandenburg 2002) in a details box |
| D5 | Personal voice | pass (plan) | "you might expect" |
| D6 | Concise | doubt | judge at render; target about 1,300-1,600 words of prose |
| E1 | Interaction buys thinking | pass | two goals with definite answers; default state shows the finding (both verdicts), static fallback gives the goals' answers |
| E2 | Explanation, not just output | pass | verdicts state the rule and the count against 35 |
| E3 | Motion only for change | pass | none |
| E4 | Generative activity | n/a by design | no prompts on this page (owner G11); the sandbox goals are the only activity |
| F1 (G) | Claims traceable | pass | ledger complete for planned claims, every added row sourced with URL and note; renderer must not add facts |
| F2 | Simplifications flagged | pass | bill-type rule, schematic seats, invented example, GG additions |
| F3 | Limits stated | pass | scope line |
| G1-G5 | Craft, accessibility, description, reading system, not default look | not yet checkable | specified in section 6; G5 helped by the embedded Literata (owner G3) |
| H1 | Readers can answer | not yet | items frozen in items.md; machine screen, 5-reader pilot from the owner's circle, simulated readers; crowd round after the pilot (owner G4/G7) |
| H2, H3 | Confusion hotspots, memorability | not yet | predicted hotspot: scene 6 (which motion is voted on) |

### 7.2 Owner questions and answers (review 2026-12-03)

| # | Question | Answer | Source of the answer |
|---|---|---|---|
| 1 | Correct the input's objection-bill route (D2)? | GG route drawn, deviation flagged "added" | owner F1 |
| 2 | Real state names with invented positions, or anonymous states? | real names and weights, invented positions, "invented vote" flag on every such figure | pre-filled recommendation (F2) |
| 3 | Prediction gate; prompt A/B; reading before render? | no prediction gate on this page (exemplar style); no A/B add-on in this experiment; RB2 done | owner G11; G6 pre-filled; G8 |
| 4 | Party-like colours? | keep Okabe-Ito actor hues | pre-filled plan (F3) |
| 5 | Bounded analogy for the two bill types? | none | pre-filled plan (F4) |
| 6 | Split scene 5? | one scene | pre-filled plan (F5) |
| 7 | Flags on general-knowledge glosses? | sourced in the ledger and the sources section, no inline flag (ADD-G) | not answered; resolved by the agent under owner decision 3 ("a source or a visible flag") |
| 8 | Reader: English-speaking newcomer or German civics students? | English-speaking newcomer, English page | owner G2; G1 pre-filled |
