---
title: Situational judgement tests (format, construction, instructions, validity, use for learning)
type: concept
tags: [action-knowledge, assessment, situational-judgement, judgement, interpersonal, measurement, feedback]
sources: [raw/decision-and-tacit-knowledge/patterson-zibarras-ashworth-2016-sjt-amee-guide.md, raw/measuring-performance/mcdaniel-2007-sjt-response-instructions-meta-analysis.md, raw/measuring-performance/webster-2020-sjt-validity-medical-selection-meta-analysis.md, raw/decision-and-tacit-knowledge/reiser-et-al-2026-feedback-in-online-sjt.md, raw/decision-and-tacit-knowledge/klein-borders-2016-shadowbox-training.md, raw/measuring-performance/roth-bobko-mcfarland-2005-work-sample-validity.md]
updated: 2026-12-03
---
# Situational judgement tests

A described situation, several plausible actions, and a question about which to take, scored against a key agreed by
experts. A mature format for **checking judgement** - "knows how" in Miller's terms
([measuring action knowledge](measuring-action-knowledge.md)) - and, with expert-rationale feedback, a candidate format
for practising it.

## Format and construction

From the AMEE guide (Patterson, Zibarras & Ashworth 2016; main sections read) ([note](../../raw/decision-and-tacit-knowledge/patterson-zibarras-ashworth-2016-sjt-amee-guide.md)):

- Written (low-fidelity) or video (medium-fidelity) scenarios; responses by ranking ("Rank in order the appropriateness
  of the following actions in response to this situation (1= Most appropriate; 5= Least appropriate)."), rating each
  option, or choosing the best three.
- Built from a role analysis and **critical incidents** collected from role incumbents; items reviewed with subject
  matter experts; the **key agreed by an expert panel**.
- Internal consistency is often modest because SJTs measure several constructs at once (alpha .43 to .94 across 39
  studies, as reported); McDaniel et al. argue alpha is the wrong reliability estimate for them.
- Theory: SJTs are argued to measure implicit trait policies (beliefs about when expressing traits such as
  agreeableness is effective) plus job knowledge.

## Response instructions change the construct, not the validity

McDaniel et al. 2007 (main results read; [note](../../raw/measuring-performance/mcdaniel-2007-sjt-response-instructions-meta-analysis.md)):
**knowledge** instructions ("what should you do", best response, best and worst) vs **behavioural tendency** ("what
would you do", most and least likely).

| Result | Value |
|---|---|
| Criterion validity for job performance | rho = .26 (k = 118, N = 24,756); **identical** for knowledge (.26, k = 96) and behavioural tendency (.26, k = 22); 80% credibility interval .13-.39 |
| Correlation with cognitive ability | .35 knowledge vs .19 behavioural tendency |
| Personality | behavioural tendency correlates more with Agreeableness (.37 vs .19), Conscientiousness (.34 vs .24), Emotional Stability (.35 vs .12) |

Knowledge instructions ask for maximal performance; behavioural-tendency instructions are a self-report, open to
self-deception and impression management (argument). Medical selection: r = .32 [0.26, 0.39] for interpersonal
outcomes, I² = 96.5%; text vs video not significantly different, but only six video studies (low power), and an earlier
meta-analysis found video higher ([Webster et al. 2020](../../raw/measuring-performance/webster-2020-sjt-validity-medical-selection-meta-analysis.md)).
For comparison, work samples: r = .26 observed, .33 corrected ([Roth et al. 2005](../../raw/measuring-performance/roth-bobko-mcfarland-2005-work-sample-validity.md)).

**Coaching**: one study estimated a 0.5 SD coaching advantage, others little effect; item banking and knowledge
instructions reduce it (as reported in the AMEE guide).

## Contradictions recorded

1. **Should vs would.** The AMEE guide reports that McDaniel et al. 2007 found knowledge instructions correlated better
   with work performance; the primary paper reports identical validity and a difference only in what is measured. The
   primary source is taken as correct on validity, the guide on fakeability.
2. **.34 or .26?** The decision strand cites r = .34 (McDaniel et al. 2001, via the AMEE guide); the 2007 update with
   more unpublished studies gives .26. Christian et al. 2010 (as reported) give .25-.47.

## SJTs as learning tools

Evidence that answering SJT items teaches comes only from feedback studies:

- Reiser et al. 2026 (RCT, 269 medical students, video SJT of doctor-patient communication): expert explanations of about
  350 words per item raised germane load and perceived usefulness versus a score profile; feedback after the whole test
  was rated fairer and raised perceived competence and positive affect more than item-by-item feedback. Only perceptions
  and load were measured ([note](../../raw/decision-and-tacit-knowledge/reiser-et-al-2026-feedback-in-online-sjt.md)).
- ShadowBox uses the same ranked-options format plus own rationale and expert rationale; agreement with experts rose
  (d = .38-.63) ([recognition-primed decisions](recognition-primed-decisions-and-intuitive-expertise.md)).

## What it means for generating

A judgement check block: 4-6 short cases drawn from critical incidents in the source text; 3-5 plausible options each,
built from real mistakes (no joke options); a "what should you do" instruction; an expert-checked key; a short expert
rationale shown after the block. Whether an LLM can generate plausible wrong options and rationales that experts accept
is untested; keys in leadership topics encode a school of thought, so state whose key it is. Do not treat one block as
evidence of conversational skill: judgement items and performance measure different things.

Related: [test with questions, not ratings](../patterns/test-with-questions-not-ratings.md),
[observation checklists](observation-checklists-and-performance-scoring.md), [knowledge-types hub](knowledge-types-for-explanation.md).
