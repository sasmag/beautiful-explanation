---
title: Error management training and learning from errors of action
type: concept
tags: [action-knowledge, errors, error-management, exploration, transfer, adaptive-transfer, negative-models, minimalism]
sources: [raw/skill-learning-science/keith-frese-2008-error-management-training.md, raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md, raw/interpersonal-skills/baldwin-1992-positive-and-negative-models.md, raw/procedural-instructions/van-der-meij-lazonder-1994-minimal-manuals.md, raw/interpersonal-skills/fukkink-trienekens-kramer-2011-video-feedback-meta-analysis.md, raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md, raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md]
updated: 2026-12-03
---
# Error management training and learning from errors of action

How errors made **while doing** something - choosing the wrong step, the wrong tool action, the wrong line in a
conversation - can be used for learning. Distinct from conceptual misconceptions, which the wiki treats in
[misconceptions first](misconceptions-first.md), [refutation text](refutation-text-and-conceptual-change.md) and the
[wrong model made to fail](../patterns/wrong-model-made-to-fail.md) pattern: those correct a wrong belief about how
something works; this page is about errors of action.

## Error management training (Keith & Frese 2008)

Meta-analysis, read in full ([note](../../raw/skill-learning-science/keith-frese-2008-error-management-training.md)).
Error management training (EMT) has two elements: (1) minimal guidance and active exploration on difficult tasks, so
errors are likely; (2) explicit instructions that frame errors as informative, for example "The more errors you make,
the more you learn!", repeated by a trainer who otherwise gives no help when an error happens. It is compared with
proceduralised training (step-by-step tutorials to the correct solution) and with exploration without error framing.

| Outcome | d | Base |
|---|---|---|
| Overall | 0.44 | k = 24, N = 2,183 |
| Performance **within** training | -0.15, n.s. | k = 4 |
| Post-training transfer | 0.56 | k = 20 |
| Analogical transfer (tasks like the training tasks) | 0.20 | k = 13, N = 1,647 |
| **Adaptive transfer** (structurally different tasks, procedure must be modified) | **0.80** (90% CI 0.56-1.05) | k = 11, N = 536 |
| vs proceduralised training | 0.58 | k = 16 |
| vs exploration without error instructions (the framing alone) | 0.19 | k = 13 |

Limits stated by the authors: 21 of 24 studies taught software skills, the other three computerised decision tasks;
almost all were lab studies with students (six samples of community employees); no study measured on-the-job
behaviour; generalisation to social or managerial skills is untested; only tasks with clear feedback gave a
significant effect (moderator p = .08). Their practical reading: do not optimise within-training performance; when
the goal is one fixed procedure, direct instruction may be as effective and cheaper; EMT fits when job demands are
too diverse to cover in training.

**Vicarious variant.** Firefighters who studied incident stories containing other people's errors later identified
more problems in new scenarios than those who studied success stories (Joung et al. 2006, mentioned by Keith & Frese,
not in the meta-analysis). This is the form a page or deck can deliver; it rests on **one study**.

## Related findings on errors of action

- **Errors as manual content.** Minimalism treats error recognition and recovery as content: with error information,
  users recognised errors 33% faster, diagnosed 28% better and corrected 73% more successfully; one error note per
  three actions worked, one per five was not significant (one study, relayed)
  ([minimalism](minimalism-in-instruction-design.md)).
- **Negative models.** Showing a wrong way beside the right way raised generalisation and lowered reproduction
  (Baldwin 1992, abstract) ([modelling examples](modelling-examples-and-demonstrations.md)).
- **Incorrect worked examples** helped only learners with higher prior knowledge, and erroneous examples helped only
  with elaborated feedback (Große & Renkl; Kopp et al.; via [van Gog & Rummel](../../raw/skill-learning-science/van-gog-rummel-2010-example-based-learning.md)).
- **Unlearning is harder.** Video feedback improved positive behaviours more than it reduced negative ones (0.41 vs
  0.28, a moderator explaining 1% of variance) ([Fukkink et al.](../../raw/interpersonal-skills/fukkink-trienekens-kramer-2011-video-feedback-meta-analysis.md)).
- **Teaching common decision failures** is one of the training implications Klein draws from fireground studies
  ([Klein 1995](../../raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md)).
- **Wrong paths cost time, not the game.** Julia Evans' debugging mysteries let wrong choices cost only time and
  include red herrings to teach ruling-out ([note](../../raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md);
  documented design, no outcome data).

## Contradictions recorded

1. **Error-free or error-full?** Bandura's social-cognitive view, the basis of behaviour modelling, favours guided,
   error-free practice and praise; EMT encourages errors and wins on transfer. Keith & Frese name this opposition
   themselves. Behaviour modelling transfers better with negative models. Earlier single studies went both ways
   (about d = 1 in favour in four studies; about -0.75 and -0.50 against, per Keith & Frese).
2. **Guidance for novices.** Worked and modelling examples beat problem solving for novices
   ([worked examples](worked-examples-and-fading.md)); minimal-guidance EMT beats step-by-step tutorials on transfer.
   The comparisons and outcome measures differ (software with clear system feedback; post-training transfer); no
   direct test. Linked to the example-first vs problem-first conflict ([problem before instruction](problem-before-instruction.md)).
3. **Working rule (assumption):** show errors to novices as annotated examples with what to do instead; let more
   advanced learners make them in practice with an error frame; judge both by a changed task later.

## What it means for generating

- Extract **typical errors** from the source text, each with why it tempts, what it leads to, how to notice it and
  how to fix it. If the text has none, mark generated errors as assumptions.
- In a lesson, include practice where errors are likely and say beforehand that they are expected and informative;
  after each error, ask what it shows.
- Where real errors are costly (safety, live conversations with employees), use the vicarious form: short realistic
  stories of other people's errors with annotated consequences.
- Do not use smooth in-session performance as the success measure; test adaptive transfer on a changed case
  ([measuring action knowledge](measuring-action-knowledge.md)).

Related: [practice schedules](retrieval-practice-and-desirable-difficulties.md#skill-practice-schedules-performance-versus-learning),
[expertise reversal](expertise-reversal-effect.md), [flaw-and-fix path](../patterns/flaw-and-fix-path.md),
[knowledge-types hub](knowledge-types-for-explanation.md).
