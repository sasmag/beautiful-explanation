---
title: Hand-over close
type: pattern
tags: [action-knowledge, transfer, implementation-intentions, habits, if-then-plan, closing, workplace, all-formats]
sources: [raw/motor-tool-and-behaviour/sheeran-listrom-gollwitzer-2024-implementation-intentions-642-tests.md, raw/decision-and-tacit-knowledge/gollwitzer-sheeran-2006-implementation-intentions-meta-analysis.md, raw/motor-tool-and-behaviour/lally-2010-how-habits-are-formed.md, raw/skill-learning-science/blume-2010-transfer-of-training-meta-analysis.md, raw/skill-learning-science/taylor-russ-eft-taylor-2009-transfer-of-management-training.md, raw/skill-learning-science/taylor-russ-eft-chan-2005-behavior-modeling-training.md, raw/motor-tool-and-behaviour/webb-sheeran-2006-intention-behaviour-meta-analysis.md, raw/procedural-instructions/gawande-2007-the-checklist.md]
updated: 2026-12-03
---
# Hand-over close

Merges "Transfer close" (skill-learning strand), "If-then plan builder" and "hand-over block" (motor/tool/behaviour
strand) and the if-then plan row of the decision strand. Background in
[implementation intentions](../concepts/implementation-intentions.md), [habit formation](../concepts/habit-formation.md)
and [transfer of training](../concepts/transfer-of-training.md).

## Intent
End every piece of action-knowledge material with a block that **hands the skill over to the learner's work**: the
first real occasion of use, written by the learner as an **if-then plan** tied to a cue they will actually meet
("If Monday's stand-up turns into status reports, then I will ask: 'What is blocking you?'"), said aloud once, plus who
will notice or give feedback, what in the environment will remind them, and a realistic time line. The explanation
stops promising change and starts arranging it.

## When to use / when not
- Use at the end of any lesson whose goal is doing: a procedure, a decision rule, a conversation move, a tool, a habit,
  a value in practice.
- Use especially for open skills (leadership, communication), whose transfer depends on the work environment.
- Not as the only intervention for habits: a plan starts a habit; weeks to months of cued repetition build it.
- Not with more than one or two plans per learner (Evidence).
- Not as a feedback form: a reaction or confidence rating at the end is not evidence of transfer.

## How it works
1. **Name the first occasion**: when and where the learner will next meet the situation (a meeting, a task juncture,
   a type of request). Task junctures - starting or ending a phase, the moment of responding - make good cues.
2. **If-then plan**: "If [cue I will notice], then I will [one specific behaviour or inner sentence]." One or two
   plans, not five; the if-part is a situation, not a time ("on Monday") alone.
3. **Rehearse once**: say the plan aloud or to a partner, or play the cue and respond, rather than only typing it.
4. **Obstacle plan** (optional): "If [the likely obstacle], then I will ...".
5. **Who notices**: a supervisor, peer or the team who knows what was trained and will give feedback; name the
   conversation in which it happens.
6. **What reminds**: a cue in the environment - a card at the place of work ([lesson plus job aid](lesson-plus-job-aid.md)),
   a calendar entry tied to the occasion, an agenda item.
7. **Realistic time line**: "This will feel deliberate for weeks; it gets easier with repetition in the same
   situation." Never "21 days".
8. **Check later by behaviour**, not self-rating: a follow-up question about the occasion, a peer's observation, a
   [behaviour checklist](behaviour-checklist.md) applied to a real instance.

## Exemplars
- WOOP (Wish, Outcome, Obstacle, Plan) ends in an obstacle-based if-then plan (https://woopmylife.org/); research basis
  not read (unverified).
- Pronovost's checklist programme as told by Gawande: the list came with nurses authorised to stop doctors and
  executives who fixed supply problems - the environment side of a hand-over
  (https://www.newyorker.com/magazine/2007/12/10/the-checklist; [note](../../raw/procedural-instructions/gawande-2007-the-checklist.md)).
- No published course close built this way was torn down (gap).

## Evidence
- **Contradiction (how big is the if-then effect?)**: Gollwitzer & Sheeran 2006, d = .65 (k = 94, mostly students)
  ([note](../../raw/decision-and-tacit-knowledge/gollwitzer-sheeran-2006-implementation-intentions-meta-analysis.md));
  Sheeran, Listrom & Gollwitzer 2024, d = .36 over 642 tests, behaviour change .27, bias-adjusted (RoBMA) .15, with
  extreme evidence that an effect exists ([note](../../raw/motor-tool-and-behaviour/sheeran-listrom-gollwitzer-2024-implementation-intentions-642-tests.md)).
  The 2024 figure supersedes the 2006 one as the planning estimate; the effect is robust but small.
- **Plan features (2024 moderators)**: if-then .43 vs plain schedule .29; some rehearsal .45 vs .33; **writing the
  plan down .31 vs .44** (associated with smaller effects); in person .53 vs online .31; 3-5 plans smaller than 1-2;
  task-juncture cues .49-.64; stronger when the goal intention is strong. Workplace samples k = 23, d = .26; workplace
  communication hardly tested. That written plans in a course page should be followed by rehearsal is our inference.
- **Transfer depends on the environment for open skills**: work environment and transfer rho .26 for open vs .04 for
  closed skills; supervisor support .31 vs peer .14 (second-hand via a review chapter;
  [Blume et al. 2010](../../raw/skill-learning-science/blume-2010-transfer-of-training-meta-analysis.md)). Behaviour
  modelling transferred best with goal setting, trained supervisors and consequences at work
  ([Taylor et al. 2005](../../raw/skill-learning-science/taylor-russ-eft-chan-2005-behavior-modeling-training.md), as summarised).
- **Self-ratings inflate transfer**: in management training, self- and superior ratings gave the largest and most
  variable transfer effects, subordinate ratings much smaller
  ([Taylor et al. 2009](../../raw/skill-learning-science/taylor-russ-eft-taylor-2009-transfer-of-management-training.md)).
- **Habits take time**: 18 to 254 days to 95% of the automaticity plateau with daily cued repetition (fitted for a
  subset; self-reported); one missed day did not matter; the often-cited 66-day average is second-hand
  ([Lally et al. 2010](../../raw/motor-tool-and-behaviour/lally-2010-how-habits-are-formed.md)).
- **Intention is not enough**: intention change d = 0.66 produced behaviour change d = 0.36
  ([Webb & Sheeran 2006](../../raw/motor-tool-and-behaviour/webb-sheeran-2006-intention-behaviour-meta-analysis.md)),
  which is why the close targets the occasion, not motivation.

## Generating it from text
From the lesson, extract the target behaviours and the situations in which they apply; propose two or three candidate
cues phrased as situations in the learner's work (flag them as suggestions), and leave the plan for the learner to
complete: `{occasion, plan: {if_cue, then_behaviour}, obstacle_plan?, rehearsal_prompt, who_notices, reminder_in_environment,
time_line_text, follow_up_check}`. Lint: at most two plans; if-part is a situation; then-part is one observable behaviour
or one inner sentence; no "21 days"; no promise of attitude change; follow-up is a behaviour, not a rating.

## Fits
- Interactive HTML: a plan builder with cue suggestions, a "say it aloud now" step, export to calendar or card.
- Static: a final half-page with the if-then template, a box for who notices and the reminder.
- Slides: the last slide gives the template; learners rehearse in pairs; the trainer collects plans for the follow-up.

## Related patterns
[Why, how, you can](why-how-you-can.md) · [Lesson plus job aid](lesson-plus-job-aid.md) ·
[If-then decision card](if-then-decision-card.md) · [Rules, model, rehearse](rules-model-rehearse.md) ·
[Backward-designed lesson](backward-designed-lesson.md) · [Observable behaviour checklist](behaviour-checklist.md)
