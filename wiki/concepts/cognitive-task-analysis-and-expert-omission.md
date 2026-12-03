---
title: Cognitive task analysis and the expert omission problem
type: concept
tags: [action-knowledge, cognitive-task-analysis, tacit-knowledge, expertise, elicitation, curse-of-knowledge, judgement]
sources: [raw/decision-and-tacit-knowledge/tofel-grehl-feldon-2013-cta-based-training-meta-analysis.md, raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md, raw/decision-and-tacit-knowledge/militello-2026-cta-methods-cdm-and-acta.md, raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md, raw/skill-learning-science/anderson-1982-acquisition-of-cognitive-skill.md, raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md, raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md]
updated: 2026-12-03
---
# Cognitive task analysis and the expert omission problem

**The problem.** Experts leave out most of their decisions when they describe or teach a skill. **The remedy** in
the research literature is cognitive task analysis (CTA): structured elicitation of the cues, judgements and
strategies behind expert performance. For a generator, this means that an expert-written source text will usually
lack exactly the decision content that action knowledge needs. It is the action-knowledge form of the
[curse of knowledge](curse-of-knowledge.md).

## How much experts omit

| Source | Finding | Depth |
|---|---|---|
| Tofel-Grehl & Feldon 2013 | "Across multiple studies, the rate of omission is approximately 70%" (citing Clark 2009); as skills automate, decision points become hard to notice and say | first-pass read; this figure not re-checked on 2026-12-03 (unverified in this pass) ([note](../../raw/decision-and-tacit-knowledge/tofel-grehl-feldon-2013-cta-based-training-meta-analysis.md)) |
| Sullivan et al. 2014 | three surgical experts teaching one procedure omitted on average 73% of decision steps, 71% of clinical-knowledge steps and 51% of action steps; they described *how* to do an action 13% of the time; prompting raised described steps from 44% to 66% | abstract only ([note](../../raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md)) |
| Klein 1995 | fireground commanders said they "never made any decisions" and only followed procedure, although each case involved quick recognition of an option and its mental test | full keynote ([note](../../raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md)) |

Mechanism, consistent with [declarative-to-procedural shift](declarative-to-procedural-shift.md): compiled knowledge
is no longer held as statable rules; Anderson notes that teachers have "a poor conception of the flow of control in
the student". van Gog & Rummel: naturally behaving experts are poor models because automated performance skips steps
([note](../../raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md)).

## Does CTA-based training work?

Tofel-Grehl & Feldon 2013: 20 studies, 56 comparisons, overall **g = 0.87** for training built from CTA versus training
built otherwise. By method: CDM g = 0.33 (k = 4), PARI g = 1.60 (k = 11), unreported 0.73 (k = 41); by setting:
military 1.44, industry 1.06, medical 0.73, academic 0.67, **government (non-military) -0.17** (k = 4, one
social-services project). Only the overall g was re-checked against the abstract on 2026-12-03; the subgroup values
stay as read on the first pass. Small, mostly technical evidence base. Internal inconsistency: procedural g is 0.872 in
the text and 0.830 in Table 4 (first-pass reading).

## CTA methods that shape the output

From Militello 2026, a synoptic report ([note](../../raw/decision-and-tacit-knowledge/militello-2026-cta-methods-cdm-and-acta.md)):

| Method | Elicits | Output shape |
|---|---|---|
| **Critical decision method** (Klein, Calderwood & MacGregor 1989) | one challenging lived incident, retold and probed for cues noticed, how they were read, actions taken; up to two hours | timeline of decision points with cues, assessments, actions |
| **ACTA task diagram** | 3-6 steps of the job, the cognitively hard ones marked; about 20 minutes | overview map |
| **ACTA knowledge audit** | short examples per aspect of expertise: diagnosing and predicting, situation awareness, perceptual skills, tricks of the trade, improvising, metacognition, noticing anomalies, working around equipment limits; each followed by cues, strategies and "why is this difficult" | matrix |
| **ACTA simulation interview** | the expert works a supplied scenario; each event probed for assessment, critical cues, likely errors | matrix ending in "where a less experienced person would struggle" |
| **PARI** | precursor, action, result, interpretation for tasks as typically performed | step-level rationale |

ACTA was built so that instructional designers, not only CTA specialists, could do it; naive graduate students used it
after a six-hour workshop (12 and 11 interviewers in two domains).

## Craft parallel

Julia Evans needed six months of weekday sessions to turn "Reproduce the bug! Be rigorous!" into "specific things that
you can actually do" ([note](../../raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md)): the maker-side
version of eliciting what experts do but do not say.

## Contested

- **Domain transfer.** The CTA effect comes from technical domains (surgery, troubleshooting, military); the only
  social-services comparisons were slightly negative. Whether CTA helps for leadership conversations is untested.
- **Who counts as expert** - see [recognition-primed decisions](recognition-primed-decisions-and-intuitive-expertise.md).

## What it means for generating

1. **Treat missing decision content as the normal case.** For every decision point, fill the slots situation type,
   cues, goals in tension, tempting options, expert choice and rationale, expectancies, typical errors, validity; mark
   empty slots ([decision strand](../syntheses/strand-decision-and-tacit-knowledge.md)).
2. **Do not invent** cues, options or rationales silently ([flagged simplification](flagged-simplification.md)).
3. **Ask the author.** For the owner's marketplace, the knowledge-audit and simulation-interview probes could be put to
   a trainer before generation (assumption: an LLM can run a useful CTA-style interview; untested, and the Tofel-Grehl
   effect is for human analysts).
4. A text with many imperatives and few conditionals about a judgement-heavy task is a warning sign
   ([knowledge-types hub](knowledge-types-for-explanation.md)).

Related: [Gary Klein](../entities/gary-klein.md), [cognitive apprenticeship](cognitive-apprenticeship.md),
[illusion of explanatory depth](illusion-of-explanatory-depth.md), [curse of knowledge](curse-of-knowledge.md) (the same
expert blind spot for concepts and wording).
