---
title: "Strand overview: motor and tool skills, habits and attitudes"
type: synthesis
tags: [strand, action-knowledge, motor-skills, tool-skills, software-tutorials, video-modelling, attentional-focus, habits, implementation-intentions, self-efficacy, behaviour-change-techniques, attitudes, persuasion]
sources: [raw/motor-tool-and-behaviour/chua-2021-external-focus-meta-analysis.md, raw/motor-tool-and-behaviour/mckay-2024-reporting-bias-not-external-focus.md, raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md, raw/motor-tool-and-behaviour/ashford-bennett-davids-2006-observational-modeling-meta-analysis.md, raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md, raw/motor-tool-and-behaviour/grossman-fitzmaurice-2010-toolclips.md, raw/motor-tool-and-behaviour/van-der-meij-2013-eight-guidelines-software-video.md, raw/motor-tool-and-behaviour/michie-2013-bct-taxonomy-v1.md, raw/motor-tool-and-behaviour/bandura-1977-self-efficacy.md, raw/motor-tool-and-behaviour/ashford-edmunds-french-2010-changing-self-efficacy.md, raw/motor-tool-and-behaviour/sheeran-listrom-gollwitzer-2024-implementation-intentions-642-tests.md, raw/motor-tool-and-behaviour/webb-sheeran-2006-intention-behaviour-meta-analysis.md, raw/motor-tool-and-behaviour/sheeran-harris-epton-2014-risk-appraisals-meta-analysis.md, raw/motor-tool-and-behaviour/peters-ruiter-kok-2013-threatening-communication.md, raw/motor-tool-and-behaviour/bezrukova-2016-diversity-training-meta-analysis.md, raw/motor-tool-and-behaviour/lally-2010-how-habits-are-formed.md, raw/decision-and-tacit-knowledge/gollwitzer-sheeran-2006-implementation-intentions-meta-analysis.md, raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md, raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md, raw/procedural-instructions/de-koning-tabbers-2011-movements-in-dynamic-visualizations.md, raw/skill-learning-science/taylor-russ-eft-chan-2005-behavior-modeling-training.md]
updated: 2026-12-03
---
# Strand: motor and tool skills, habits and attitudes

Question: the wiki explains concepts and mechanisms well. For the parts of action knowledge that are furthest from
"understanding" - **moving the body and handling tools or software**, and **building habits and shifting attitudes**
- what can an explanation page, a static visual or a slide deck actually do, where does it have to hand over to
practice, and how should a generator build such material from plain text?

This strand complements four parallel strands written the same day:
[skill learning science](strand-skill-learning-science.md) (ACT, 4C/ID, behaviour modelling, deliberate practice),
[procedural instructions](strand-procedural-instructions.md) (step lists, checklists, animation vs static),
[decisions and tacit knowledge](strand-decision-and-tacit-knowledge.md) and
[interpersonal skills](strand-interpersonal-skills.md). The procedural strand lists "habits and attitudes" as a gap
with no instruction format found; this strand is meant to fill it.

## Read this first: how far to trust this strand

Sixteen raw notes in `raw/motor-tool-and-behaviour/`, one per source, all accessed 2026-12-03.

The numbers in this strand were re-checked against the sources on 2026-12-03 and several corrected; see "Verification (2026-12-03)" at the end of this page.

- **Read in full (11):** Chua et al. 2021 and McKay et al. 2024 (external focus meta-analysis and its re-analysis);
  Fiorella et al. 2017 (first-person video); Kelleher & Pausch 2005 (Stencils); Grossman & Fitzmaurice 2010
  (ToolClips); van der Meij & van der Meij 2013 (software video guidelines); Michie et al. 2013 (BCT taxonomy);
  Bandura 1977 (self-efficacy); Sheeran, Listrom & Gollwitzer 2024 (implementation intentions, 642 tests);
  Peters, Ruiter & Kok 2013 (fear appeals); Bezrukova et al. 2016 (diversity training).
- **Abstract or secondary only (5):** Ashford, Bennett & Davids 2006 (observational modelling); Ashford, Edmunds &
  French 2010 (changing self-efficacy); Webb & Sheeran 2006 (intention-behaviour); Sheeran, Harris & Epton 2014 (risk
  appraisals); Lally et al. 2010 (habit formation; abstract plus two summaries, the "66 days" figure is second-hand).
- **Not obtained:** Wulf 2013 review and the OPTIMAL theory paper (known through Chua and McKay); Stajkovic & Luthans
  1998 (self-efficacy and work performance; only a truncated abstract seen, so not used); Grossman et al.'s
  learnability survey; any study of screencasts for *interpersonal* skills.

The populations matter even more here than in the neighbouring strands. Motor evidence is from lab tasks (balance
platforms, golf putts, circuit boards). Tool evidence is from small HCI studies (10 to 22 participants per
study) in one application each. Habit and planning evidence is mostly **health behaviour** (diet, exercise,
screening). Attitude evidence is mostly **diversity training**, and in the one large meta-analysis about three
quarters of the samples are students (198 of 260; verified 2026-12-03). None of it tests leadership conversations,
OKR or agile practice; every transfer to the owner's topics below is an assumption unless marked otherwise.

## What this strand teaches, in one paragraph

An explanation can carry the **form** of an action and the **reason** to do it, but not the **outcome**, the
**automaticity** or the **belief that one can**. Demonstrations change how a movement is made far more than what it
achieves (movement form 0.77 vs outcome 0.17; Ashford et al. 2006). In-context tool guidance makes the first run faster (26%, p = .057) and with fewer errors without making people learn
more (Kelleher & Pausch). Changing what people intend changes behaviour by
only about half as much (d 0.66 -> 0.36; Webb & Sheeran). Attitudes move least of all training outcomes and fade
(g = .30, decaying; Bezrukova et al.), while knowledge stays. Habits take weeks to months of cued repetition (18 to
254 days; Lally et al.). So for these kinds of action knowledge the useful output is a page that **shows the form,
gives the reason honestly, and ends in a hand-over**: an if-then plan tied to a cue in the learner's work, a small
first task the learner can succeed at, a practice and feedback loop, and something in the environment that keeps
prompting. Several popular single-lever effects (external focus wording, implementation intentions) shrink sharply
once publication bias is modelled, so the generator should treat them as cheap defaults, not as guaranteed gains.

## The evidence at a glance

| Finding | Best available number | Confidence | Source note |
|---|---|---|---|
| External vs internal focus of attention (instruction wording), motor skills | Chua: performance g = 0.26, retention 0.58, transfer 0.58 (73 and 40 studies). **Bias-corrected** (McKay): 0.01, 0.15, 0.09; Bayes factors favour the null | **contested**; direction plausible, size unknown | [Chua 2021](../../raw/motor-tool-and-behaviour/chua-2021-external-focus-meta-analysis.md), [McKay 2024](../../raw/motor-tool-and-behaviour/mckay-2024-reporting-bias-not-external-focus.md) |
| Watching a demonstration vs practice only (motor) | movement form 0.77 vs outcome 0.17; serial tasks 1.62 / 0.61; discrete 0.56 / 0.10 | medium (abstract only) | [Ashford et al. 2006](../../raw/motor-tool-and-behaviour/ashford-bennett-davids-2006-observational-modeling-meta-analysis.md) |
| First-person vs third-person demonstration video (assembly) | accuracy partial eta squared .06 and .08 in two experiments; larger for complex task | medium-low (one task, immediate test) | [Fiorella et al. 2017](../../raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md) |
| Animation/video for procedural-motor knowledge | d = 1.06 (5 comparisons) vs procedural overall g = 0.39 n.s. (video excluded) | contested, see procedural strand | [Höffler & Leutner](../../raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md), [Berney & Bétrancourt](../../raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md) |
| In-application overlay tutorial (Stencils) vs paper | 26% faster (p = .057, n.s. at .05); fewer skipped steps (p = .012) and world errors (p = .023); interface errors (p = .069) and help requests (p = .08) n.s.; **same learning** (4.82 vs 5.00 of 6, p = .746); confidence to build alone 3.55 vs 4.18 (p = .051) | low (n = 22 girls aged 12-16, one application) | [Kelleher & Pausch](../../raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md) |
| Contextual short video help (ToolClips) vs function-oriented online help | task completion 70% vs 10% (p < .001); a week later vs operative static help 83.3% vs 56.7% (p = .10, n.s.), time 166 s vs 242 s (p < .05) | low-medium (10 users, one application) | [Grossman & Fitzmaurice](../../raw/motor-tool-and-behaviour/grossman-fitzmaurice-2010-toolclips.md) |
| If-then plans (implementation intentions) | 2006: d = .65 (k = 94). **2024: d = .36 (k = 642); behaviour .27, affect regulation .66; bias-adjusted .15-.35** | effect robust, size small; workplace samples k = 23, d = .26; workplace *communication* hardly tested | [Sheeran et al. 2024](../../raw/motor-tool-and-behaviour/sheeran-listrom-gollwitzer-2024-implementation-intentions-642-tests.md), [Gollwitzer & Sheeran 2006](../../raw/decision-and-tacit-knowledge/gollwitzer-sheeran-2006-implementation-intentions-meta-analysis.md) |
| Plan features | if-then .43 vs schedule .29; rehearsed .45 vs .33; **written down .31 vs .44**; in person > online | medium (moderator analyses) | Sheeran et al. 2024 |
| Changing intention -> changing behaviour | intention d = 0.66 produced behaviour d = 0.36 (47 experiments) | medium-high (abstract only) | [Webb & Sheeran 2006](../../raw/motor-tool-and-behaviour/webb-sheeran-2006-intention-behaviour-meta-analysis.md) |
| Explaining risks and consequences | intention d = .31, behaviour .23; with response efficacy and self-efficacy also raised: .98 and .45 | medium (abstract only) | [Sheeran, Harris & Epton 2014](../../raw/motor-tool-and-behaviour/sheeran-harris-epton-2014-risk-appraisals-meta-analysis.md) |
| Threat messages | threat works only under high efficacy (d = 0.31; at low efficacy d = -0.32, n.s.); efficacy works only under high threat (0.71); 6 studies | medium-low | [Peters et al. 2013](../../raw/motor-tool-and-behaviour/peters-ruiter-kok-2013-threatening-communication.md) |
| Interventions targeting self-efficacy (physical activity) | mean d = 0.16; feedback and vicarious experience associated with higher, persuasion and graded mastery with lower self-efficacy | low-medium (abstract only, moderator correlations) | [Ashford, Edmunds & French 2010](../../raw/motor-tool-and-behaviour/ashford-edmunds-french-2010-changing-self-efficacy.md) |
| Training aimed at attitudes (diversity; mostly student samples, 198 of 260) | reactions .61, knowledge .57, behaviour .48, **attitudes .30**; attitudes and reactions decay, knowledge stable; integrated > standalone (behaviour .86 vs .42, integrated programmes rare); awareness-only weakest | medium-high for the numbers (260 samples, full text); low for transfer to workplace training | [Bezrukova et al. 2016](../../raw/motor-tool-and-behaviour/bezrukova-2016-diversity-training-meta-analysis.md) |
| Habit formation by daily cued repetition | 18 to 254 days to 95% of plateau (curve fitted for 62 of 82, well for 39; 254 extrapolated); reported average 66 days (second-hand); one missed day harmless | medium (abstract plus summaries; self-reported automaticity) | [Lally et al. 2010](../../raw/motor-tool-and-behaviour/lally-2010-how-habits-are-formed.md) |
| Behaviour change techniques | 93 techniques in 16 groups; 23 of 26 frequent ones coded reliably (kappa >= .60); reliability not assessable for 62 rare ones; *instruction on how to perform the behaviour* had kappa .38 | high as a vocabulary; says nothing about effects | [Michie et al. 2013](../../raw/motor-tool-and-behaviour/michie-2013-bct-taxonomy-v1.md) |

## What is established

### 1. Demonstrations carry the form of an action, not its result

Observational modelling helps movement **form** about four times as much as movement **outcome**, and helps most for
**serial** tasks - sequences of movements - (Ashford et al. 2006). This matches the behaviour-modelling result one
level up: modelling raises knowledge and skill in training much more than behaviour on the job
([Taylor et al. 2005](../../raw/skill-learning-science/taylor-russ-eft-chan-2005-behavior-modeling-training.md),
effect sizes second-hand). Consequence for generation: a page can show *what doing it looks like*; getting the result
right needs practice with feedback on the result.

### 2. For manual and tool demonstrations, viewpoint, segmentation, signals and brevity matter

- **Viewpoint.** Show hands and work from the learner's own position; the advantage was larger for the more complex
  task (Fiorella et al. 2017). The proposed mechanism is avoiding a mental left-right transformation.
- **Segments at subgoal boundaries, short clips, deliberate pauses.** ToolClips settled on 10-25 second clips, the
  first giving the bare minimum to act (Grossman & Fitzmaurice); van der Meij & van der Meij cut tasks into sub-task
  videos of about one minute, with pauses of a few seconds at event boundaries.
- **Signals on the real interface.** A red circle or arrow large enough not to be mistaken for interface, plus zoom
  (van der Meij); a translucent mask with a hole over the one control to use (Kelleher & Pausch).
- **Operative, not descriptive.** Help that says how to do the task beats help that says what the tool is
  (Grossman & Fitzmaurice's own caveat; van der Meij guideline 5, "procedural rather than conceptual"). This is the
  same finding as minimalism in the [procedural strand](strand-procedural-instructions.md).
- **Demonstration, then practice with a stated start and goal state** (van der Meij guideline 8).

These are consistent with [segmenting and pre-training](../concepts/segmenting-and-pre-training.md),
[signaling and contiguity](../concepts/signaling-and-contiguity.md) and
[worked example, then faded twin](../patterns/worked-example-then-faded-twin.md); what is new is the tool-specific
form: in-context, operator viewpoint, one control at a time.

### 3. Guidance that prevents errors speeds the first run but does not by itself produce learning

Stencils users were 26% faster (p = .057, short of significance at .05), skipped fewer steps and made fewer errors in
the worlds (both significant; interface errors and help requests were not), but learned the same as paper users and
felt slightly less able to build a world alone (p = .051) (Kelleher & Pausch; 22 girls, one application). This is the
[guided path, then sandbox](../patterns/guided-path-then-sandbox.md) logic and the
[expertise reversal effect](../concepts/expertise-reversal-effect.md) applied to tools: in-context constraint is a
good **job aid** and a good **first exposure**; for learning it has to be faded into unguided attempts.

### 4. Changing minds changes behaviour only partly, and less with time

A real change in intention produces about half as large a change in behaviour (Webb & Sheeran 2006). Explaining risks
moves behaviour by d = .23 on its own (Sheeran et al. 2014). Training aimed at attitudes moves them least of all
outcomes and the effect decays, while the knowledge taught stays (Bezrukova et al. 2016). Read together: **an
explanation that persuades is the smaller half of behaviour change.** The other half is planning, practice, feedback
and the environment.

### 5. "Why" works only next to "how" and "you can"

Risk information works much better when response efficacy and self-efficacy are raised at the same time (behaviour
d .45 vs .23; Sheeran et al. 2014). Threat has an effect only when efficacy is high (Peters et al. 2013), and the
authors call threat-only messages potentially counter-productive. In professional training this applies to every
"cost of getting it wrong" slide or scenario.

### 6. If-then plans are the best-evidenced hand-over from explanation to action, with a small effect

Across 642 tests, forming implementation intentions improved outcomes (d = .36; behaviour .27; affect regulation .66),
robust to bias but small after correction (Sheeran et al. 2024). The design details are usable by a generator:
contingent if-then format, a cue at a task juncture or a specific event, inner-speech responses for emotional moments,
one rehearsal, in-person induction better than online (d = .53 vs .31 online). Workplace communication is named by
the authors as under-studied: the paper has 23 workplace-sample tests (d = .26) and 10 communication-behaviour tests
(d = .49, examples are parent-teacher and family conversations), none of them about leadership conversations. Lab
tests had d = .49 against .27 in the field.

### 7. Self-efficacy is a separate target from skill, with four sources that an explanation reaches unequally

Bandura distinguishes believing an action works (outcome expectation) from believing one can do it (efficacy
expectation), and names four sources: mastery, vicarious experience, verbal persuasion, physiological state; mastery
is the most dependable, vicarious experience and persuasion are called weaker and more fragile (Bandura gives no full
ordering of the weaker ones; "persuasion the weakest" is our reading, unverified), and **coping models** who struggle and recover beat polished experts
(Bandura 1977). A page or deck can deliver vicarious experience, reinterpretation of arousal and (weak) persuasion;
it can deliver mastery only through small successes in interactive practice.

### 8. Habits are built by cued repetition over weeks to months

Automaticity rises steeply at first and then plateaus; time to plateau varied from 18 to 254 days (curve fitted for 62
of 82 participants, 254 days extrapolated beyond the 84-day study), one missed repetition did not matter, and
consistency in the same context mattered (Lally et al. 2010; automaticity was self-reported; the average of 66 days
is quoted second-hand). The BCT taxonomy lists
*habit formation*, *prompts/cues* and *restructuring the environment* as separate techniques (Michie et al. 2013).
No page builds a habit; a page can specify the cue, the small behaviour and the repetition plan.

### 9. A shared vocabulary exists for what an intervention contains

BCTTv1 gives 93 named techniques in 16 groups with reliable coding for the frequent ones (Michie et al. 2013);
reliability could not be assessed for 62 rare ones, and *instruction on how to perform the behaviour* itself was coded
unreliably (kappa .38, confused with *demonstration*). The explanation-like ones (*instruction on how to perform the behaviour*, *demonstration of the behaviour*, *information
about consequences*) are a small share of the list. This is useful as a checklist and as a tagging scheme for
generated training kits, but it does not rank techniques by effect.

## What is contested (recorded, not resolved)

1. **External focus of attention.** Chua et al. (2021; Wulf as author) conclude that EF is superior and robust to
   publication bias (learning g = 0.58). McKay et al. (2024), re-analysing the same data with robust Bayesian
   meta-analysis, find strong evidence of publication bias and negligible corrected effects (performance g = 0.01,
   retention 0.15), while explicitly saying uncertainty remains and moderators may exist. Neither side disputes that
   the instruction costs nothing. Working position for the wiki: use effect-focused wording as a default, cite no
   effect size for it.
2. **Implementation intentions: d = .65 (2006, k = 94) vs d = .36 (2024, k = 642) vs .15 (RoBMA).** The 2006 number
   is already in the wiki's [decision strand](strand-decision-and-tacit-knowledge.md) (section 8). The 2024 paper by
   two of the same authors supersedes it; the decision strand's number should be read with this correction.
3. **Writing the plan down.** Sheeran et al. 2024 found that recording one's plan was associated with *smaller*
   effects (d = .31 vs .44). Course material commonly ends with a written action plan (assumption about common
   practice). This is a moderator analysis, not an experiment; it does not show that writing harms, but it means
   "the learner typed a plan into a form" is not evidence that the plan will work. Rehearsal (saying or repeating
   the plan) was associated with larger effects.
4. **Which self-efficacy source is strongest.** Bandura (1977) names mastery the most dependable source and calls
   vicarious experience and persuasion weaker (a strict ranking with persuasion last is our reading). Ashford,
   Edmunds & French (2010) agree on persuasion (associated with lower self-efficacy) but found *graded mastery* also
   associated with lower self-efficacy, and feedback on own or others' performance with the highest. Kelleher &
   Pausch's guided-success condition produced slightly lower confidence. Possible reconciliation (assumption):
   mastery only builds efficacy when the learner can attribute the success to themselves, which heavy scaffolding
   and pre-planned grading may undermine.
5. **Video vs static for tool and procedural-motor skills.** ToolClips beat function-oriented help hugely but not
   operative static help (n.s.); van der Meij reports video beating a paper tutorial (their own studies, not read).
   The [procedural strand](strand-procedural-instructions.md) records the same tension at meta-analytic level
   (Höffler & Leutner d = 1.06 for procedural-motor vs Berney & Bétrancourt n.s. for procedural). The safe reading:
   human hand and body movement favours video or animation; screen procedures can be carried by operative text with
   annotated screenshots, with video as an option.
6. **Mandatory training.** Bezrukova et al. found mandatory diversity training had larger behavioural effects (.63 vs .42) but
   worse reactions (.37 vs .71) than voluntary training; the overall difference (.42 vs .37) was not significant. This cuts against the rule that learner choice always helps, and against
   using reaction scores as a quality signal (consistent with
   [perceived versus actual learning](../concepts/perceived-versus-actual-learning.md)).
7. **"21 days to a habit"** is a popular claim; a UCL research group's summary calls it a myth, and the measured range is
   18-254 days (Lally et al.).

## Where an explanation has to hand over to practice

| Kind of action knowledge | What a page, static visual or deck can do | What it cannot do; hand over to | Evidence |
|---|---|---|---|
| **Motor skill** (handling equipment, body technique, demonstration on a flipchart) | Show the form: key frames or short clip from the operator's viewpoint, segmented at subgoals; one cue per step phrased as the effect on the world | The outcome and the feel: practice with feedback on the result; coach observation | Ashford 2006; Fiorella 2017; Chua/McKay |
| **Tool or software skill** (Jira board, OKR tool, Miro) | Operative step list with annotated screenshots, one control per step, signals on the real interface; short clips per subtask; practice file with start and goal state | Fluency and recall without the aid: unguided attempt on a practice file, then the real task; the aid stays available as a job aid | van der Meij 2013; Kelleher & Pausch; Grossman & Fitzmaurice |
| **Habit** (weekly 1:1, writing the sprint goal first, asking before advising) | Name the cue, the minimal behaviour and why; let the learner write and rehearse an if-then plan; show a coping model's first weeks | The repetition itself, over weeks: reminders, self-monitoring, a peer or manager who asks, a changed calendar or template | Lally 2010; Sheeran 2024; Michie 2013 |
| **Self-efficacy** ("I can hold this conversation") | Coping model similar to the learner; normalise arousal; feedback on others' attempts; a first task small enough to succeed at | Mastery: real attempts with feedback, attributed to the learner's own effort | Bandura 1977; Ashford 2010 |
| **Attitude or value** (psychological safety, outcome orientation, transparency) | Explain the reasons and consequences honestly, alongside how to act and why the learner can; contrasting cases of the value in action | Lasting attitude change: repeated behaviour in an organisation that reinforces it; integration with other initiatives | Bezrukova 2016; Webb & Sheeran 2006; Sheeran 2014; Peters 2013 |

### The boundary between explanation and persuasion

The sources in this strand give a practical line, not a philosophical one (our synthesis, assumption where not
cited):

- An **explanation** of a behaviour states what to do, why it works and under which conditions, with sources, and
  leaves the decision to the learner. It is honest about uncertainty ("the effect is small"; "the evidence is from
  health behaviour").
- **Persuasion** adds techniques aimed at the decision itself: threat, social proof, identity appeals, commitment
  devices. BCTTv1 lists many of these (*credible source*, *framing/reframing*, *identity associated with changed
  behaviour*, *anticipated regret*). They are legitimate in training the learner has chosen, but should be visible
  as such. Threat without efficacy can backfire (Peters 2013); persuasion about capability is a weaker efficacy
  source than personal accomplishment (Bandura 1977) and was associated with lower self-efficacy in one meta-analysis (Ashford 2010).
- For the owner's context (DACH trainers, works councils), material that tries to change attitudes or values of
  employees is likely to be scrutinised (assumption). A generator should label persuasive elements and should never
  invent consequences, statistics or testimonials to make the case stronger (the wiki's general fact-binding rule).

## What it means for generating explanations of action knowledge from text

### What to extract from the input text

An extension of the step object proposed in the [procedural strand](strand-procedural-instructions.md) and the
step-as-data idea ([steps as data](../concepts/steps-as-data.md)) (assumption: not tested):

- `knowledge_kind`: motor | tool | habit | attitude (in addition to the procedure / decision / interpersonal kinds
  of the neighbouring strands).
- For motor and tool steps: `actor_viewpoint` (what the operator sees), `control` (the one thing touched),
  `effect_cue` (the visible effect to attend to, not the body movement), `subgoal` (segment boundary),
  `start_state` and `goal_state` for the practice task.
- For habits: `cue` (situation in the learner's work, ideally a task juncture or a specific event), `response`
  (smallest observable behaviour, or an inner-speech line for emotional moments), `frequency`, `reminder` (what in the
  environment prompts it).
- For attitudes and values: `claim` and its `source`, `consequence` (only if sourced), `how_to_act` (at least one
  concrete behaviour), `efficacy_support` (model, small first task), `persuasive_elements` (flagged list).
- `bct_tags`: the BCTTv1 labels each element implements, so the kit shows what is explanation and what is a
  hand-over (assumption; proposed, not tested).
- `handover`: what practice, feedback and environmental support must follow, and who provides it (trainer, manager,
  peer, tool).

### What to render

- **Motor:** key-frame panels from the operator's viewpoint ([key-frame panels](../patterns/key-frame-panels.md)), or
  a short clip per subgoal if video is available; each frame captioned with one effect cue. Avoid mirrored
  third-person views for complex steps (Fiorella 2017).
- **Tool:** an operative step list with one annotated screenshot per step (signal on the control, zoomed), grouped
  under subgoal headings; optionally 10-60 second clips per subgoal; end with a practice task with stated start and
  goal; then an unguided variant (Kelleher & Pausch; van der Meij). In interactive HTML, an in-context overlay is a
  job-aid mode, not the learning mode.
- **Habit:** a one-screen "cue -> behaviour -> reminder" card, a coping model's story over several weeks (with
  setbacks), and an if-then plan builder that asks the learner to **say or rehearse** the plan, not only type it
  (Sheeran 2024; the rehearsal design is our inference). A realistic time line ("weeks to months") replaces "21 days"
  (Lally 2010).
- **Attitude or value:** a "why - how - you can" triplet as the minimum unit: never a consequence slide without a
  concrete behaviour and an efficacy element next to it (Sheeran 2014; Peters 2013). Contrasting cases of the value
  in action ([contrasting cases](../patterns/contrasting-cases.md)) rather than declarations of the value.
- **Every action-knowledge kit ends in a hand-over block:** the first real task, when, with whom, how feedback comes,
  and what in the environment will cue it (assumption: derived from points 4, 6 and 8 above).

### Checks before shipping

- Does every demonstration have practice after it? (Ashford 2006; van der Meij guideline 8.)
- Is each motor or tool cue phrased as an effect, not a body movement? (cheap default; contested effect size.)
- Is every consequence or risk element paired with how-to and efficacy elements, and is every consequence sourced?
- Are persuasive elements labelled, and are no testimonials, numbers or outcomes invented?
- Does the kit claim habit or attitude change it cannot deliver (e.g. "after this module you will...")? Rephrase as
  "you will have a plan and a first step".
- Are reaction or confidence ratings the only success measure? They are not evidence of behaviour change
  (Bezrukova 2016; [perceived versus actual learning](../concepts/perceived-versus-actual-learning.md)).

## Exemplars with URLs

- **Stencils** in Alice (in-application overlay tutorial with a hole over the next control):
  https://www.cs.cmu.edu/~caitlin/kelleherCHI05.pdf ([note](../../raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md)).
- **ToolClips** (tooltips with 10-25 s narrated clips, Paint.NET and AutoCAD):
  https://research.autodesk.com/app/uploads/2023/03/toolclips-an-investigation-of.pdf_recbnW20cbxDanglq.pdf
  ([note](../../raw/motor-tool-and-behaviour/grossman-fitzmaurice-2010-toolclips.md)).
- **TechSmith Camtasia "Getting Started" videos** and the authors' Word formatting videos, as analysed by van der
  Meij & van der Meij (2013); the TechSmith URL given in the paper (http://www.techsmith.com/tutorial-camtasia-7.html)
  was not checked and probably refers to an outdated product version
  ([note](../../raw/motor-tool-and-behaviour/van-der-meij-2013-eight-guidelines-software-video.md)).
- **First-person circuit assembly video** (figures in Fiorella et al. 2017, https://dspace.library.uu.nl/handle/1874/356693).
- **BCT Taxonomy online and training**: https://www.bct-taxonomy.com/ (site loads; content not reviewed) - a
  searchable list of techniques with definitions, a model for a tagged "what this element does" layer.
- **NCSCT** (UK National Centre for Smoking Cessation and Training), named by Michie et al. as a national training
  programme built on BCTs: https://www.ncsct.co.uk/ (site loads; content not reviewed).
- **WOOP** (Wish, Outcome, Obstacle, Plan): https://woopmylife.org/ - describes itself as "a science-based mental
  strategy" to fulfil wishes and change habits; it is an exemplar of an explanation that ends in an
  obstacle-based if-then plan. Its research basis (mental contrasting with implementation intentions) was not read
  in this strand (unverified).

## How this strand relates to existing pages

- [Key-frame panels](../patterns/key-frame-panels.md) and [one step list, many renders](../patterns/one-step-list-many-renders.md):
  the motor and tool rules (operator viewpoint, one control per frame, effect cue in the caption) are refinements.
- [Worked example, then faded twin](../patterns/worked-example-then-faded-twin.md) and
  [guided path, then sandbox](../patterns/guided-path-then-sandbox.md): the Stencils result is the tool-skill case
  for fading in-context guidance.
- [Segmenting and pre-training](../concepts/segmenting-and-pre-training.md),
  [signaling and contiguity](../concepts/signaling-and-contiguity.md),
  [animation versus static graphics](../concepts/animation-versus-static-graphics.md): software-video guidelines
  apply these to screencasts.
- [Scenario-based learning](../concepts/scenario-based-learning.md) and
  [branching scenario](../patterns/branching-scenario.md): a branching scenario can deliver vicarious experience and
  a safe first "mastery" for interpersonal skills; Bandura's coping-model finding argues for showing a protagonist who
  recovers from a weak move.
- [Refutation text and conceptual change](../concepts/refutation-text-and-conceptual-change.md): attitudes are not
  misconceptions; the refutation pattern changes beliefs about facts, but the attitude evidence here suggests that
  stating the better view does little lasting work without behaviour and environment (inference).
- [Motivation, macro and micro](../concepts/motivation-macro-and-micro.md): "why care" in an explanation is the
  outcome-expectation half; self-efficacy is a second, separate motivational target.
- Neighbouring strands: behaviour modelling, error management and transfer
  ([skill learning science](strand-skill-learning-science.md)); checklists and job aids
  ([procedural instructions](strand-procedural-instructions.md)); if-then rules for judgement
  ([decisions](strand-decision-and-tacit-knowledge.md)); feedback interventions and observation forms
  ([interpersonal skills](strand-interpersonal-skills.md)).

## Open questions

1. Does effect-focused wording ("watch the other person's reaction" instead of "watch your tone") help in
   conversation skills at all? No source tests it; the motor evidence itself is contested.
2. Do implementation intentions work for **workplace communication** behaviours (e.g. "If an employee says 'that is
   not my job', then I ask what they see as their job")? The 2024 meta-analysis names this as a gap. A cheap test in
   the owner's trainings would be valuable.
3. Should the generated if-then plan be typed, spoken, rehearsed with a peer, or all three? The moderator result on
   recording vs rehearsal needs an experimental test.
4. What is the "first-person view" of an interpersonal demonstration - camera at the listener's eye line, or the
   leader's? Untested.
5. Does a branching scenario produce **mastery** experience in Bandura's sense, or only vicarious experience? If
   learners attribute success to the scenario's design, the efficacy gain may be small (assumption).
6. How should generated material handle the explanation/persuasion line for **works councils** and DACH
   co-determination? A labelling convention for persuasive elements is proposed above but not designed or tested.
7. Can BCT tagging of generated kits be done reliably by an LLM? Human coders reached kappa >= .60 on 23 of 26
   frequent techniques after training, but only .38 on *instruction on how to perform the behaviour*, the technique
   closest to an explanation; LLM coding was not checked.
8. What follow-up after a workshop is the minimum that turns a plan into a habit (reminder frequency, manager
   involvement)? Habit-formation evidence is from health behaviours; the transfer strand's finding that supervisor
   support matters (skill learning science strand) points in the same direction.

## Pages proposed from this strand (not yet created)

Concepts: self-efficacy and its four sources; the intention-behaviour gap and explanation vs persuasion;
implementation intentions (update of the 2006 figure); habit formation; behaviour change technique taxonomy;
attentional focus of instructions (with the contested status); demonstration and video modelling for motor and tool
skills; attitude change in professional training. Patterns: operator-view demonstration; in-context tool overlay
(job-aid mode, faded for learning); why-how-you-can triplet; if-then plan builder; coping model; hand-over block.
See the strand's structured output for details and the existing page each would extend.

## Verification (2026-12-03)

Sources were re-fetched on 2026-12-03 (publisher or repository PDFs via curl, PMC full text through Europe PMC, abstracts
via OpenAlex) and the load-bearing numbers, quotes and conclusions checked against them. Corrections were made in place
in this page and in the raw notes.

**Checked and confirmed**

1. Chua et al. 2021: performance g = 0.264 (73 studies, 1,824 participants), retention 0.583 (40 studies, 1,274),
   transfer 0.584, EMG 0.833, distance effect 0.224, no moderation by age, health or skill (abstract; the full text
   could not be re-fetched, see below).
2. McKay et al. 2024: bias-corrected g = 0.01 / 0.15 / 0.09 / 0.06 / -0.01, BF01 from 1.3 to 5.75, "moderate to
   strong evidence of publication bias", "uncertainty remains", and the quoted sentence (PDF).
3. Ashford, Bennett & Davids 2006: MD 0.77 vs MO 0.17; serial 1.62 / 0.61; continuous 1.01 / 0.51; discrete 0.56 /
   0.10 (abstract; full text still paywalled).
4. Fiorella et al. 2017: n = 105 and 121, F(1,96) = 6.38, F(1,116) = 10.64, partial eta squared .06 / .08 / .05, time
   p = .080 in Experiment 2, stated limitations (PDF).
5. Grossman & Fitzmaurice 2010: 10% vs 70% (F(1,9) = 25.1, p < .001), 3 of 30 tasks, clips of 10-25 s, 83.3% vs 56.7%
   (p = .10), 16 and 10 participants (PDF).
6. Sheeran, Listrom & Gollwitzer 2024: d = .36 (642 tests), trim-and-fill .35, RoBMA .15 (CI .08-.22, BF10 = 319.3),
   behaviour .27, affect regulation .66, if-then .43 vs schedule .29, rehearsal .45 vs .33, recording .31 vs .44,
   3-5 plans smaller, in-person > online, no decline with follow-up, cue ranges .31-.44 and .49-.64 (PDF).
7. Webb & Sheeran 2006 (d = 0.66 -> 0.36, 47 tests), Sheeran, Harris & Epton 2014 (.31, .23, .98, .45), Ashford,
   Edmunds & French 2010 (27 studies, 5,501 participants, d = 0.16, direction of technique associations), Lally et
   al. 2010 (18 to 254 days, 95% of asymptote, 12 weeks, 96/82/62/39 participants, one missed day) - all against the
   abstracts.
8. Bezrukova et al. 2016: g = .38, outcome means .61 / .57 / .48 / .30, decay pattern, integrated vs standalone
   (.47 vs .27; .86 vs .42), awareness-only .22 / .35, mandatory vs voluntary (.63 vs .42; reactions .37 vs .71),
   published vs unpublished (.36 vs .41), follow-up mean 7.23 months (manuscript PDF).
9. Also confirmed: Peters et al. 2013 (six studies, d = 0.31 and 0.71, quote, "over 80%" figure), Michie et al. 2013
   (93 BCTs, 16 groups, 23 of 26 kappa >= .60, 14 + 18 experts, 55 experts, seven of 16 clusters above 95%),
   Bandura 1977 (definition of efficacy expectation, four sources, coping models, abstract sentence), van der Meij &
   van der Meij 2013 (eight guidelines, 90% vs 63%, 2-second pauses, 15-60 s).

**Corrected**

- **Stencils (Kelleher & Pausch):** the "26% faster" result has p = .057 and the reduction in help requests p = .08;
  interface errors p = .069. Only skipped steps (p = .012) and world errors (p = .023) were significant. Participants
  were Cadette Girl Scouts aged 12-16, not "middle-school age". "Error-free" in the strand paragraph was wrong (mean
  errors fell, e.g. skipped steps 1.27 vs 3.82). Table, paragraph and section 3 and the raw note were corrected.
- **ToolClips:** the one-week result is about time (ToolClips 306 s in session 1 to 166 s in session 2; 166 s vs 242 s
  against the new operative static help, p < .05), not "faster on tasks learned with ToolClips"; Study 1 was a
  Help vs ToolClips comparison (8 pairs). Raw note corrected.
- **Bezrukova:** the strand called this "professional training". 198 of 260 samples (23,429 of 29,407 participants)
  are students in educational settings; managers and non-managers are 12 studies. The note also said longer training
  was "strongly" associated with larger effects; the paper reports b = .002 per hour (p = .002). The "decay" is a
  between-study regression, significant only at .10 for behavioural learning. Integrated programmes are rare, so the
  behaviour g = .86 rests on few studies. Page and note corrected.
- **Sheeran et al. 2024:** the table said "workplace untested"; the paper contains workplace samples (k = 23, d = .26)
  and 10 communication-behaviour tests (d = .49; parent-teacher and family examples). Workplace *leadership
  conversations* remain untested. Added lab vs field (.49 vs .27) and the non-monotonic follow-up pattern.
- **Peters et al. 2013:** added that the low-efficacy threat estimate is d = -0.32 (p = .074, not significant), the basis
  for the "backfire" language, and that the interaction rests on six studies after excluding one outlier.
- **Bandura 1977:** the strand said persuasion is the weakest source and that Bandura ranks it last. The paper calls
  vicarious experience and persuasion both weaker than performance accomplishments and gives no ordering between them.
  Reworded in sections 7 and "contested" 4 and in the explanation/persuasion boundary.
- **Michie et al. 2013:** added that reliability could not be assessed for 62 of 93 techniques and that *instruction on
  how to perform the behaviour* (the most explanation-like one) had kappa .38.
- **Chua et al. 2021 / McKay et al. 2024:** added McKay's account that Chua et al. themselves found funnel-plot
  asymmetry and ran a worst-case analysis, but reported primary estimates that assume no bias; and that "favoured the
  null" means BF01 of 1.3 to 5.75, i.e. weak to moderate evidence for no effect.
- **Lally et al. 2010:** the 18 to 254 day range and the 66-day average describe the subset with fitted curves (62 of
  82; 39 good fits) and 254 is extrapolated beyond the 84-day study; which participants the 66 days refers to is not
  stated in the summaries.
- **van der Meij & van der Meij 2013:** the "just over one minute" figure is for the authors' own Word videos; the
  TechSmith exemplar videos run 2-4 minutes (about 3 on average).

**Could not be verified (marked (unverified) where they stand)**

- Chua et al. 2021 full text (inclusion window, trim-and-fill and p-curve results, the quoted sentence): paywalled, no
  open copy found; only the abstract, the Semantic Scholar author list and McKay's description were re-checked.
- Ashford, Bennett & Davids 2006 beyond the abstract (number of studies, moderators, bias analyses).
- Ashford, Edmunds & French 2010 per-technique effect sizes and coding; Webb & Sheeran 2006 moderators; Sheeran, Harris
  & Epton 2014 k for the combined condition.
- Lally et al. 2010 full text: the 66-day average (confirmed only in two secondary summaries, UCL blog and BPS digest),
  mean vs median, and the subset it describes.
- The van der Meij & van der Meij 2013 video-vs-paper results (90% vs 63%, flow, self-efficacy) are cited by the paper
  as unpublished work "in review"; they remain unverified as evidence.
- Bandura 1977 claims about the paper's cited comparative studies were not re-read in detail.

