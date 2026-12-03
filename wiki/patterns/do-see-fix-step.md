---
title: Do-see-fix step
type: pattern
tags: [action-knowledge, procedure, step-grammar, minimalism, error-recovery, how-to, specificity, all-formats]
sources: [raw/procedural-instructions/van-der-meij-lazonder-1994-minimal-manuals.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md, raw/procedural-instructions/zacks-tversky-2003-structuring-interfaces-for-procedural-learning.md, raw/procedural-instructions/agrawala-2003-step-by-step-assembly-instructions.md, raw/procedural-instructions/atd-design-considerations-for-job-aids.md, raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md, raw/how-to-exemplars/google-developer-style-guide-procedures.md, raw/how-to-exemplars/wikihow-writers-guide.md, raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md, raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md]
updated: 2026-12-03
---
# Do-see-fix step

Merges "Do-see-fix step" (procedural strand) with the step grammar of the how-to exemplars strand (Google developer
style guide, wikiHow) and its "specificity check". Layout of whole procedures (lists, lanes, blueprints) stays in
[swimlane and step list](swimlane-and-step-list.md).

## Intent
Write every step of a procedure as one action on one object, in a fixed internal order - where, goal, action, visible
result, one-clause reason - with a first sentence that summarises the step for skimmers. At steps where errors are
likely, add the likely error, how to notice it and how to fix it. Refuse steps that would fit any task.

## When to use / when not
- Use for procedures done now (how-to, job aid) and procedures learned for later (tutorial), software and tool use,
  setup and administration tasks.
- For conversational procedures the "result" is the other person's typical response and the "error" a typical
  derailment (assumption; untested).
- Not for goals reached by judgement (use [phase map and move cards](phase-map-and-move-cards.md)) or for branch
  decisions (use [if-then decision card](if-then-decision-card.md)); a do-see-fix step holds at most one reader
  decision.

## How it works
1. **Verb + object.** One action per step, starting with an imperative verb; group steps under subgoal headings
   named by the object or result. Impose a hierarchy only when the order is obligatory or the source gives natural
   subgoals.
2. **Fixed order inside the step**: location ("In the board settings,"), goal ("to limit work in progress,"), action
   ("set the column limit to 3."), result ("The column header shows 0/3."), reason in one clause or a link ("You need
   this to see queues early."). The order location-goal-action is the Google style guide's; result and reason after the
   action.
3. **First sentence summarises the step** (wikiHow), so a skimmer who reads only first sentences can still act.
4. **Expected result on every step** - the "narrative of the expected" of a tutorial: "You will see ...".
5. **Error notes where errors are likely and hard to correct**: what goes wrong, how you notice, how you fix it; set
   apart typographically (minimal manuals used italics). In the one study that compared rates, one note per three
   actions worked and one per five did not quite.
6. **Every distinct step shown, repeats collapsed** after two or three full showings ("Repeat for each shelf").
7. **Optional steps say "Optional:"**; prerequisites go before step 1; alternatives go to separate methods, never
   interleaved in one step.
8. **Specificity lint**: delete or rewrite any step that could appear in a how-to for a different task ("Be patient",
   "Communicate clearly"); turn anecdotes into "Do X, otherwise Y".

## Exemplars
- Google developer documentation style guide, Procedures (https://developers.google.com/style/procedures;
  [note](../../raw/how-to-exemplars/google-developer-style-guide-procedures.md)).
- wikiHow Writer's Guide: verb-first steps, first-sentence summaries, no generic steps, Parts vs Methods
  (https://www.wikihow.com/wikiHow:Writer%27s-Guide; [note](../../raw/how-to-exemplars/wikihow-writers-guide.md)).
- Diataxis on tutorials ("narrative of the expected") and how-to guides (conditional imperatives)
  (https://diataxis.fr/tutorials/, https://diataxis.fr/how-to-guides/;
  [note](../../raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md)).
- GOV.UK step-by-step navigation, with a "you are here" marker in collapsed steps
  (https://www.gov.uk/learn-to-drive-a-car).

## Evidence
- **Minimalism** (relayed by van der Meij & Lazonder 1994, checked against the Dutch text): action first, real tasks,
  error recognition and recovery as content, brevity. Carroll et al. 1987, in one study: 40% less learning time and 58%
  more tasks correct than a conventional manual. With error information: 33% faster error recognition, 28% better
  diagnosis, 73% more successful correction; one note per three actions effective, one per five "just" not significant;
  iterative tests with 5-8 users per round ([note](../../raw/procedural-instructions/van-der-meij-lazonder-1994-minimal-manuals.md)).
- **Steps are actions on objects**: over 90% of the segment descriptions people wrote were actions on objects; coarse
  units change with the object, fine units with the action. A hierarchy significantly hurt order memory where several
  orders were possible and only directionally helped where the order was obligatory
  ([Zacks & Tversky 2003](../../raw/procedural-instructions/zacks-tversky-2003-structuring-interfaces-for-procedural-learning.md)).
- **One new thing per step, repeats skipped** after a few detailed showings (Agrawala et al. 2003); **no step
  omitted** for one-time performance (Heiser et al. 2004)
  ([Agrawala](../../raw/procedural-instructions/agrawala-2003-step-by-step-assembly-instructions.md),
  [Heiser](../../raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md)).
- **Specificity is the hard part**: wikiHow bans generic steps; Julia Evans needed six months of weekday sessions to
  turn "Reproduce the bug! Be rigorous!" into specific actions
  ([wikiHow](../../raw/how-to-exemplars/wikihow-writers-guide.md), [Evans 2022](../../raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md)).
  Experts describing a procedure said *how* to do an action step only 13% of the time
  ([Sullivan et al. 2014](../../raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md), abstract),
  so the "how" and the error notes are often missing from source texts.
- **Contradiction (show every step or omit)**: Heiser - no step omitted; Agrawala - skip repeats; minimalism - be brief,
  let users discover details; inferring steps may deepen understanding (Black, Carroll & McGuigan via Heiser). Likely
  resolution by mode (show every distinct step for doing now; leave inference to the lesson), untested.
- **Contradiction (wording)**: ATD advises job aids to "favor nouns over verbs" and keywords
  ([note](../../raw/procedural-instructions/atd-design-considerations-for-job-aids.md)); minimalism, Diataxis, Google and
  wikiHow are imperative and action-first. Possibly labels on a reference aid vs step text (assumption).

## Generating it from text
Emit each step as `{subgoal, where, goal, action (verb + object), expect, error?: {what, notice, fix}, why (one clause),
optional: bool, critical: bool, visual}` - the step object of [steps as data](../concepts/steps-as-data.md) extended by
the procedural strand. Checks: one action per step; every step has `expect`; error notes at error-prone steps, roughly
one per three actions where errors are likely; no generic step (lint: "would this sentence fit a different task?");
every step maps to a source sentence, and invented "how" or error content is flagged. The cheapest validation is a
follow-the-steps run by a naive performer, real or simulated (assumption,
[testing with simulated readers](../processes/testing-explanations-with-simulated-readers.md)).

## Fits
- Interactive HTML: a stepper with an "I see this" check per step and collapsible error notes; links from the lesson.
- Static: numbered steps, error notes in a distinct style, subgoal headings; the basis of a one-page job aid.
- Slides: one step or subgoal per slide in a tutorial; the full list belongs in a handout, not on slides.

## Related patterns
[Swimlane and step list](swimlane-and-step-list.md) · [One step list, many renders](one-step-list-many-renders.md) ·
[Lesson plus job aid](lesson-plus-job-aid.md) · [Mistake gallery and error-framed practice](mistake-gallery-and-error-framed-practice.md) ·
[Operator-view demonstration](operator-view-demonstration.md) · [Worked example, then faded twin](worked-example-then-faded-twin.md)
