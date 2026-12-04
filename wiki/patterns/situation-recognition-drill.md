---
title: Situation-recognition drill
type: pattern
tags: [action-knowledge, judgement, situational-knowledge, classification, interleaving, case-library, interpersonal, all-formats]
sources: [raw/skill-learning-science/de-jong-ferguson-hessler-1996-types-and-qualities-of-knowledge.md, raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md, raw/skill-learning-science/schmidt-bjork-1992-new-conceptualizations-of-practice.md, raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md, raw/skill-learning-science/collins-brown-holum-1991-cognitive-apprenticeship.md, raw/decision-and-tacit-knowledge/kahneman-klein-2009-conditions-for-intuitive-expertise.md, raw/decision-and-tacit-knowledge/kolodner-guzdial-case-based-learning-aids.md, raw/non-stem-and-professional-explanation/ncase-adventures-with-anxiety.md, raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md]
updated: 2026-12-04
---
# Situation-recognition drill

Merges "Situation-recognition drill" (skill-learning strand) with "Situation-indexed case library" (decision
strand) as its reference counterpart.

## Intent
Before any advice on what to do, present short, interleaved cases and ask which kind of situation each one is, and
by which cue the learner can tell. The cases vary along the dimensions the job produces. The action for each type
comes only after the situation has been classified. A case library indexed by the same situation types ("when you
face ...") is the reference version for later look-up.

## When to use / when not
- Use when the right action depends on recognising the kind of situation: a defensive reaction vs a factual
  disagreement; an impediment vs a status report; a capability gap vs a motivation problem; an outcome vs an output
  key result.
- Use early in a skill lesson, before rules and models, and again later as mixed review.
- Not when there is only one situation type, or when the typology is the generator's invention; a made-up taxonomy
  taught as recognition training does harm (assumption). Flag types that the source does not state.
- Not as a replacement for practising the action; it trains the first step of the judgement only.

## How it works
1. **Two to five situation types**, each with the cues that distinguish it (what is said, what is not said, timing,
   history) and the typical action, taken from the source.
2. **Short cases** of three to six lines each with the cues embedded, not announced. Vary incidental features (team,
   setting, person, wording) so the cue, not the surface, decides; include near misses and one anomaly that fits no
   type cleanly.
3. **Interleave** the types in random order; never a block of one type.
4. The learner **classifies and names the cue** ("defensive reaction - she answered a question nobody asked").
5. **Feedback names the cue** that decides the case, and for the anomaly says why it is ambiguous.
6. **Only then the action**: per type, a rule or an [if-then card](if-then-decision-card.md), then a model.
7. **Later rounds**: new cases, fewer hints, feedback after several cases rather than after each.
8. **Case library (reference variant)**: each case told as setting, actors and goals, what was done, result,
   explanation and lesson, and indexed by the situation in which its lesson applies, so a learner at an impasse can
   find it.

## Exemplars
- Adventures with Anxiety: the player picks a typical anxious thought and the game names its category ("you used
  fear of being unloved") (https://ncase.me/anxiety/; [note](../../raw/non-stem-and-professional-explanation/ncase-adventures-with-anxiety.md));
  the nearest exemplar, though it labels the learner's own choice rather than a presented case.
- Julia Evans names "learn common bugs (recognise them next time)" as one goal of her debugging mysteries
  (https://jvns.ca/blog/2021/04/16/notes-on-debugging-puzzles/; [note](../../raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md)).
- ARCHIE-2, a case library of public-library designs indexed by building component and issue (described in
  Kolodner & Guzdial, https://www.cs.auckland.ac.nz/~ian/CBR/kolodner.pdf;
  [note](../../raw/decision-and-tacit-knowledge/kolodner-guzdial-case-based-learning-aids.md)).
- No dedicated situation-recognition drill for interpersonal skills was found (gap).

## Evidence
- **Situational knowledge** is a distinct type in de Jong & Ferguson-Hessler's task-based classification: knowledge
  of situations as they typically appear, which lets a solver sift relevant features (framework, no effect;
  [note](../../raw/skill-learning-science/de-jong-ferguson-hessler-1996-types-and-qualities-of-knowledge.md)).
  That it is the first skill in difficult conversations is an assumption of the
  [skill-learning strand](../syntheses/strand-skill-learning-science.md).
- **Expert judgement starts with recognition**: in the recognition-primed decision model the situation is recognised
  as typical, which brings expectancies, relevant cues, plausible goals and a typical action; Klein recommends a
  bigger experience base of typical cases and anomalies ([Klein 1995](../../raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md)).
- **Interleaving and variability**: random practice order and variable practice depressed acquisition and improved
  delayed retention and transfer in simple motor and verbal tasks (Schmidt & Bjork 1992); random rather than blocked
  sequencing of example types improved transfer (van Gog & Rummel 2010); cognitive apprenticeship sequences tasks by
  increasing diversity so that learners learn when a strategy applies (framework)
  ([Schmidt & Bjork](../../raw/skill-learning-science/schmidt-bjork-1992-new-conceptualizations-of-practice.md),
  [van Gog & Rummel](../../raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md),
  [Collins et al.](../../raw/skill-learning-science/collins-brown-holum-1991-cognitive-apprenticeship.md)).
  Whether these hold for interpersonal situation types is untested (open question 4 of the skill-learning strand).
- **Validity of the typology**: cue-based recognition can be learned only where the environment is regular and gives
  timely feedback ([Kahneman & Klein 2009](../../raw/decision-and-tacit-knowledge/kahneman-klein-2009-conditions-for-intuitive-expertise.md),
  abstract). Leadership conversations probably have partly regular cues and slow, ambiguous feedback (assumption of
  the [decision strand](../syntheses/strand-decision-and-tacit-knowledge.md)).
- **Case libraries**: design rationale and project experience, no controlled outcomes; learners consulted the library
  only at impasses it could answer ([Kolodner & Guzdial](../../raw/decision-and-tacit-knowledge/kolodner-guzdial-case-based-learning-aids.md)).

## Generating it from text
Extract the situation types the source distinguishes, the cues per type and the action per type. If the source gives
actions but no cues, ask the author ("how do you know which one it is?") or mark the cues as assumptions. Generate
cases as `{text, type, deciding_cue, distractor_features[], ambiguous: bool}`; verify that each non-ambiguous case is
decidable by its cue alone and not by surface features (swap the surface and check the type does not change). Order
randomly with no more than two of a type in a row.

## Fits
- Interactive HTML: case cards with type buttons and a cue field; feedback highlights the deciding phrase; a mixed
  review round later in the course.
- Static: a grid of short cases with types and cues overleaf.
- Slides: one case per slide, the group votes, then the cue is highlighted on the slide.

## Experiment notes (2026-12)
From [action kit 1](../../experiments/2026-12-action-kit-1/README.md) (one kit, model reviewers only; no reader data).
- **Built**: six short constructed cases in six workplaces, interleaved, can't / won't / hindered from the owner's
  scheme; the learner picks a cause, then sees the deciding cue highlighted in the case text and the resolution
  ([lektion.html, section 7](../../experiments/2026-12-action-kit-1/lektion.html#s7)). Review 2 lists it among
  the parts to keep.
- **The anomaly needs its own answer button.** With only the three type buttons, the ambiguous case ("das war nie so",
  decidable only after the expectation is set) could not be answered right; a neutral fourth button "noch nicht zu
  entscheiden" on every case fixed it without giving the case away ([review 1](../../experiments/2026-12-action-kit-1/review-1.md), fix 2).
- **Resolutions are the agent's, not the expert's.** The expert gave cues per type, not verdicts per case; v1 labelled
  the resolutions "Einschätzung der erfahrenen Führungskraft". Now "Auflösung", badged, and sent to the trainer (D17).
- **Types can share cues.** "Dropped at a point in time" (hindered) and "demands changed, it used to work" (can't) fit
  the model case and one drill case; the surface-swap check in *Generating it from text* does not catch overlap between
  types. The kit states the tie-break as a draft (D13) ([open questions](../syntheses/open-questions.md) 6.20).
- **Multi-select elicitation gave non-discriminating cue lists**: the owner accepted every offered cue for every type
  ([interview](../../experiments/2026-12-action-kit-1/interview.md), method note), so cue lists drafted by a generator
  and confirmed by multi-select should not be treated as validated.

## Related patterns
[Contrasting cases](contrasting-cases.md) (examples and non-examples) · [If-then decision card](if-then-decision-card.md) ·
[Commit, then compare with the expert](commit-then-compare-with-expert.md) · [Branching scenario](branching-scenario.md) ·
[Instances before the rule](instances-before-the-rule.md)
