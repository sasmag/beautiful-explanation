---
title: Test with questions, not ratings
type: pattern
tags: [system, evaluation, fluency, learner-testing, process, action-knowledge, performance-assessment]
sources: [raw/other-traditions-and-critiques/carpenter-2013-fluency-illusion.md, raw/visual-math-craft/muller-2008-misconceptions-in-multimedia.md, raw/learning-science/bjork-2011-desirable-difficulties-and-testing-effect.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/learn-your-way-google.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/production-processes/nngroup-thinking-aloud.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/other-traditions-and-critiques/bastani-2025-guardrails.md, raw/non-stem-and-professional-explanation/passera-2017-flowcharts-swimlanes-timelines.md, raw/measuring-explanations/deslauriers-2019-actual-vs-feeling-of-learning.md, raw/measuring-explanations/sitzmann-2010-self-assessment-meta-analysis.md, raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md, raw/measuring-performance/singh-gupta-shah-2026-millers-pyramid-re-examined.md, raw/measuring-performance/shavelson-gao-baxter-1993-sampling-variability-performance-assessments.md, raw/measuring-performance/mcdaniel-2007-sjt-response-instructions-meta-analysis.md, raw/measuring-performance/davis-2006-physician-self-assessment-accuracy.md, raw/measuring-performance/beckman-2022-mi-self-assessment-vs-miti.md, raw/measuring-performance/lund-kordahl-2019-cpr-self-report-vs-manikin.md, raw/measuring-performance/sitzmann-yeo-2013-self-efficacy-within-person-meta-analysis.md, raw/measuring-performance/alliger-1997-relations-among-training-criteria.md, raw/measuring-performance/fox-ericsson-best-2011-think-aloud-reactivity.md, raw/measuring-performance/roth-bobko-mcfarland-2005-work-sample-validity.md, raw/skill-learning-science/taylor-russ-eft-taylor-2009-transfer-of-management-training.md]
updated: 2026-12-03
---
# Test with questions, not ratings

Merges "Quiz-after-viewing as explanation metric", "No-help delayed post-test", "Learner-feedback categories"
and Case's playtesting rules.

## Intent
Judge an explanation by whether readers can answer discriminating questions afterwards, ideally after a delay
and without help, not by whether it felt clear; collect reader feedback as specific confusions at specific
places.

## When to use / when not
- Use whenever a pattern or a generator is evaluated, and for any explanation that will be reused.
- Preference ratings are still useful for reach and trust, but are not summed with comprehension.

## How it works
1. Write questions that separate the target model from the common wrong one (from the plan's misconceptions
   and check questions).
2. Test after reading, without the page, and where possible after a delay.
3. Reader feedback with fixed categories: learned / confused / question / love / suggestion, tied to a location;
   look for the same confusion at the same spot across readers.
4. Test from the outline stage; have testers interrupt at the first unclear moment, then summarise and apply
   (Case).
5. Automated proxy: a model quizzed after "reading" (TeachQuiz-style); treat as a proxy only.

## Exemplars
- [Julia Evans](../entities/julia-evans.md)'s beta readers and zine feedback site (https://jvns.ca/blog/2020/11/07/a-new-way-i-m-getting-feedback-on-my-zines--beta-readers-/).
- Learn Your Way's retention check 3-5 days later ([Learn Your Way](../entities/learn-your-way.md)).
- Code2Video's TeachQuiz ([Code2Video](../entities/code2video.md)).

## Evidence
- Carpenter et al. 2013: a fluent lecture raised predicted scores but not actual scores (digest only)
  ([critiques of the explainer canon](../concepts/critiques-of-the-explainer-canon.md)).
- Muller: clear exposition raised confidence, not scores ([misconceptions first](../concepts/misconceptions-first.md)).
- Retrieval strength vs storage strength ([retrieval practice and desirable difficulties](../concepts/retrieval-practice-and-desirable-difficulties.md)).
- Passera: visual guides felt slower though they were faster ([process and procedure diagrams](../concepts/process-and-procedure-diagrams.md)).
- Bastani et al. 2025 (write-up): unguarded AI help improved practice scores and lowered later exam scores
  ([distributional convergence](../concepts/distributional-convergence-and-the-ai-look.md)).
- Evaluation methods ladder ([evaluating generated explanations](../concepts/evaluating-generated-explanations.md));
  reader-testing practice ([learner feedback loops](../concepts/learner-feedback-loops.md)).
- Deslauriers et al. 2019: in a randomized classroom crossover, active learning scored higher on the test of
  learning (+0.46 SD) and lower on the feeling of learning (-0.56 SD)
  ([perceived versus actual learning](../concepts/perceived-versus-actual-learning.md)).
- Sitzmann et al. 2010 (meta-analysis): self-assessed knowledge correlates .34 with learning, .51 with
  satisfaction ([note](../../raw/measuring-explanations/sitzmann-2010-self-assessment-meta-analysis.md)).
- A pretest on the same items is itself an intervention: specific prequestions improve later performance on those
  items (g = 0.54), so use a no-text group as baseline
  ([learning gain and study design](../concepts/learning-gain-and-study-design.md)).
- Simulated-learner critics finding the same confusions as real readers is untested (assumption). LLM readers know
  too much to stand in for novices ([simulated readers and LLM judges](../concepts/simulated-readers-and-llm-judges.md)).
- How to write the questions, how many readers, and which rating scales to use alongside them:
  [comprehension test design](../concepts/comprehension-test-design.md),
  [cheap reader studies](../concepts/cheap-reader-studies.md),
  [measuring liking and aesthetics](../concepts/measuring-liking-and-aesthetics.md); the full protocol is in the
  [measuring-explanations strand](../syntheses/strand-measuring-explanations.md).

## Action knowledge: test what was taught at the level it was taught
Added 2026-12-03 from the measuring-performance strand. For skills, comprehension questions test only knowing *that*.
Treat Miller's levels (knows, knows how, shows how, does) as **kinds of evidence**, not a ladder, and choose items by
what the material claims to teach (Singh et al. argue the levels are integrated and that a method is a sampling
strategy; [note](../../raw/measuring-performance/singh-gupta-shah-2026-millers-pyramid-re-examined.md)):
- **Knows / knows how**: discriminating questions as above; for procedures, order and condition items ("which step
  comes before X; when would you skip Y").
- **Judgement**: situational judgement items with "What should you do?" and an expert key - see the check variant of
  [commit, then compare with the expert](commit-then-compare-with-expert.md). They predicted job performance at
  rho = .26 ([McDaniel et al. 2007](../../raw/measuring-performance/mcdaniel-2007-sjt-response-instructions-meta-analysis.md)).
- **Shows how**: several short constructed-response "show me" prompts ("write your next line", "do the first three
  steps"), scored with the [observable behaviour checklist](behaviour-checklist.md). **Sample tasks, not raters**: with
  one task, generalisability was .12-.32 and 8-35 tasks were needed for .80
  ([Shavelson et al. 1993](../../raw/measuring-performance/shavelson-gao-baxter-1993-sampling-variability-performance-assessments.md));
  work samples predicted job performance at r = .26 observed
  ([Roth et al. 2005](../../raw/measuring-performance/roth-bobko-mcfarland-2005-work-sample-validity.md)).
- **Does**: a later behavioural check at work (the occasion named in the [hand-over close](hand-over-close.md)), by an
  observer, peer or subordinate rather than the learner: self- and superior ratings inflated transfer of management
  training ([Taylor et al. 2009](../../raw/skill-learning-science/taylor-russ-eft-taylor-2009-transfer-of-management-training.md)).

**Self-assessment is no substitute.** 13 of 20 comparisons in practising physicians showed little, no or inverse
relation to external assessment, worst among the least skilled and most confident
([Davis et al. 2006](../../raw/measuring-performance/davis-2006-physician-self-assessment-accuracy.md)); self-rated and
coded motivational-interviewing skills correlated weakly
([Beckman et al. 2022](../../raw/measuring-performance/beckman-2022-mi-self-assessment-vs-miti.md)); self-efficacy is
mainly a product of past performance (within person rho = .06 once the trend is controlled;
[Sitzmann & Yeo 2013](../../raw/measuring-performance/sitzmann-yeo-2013-self-efficacy-within-person-meta-analysis.md)).
**Contradiction**: in CPR, self-reported skills were associated with manikin-measured performance on all but one
indicator ([Lund-Kordahl et al. 2019](../../raw/measuring-performance/lund-kordahl-2019-cpr-self-report-vs-manikin.md));
plausibly concrete, closed skills are easier to self-judge than open ones (assumption).

**If you ask for reactions, ask about utility** ("Was this useful for your job?"), which related more strongly to
learning and transfer than liking did ([Alliger et al. 1997](../../raw/measuring-performance/alliger-1997-relations-among-training-criteria.md)).
**Think-aloud while testing** does not change performance in its plain form (r = -.03), but asking people to *explain*
while performing does ([Fox et al. 2011](../../raw/measuring-performance/fox-ericsson-best-2011-think-aloud-reactivity.md)),
so use plain think-aloud for observation and keep explanation prompts out of the test. The full minimal protocol is in
the [measuring-performance strand](../syntheses/strand-measuring-performance.md).

## Generating it from text
Generate the question set from the plan before writing the explanation (backward design); keep it out of the
generator's context when grading (assumption: to avoid teaching to the test). Store results per pattern so the
catalogue can be updated with evidence.

## Fits
Format-independent.

## Experiment notes (2026-12)

This project's own observations from four generated pages, two model reviews each and simulated readers; no human reader yet ([experiment README](../../experiments/2026-12-first-four/README.md)). Four item sets (four transfer items, one two-tier, two retention items and an open "why" per page) were
written before rendering and kept away from the renderer and reviewers. Before any human reader:

- **Models answered nearly everything without the page.** With a stripped, shuffled sheet and no page, Haiku and Sonnet
  scored 4/4 transfer and 2/2 retention on three texts and 3-4/4 on the fourth, the same as a model that skimmed the
  page ([testing explanations with simulated readers](../processes/testing-explanations-with-simulated-readers.md)).
  On well-known topics, model answerers cannot measure a page effect; the human no-text group is the baseline that
  matters (now part of the pilot, [pilot guide](../../experiments/2026-12-first-four/pilot-guide.md), section 10).
- **Keys must never sit next to stems** in any file an answerer may read: all four first machine rounds saw them.
- **The open "why" answer** was the only place where page readers and no-text answerers differed at all, one answer
  each, and the two-tier pair was the only scored item that separated the two no-text models (legislation).
- Reserve swaps were proposed for ceiling items on three of the four texts and not yet applied (each folder's
  `results/blind-round.md`).

## Related patterns
[Self-explanation and recall prompts](self-explanation-and-recall-prompts.md) · [Editorial lint pass](editorial-lint-pass.md) ·
[Wrong model made to fail](wrong-model-made-to-fail.md) · [Backward-designed lesson](backward-designed-lesson.md) ·
[Observable behaviour checklist](behaviour-checklist.md) · [Commit, then compare with the expert](commit-then-compare-with-expert.md) ·
[Hand-over close](hand-over-close.md)
