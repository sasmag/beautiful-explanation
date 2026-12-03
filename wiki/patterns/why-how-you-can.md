---
title: Why, how, you can
type: pattern
tags: [action-knowledge, attitudes, values, persuasion, self-efficacy, behaviour-change, motivation, all-formats]
sources: [raw/motor-tool-and-behaviour/sheeran-harris-epton-2014-risk-appraisals-meta-analysis.md, raw/motor-tool-and-behaviour/peters-ruiter-kok-2013-threatening-communication.md, raw/motor-tool-and-behaviour/webb-sheeran-2006-intention-behaviour-meta-analysis.md, raw/motor-tool-and-behaviour/bezrukova-2016-diversity-training-meta-analysis.md, raw/motor-tool-and-behaviour/bandura-1977-self-efficacy.md, raw/motor-tool-and-behaviour/ashford-edmunds-french-2010-changing-self-efficacy.md, raw/motor-tool-and-behaviour/michie-2013-bct-taxonomy-v1.md]
updated: 2026-12-03
---
# Why, how, you can

The "why - how - you can triplet" of the motor/tool/behaviour strand, with its "label persuasive elements" check
and the coping-model element. Background in [intention-behaviour gap and persuasion](../concepts/intention-behaviour-gap-and-persuasion.md)
and [self-efficacy](../concepts/self-efficacy.md).

## Intent
Whenever an explanation argues that something matters - a risk, a cost, a value ("psychological safety matters",
"avoided conversations cost the team") - never let the reason stand alone. Pair it, on the same screen or slide, with
**how**: one concrete behaviour that addresses it; and **you can**: evidence that someone like the learner can do it
- a coping model who struggled and managed, feedback on a first small attempt, or a peer's result. The unit is the
triplet, not the consequence slide.

## When to use / when not
- Use for attitude and value content (respect, psychological safety, customer focus), for "why change" openings of a
  course, and for any risk or consequence message.
- Use as the minimum structure where the source is mostly appeals ("leaders must ..."): the triplet forces the
  generator to find or ask for the behaviour.
- Not as a promise of attitude change: training moves attitudes least and the change fades; say "you will have a
  first step", not "after this module you will be ...".
- Not with threat alone: a consequence without a feasible response can backfire (Evidence).
- Not with invented testimonials, numbers or outcomes for the "why" or the "you can".

## How it works
1. **Why (one element)**: the consequence or value, sourced, stated once and without drama; prefer the concrete cost in
   the learner's work to large abstractions.
2. **How (one behaviour)**: a specific, observable action with a cue ("In the next retro, before discussing causes,
   ask each person what surprised them") - written to the standard of [do-see-fix step](do-see-fix-step.md) or a
   [move card](phase-map-and-move-cards.md).
3. **You can (one efficacy element)**, in order of preference: feedback on the learner's own small attempt; a
   **coping model** - someone similar who hesitated, made a mistake and recovered; a peer's result. Avoid bare
   persuasion ("You can do it!").
4. **Label persuasive elements** as such ("Why this matters" box), separate from instruction, so the learner can tell
   argument from method.
5. **Close with a hand-over**: the first small task and the cue for it ([hand-over close](hand-over-close.md)).
6. For values, prefer **cases of the value in action** - a [good and weak model pair](good-and-weak-model-pair.md) or
   [contrasting cases](contrasting-cases.md) - to declarations of the value.

## Exemplars
- WOOP (Wish, Outcome, Obstacle, Plan), which ends an explanation in an obstacle-based if-then plan
  (https://woopmylife.org/); its research basis was not read (unverified).
- The behaviour change technique taxonomy as a vocabulary for tagging which element does what - "information about
  consequences", "instruction on how to perform the behaviour", "demonstration of the behaviour", "feedback"
  (https://www.bct-taxonomy.com/; [note](../../raw/motor-tool-and-behaviour/michie-2013-bct-taxonomy-v1.md)).
- No published course page built explicitly on this triplet was found (gap).

## Evidence
- **Consequences alone move behaviour little**: heightening risk appraisals d = .31 on intention and .23 on behaviour;
  when risk appraisal, response efficacy and self-efficacy were all raised, .98 and .45 (moderator comparison across
  studies, abstract; health behaviour)
  ([Sheeran, Harris & Epton 2014](../../raw/motor-tool-and-behaviour/sheeran-harris-epton-2014-risk-appraisals-meta-analysis.md)).
- **Threat needs efficacy**: threat had an effect only under high efficacy (d = 0.31); at low efficacy d = -0.32,
  not significant but pointing the wrong way; efficacy worked only under high threat (0.71); six studies; the authors
  call threat-based interventions unethical unless efficacy is shown to rise too
  ([Peters, Ruiter & Kok 2013](../../raw/motor-tool-and-behaviour/peters-ruiter-kok-2013-threatening-communication.md)).
- **Intention is not behaviour**: interventions that changed intention by d = 0.66 changed behaviour by d = 0.36
  ([Webb & Sheeran 2006](../../raw/motor-tool-and-behaviour/webb-sheeran-2006-intention-behaviour-meta-analysis.md), abstract).
- **Attitude training**: across 260 samples (mostly students), reactions .61, knowledge .57, behaviour .48, attitudes
  .30; attitudes and reactions decayed while knowledge held; awareness-only training was weakest, awareness plus
  skills strongest; integrated programmes beat standalone ones but were rare
  ([Bezrukova et al. 2016](../../raw/motor-tool-and-behaviour/bezrukova-2016-diversity-training-meta-analysis.md)).
- **Sources of efficacy**: performance accomplishments are the most dependable source; coping models help more than
  facile, adept models; persuasion-induced expectations are weaker
  ([Bandura 1977](../../raw/motor-tool-and-behaviour/bandura-1977-self-efficacy.md)).
- **Contradiction (which efficacy lever)**: in 27 physical-activity interventions, feedback and vicarious experience were
  associated with higher self-efficacy, while persuasion and **graded mastery** were associated with lower (mean d =
  0.16; correlational moderators, abstract only)
  ([Ashford, Edmunds & French 2010](../../raw/motor-tool-and-behaviour/ashford-edmunds-french-2010-changing-self-efficacy.md)).
  Bandura ranks mastery as most dependable. Unresolved; the page therefore prefers feedback and coping models.
- All of this is health behaviour or diversity training; transfer to leadership and agile values is an assumption.

## Generating it from text
For every sentence of the source that argues importance (consequence, risk, value, "must"), emit
`{why: {claim, source}, how: {behaviour, cue}, you_can: {type: feedback | coping_model | peer_result, content,
source_or_flag}, label: "Why this matters"}`. If the source gives no behaviour, ask the author or flag the triplet as
incomplete; never fill "you can" with an invented testimonial. Lint: no consequence element without how and you-can
next to it; no persuasion-only efficacy ("You can do it!"); no promise of attitude change; every number sourced.
Tag each element with its behaviour change technique label if the course needs an audit trail.

## Fits
- Interactive HTML: a three-part card (why / how / you can) with the how linked to its practice and the you-can as a
  short coping-model story or a feedback widget on a first attempt.
- Static: a three-column box; the "Why this matters" panel visually distinct from instruction.
- Slides: one slide holding all three, or three consecutive slides never separated by unrelated content; never a
  consequence slide as the last word.

## Related patterns
[Hand-over close](hand-over-close.md) · [Concrete hook](concrete-hook.md) ·
[Modelled performance with visible thinking](modelled-performance-with-visible-thinking.md) (coping model) ·
[Good and weak model pair](good-and-weak-model-pair.md) · [Contrasting cases](contrasting-cases.md)
