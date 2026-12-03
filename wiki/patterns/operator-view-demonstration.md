---
title: Operator-view demonstration
type: pattern
tags: [action-knowledge, motor-skills, tool-skills, software-tutorial, video, demonstration, first-person, segmenting, signaling, all-formats]
sources: [raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md, raw/motor-tool-and-behaviour/grossman-fitzmaurice-2010-toolclips.md, raw/motor-tool-and-behaviour/van-der-meij-2013-eight-guidelines-software-video.md, raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md, raw/motor-tool-and-behaviour/ashford-bennett-davids-2006-observational-modeling-meta-analysis.md, raw/motor-tool-and-behaviour/chua-2021-external-focus-meta-analysis.md, raw/motor-tool-and-behaviour/mckay-2024-reporting-bias-not-external-focus.md, raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md, raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md, raw/procedural-instructions/de-koning-tabbers-2011-movements-in-dynamic-visualizations.md, raw/procedural-instructions/zacks-tversky-2003-structuring-interfaces-for-procedural-learning.md]
updated: 2026-12-03
---
# Operator-view demonstration

Merges, from the motor/tool strand, "first-person demonstration", "short operative clip at the point of use",
"effect-focused cue", "in-context overlay, then fade" and "demonstrate, then practise on a matching file", with the
procedural strand's "human-movement clip plus static twin". Static step-by-step frames for assembly stay in
[key-frame panels](key-frame-panels.md); the wording of each step follows [do-see-fix step](do-see-fix-step.md).

## Intent
Show a manual, tool or software action from the **operator's own position** - over the shoulder, hands and work in
the learner's orientation, the screen as the user sees it - cut into **short segments that each reach one subgoal**,
with a signal on the one control being used, the system's reaction made visible, and the cue worded as the **effect
on the work** rather than as a body movement. Every demonstration ends in **practice on a matching start state** with
a stated goal. Help is reachable from the place where the action happens.

## When to use / when not
- Use for hand-manipulative tasks (assembly, first aid, knots), physical tool use, and software or UI tasks.
- Use motion (video, animation) mainly where the action is a **human movement**; for non-human processes and most
  software steps a static frame with a highlighted control may do (Evidence: contested).
- Not as a substitute for practice: a demonstration conveys the form of an action much more than its outcome.
- Not for interpersonal skills by default: a "first-person" conversation view (camera at the listener's eyes) is
  untested here; use [modelled performance with visible thinking](modelled-performance-with-visible-thinking.md).
- Not for reference look-up of what a tool does; that is a job aid ([lesson plus job aid](lesson-plus-job-aid.md)).

## How it works
1. **Viewpoint**: film or draw from the operator's position; keep the viewpoint constant across a sequence; left and
   right as the learner will see them.
2. **Segment by subgoal**, not by time; one control or one hand action per step; pause briefly at each boundary
   (about two seconds was reported to help); give play, pause, replay and skip control.
3. **Length**: software clips short - one bare-minimum clip first, further clips on demand (ToolClips used 10-25 s;
   van der Meij cite 15-60 s and their own averaged about a minute).
4. **Signal and show the link**: a circle or arrow clearly not part of the interface, with zoom on small controls;
   show the system's reaction right after the action, so cause and effect stay together.
5. **Operative content**: say how to do the task, not what the tool is; narration synchronous with the action.
6. **Effect-focused cue wording** as a harmless default ("keep the blade on the line", "drag until the guide snaps"),
   not "move your wrist" - but do not claim a learning gain for it (Evidence).
7. **Human movement**: a short clip plus a **static twin** (key frames with arrows) for review, because animation is
   transient.
8. **In context**: help reachable from the tool itself (tooltip, hover clip, overlay); an in-application overlay may be
   used for the first run and then **faded**, because preventing errors did not raise learning.
9. **Practice**: a practice file or task structurally identical to the demonstration, with a stated start state and
   end goal; the demonstration stays available during practice.

## Exemplars
- First-person assembly videos in Fiorella et al. 2017 (https://doi.org/10.1037/edu0000161; repository copy
  https://dspace.library.uu.nl/handle/1874/356693; [note](../../raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md)).
- ToolClips: hover a tool to get a 10-25 s narrated clip, then further clips (Autodesk Research,
  https://research.autodesk.com/app/uploads/2023/03/toolclips-an-investigation-of.pdf_recbnW20cbxDanglq.pdf;
  [note](../../raw/motor-tool-and-behaviour/grossman-fitzmaurice-2010-toolclips.md)).
- Stencils overlay tutorials for Alice (https://www.cs.cmu.edu/~caitlin/kelleherCHI05.pdf;
  [note](../../raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md)).
- Van der Meij & van der Meij's eight guidelines, illustrated with TechSmith Camtasia "Getting Started" videos and
  their own Word videos (https://ris.utwente.nl/ws/files/6827789/s4.pdf;
  [note](../../raw/motor-tool-and-behaviour/van-der-meij-2013-eight-guidelines-software-video.md)).

## Evidence
- **First-person viewpoint**: more correctly placed components in two experiments (partial eta squared .06 and .08),
  larger for the more complex circuit; one task family, lab, immediate test
  ([Fiorella et al. 2017](../../raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md)).
- **Demonstration carries form, not outcome**: watching a model vs practice only, movement form 0.77 vs outcome 0.17;
  serial tasks 1.62 / 0.61 (abstract only;
  [Ashford et al. 2006](../../raw/motor-tool-and-behaviour/ashford-bennett-davids-2006-observational-modeling-meta-analysis.md)).
- **Short operative clips in context**: AutoCAD novices completed 70% vs 10% of tasks with ToolClips vs function-oriented
  help (n = 10); a week later vs operative static help 83.3% vs 56.7% (p = .10, n.s.) and faster (166 vs 242 s). The
  authors themselves say much of the gain may come from operative content, not the medium
  ([Grossman & Fitzmaurice](../../raw/motor-tool-and-behaviour/grossman-fitzmaurice-2010-toolclips.md)).
- **Overlay prevents errors, not ignorance**: Stencils vs paper, 26% faster (p = .057), fewer skipped steps and world
  errors, same quiz score (4.82 vs 5.00 of 6), slightly lower confidence to build alone (p = .051); n = 22
  ([Kelleher & Pausch](../../raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md)).
- **Pauses, signals, length, practice**: practitioner guidelines with cited single studies; the authors' own
  video-vs-paper results (90% vs 63% task success) were in review and are (unverified) as evidence
  ([van der Meij & van der Meij 2013](../../raw/motor-tool-and-behaviour/van-der-meij-2013-eight-guidelines-software-video.md)).
- **Contradiction (effect-focused wording)**: Chua et al. 2021 report g = 0.26 for performance and 0.58 for retention
  in favour of an external focus; McKay et al. 2024's bias-corrected re-analysis of the same data gives 0.01 and 0.15,
  with Bayes factors weakly favouring the null ([Chua](../../raw/motor-tool-and-behaviour/chua-2021-external-focus-meta-analysis.md),
  [McKay](../../raw/motor-tool-and-behaviour/mckay-2024-reporting-bias-not-external-focus.md)). Kept as a wording
  default only.
- **Contradiction (motion for procedures)**: Höffler & Leutner 2007 found d = 1.06 for procedural-motor knowledge,
  resting on 5 comparisons; Berney & Bétrancourt 2016 found procedural g = 0.387, not significant (k = 15, video
  excluded) and no moderation by knowledge type
  ([Höffler & Leutner](../../raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md),
  [Berney & Bétrancourt](../../raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md)).
  Studies cited by de Koning & Tabbers favour dynamic displays for human movement (first aid, origami, knots); the
  mirror-neuron explanation is called "rather speculative"
  ([note](../../raw/procedural-instructions/de-koning-tabbers-2011-movements-in-dynamic-visualizations.md)). Hence
  motion is restricted to human movement here.
- **Segment by subgoal**: people segment procedures at actions on objects
  ([Zacks & Tversky 2003](../../raw/procedural-instructions/zacks-tversky-2003-structuring-interfaces-for-procedural-learning.md)).

## Generating it from text
A generator without a camera produces the **script and the frames**, not footage: for each segment
`{subgoal, viewpoint: "operator", control_or_hand_action, signal_target, system_reaction, cue_effect_wording,
duration_target_s, pause_after, static_twin_frame}` plus `practice: {start_state, goal_state, matching_demo_segment}`.
Never invent UI screenshots, menu names or control labels: take them from the source or from a real screen capture, or
leave a placeholder and flag it. Lint cue wording for body-focused phrasing and rewrite it to the effect on the work
where the source allows. If the source describes what a tool *is*, rewrite to how to *use* it for a task, and flag the
rewrite.

## Fits
- Interactive HTML: a stepper of short clips or annotated frames with replay; hover help on the real control in a
  sandbox; an overlay for the first run that can be switched off.
- Static: operator-view key frames with arrows and highlighted controls, one subgoal per frame; practice task overleaf.
- Slides: one segment per slide with the control circled; live demo in the session, then the practice file.

## Related patterns
[Key-frame panels](key-frame-panels.md) · [Do-see-fix step](do-see-fix-step.md) ·
[Guided path, then sandbox](guided-path-then-sandbox.md) · [Rules, model, rehearse](rules-model-rehearse.md) ·
[Lesson plus job aid](lesson-plus-job-aid.md) · [Mistake gallery and error-framed practice](mistake-gallery-and-error-framed-practice.md)
