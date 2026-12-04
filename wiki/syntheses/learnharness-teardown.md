---
title: LearnHarness teardown – what it does, what the evidence says, what this project can take from it
type: synthesis
tags: [learning-harness, teardown, tutoring, evidence, comparison, llm]
sources: [raw/learning-harnesses/learnharness-readme.md, raw/learning-harnesses/learnharness-teaching-methodology.md, raw/learning-harnesses/learnharness-teaching-prompts.md, raw/learning-harnesses/learnharness-practice-doctrine.md, raw/learning-harnesses/learnharness-artifact-subagents.md, raw/learning-harnesses/learnharness-architecture-and-graph.md, raw/learning-harnesses/learnharness-design-history.md, raw/learning-harnesses/learnharness-site-videos-and-reception.md, raw/learning-harnesses/blomqvist-learn-teach-skill.md, raw/learning-harnesses/jane-street-socratic-tutor-skill.md, raw/learning-harnesses/comparable-tutoring-systems.md, raw/learning-harnesses/tutoring-and-harness-evidence.md]
updated: 2026-12-04
---
# LearnHarness teardown

Owner request of 2026-12-04: research the repository <https://github.com/amosblomqvist/learnharness>, because the
project's path (stories, then simple explanations, then kits) may lead to something like a learning harness. This
page is research only; nothing was built. The system is described on its [entity page](../entities/learnharness.md),
the general idea on [learning harness](../concepts/learning-harness.md).

## In short

1. LearnHarness is a carefully worked-out design, with an explicit theory, a full prompt set and a working app. It
   is the closest existing thing to "an explanation made for one reader while they read".
2. It has no evidence of learning outcomes: none in the repository, none found in public
   ([reception note](../../raw/learning-harnesses/learnharness-site-videos-and-reception.md)). Its theory cites no
   research. It was tested on the author's own sessions.
3. Most of its single mechanisms match what this wiki's sources support. Three do not: its success criterion (the
   goal "feels obviously true"), a check after every single step for every learner, and a learner model that lives
   only in the model's reading of the transcript.
4. It is built for knowledge that can be derived step by step. Its fit for action knowledge, the subject of this
   project's first kit, is weak in the teaching part and good in the practice part (assessment of this wiki, see
   below).
5. It does not address what this project is named for. Its lessons are chat documents in markdown; figures and
   demos are checked for correctness and for running, not for quality as explanations.
6. Worth taking over now, without building a harness: the probe, the distractor rule, the practice doctrine with
   its hint ladder, the rule that a figure worker gets a complete brief and never the lesson, and the split between
   what code enforces and what prompts ask for.

## Mechanism by mechanism

| LearnHarness does | What this wiki's sources say | Verdict |
|---|---|---|
| Measures the learner before planning; prunes what they hold | [Expertise reversal](../concepts/expertise-reversal-effect.md): support that helps novices can hinder advanced learners; "audience is a required input". The wiki had only a one-question router, untested. | Supported in principle; the probe is the missing piece in the wiki's pipeline. |
| Plans a minimal dependency tree, shows it, revises it | [Plan before render](../patterns/plan-before-render.md); owner decision 4 (human reviews the plan). Here the reviewer is the learner. | Same principle. Whether a learner can review a plan of what they do not know is open. |
| One reasoning step at a time, from what is held | [One new thing per step](../patterns/one-new-thing-per-step.md); [cognitive load theory](../concepts/cognitive-load-theory.md). | Supported for novices. See contradiction 2. |
| Motivates each step ("how could I have discovered this?") | [Flaw-and-fix path](../patterns/flaw-and-fix-path.md), [but/therefore spine](../patterns/but-therefore-spine.md); same named model, [Grant Sanderson](../entities/grant-sanderson-3blue1brown.md). | Same pattern. |
| Starts from "unconditional truths" without caveats | [Flagged simplifications](../patterns/flagged-simplifications-and-sources.md) asks to mark simplifications where they occur. | Tension: a caveat-free foundation is a simplification that is deliberately not flagged. |
| Prediction before each step, need not be answerable | [Prediction before reveal](../concepts/prediction-before-reveal.md): helps recall of the predicted material, little or nothing beyond it (g = 0.54 against 0.04); mixed in later tests. [Retrieval practice](../concepts/retrieval-practice-and-desirable-difficulties.md): a question the reader cannot possibly answer yields guessing. [Problem before instruction](../concepts/problem-before-instruction.md). | Supported with limits. "Need not be answerable" sits at the edge the sources warn about; the one reported user complaint is "tested before taught". |
| Check after each step; must apply, not repeat; a miss should name the wrong model | [Test with questions, not ratings](../patterns/test-with-questions-not-ratings.md); [two-tier items](../concepts/two-tier-and-multi-tier-items.md); [misconceptions first](../concepts/misconceptions-first.md). | Same principles, well put. But see contradiction 2 and the active/inactive point below. |
| Distractors = the correct claim mutated into what a specific misconception would say; no formatting asymmetry | Open question 6.21 of this wiki: generated keys were recognisable by length and form. | New, directly usable rule. |
| Thinking fields and confidence as primary data | [Self-explanation](../concepts/self-explanation.md) helps the learner (g = 0.55). That a model reads such text reliably as a diagnosis is a different claim; search excerpts report models missing misconceptions when the answer is right ([evidence note](../../raw/learning-harnesses/tutoring-and-harness-evidence.md), g; unverified). | Good for the learner; diagnostic use unproven. |
| No praise, plain verdicts | [Feedback interventions](../concepts/feedback-interventions.md): praise and self-directed feedback weaken feedback. | Supported. |
| No meta-narration, no "Node 3" chapters | [Main line plus details](../patterns/main-line-plus-details.md). The wiki's skim rule, though, asks headings to state the point. | Compatible for a dialogue; not a rule for a page. |
| Practice on inactive knowledge, interleaved, varied surfaces, retest of misses | [Retrieval practice and desirable difficulties](../concepts/retrieval-practice-and-desirable-difficulties.md); [transfer of training](../concepts/transfer-of-training.md); [situation-recognition drill](../patterns/situation-recognition-drill.md). | Supported; the best-grounded part, although it cites nothing. The 85 % success target has no source in the repository. |
| Metered hints, one rung per request | The "assistance dilemma" (Koedinger and Aleven 2007; unverified, search excerpt). | Plausible; a design answer to an open trade-off. |
| Sub-agents build figures and demos from a complete brief and verify by rendering | [Plan before render](../patterns/plan-before-render.md); [render, look, fix loop](../patterns/render-look-fix-loop.md). | Independent confirmation from a shipped product. Checks are narrower than the wiki's rubric. |
| Graph of propositions and entailment chains, extracted from the teacher's prose | [Grammar diagram from triples](../patterns/grammar-diagram-from-triples.md) extracts relations from text for drawing. | A candidate format for "what does this text assert"; entailment only, so narrative and historical links are dropped by design. |
| Stores no rating of the learner | Comparable systems store one ([learning harness](../concepts/learning-harness.md)). | Open; the author calls it unsolved. |

## Three contradictions with this wiki

**1. "Feels obviously true" as the end condition.** The theory says the strength of understanding "is measured in
self-evidence" ([methodology note](../../raw/learning-harnesses/learnharness-teaching-methodology.md)). This wiki's
owner decision 1 rests on the opposite finding: felt understanding is an unreliable guide
([illusion of explanatory depth](../concepts/illusion-of-explanatory-depth.md),
[perceived versus actual learning](../concepts/perceived-versus-actual-learning.md)). Search excerpts add that
conditions which make performance smooth during learning can reduce later retention (Soderstrom and Bjork 2015;
unverified). The system does not rely on the feeling alone: it checks every step with a question and practises
separately. But what it optimises and what it reports to the learner is the feeling. Recorded as a contradiction,
not resolved.

**2. A check after every step, for everyone.** The author recorded this as a "locked decision" to be revisited if
the rhythm proves unpleasant. The [expertise reversal effect](../concepts/expertise-reversal-effect.md) predicts
that step-by-step guidance costs advanced learners. LearnHarness answers this by pruning what the learner already
holds, so step size is supposed to adapt through the plan, not through the rhythm. Whether that is enough is not
tested anywhere.

**3. Check questions on what was just said.** The practice doctrine itself states the limit: a teaching check asks
about a proposition "named or derived moments ago", still active in the mind, so it measures comprehension of the
active, not the ability to use it later
([practice note](../../raw/learning-harnesses/learnharness-practice-doctrine.md)). That is the same limit this wiki
found for in-page prompts and for its own frozen items
([prompt-item overlap](../concepts/prompt-item-overlap.md)). LearnHarness's answer is a separate practice session;
the answer is sound, and it means the teaching session alone proves little.

## Fit for this project's contents

LearnHarness's theory assumes knowledge that derives from a few caveat-free foundations. Its graph extractor keeps
only entailment and drops narrative or historical connection. The author's examples are the chain rule and
differential forms; the test sessions that exposed structural faults were on Nietzsche and Lacan
([history note](../../raw/learning-harnesses/learnharness-design-history.md)).

For [action knowledge](action-knowledge.md) (how to hold a difficult conversation) there are no unconditional truths
to derive from; the wiki's sources say such knowledge is conditional, cue-based and learned by modelling and
rehearsal. So (assessment of this wiki, not tested):

- the **teaching** part transfers badly: "obviously true" is the wrong end state for a judgement call;
- the **probe** transfers well: asking what someone would do in a case, and why, before teaching, is what the kit's
  owner interview did by hand;
- the **practice** part transfers best: situations that do not name the move, a committed model solution, metered
  hints, miss classes (cue miss, wrong candidate, execution slip, misconception), retest in a new surface. The
  kit's role-play prompt and drill could be rebuilt on it.

For **stories and narrative explanation**, the system has nothing: its prompts push toward derivation and away from
narrative, and its graph cannot hold a story.

## What it does not do

- **No beauty, no page.** Output is a chat transcript in markdown with LaTeX, Mermaid and cards. The figure worker's
  style rules are six lines ([sub-agents note](../../raw/learning-harnesses/learnharness-artifact-subagents.md)).
  Nothing corresponds to this wiki's typography, layout or figure-quality work.
- **No review of the lesson.** A demo is accepted when it runs without errors; a figure when the maker judges it
  true to the brief. Nothing checks whether an explanation teaches.
- **No outcome measurement.** No delayed test, no comparison, no record of ability.
- **No trainer or second person.** Single user; the kit's trainer sheet and hand-over have no counterpart.
- **No fixed artefact to reuse.** Each lesson exists once, for one person. Nothing accumulates that a second
  learner could read, apart from the graph.

## What this project can take from it

Ordered by cost (assessment of this wiki):

1. **Rules to copy into existing patterns now.** The distractor rule; "explanation before the correct answer" as
   field order; "a check must be answerable from the lesson, must not repeat it, should apply it"; the hint ladder;
   the miss classes; "the brief is the builder's entire world".
2. **A probe in front of a page or kit.** Three to five questions, then choose or assemble a variant. This is the
   untested one-question router of the [expertise reversal page](../concepts/expertise-reversal-effect.md), made
   concrete. It keeps the artefact reviewable.
3. **Practice as an agent prompt next to a kit.** The kit's role play is already this; the practice doctrine is a
   more worked-out base for it.
4. **A harness around the wiki's patterns.** The reverse of LearnHarness's strengths: it has the loop and little
   craft of presentation; this wiki has the craft and no loop. LearnHarness is AGPL-3.0, has editable prompts and
   a plugin system, so a first test could run inside it with replaced prompt fragments instead of a new build
   (assumption: feasibility not checked; the licence obliges anyone who distributes or hosts a modified version to
   publish the source).
5. **Running LearnHarness as it is** on one of the project's own topics, as a learner, and recording the
   transcript. This costs an evening and model fees and would replace most of the guesses on this page.

## Evidence status of this page

- Read in full from the repository: README, theory, prober/teacher/shared/practice prompts, sub-agent instructions.
- Read by a delegated reader with quotes re-checked: architecture, graph code, design history, flashcards, plugins.
- Web pages read through a summarising tool: site, reception, predecessor skill, Jane Street skill.
- Search excerpts only: all research under "evidence" that is not already in this wiki, and all comparable systems.
- Not obtained: the author's two videos (only third-party summaries), the two essays named in the repository, the
  Discord, issue discussions, release dates.

Open questions from this page: [open questions, section 7](open-questions.md#7-questions-opened-by-the-learnharness-research-2026-12-04).
