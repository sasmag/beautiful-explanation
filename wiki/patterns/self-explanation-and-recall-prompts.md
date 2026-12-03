---
title: Self-explanation and recall prompts
type: pattern
tags: [structure, retrieval, self-explanation, mnemonic-medium, evaluation, all-formats, action-knowledge]
sources: [raw/learning-science/bisra-2018-self-explanation-and-chi-1994.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/learning-science/dunlosky-2013-effective-learning-techniques.md, raw/learning-science/chi-wylie-2014-icap-framework.md, raw/explorable-explanations/matuschak-nielsen-transformative-tools-for-thought.md, raw/explorable-explanations/matuschak-orbit-readme.md, raw/explorable-explanations/matuschak-why-books-dont-work.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/how-to-exemplars/giacomino-2020-peyton-four-step-meta-analysis.md, raw/measuring-performance/fox-ericsson-best-2011-think-aloud-reactivity.md, raw/skill-learning-science/collins-brown-holum-1991-cognitive-apprenticeship.md]
updated: 2026-12-03
---
# Self-explanation and recall prompts

Merges "Why-does-this-follow prompt", "Recall close instead of summary" and "Embedded review prompts
(mnemonic medium)".

## Intent
Make the reader produce the key ideas: one structured "why does this follow?" prompt per section at a
load-bearing step, always followed by the intended explanation; and close each section and the whole piece
with questions that require recalling the key idea with the figure hidden, instead of a takeaways box to
reread; optionally re-present them on a spaced schedule.

## When to use / when not
- Use when the goal is understanding that lasts (lessons, course material, long articles).
- Keep it light in a short public explainer read once for orientation (assumption).
- Inside worked examples, prompts can reduce the benefit (Barbieri et al.); prefer them at derivable steps of
  the explanation rather than at every worked step.

## How it works
1. Per section, pick the step that is derivable and load-bearing.
2. Ask a structured prompt (multiple choice of reasons, or fill-in-the-reason) rather than an open
   "explain this"; then show the intended reasoning.
3. At section end: 2-4 short recall questions written by the author, answers hidden; mix questions across
   sections at the end of the piece.
4. Provide material for a later revisit (spaced prompts, an export, a review link).

## Exemplars
- Quantum Country, the mnemonic-medium text with author-written spaced prompts (https://quantum.country).
- Orbit platform (https://github.com/andymatuschak/orbit).

## Evidence
- Self-explanation: g = 0.55 (Bisra et al. 2018); structured prompts larger than open ones per a
  clearinghouse summary (unverified) ([self-explanation](../concepts/self-explanation.md)).
- Practice testing: g = 0.50-0.70; high utility in Dunlosky et al.
  ([retrieval practice and desirable difficulties](../concepts/retrieval-practice-and-desirable-difficulties.md)).
- ICAP ranks constructive activities above active ones ([ICAP](../concepts/icap-framework.md)).
- Mnemonic medium: argued by Matuschak and Nielsen; its effect is unproven in what was read
  ([mnemonic medium](../concepts/mnemonic-medium.md), [critiques of the explainer canon](../concepts/critiques-of-the-explainer-canon.md)).
- Learning-science notes are search-snippet level ([strand: learning science](../syntheses/strand-learning-science.md)).
- Absent from admired practice: none of the 16 pages measured in a browser on 2026-12-03 has recall questions,
  quizzes or self-explanation prompts ([exemplar teardowns](../syntheses/exemplar-teardowns.md)). Ciechanowski uses "Recall" only as a backward reference (3 times in
  Watch, [raw](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md)). Pudding turns the reader's questions into headings ("What about
  back pockets?") and answers them, which is the author asking on the reader's behalf, not the reader explaining
  ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)). The admired canon is not evidence for or against this pattern; the
  evidence above comes from lessons, not from voluntary reading.

## Action knowledge: narrate the next step
Added 2026-12-03. For procedures and skills the prompt is not "why does this follow?" but **"say what you will do
next and why, before you do it"** - articulation in cognitive apprenticeship terms
([Collins et al.](../../raw/skill-learning-science/collins-brown-holum-1991-cognitive-apprenticeship.md), framework).
It is beat 3 of Peyton's four steps, where the learner talks the instructor through the procedure
([Giacomino et al. 2020](../../raw/how-to-exemplars/giacomino-2020-peyton-four-step-meta-analysis.md); see
[rules, model, rehearse](rules-model-rehearse.md) for the effect sizes and their limits). Recall for procedures asks
for the order and the conditions ("what comes after X; when would you skip Y"), not for definitions. Asking people to
explain while they perform changes their performance, whereas plain thinking aloud does not
([Fox et al. 2011](../../raw/measuring-performance/fox-ericsson-best-2011-think-aloud-reactivity.md)): use the
explain prompt in practice, not in a test.

## Generating it from text
From the plan's key claims, generate per section one reason-prompt with options built from plausible wrong
reasons, and 2-4 recall questions whose answers are in the text. Check each question is answerable from the
piece and not from the figure caption alone. These questions double as the evaluation set
([test with questions, not ratings](test-with-questions-not-ratings.md)).

## Fits
Interactive: inline prompts with reveal; optional spaced review. Static: "check yourself" boxes with answers
upside down or at the end. Slides: recall slide per section; practice slide at the end.

## Experiment notes (2026-12)

This project's own observations from four generated pages, two model reviews each and simulated readers; no human reader yet ([experiment README](../../experiments/2026-12-first-four/README.md)). The Kanban page put the step a later item needed ("the work is held up one step earlier") inside a
self-explanation prompt's collapsed answer; the simulated hurried reader passed over the box and lost the item
([Kanban machine round](../../experiments/2026-12-first-four/kanban-wip-limits/results/machine-round.md), section 4). The polish pass added the rule to
the prose and the figure title as well ([Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md), section 4). A prompt can ask for a step, but the page should
also state it outside the prompt for readers who skip it (assumption, one page).

## Related patterns
[Predict, then reveal](predict-then-reveal.md) · [Worked example, then faded twin](worked-example-then-faded-twin.md) ·
[Backward-designed lesson](backward-designed-lesson.md) · [Test with questions, not ratings](test-with-questions-not-ratings.md) ·
[Rules, model, rehearse](rules-model-rehearse.md) · [Do-see-fix step](do-see-fix-step.md)
