---
title: Cheap reader studies (pilot rounds, crowd platforms, attention checks, minimal credible tests)
type: concept
tags: [evaluation, user-study, crowdsourcing, prolific, pilot, measuring-explanations]
sources: [raw/measuring-explanations/nielsen-2000-five-users.md, raw/measuring-explanations/peer-2022-online-platform-data-quality.md, raw/measuring-explanations/veselovsky-2023-llm-use-in-crowd-work.md, raw/measuring-explanations/he-2022-beauvis-scale.md, raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md, raw/measuring-explanations/moshagen-thielsch-visawi.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/measuring-explanations/borkin-2013-2016-memorability.md, raw/measuring-explanations/leiner-2019-too-fast-too-straight-too-weird.md, raw/measuring-explanations/greszki-2014-impact-of-speeding.md]
updated: 2026-12-03
---
# Cheap reader studies

How to get real-reader evidence quickly and cheaply, and the smallest study whose result means something. Open
question 1.5 ("real-reader testing budget") in [open questions](../syntheses/open-questions.md) is answered from this
page.

## Two kinds of study, two purposes

| | Pilot round | Crowd test |
|---|---|---|
| Purpose | find problems (confusions, leaky or ambiguous items, misconceptions the plan missed) | measure comprehension and liking with a stated precision |
| Readers | 5 per round, at least 3 per distinct audience | 30 per explanation to describe it; 50+ within-subject per comparison |
| Method | read, answer items, think aloud or leave Evans-category comments | read, rate, answer items, no page in view |
| Evidence | Nielsen: 5 users find about 85% of problems; 3 rounds of 5 beat 1 of 15 ([note](../../raw/measuring-explanations/nielsen-2000-five-users.md)); Evans: same confusion at the same spot is "a clear sign" ([learner feedback loops](learner-feedback-loops.md)) | power and precision tables on [learning gain and study design](learning-gain-and-study-design.md) |
| Must not | report effect sizes (pilot effect sizes are unreliable, [note](../../raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md)) | compare variants with 20 readers |

The chance that a problem affecting a share p of readers shows up at least once among n readers is 1 - (1 - p)^n.
For a problem that hits 30% of readers, that is about 83% with 5 readers and 97% with 10. For one that hits 10%, it
is 41% with 5 and 65% with 10 (computed). Five readers catch the common problems; rarer ones need more rounds.

## Crowd platform and data quality

- **Platform.** Without prescreening filters, Prolific had the best data quality of five platforms and panels: 68.7%
  passed both attention checks, against about 46% on MTurk and 22% on two commercial panels. With filters,
  CloudResearch matched it. Three of the authors worked for Prolific
  ([note](../../raw/measuring-explanations/peer-2022-online-platform-data-quality.md)). BeauVis recruited 1001
  participants there for its exploratory study and paid EUR 10.2 per hour in its confirmatory study
  ([note](../../raw/measuring-explanations/he-2022-beauvis-scale.md)). Borkin's memorability data came from Mechanical
  Turk ([note](../../raw/measuring-explanations/borkin-2013-2016-memorability.md)).
- **Attention.** One instructed-response item (the preface tells you which option to choose) and one covert
  nonsense item in a scale. Passing attention checks is not the same as understanding the instructions, so add one
  check that instructions were understood (Peer et al., citing Berinsky et al. 2014).
- **Reading time.** Record time on page and exclude readings far below the median. Survey research uses
  50-70% of the median page time; Leiner's pragmatic cut-off is 50% (speed index 2.0). Details and a recommended
  rule for this project on [reading-time exclusion](reading-time-exclusion.md).
- **AI use.** About a third of Prolific workers used an LLM for a 2023 summarisation task. Asking directly not to
  use one, and blocking paste, roughly halved it
  ([note](../../raw/measuring-explanations/veselovsky-2023-llm-use-in-crowd-work.md)). Score comprehension with
  closed items, ask explicitly, disable paste in free-text fields, and remove the page before the test (assumption:
  removing the page also stops look-up).
- **Oversample** by 20-30% to cover exclusions (assumption, from the pass rates above). Fix the exclusion rules
  before data collection.
- **Audience.** The project will later serve German-speaking readers among others. VisAWI-S and Klepsch's load
  items have German versions ([note](../../raw/measuring-explanations/moshagen-thielsch-visawi.md)). Whether Prolific's
  German-speaking pool is large enough for 30-50 readers per round was not checked (open).

## What a minimal credible test looks like (assumption, assembled from the sources above)

1. Items written and frozen before the explanation is generated (backward design), linted, and screened without the
   text (by a model and in the pilot).
2. One pilot round of 5 readers per explanation. Fix the explanation and the items.
3. A crowd test with at least 30 valid readers per explanation. Pre-stated exclusions, ratings before the test,
   the page removed during the test, and a no-text group (about 15-20 readers per text) as baseline.
4. Report N, exclusions, scores with CIs, item statistics, and reliabilities. Make no comparative claim unless the
   comparison had at least 50 readers within-subject.

The full protocol for this project is at the end of the
[strand overview](../syntheses/strand-measuring-explanations.md).

## Related

[Visualization evaluation methods](visualization-evaluation-methods.md) ·
[Simulated readers and LLM judges](simulated-readers-and-llm-judges.md) ·
[Evaluating generated explanations](evaluating-generated-explanations.md)
