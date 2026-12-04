---
title: Research bearing on the mechanisms of a learning harness (collected search results)
author: various
year: 1990-2026
url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/
type: paper
accessed: 2026-12-04
fetched: search-snippets-only
---
Collected by a delegated web reader. Every item rests on search-result excerpts; no paper was read. All numbers are
(unverified) and must be checked against the papers before they are used as more than pointers. Where this wiki
already holds a note read from the source, that note takes precedence and is named.

## Summary

Pointers to the research that supports or qualifies seven mechanisms: prediction before teaching, confidence
ratings, think-aloud as data, mastery and prerequisite graphs, LLM tutors in controlled trials, small steps with a
check each, and LLMs as learner models.

## Key points

**(a) Prequestions and prediction**
- Pan and Carpenter 2023, "Prequestioning and Pretesting Effects", Educational Psychology Review
  (doi 10.1007/s10648-023-09814-5): prequestions often help; size depends on procedure and on the test.
- St. Hilaire, Chan and Ahn 2024: already in this wiki, read from the source
  (raw/measuring-explanations/st-hilaire-2024-prequestion-effect-meta-analysis.md).

**(b) Confidence and hypercorrection**
- Butterfield and Metcalfe 2001, JEP: Learning, Memory, and Cognition 27(6): errors made with high confidence are
  corrected more often after feedback (via pmc.ncbi.nlm.nih.gov/articles/PMC4084803). A competing account ties the
  effect to familiarity with the domain. The finding concerns correction through feedback, not diagnosis.

**(c) Self-explanation and think-aloud**
- Chi et al. 1994 and Bisra et al. 2018: already in this wiki
  (raw/learning-science/bisra-2018-self-explanation-and-chi-1994.md).
- Ericsson and Simon on verbal reports as data: not retrieved.

**(d) Mastery learning and prerequisite graphs**
- Kulik, Kulik and Bangert-Drowns 1990, Review of Educational Research: 108 evaluations of mastery learning,
  positive effects, larger for weaker students.
- Bloom's "2 sigma" claim rests on two dissertations; later reviews find much smaller effects (blog review at
  nintil.com/bloom-sigma/).
- Fang, Ren, Hu and Graesser 2019, Educational Psychology 39(10) (doi 10.1080/01443410.2018.1495829): meta-analysis
  in which ALEKS performed about on par with traditional instruction.

**(e) LLM tutors in controlled trials**
- Kestin, Miller, Klales, Milbourne and Ponti 2025, Scientific Reports (pmc.ncbi.nlm.nih.gov/articles/PMC12179260/):
  Harvard physics course; median post-test 4.5 with an AI tutor (N = 142) against 3.5 for in-class active learning
  (N = 174), in less time. One course, short-term test.
- Bastani et al. 2025, PNAS 122(26), "Generative AI without guardrails can harm learning"
  (papers.ssrn.com/abstract=4895486): unrestricted GPT-4 raised practice performance by 48 % and lowered unassisted
  exam performance by 17 %; a guard-railed tutor raised practice by 127 % with exam performance about equal to
  control.
- Wang, Ribeiro, Robinson, Loeb and Demszky 2024/25, Tutor CoPilot (arxiv.org/abs/2410.03017): 900 human tutors,
  1,800 students; 4 percentage points more topic mastery, 9 for students of lower-rated tutors. Assists tutors, not
  learners.
- LearnLM/Eedi exploratory trial (arxiv.org/html/2512.23633v1): 165 UK students; supervised AI tutoring at least as
  effective as human tutors.

**(f) Against or qualifying "one small step, a check after every step"**
- Expertise reversal: already in this wiki (raw/learning-science/kalyuga-2007-expertise-reversal-effect-review.md).
- Sinha and Kapur 2021, Review of Educational Research (doi 10.3102/00346543211019105): 53 studies; problem solving
  before instruction g = 0.36, larger at high fidelity; reversed for grades 2 to 5. Already referred to in this
  wiki's problem-before-instruction page.
- Soderstrom and Bjork 2015, "Learning Versus Performance", Perspectives on Psychological Science: conditions that
  make performance smooth during practice can reduce long-term learning.
- Koedinger and Aleven 2007, "Exploring the Assistance Dilemma in Experiments with Cognitive Tutors", Educational
  Psychology Review 19 (doi 10.1007/s10648-007-9049-0): how much assistance to give is an open empirical
  trade-off.

**(g) LLMs as learner models**
- Hooshyar et al., arXiv 2512.23036: deep knowledge tracing (AUC 0.83) beat zero-shot and fine-tuned LLMs, which
  showed inconsistent and wrong-direction updates over time.
- TutorBench, arXiv 2510.02663: frontier models passed under 60 % of criteria for guiding, diagnosing and
  supporting students.
- "Correct answer trap", arXiv 2605.23925: models under-detect misconceptions when the final answer is right.
- GuideEval (Liu et al. 2025, as cited in aclanthology.org/2026.aacl-long.112.pdf): models handle explicit
  confusion but miss implicit cues.
- Review of knowledge tracing and LLMs: arXiv 2412.09248.

## Why it matters for this wiki

It marks which of a harness's mechanisms have controlled evidence and which rest on a designer's conviction. The
entries under (e) and (g) are new to the wiki and are the ones to read in full before any build decision.
