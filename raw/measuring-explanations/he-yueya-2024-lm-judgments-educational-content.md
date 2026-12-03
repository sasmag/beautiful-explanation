---
title: "Evaluating and optimizing educational content with large language model judgments"
author: Joy He-Yueya, Noah D. Goodman, Emma Brunskill
year: 2024
url: https://arxiv.org/abs/2403.02795
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
Educational Data Mining 2024; arXiv v2 read in part (abstract, introduction, discussion, appendix on simulated
students). Uses GPT-3.5/GPT-4 as "educational experts" that predict the effect of instructional materials on
student groups, rather than as simulated students.

## Key points
- GPT-3.5's judgments replicated two known findings: the expertise reversal effect and the variability effect.
- An optimisation loop where one LM writes math word-problem worksheets and another LM's judgment is the reward;
  human teachers' preferences aligned significantly with the LM judgments.
- Their earlier attempt to simulate students directly failed: given pedagogical material and asked how a fifth
  grader would now answer, the LM often "forgot" the student's limited knowledge and answered perfectly; it had a
  poor model of learning dynamics (Appendix A).
- Caveats: LM evaluators may not replicate other findings; teachers sometimes could not distinguish materials the
  LM saw as different and disagreed on what is optimal.

## Short quotes (optional, each < 40 words)
- "the LM may be useful as a coarse evaluator to help speed up content design as a human augmentor but not to
  replace human evaluators or empirical studies"

## Why it matters for this wiki
Two lessons for the simulated-reader idea: an LLM "reader" answering questions tends to answer from its own
knowledge (ceiling), while an LLM asked to predict a novice's difficulty may be a usable coarse filter. Neither
replaces a human test. See [simulated readers and LLM judges](../../wiki/concepts/simulated-readers-and-llm-judges.md).
