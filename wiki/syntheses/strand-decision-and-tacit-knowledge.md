---
title: "Strand overview: decisions, judgement and tacit expertise"
type: synthesis
tags: [strand, action-knowledge, judgement, decision-making, tacit-knowledge, cognitive-task-analysis, naturalistic-decision-making, cases, analogical-encoding, situational-judgement, heuristics, if-then]
sources: [raw/decision-and-tacit-knowledge/tofel-grehl-feldon-2013-cta-based-training-meta-analysis.md, raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md, raw/decision-and-tacit-knowledge/militello-2026-cta-methods-cdm-and-acta.md, raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md, raw/decision-and-tacit-knowledge/kahneman-klein-2009-conditions-for-intuitive-expertise.md, raw/decision-and-tacit-knowledge/klein-borders-2016-shadowbox-training.md, raw/decision-and-tacit-knowledge/gentner-loewenstein-thompson-2003-analogical-encoding.md, raw/decision-and-tacit-knowledge/kolodner-guzdial-case-based-learning-aids.md, raw/decision-and-tacit-knowledge/patterson-zibarras-ashworth-2016-sjt-amee-guide.md, raw/decision-and-tacit-knowledge/reiser-et-al-2026-feedback-in-online-sjt.md, raw/decision-and-tacit-knowledge/gollwitzer-sheeran-2006-implementation-intentions-meta-analysis.md, raw/decision-and-tacit-knowledge/marewski-gigerenzer-2012-heuristic-decision-making-in-medicine.md, raw/decision-and-tacit-knowledge/van-gog-paas-van-merrienboer-process-oriented-worked-examples.md]
updated: 2026-12-03
---
# Strand: decisions, judgement and tacit expertise

**Question.** How do you explain *conditional and strategic* knowledge (when to do what, and why) and the tacit
part of expertise (what an expert notices and does without being able to say it), and what does that mean for
generating explanations and course material of **action knowledge** from plain text?

The wiki so far explains concepts and mechanisms well. Its pages on action knowledge cover branching scenarios
([branching scenario](../patterns/branching-scenario.md), [scenario-based learning](../concepts/scenario-based-learning.md)),
procedures ([swimlane and step list](../patterns/swimlane-and-step-list.md),
[process and procedure diagrams](../concepts/process-and-procedure-diagrams.md)) and worked examples
([worked example, then faded twin](../patterns/worked-example-then-faded-twin.md)). This strand adds what sits
*upstream* of all of them: where the content of a judgement comes from (cognitive task analysis), what shape expert
judgement has (recognition-primed decisions), and which teaching forms carry it (expert-rationale feedback, case
comparison, case libraries, situational judgement items, heuristics and if-then rules). It covers decisions and
interpersonal judgement; motor and tool skills are not covered here (see the open questions).

## Sources and how far they were read

13 raw notes in `raw/decision-and-tacit-knowledge/`. Read in full: Tofel-Grehl & Feldon 2013 (CTA meta-analysis),
Gentner, Loewenstein & Thompson 2003 (analogical encoding), Klein & Borders 2016 (ShadowBox), Reiser et al. 2026
(feedback in a communication SJT), Marewski & Gigerenzer 2012 (heuristics in medicine), Klein 1995 (NDM and RPD
keynote), Kolodner & Guzdial (case-based learning aids, manuscript). Partial: Militello 2026 (CDM and ACTA chapters of
a synoptic report), Patterson et al. 2016 (AMEE SJT guide, main sections), Gollwitzer & Sheeran 2006 (results pages
as scans). Abstract level only: Sullivan et al. 2014, Kahneman & Klein 2009 (plus Klein's 2024 retrospective),
van Gog et al. 2004/2006/2008.

Not obtained: Clark, Feldon, van Merrienboer, Yates & Early 2008 (CTA handbook chapter; its five CTA steps are known
only as quoted by Tofel-Grehl & Feldon), Klein, Calderwood & MacGregor 1989 and Hoffman, Crandall & Shadbolt 1998
(CDM primary papers; known through Militello 2026), Klein 2008 (*Human Factors*), Kahneman & Klein 2009 full text,
Gigerenzer & Gaissmaier 2011, Jonassen & Hernandez-Serrano 2002 (stories for problem solving), McDaniel et al. 2001 and
2007 (SJT meta-analyses; known through the AMEE guide), Wright & Reid 1973 (flowcharts and tables vs prose for complex
contingencies; no readable copy found).

Related notes from other strands that this synthesis leans on: de Jong & Ferguson-Hessler 1996 on *situational* and
*strategic* knowledge ([note](../../raw/skill-learning-science/de-jong-ferguson-hessler-1996-types-and-qualities-of-knowledge.md)),
cognitive apprenticeship ([note](../../raw/skill-learning-science/collins-brown-holum-1991-cognitive-apprenticeship.md)),
Spiro's cognitive flexibility theory ([concept](../concepts/cognitive-flexibility-and-ill-structured-domains.md)),
Cathy Moore's action mapping ([concept](../concepts/scenario-based-learning.md)), and the comparison literature on
[contrasting cases](../concepts/contrasting-cases.md) and [structure-mapping](../concepts/structure-mapping-and-analogy.md).

## What is established

### 1. Experts cannot tell you most of their decisions, and instruction built on their free recall is incomplete

- Tofel-Grehl & Feldon summarise the omission rate across studies as "approximately 70%" (citing Clark 2009); as
  skills automate, decision points become hard to notice and say
  ([note](../../raw/decision-and-tacit-knowledge/tofel-grehl-feldon-2013-cta-based-training-meta-analysis.md)).
- Sullivan et al. 2014 itemise it for one surgical procedure: when teaching, experts omitted on average 73% of
  decision steps, 71% of clinical knowledge steps and 51% of action steps, and described *how* to do an action only
  13% of the time; prompting raised described steps from 44% to 66%
  ([note](../../raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md); abstract only,
  three experts).
- Klein's fireground commanders said they "never made any decisions" and just followed procedure, although each case
  involved quick recognition of one option and its mental test
  ([note](../../raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md)).

So the decision content is exactly the part most likely to be missing from an expert-written source text.

### 2. Training built on cognitive task analysis beats training built on other content

Tofel-Grehl & Feldon 2013: 20 studies, 56 comparisons, overall **Hedges' g = 0.87**; by method CDM g = 0.33 (k = 4),
PARI g = 1.60 (k = 11); by setting military 1.44, industry 1.06, medical 0.73, academic 0.67, government
(non-military) **-0.17** (k = 4, one social-services project); no difference between declarative and procedural
outcomes. Small, mostly technical evidence base (surgery, troubleshooting), comparisons nested in studies, few
reported their CTA method ([note](../../raw/decision-and-tacit-knowledge/tofel-grehl-feldon-2013-cta-based-training-meta-analysis.md)).

CTA methods that matter for a generator ([note](../../raw/decision-and-tacit-knowledge/militello-2026-cta-methods-cdm-and-acta.md)):

| Method | What it elicits | Shape of the output |
|---|---|---|
| Critical decision method (CDM) | one challenging lived incident, retold and probed: cues noticed, how they were read, actions | timeline of decision points with cues, assessments, actions |
| ACTA task diagram | 3-6 steps of the job, the cognitively hard ones circled | overview map |
| ACTA knowledge audit | short examples per aspect of expertise: diagnosing and predicting, situation awareness, perceptual skills, tricks of the trade, improvising, metacognition, noticing anomalies, working around equipment limits | matrix: aspect, example, cues and strategies, why difficult |
| ACTA simulation interview | expert works a supplied scenario; each event probed for assessment, cues, likely errors | matrix ending in "where a less experienced person would struggle" |
| PARI | precursor, action, result, interpretation for tasks as typically performed | step-level rationale |

### 3. Expert judgement in the field is mostly recognition plus mental simulation, not option comparison

Klein's recognition-primed decision model: a situation is recognised as a type, which brings **expectancies, relevant
cues, plausible goals and a typical action**; when expectancies are violated the decision maker builds a story to
diagnose; a course of action is evaluated by **imagining it play out**, modified or dropped, and the first workable one
is taken. In the fireground study about 80% of decisions were made in under a minute
([note](../../raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md)). The training
implications Klein draws: more and better-chosen cases (typical cases and anomalies), cue learning, expert/novice
contrasts, after-action feedback on the *size-up*, teaching common decision failures.

### 4. Intuition is trustworthy only where the environment is regular and feedback is good

Kahneman & Klein 2009: judge an intuition by the **predictability of the environment** and the person's
**opportunity to learn its regularities** (practice with accurate, timely feedback); subjective confidence is not a
reliable indicator of accuracy ([note](../../raw/decision-and-tacit-knowledge/kahneman-klein-2009-conditions-for-intuitive-expertise.md);
abstract and Klein's retrospective only). This is the validity condition for everything above: CTA and expert
feedback transmit expert judgement, which is worth transmitting only where it is valid.

### 5. Comparing two cases teaches a strategy; reading them one after the other does not

Gentner, Loewenstein & Thompson 2003, negotiation strategy, novices
([note](../../raw/decision-and-tacit-knowledge/gentner-loewenstein-thompson-2003-analogical-encoding.md)):

| Experiment | Comparison | Transfer |
|---|---|---|
| Exp. 1 (N = 48), written test case | guided comparison of two cases vs no cases | 47% vs 6% used the taught strategy |
| Exp. 2 (N = 128), written test case | same two cases: "compare" vs "analyse each separately" | 48% vs 19%; full principle stated 42% vs 13% |
| Exp. 3 (N = 158), live face-to-face negotiation | guided analogy / compare / separate / no cases | 90% / 70% / 55% / 37% formed a contingent contract |

Earlier studies with MBA students and managers reported a two- to threefold advantage and an advantage over reading
the abstract principle (cited in the paper). Alfieri et al.'s meta-analysis of case comparison, already in the wiki at
abstract level, gives about d = .50 ([contrasting cases](../concepts/contrasting-cases.md)). This is the best measured
result in the strand for an *interpersonal* strategy transferring to *live behaviour*.

### 6. Expert rationale as feedback on a judgement trains judgement without an expert present

ShadowBox ([note](../../raw/decision-and-tacit-knowledge/klein-borders-2016-shadowbox-training.md)): scenario with
decision points; the trainee **ranks 3-6 options and writes a rationale**; then sees the expert panel's ranking and
synthesised rationale (with a **minority view** where experts disagree) and writes **what the experts noticed that
they had not**. Decision points ask about actions, but also goals to prioritise, cues to watch, information to seek.

| Study | Result |
|---|---|
| Hintze (fire lieutenants, n = 14 vs 15) | match to expert ranking 86.9 vs 73.6 after one day |
| Marines, paper, 3 h (N = 59) | feedback vs no feedback at scenario 4: .59 vs .44 agreement, **d = .63**; within-group .46 to .59, d = .51 |
| Army lieutenants, tablet, 47 min (N = 30, no control) | .48 to .58, d = .38 |

Outcome = agreement with the experts' top choice, not field performance; small samples; both authors are affiliated
with companies that offer the method (ShadowBox LLC, MacroCognition LLC).

Reiser et al. 2026, an RCT with 269 medical students on a video SJT of doctor-patient communication: expert
explanations (about 350 words of rationale per item, based on the Calgary-Cambridge guide) raised germane load
compared with a score profile and raised perceived usefulness compared with both the profile and reflection prompts; feedback after the whole test was felt
fairer and more motivating than after each item. Only perceptions and load were measured
([note](../../raw/decision-and-tacit-knowledge/reiser-et-al-2026-feedback-in-online-sjt.md)).

### 7. Situational judgement items are a mature format for *checking* judgement

SJTs: written or video scenario, plausible options, rank/rate/pick, scored against an SME key built from critical
incidents. As selection tools they predict job performance modestly (r = .34, McDaniel et al. 2001; .25-.47,
Christian et al. 2010; as reported); knowledge-based instructions ("what should you do") predict better and are less
coachable than "what would you do" ([note](../../raw/decision-and-tacit-knowledge/patterson-zibarras-ashworth-2016-sjt-amee-guide.md)).
Evidence that answering SJT items *teaches* comes only from the feedback studies above.

### 8. If-then plans make conditional action happen

Implementation intentions ("If situation Y, then I will do X") vs goal intentions alone: **d = .65** (95% CI .60-.70,
k = 94, N = 8,461), with larger effects for shielding a goal from unwanted influences (d = .77) and in prosocial and
antiracist goals (d = 1.01, .87); mostly student samples, 2006 evidence
([note](../../raw/decision-and-tacit-knowledge/gollwitzer-sheeran-2006-implementation-intentions-meta-analysis.md)).
The if-then form is therefore both an explanation form for conditional knowledge and a learner activity with measured
effect on doing it.

### 9. Simple, ordered decision rules can be accurate, transparent and teachable - in the right environment

Fast-and-frugal trees: few binary cues in a fixed order, an exit after each; the Green & Mehr coronary-care tree (at
most three questions) beat both a logistic-regression instrument and physicians on sensitivity and false positives in
the reported comparison; heuristics are "transparent and generally easy to teach"; whether a rule works depends on
the environment (ecological rationality); test by prediction, not fit
([note](../../raw/decision-and-tacit-knowledge/marewski-gigerenzer-2012-heuristic-decision-making-in-medicine.md)).

### 10. Case libraries need indexes phrased as situations

Kolodner & Guzdial: a case = setting, actors and goals, events, results, and the explanation linking them, from which
the lesson comes; a case library is only as good as its **indexes**, which should anticipate when a lesson applies;
learners consult it only at an impasse the cases can answer; building the library teaches its builders
([note](../../raw/decision-and-tacit-knowledge/kolodner-guzdial-case-based-learning-aids.md); design experience, no
controlled outcomes).

## What is contested or unresolved

- **Does reading expert reasoning help?** ShadowBox and Reiser put the learning in the expert rationale; van Gog et al.
  found that adding process information ("why" and "how") to worked examples raised effort but not transfer, and that
  it helps early and becomes redundant later (expertise reversal)
  ([note](../../raw/decision-and-tacit-knowledge/van-gog-paas-van-merrienboer-process-oriented-worked-examples.md)).
  A plausible reconciliation, untested here (assumption): rationale pays off when the learner has committed to their
  own answer and rationale first and is asked to compare (ShadowBox), and less when it is read passively alongside a
  worked solution.
- **Who is the expert?** ShadowBox excluded five of eight recruited experts because their answers did not fit the
  trust-building frame the programme wanted to teach; SJT keys are SME consensus. In leadership and communication the
  key encodes values and a school of thought, not only skill. Showing the minority view is ShadowBox's partial answer.
- **Trust in intuition.** Klein's 1995 talk asserts that people forced to follow the rational-choice model decided
  worse than with their experience (no study cited); Kahneman's tradition stresses expert overconfidence. The 2009
  joint paper settles on conditions, not a verdict. Leadership conversations probably have partly regular cues but
  slow and ambiguous feedback (assumption), which puts expert gut rules there in doubtful territory.
- **Decision trees vs recognition.** RPD says experts do not compare options; flowcharts and SJT ranking make learners
  compare options. Fast-and-frugal trees sit in between: sequential cue checks with an exit each, closer to how
  recognition works than a weighted comparison. No source here compares tree-shaped and case-shaped teaching of the same
  judgement.
- **Commonalities or differences?** Gentner et al. prompt for *what two cases share*; the wiki's contrasting-cases
  pattern prompts for *what differs*. Alfieri's meta-analysis reportedly favoured similarity-only prompts (abstract
  level). Both may be right for different goals: shared structure for a strategy, differences for a boundary
  (assumption).
- **Static vs branching.** ShadowBox is static (no consequences, the scenario does not branch) and has measured
  effects; branching scenarios simulate consequences and have no measured outcome in the wiki. No head-to-head found.
- **Feedback timing.** ShadowBox gives expert feedback after each decision point; Reiser found after-test feedback
  better for motivation and fairness. Outcomes differ (agreement vs perceptions), so not a real contradiction yet.
- **Domain transfer of CTA.** The CTA effect comes from technical domains; the only social-services comparisons were
  slightly negative. A small internal inconsistency in Tofel-Grehl & Feldon: procedural g is 0.872 in the text and
  0.830 in Table 4.

## What it means for generating explanations of action knowledge from text

**1. Classify first.** The wiki's mapping for non-STEM content already separates procedures, processes and judgement
([non-STEM strand](strand-non-stem-and-professional-explanation.md)). For action knowledge, add a finer split
(assumption, derived from this strand and de Jong & Ferguson-Hessler): *procedure* (fixed steps), *conditional rule*
(cue -> action, validated), *judgement under cues* (recognise the situation type, read cues, choose and test an action),
*interpersonal move* (judgement whose consequences come from another person), *habit or attitude* (a cue-response the
learner wants to make automatic). Each wants a different form (table below).

**2. Extract decision points, not just steps.** For every decision point in the source, fill this schema (from CDM,
ACTA, RPD and ShadowBox):

| Slot | Question to the text |
|---|---|
| Situation type | What kind of situation is this, and how would you recognise it? |
| Cues | What does an expert notice here? What would a novice miss? |
| Goals in tension | What is the person trying to achieve, and what competes with it? |
| Options | What would a less experienced person consider? Why is each tempting? |
| Expert choice and rationale | What does the expert do, and why? Is there a minority view? |
| Expectancies | What should happen next if the reading is right? What would show it is wrong? |
| Typical errors | Where do people get this wrong? |
| Validity | Is the environment regular? Is there timely feedback? Who counts as expert, and by what standard? |

**3. Treat empty slots as the normal case, and flag them.** Because experts omit most decision steps when they write or
teach, an expert-written source text will usually leave cues, options and rationales empty. The generator must not
silently invent them (the wiki's fact-binding rule); it should mark invented content as an assumption, or ask the
author. For the owner's marketplace, the knowledge-audit and simulation-interview probes could be put to the trainer
as an interview before generation (assumption: an LLM can conduct a useful CTA-style interview; untested).

**4. Choose the form by kind of action knowledge** (assumption-level rules derived from the sources above):

| Kind | Form | Interaction | Evidence behind it |
|---|---|---|---|
| Judgement under cues; interpersonal move | Scenario with decision points; rank options; write own rationale; then expert ranking + rationale + minority view; "what did the expert notice that you did not?" | commit, compare, reflect | ShadowBox d = .38-.63 on agreement with experts |
| Strategy that recurs across surface contexts (a negotiation or conversation move) | Two short cases from different contexts embodying the same move, side by side; "what do they have in common?"; then name the principle | write the commonality | Gentner et al.: 2-3x transfer, incl. live negotiation |
| Validated conditional rule | Fast-and-frugal tree or if-then card: ordered cues, an exit with an action after each, conditions of validity stated | trace a case through the tree | Marewski & Gigerenzer; trees are transparent and teachable |
| Habit or attitude | Close with the learner's own if-then plan (cue -> response) | write the plan | implementation intentions d = .65 |
| Many experiences, ill-structured domain | Case library: each case as setting, goals, events, result, explanation, lesson, indexed by "when you face..." | look up at an impasse | design experience only (Kolodner); CFT |
| Checking judgement | SJT items with knowledge-based instruction ("what should you do"), plausible options, expert key, short expert rationale after the block | rank or pick | SJT validity r = .34 (selection); Reiser on feedback perceptions |
| Novice, first exposure | Process-oriented worked example (each move with its why), faded to bare solutions later | self-explain | van Gog: helps early, becomes redundant |

Fits: all of these work as interactive HTML; ShadowBox and SJT items also work printed (turn-page answers) and as
facilitated slides (one decision point per slide, vote, then expert rationale); paired cases work best side by side
on one spread or slide.

**5. Show the warrant.** Every expert rule shown should carry where it comes from (study, guideline, panel, one
trainer's experience) and whether the Kahneman-Klein conditions hold. In domains with weak feedback, present rules as
contested, show the minority view, and prefer case comparison and rationale over a single "correct" key.

## Open questions

- Does ShadowBox-style feedback, or case comparison, change behaviour in real leadership conversations? No study in this
  strand measures conversational behaviour in the workplace; Gentner's Exp. 3 (a 10-minute student negotiation) is the
  closest.
- Branching scenario vs static ranked decision points vs paired-case comparison on the same content: no head-to-head.
- Can an LLM act as the CTA interviewer for a trainer, and does content elicited that way produce better material than
  the trainer's free text? Untested; the Tofel-Grehl effect is for human analysts.
- Can an LLM generate *plausible wrong options* and *expert rationales* that experts accept? The SJT and ShadowBox
  literature assumes SME panels.
- How to explain motor and tool skills (demonstration video, key frames, error-cue lists) and habits beyond if-then plans
  was not covered here; the procedural-instructions and skill-learning strands are partial answers.
- More recent meta-analyses of implementation intentions and of situational judgement for learning were not checked.
- Primary CDM papers (Klein et al. 1989; Hoffman et al. 1998), Clark et al. 2008, Klein 2008, Kahneman & Klein 2009 full
  text, Jonassen & Hernandez-Serrano 2002 and Wright & Reid 1973 should be read to upgrade the partial notes.
