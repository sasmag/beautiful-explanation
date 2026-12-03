---
title: Four-component instructional design (4C/ID) - routine vs non-routine, supportive vs procedural information
type: concept
tags: [action-knowledge, instructional-design, 4cid, whole-task, fading, job-aids, course-material, van-merrienboer]
sources: [raw/skill-learning-science/neck-leuders-reinhold-2025-4cid-professional-development.md, raw/skill-learning-science/costa-miranda-melo-2022-4cid-meta-analysis.md, raw/slides-course-material/van-merrienboer-4cid.md, raw/skill-learning-science/collins-brown-holum-1991-cognitive-apprenticeship.md, raw/skill-learning-science/schmidt-bjork-1992-new-conceptualizations-of-practice.md]
updated: 2026-12-03
---
# Four-component instructional design (4C/ID)

An instructional design model for **complex skills** by Jeroen van Merriënboer and colleagues
([entity](../entities/jeroen-van-merrienboer.md)). For this wiki its most useful contribution is an **extraction
rule**: split each skill into routine and non-routine aspects and give them different information, at different
times, in different formats. Source depth: the 2002 model paper and the *Ten Steps* book were **not read**; the
component definitions come from two later reviews that summarise them (Neck, Leuders & Reinhold 2025 summarising
van Merriënboer 2020; Costa, Miranda & Melo 2022) and from a 2004 conference paper by the group. The wiki's older
page [instructional design models](instructional-design-models-for-course-sequencing.md) records the model as
secondhand; this page is the fuller statement, still secondhand.

## The four components

| Component | For | Content | Timing | Format implication (assumption) |
|---|---|---|---|---|
| **Learning tasks** | the whole skill | real-world whole tasks integrating knowledge, skills and attitudes; varied as real tasks vary; ordered in task classes from simple to complex; support fades inside each class (worked-out solution, then completion task, then whole task) | the backbone | a ladder of cases or scenarios, not a sequence of topics |
| **Supportive information** | **non-routine** aspects (problem solving, weighing up, deciding) | mental models ("what is this, how is it organised, how does it work") and cognitive strategies (phases, heuristics); includes cognitive feedback | before the tasks of a class, then kept available | the explanation page or deck; a reference to return to |
| **Procedural information** | **routine** aspects (always done the same way) | how-to, step-by-step, small segments; aims at fast, error-free cognitive rules | just in time, during the task; reduced on later tasks | a job aid or step card opened at the step where it is needed |
| **Part-task practice** | routine aspects that need very high automation | separate repetition | optional, after the routine is made explicit in the whole task | drill |

Sources: [Neck et al. 2025](../../raw/skill-learning-science/neck-leuders-reinhold-2025-4cid-professional-development.md),
[Costa et al. 2022](../../raw/skill-learning-science/costa-miranda-melo-2022-4cid-meta-analysis.md). Costa et al.
list the load-management logic: simple-to-complex task classes, fading within a class, varied tasks (high
contextual interference), supportive information before and available, procedural information when needed to avoid
temporal split attention. The ten design steps (van Merriënboer & Kirschner 2012, as tabled by Neck et al.) include
analysing cognitive strategies, mental models, cognitive rules (if-then) and prerequisite knowledge.

The 2004 conference paper adds that tasks within a class should vary strongly in surface features, context and
familiarity ("variability is a key factor" for transfer), and reports small adaptive-selection studies (8 to 11
participants per group) ([note](../../raw/slides-course-material/van-merrienboer-4cid.md)).

## Evidence

| Study | Result | Design |
|---|---|---|
| Costa et al. 2022 | d = 0.79 [0.50, 1.08], 12 studies, I² = 78.6%; individual d from 0.02 to 1.48; higher education larger than school (grade explains 76% of heterogeneity) | 9 quasi-experimental and 3 non-experimental studies, none randomised |
| Neck et al. 2025 | pre-post g = 0.76 [0.15, 1.38], 32 effect sizes in 12 studies; four components reported g = 1.33, not reported 0.39 (n.s.); crafts 2.12, education 0.41 (n.s.), **medicine -0.03** | no control groups; 30 of 55 papers described the four components, 6 of 56 described the ten steps |

So the **whole model's** evidence is weak: small, heterogeneous, uncontrolled or non-randomised sets, often without
a description of what was implemented. The design logic is better supported through its components, each with its
own literature: worked examples and fading ([worked examples](worked-examples-and-fading.md)), variability and
contextual interference ([practice schedules](retrieval-practice-and-desirable-difficulties.md#skill-practice-schedules-performance-versus-learning)),
whole-task and global-before-local sequencing ([cognitive apprenticeship](cognitive-apprenticeship.md)).

Internal inconsistency recorded: Neck et al. say 37 papers collected data and 19 did not, out of 55 reviewed (sums
to 56).

## What it means for generating explanations of action knowledge

1. **Classify every step** of a skill text as routine or non-routine ([knowledge-types hub](knowledge-types-for-explanation.md)).
2. **Non-routine** content becomes the explanation: how the domain works and how experts approach it, studied before
   practice and kept available.
3. **Routine** content becomes a job aid (step list with preconditions and expected results), opened at the moment
   of use and faded across tasks ([perform now vs learn for later](perform-now-versus-learn-for-later.md),
   [swimlane and step list](../patterns/swimlane-and-step-list.md)).
4. **Sequence course material as task classes**, simple to complex versions of the whole task, each class moving from
   a modelled case to a completion case to an unsupported case, with varied cases inside a class (assumption that
   this transfers to generated decks; the 4C/ID studies are courses, not decks).
5. Generated material on communication fits the model's scope: Neck et al. list communication with patients among
   the real-life tasks in the reviewed studies.

## Contested

- Does the whole model add anything beyond its components? Not answerable from the evidence read.
- 4C/ID treats non-routine aspects as never fully automated; Anderson's ACT theory ends in automation
  ([declarative-to-procedural shift](declarative-to-procedural-shift.md)).

Related: [instructional design models](instructional-design-models-for-course-sequencing.md),
[expertise reversal](expertise-reversal-effect.md), [backward-designed lesson](../patterns/backward-designed-lesson.md),
[worked example then faded twin](../patterns/worked-example-then-faded-twin.md).
