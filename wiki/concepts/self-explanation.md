---
title: Self-explanation (make the reader explain a step)
type: concept
tags: [learning-science, self-explanation, generative-learning, prompts, chi, constructive]
sources: [raw/learning-science/fiorella-2023-making-sense-of-generative-learning.md, raw/learning-science/mayer-2023-research-based-principles-handout.md, raw/learning-science/bisra-2018-self-explanation-and-chi-1994.md, raw/learning-science/dunlosky-2013-effective-learning-techniques.md, raw/learning-science/barbieri-2023-worked-examples.md, raw/learning-science/chi-wylie-2014-icap-framework.md]
updated: 2026-12-03
---
# Self-explanation

**Finding.** Learners who are prompted to explain to themselves what a sentence, step or figure
means - why it is true, how it connects to what came before - understand more than learners who
read the same material, even twice.

## Evidence

- **Founding study** ([Michelene Chi](../entities/michelene-chi.md) et al. 1994): 14
  eighth-graders asked to self-explain after each line of a text on the circulatory system
  gained more than 10 who read it twice; every high explainer ended with the correct mental
  model, many others did not. Small sample.
- **Meta-analysis** (Bisra et al. 2018): 69 effect sizes from 64 reports, g = 0.55; the authors
  rank it with mastery learning and peer tutoring.
- **Second estimate** (Fiorella & Mayer 2015, as printed in Mayer 2023, read): self-explaining
  d = 0.61 over 54 tests, next to teaching 0.77 (19), imagining 0.65 (22), mapping 0.62 (39),
  self-testing 0.57 (76), enacting 0.51 (49), summarizing 0.50 (30), drawing 0.40 (28). These are
  Mayer-group medians (Cohen's d), larger than Bisra's pooled g.
- **Utility rating** (Dunlosky et al. 2013): moderate - promising but, at the time, not shown
  across enough conditions.
- In the [ICAP framework](icap-framework.md) it is the prototype of a *constructive* activity.

Strength: good. One of the few "make the reader do something" interventions with a medium pooled
effect.

## Boundary conditions and open disagreement

- Fiorella (2023, read in part) states that prompts targeting specific relationships or principles
  work better than open or generic prompts (Berthold et al. 2009), that partially completed
  explanations or representations help, and that learners often fail to self-explain from feedback
  without prompting.
- **Prompt format** (per a clearinghouse summary of Bisra et al.; table not verified):
  interrogative prompts g = 0.56, imperative "explain..." prompts 0.40, pre-structured prompts
  0.70. Structure helps.
- **Larger when the material does not already explain itself** (g = 0.67 when no additional
  instructional explanation was provided, same caveat). An explanation that says everything
  leaves nothing to self-explain.
- **Inside worked examples the sign can flip**: Barbieri et al. 2023 found added
  self-explanation prompts reduced the worked-example benefit in mathematics
  ([worked examples and fading](worked-examples-and-fading.md)). Candidate reasons: prompts take
  time away from examples; novices produce wrong explanations without feedback (assumptions).
- Why it works is debated: generating inferences the text omits, versus noticing and repairing
  conflicts between the text and one's own model. Chi's 1994 mental-model result favours the
  second (interpretation; unverified against the paper).

## Design implication for an explanation generator

Leave **one deliberate gap per section** and ask the reader to fill it:

- *Where*: at a step whose justification is not obvious but is derivable from what has been
  shown - not at the very first step, and not where the reader lacks the pieces.
- *How* (in descending order of evidence-fit): a multiple-choice "why does this follow?" whose
  distractors are real misconceptions; fill-in-the-reason on one step of a worked example; "what
  would change if...?" answered by operating the figure
  ([prediction before reveal](prediction-before-reveal.md)); an open text box.
- *Feedback*: always show the intended explanation afterwards. Unchecked wrong
  self-explanations are the main risk.
- *Formats*: interactive HTML - an inline question with reveal; slides - a "pause: explain to
  your neighbour why..." slide; static - a marginal question with the answer at the foot.
- *Dose*: each prompt costs time and momentum. Prefer few, well-placed prompts on the load-
  bearing steps (assumption).

The generation task: from the input text, find the inferential steps the author skipped or
compressed ("clearly", "it follows that", "therefore") - these are the natural prompt sites.
