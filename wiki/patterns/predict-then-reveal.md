---
title: Predict, then reveal
type: pattern
tags: [strategy, interaction, prediction, retrieval, all-formats, action-knowledge, interpersonal]
sources: [raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/case-evolution-of-trust.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/explanation-structure/rozenblit-keil-2002-illusion-of-explanatory-depth.md, raw/other-traditions-and-critiques/wagenschein-aeschlimann-meschede-2021-socratic.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/explanation-structure/zemla-corral-2024-mechanistic-framing.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/experiment-research/kim-reinecke-hullman-2017-explaining-the-gap.md, raw/experiment-research/rogha-2024-elicitation-recall-news-visualization.md, raw/experiment-research/crouch-2004-and-hegarty-2003-predict-before-observing.md, raw/interpersonal-skills/stokoe-carm-conversation-analytic-role-play-method.md, raw/interpersonal-skills/pilnick-2018-conversation-analysis-role-play-simulation-review.md, raw/interpersonal-skills/heritage-2007-some-vs-any-unmet-concerns.md]
updated: 2026-12-03
---
# Predict, then reveal

Merges "Prediction before reveal (Place Your Bets)", "Predict, then reveal", "Three-way choice opener",
"Prediction gate against fluency", "Spoken-ideas collection step" and the prediction half of
"Predict, reveal, refute".

## Intent
Have the reader commit to a guess (a number, a choice, a drawn line, a sentence) before showing the
answer, then show guess and truth together with one sentence explaining the gap.

## When to use / when not
- Use when a claim has a definite, non-obvious answer and the reader plausibly holds a wrong or vague
  prior: quantities, trends, which-option-wins, what-happens-next.
- Use after a polished diagram as a "what if" check, because fluent text and diagrams produce an
  illusion of understanding.
- Not for open questions (use [branching scenario](branching-scenario.md) or discussion) and not where
  the reader has no basis for any guess (a blind guess is noise; assumption).
- Avoid making the reader feel foolish: feedback stays friendly whichever way the guess went.

## How it works
1. Pick the claim; phrase the question; offer options whose wrong answers are real misconceptions (a
   three-way choice where the popular answer is wrong works well).
2. Choose the input: number field, buttons, draw-the-line, or (low-tech) "write down your guess".
3. Hide the answer until commitment.
4. Reveal guess and truth in the same frame; one sentence on why the gap exists; if the wrong option was
   a misconception, continue with [wrong model made to fail](wrong-model-made-to-fail.md).
5. Optionally refer back later ("you bet on X...").

## Exemplars
- NYT Upshot "You Draw It": readers draw a trend line before the data appears (described via Case and
  Hohman et al.; story pages not opened; a browser teardown on 2026-12-03 was blocked by HTTP 403 and a bot
  wall, see [NYT Graphics](../entities/nyt-graphics.md)).
- [The Evolution of Trust](../entities/evolution-of-trust.md): bet on which strategy wins (https://ncase.me/trust/).
- [Parable of the Polygons](../entities/parable-of-the-polygons.md): "run this simulation a few times. what happens?"
  (https://ncase.me/polygons/). Measured in the browser on 2026-12-03, this is an observation prompt: the panel runs
  and the next paragraph reacts. The reader is never asked to commit first, so Polygons is not a full exemplar of this
  pattern ([raw](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md)).
- Sanderson's praised entries: which path does a ball take when the rope is released? (three-way choice;
  [motivation](../concepts/motivation-macro-and-micro.md)).
- Wagenschein classrooms collect pupils' own spoken expectations before the experiment
  ([genetic, Socratic, exemplary teaching](../concepts/genetic-socratic-exemplary-teaching.md)).

## Evidence
- Kim, Reinecke and Hullman (CHI 2017, read in full 2026-12-03): predicting data, then seeing the guess drawn
  against the truth, lowered recall error by 2-4 percentage points; no effect when the gap was shown as text or the
  data were familiar, and predicting alone failed on unfamiliar data. A larger Prolific test with news articles
  (Rogha et al. 2024) found more surprise but no recall gain. Predicting before a demonstration or from static
  machine diagrams improved conceptual understanding (Crouch et al. 2004; Hegarty et al. 2003). Details and
  conditions on [prediction before reveal](../concepts/prediction-before-reveal.md); a prompt also acts as a
  prequestion for test items close to it ([prompt-item overlap](../concepts/prompt-item-overlap.md)).
- Brod (2021): predicting is a retrieval-based strategy; surprise at unexpected outcomes boosts memory
  (same page; restricted to simple declarative material).
- Related pooled estimates: practice testing g = 0.50-0.70, self-explanation g = 0.55
  ([retrieval practice](../concepts/retrieval-practice-and-desirable-difficulties.md),
  [self-explanation](../concepts/self-explanation.md)); in [ICAP](../concepts/icap-framework.md) terms a
  prediction turns an active widget into a constructive one.
- Illusion of explanatory depth (Rozenblit and Keil 2002, full paper read 2026-12-03): university students
  rated their understanding of devices and natural phenomena lower after writing a step-by-step explanation
  and did not drop further after a diagnostic question; independent raters agreed with the lower ratings.
  No drop for procedures or narratives. Evidence that explaining deflates overconfidence, not that
  prediction prompts raise learning (that is Hohman, Brod, retrieval literature above). Zemla and Corral
  2024 add that mechanistic questions deflate the rating, functional ones do not
  ([illusion of explanatory depth](../concepts/illusion-of-explanatory-depth.md)).
- Both the explorable and the newsroom camps endorse this one interaction type
  ([strand: data storytelling](../syntheses/strand-data-storytelling.md)).
- **Contradicting practice.** None of the 16 admired pages measured in a browser on 2026-12-03 asks the reader to
  predict before a reveal ([exemplar teardowns](../syntheses/exemplar-teardowns.md)). This covers three Ciechanowski articles, two Red Blob Games pages, two Distill
  articles, two Pudding essays, Reuters, two samwho posts, Alammar, Seeing Theory, Polygons and Setosa. Their
  interaction is vary-and-watch, run-and-watch or select-and-see; surprise is named after the fact ("did you
  notice", "You might not have expected it", the Momentum hero's "What is going on?")
  ([Watch](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md), [load balancing](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md),
  [Setosa](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md), [momentum](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md)). The
  closest is the GPS clock-bias task (find the value where all circles meet), which is a goal, not a prediction
  ([GPS](../../raw/exemplar-teardowns/ciechanowski-gps.md)). The pattern therefore rests on the learning-science evidence above, not on what
  makes admired pages admired. Whether adding it to such pages raises comprehension is untested; it is a candidate
  for the first experiment ([open questions](../syntheses/open-questions.md) 1.6,
  [exemplar teardowns section 7](../syntheses/exemplar-teardowns.md#7-research-to-plan-learning-success)).

## Action knowledge variant: stop before the turn
Added 2026-12-03 from the interpersonal strand. For conversation and other interaction skills the prediction is
**"what would you say (or do) next?"**. Play or show a transcript of a **real** encounter, stop just before the
professional's key turn, the learner writes or says their own next line, then the real line is revealed together with
what the other person did next, and the group discusses which word choice helped or hindered the outcome. This is
the workshop sequence of Stokoe's Conversation Analytic Role-play Method (CARM)
([note](../../raw/interpersonal-skills/stokoe-carm-conversation-analytic-role-play-method.md)).
- Reveal word-level findings where they exist, e.g. "willing" vs "interested" in mediation calls (second-hand
  report, not checked against primary studies), or "Is there something else ...?" vs "anything else" for unmet
  concerns (SOME wording eliminated 78% of unmet concerns relative to control in one randomised study of 20 physicians;
  [Heritage et al. 2007](../../raw/interpersonal-skills/heritage-2007-some-vs-any-unmet-concerns.md)).
- Evidence for the method itself is **asserted, not measured**: no outcome data show that CARM changes later
  behaviour; its cost is no real-time pressure and no feedback on one's own attempt
  ([Pilnick et al. 2018](../../raw/interpersonal-skills/pilnick-2018-conversation-analysis-role-play-simulation-review.md)).
  Pair it with rehearsal ([rules, model, rehearse](rules-model-rehearse.md)) and score written next lines with the
  [behaviour checklist](behaviour-checklist.md).
- A generator must not invent "real" transcripts: use recorded material from the source, or label a constructed
  dialogue as constructed ([modelled performance](modelled-performance-with-visible-thinking.md)).

## Generating it from text
Scan the input for quantitative, comparative or counter-intuitive claims. For each candidate: write the
question, the input type, two or three distractors drawn from documented misconceptions (else mark
"(assumption)"), the true answer with its source, and one gap sentence. Limit to a few per piece, placed at
load-bearing points; the true answer must be computed or quoted, never estimated by the model.

## Fits
Interactive HTML: input then reveal, native. Static page: question, then the answer after a visual break
or behind a fold. Slides: question slide, pause, reveal slide.

## Experiment notes (2026-12)

This project's own observations from four generated pages, two model reviews each and simulated readers; no human reader yet ([experiment README](../../experiments/2026-12-first-four/README.md)). Two of the four pages carried a prediction prompt by owner decision (opportunity cost, Kanban; heat pump and
legislation had none, in the admired pages' style). Observations:

- **Both prompts were given away by the page around them.** Kanban's title and standfirst ("Start less, finish
  sooner") answered the question before it was asked ([Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md), review 1). On opportunity cost the connective
  under the buttons named "$10" (a fail in review 1), and the title and standfirst, which the first review had praised
  as the page's finding (A1), stated the rule the prediction asks for (review 2) ([opportunity cost](../../experiments/2026-12-first-four/opportunity-cost/critique.md)). Neutral titles and a check of all text above the buttons
  fixed both. A title that states the finding (A1) and a prompt that asks for it (E5) pull against each other. The quality rubric now has a criterion for this (E5, [quality rubric](../processes/quality-rubric.md)).
- **The reveal must land in view.** After a pick, Kanban scrolled its figure to the top and pushed the "You picked ...
  why" line below the fold; the fix scrolls the least distance that shows both the bracket and the reason
  ([Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md), 5.3). The pick is drawn on the figure, as RB2 advised, since a text-only gap showed no benefit in the
  one study read in full ([strand RB2](../syntheses/strand-measuring-explanations.md#research-block-rb2-2026-12-03-prompts-and-interaction)).
- **Readers who will not commit** got a quiet "Skip and show the answers" button that logs a skip and locks the
  choices ([opportunity cost](../../experiments/2026-12-first-four/opportunity-cost/critique.md), section 5).
- **A goal's finding hidden until reached.** Kanban's slider asked for "the smallest limit that still finishes 4",
  but the label "the knee: limit 6" was always visible; it is now shown when the reader reaches 6, with everything
  shown in the no-JS state ([Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md), fix 6).
- **No effect can be read from this experiment.** Prompt and text are confounded, and a prompt effect of the size RB2
  suggests needs hundreds of readers per arm; simulated readers were at ceiling on both prompted pages
  ([testing explanations with simulated readers](../processes/testing-explanations-with-simulated-readers.md)).

## Related patterns
[Wrong model made to fail](wrong-model-made-to-fail.md) · [Concrete hook](concrete-hook.md) ·
[Self-explanation and recall prompts](self-explanation-and-recall-prompts.md) ·
[Input-output figure](input-output-figure.md) · [Commit, then compare with the expert](commit-then-compare-with-expert.md) ·
[Good and weak model pair](good-and-weak-model-pair.md)
