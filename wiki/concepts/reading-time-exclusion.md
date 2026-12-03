---
title: Reading-time exclusion (minimum reading time and speeding thresholds)
type: concept
tags: [measurement, experiment-design, data-quality, crowdsourcing, measuring-explanations]
sources: [raw/measuring-explanations/leiner-2019-too-fast-too-straight-too-weird.md, raw/measuring-explanations/greszki-2014-impact-of-speeding.md, raw/measuring-explanations/brysbaert-2019-reading-rate-meta-analysis.md, raw/measuring-explanations/peer-2022-online-platform-data-quality.md]
updated: 2026-12-03
---
# Reading-time exclusion

A reader who scrolls through a page in a fraction of the usual time cannot have read it, and their comprehension
score says nothing about the page. Crowd studies therefore fix a minimum reading time in advance. The
[first experiment](../../experiments/2026-12-first-four/README.md) (section 5.4) set it at 40% of the page's median
as an assumption, with no source read. Research block RB3 looked for thresholds.

## What the sources say

- **No validated cut-off for reading studies was found.** The thresholds in use come from survey research, where
  the task is answering questions, not reading a text.
- **Relative speed index** (Leiner 2019): median page time divided by the person's page time, clipped at 3 and
  averaged over pages. In four studies with known careless records, completion time was the most reliable
  non-reactive indicator. The best-separating cut-off was about 1.3; the author's pragmatic recommendation is the
  "much more lenient" 2.0, that is, **under 50% of the median time**, for records whose authors "have not read the
  questions at all" ([note](../../raw/measuring-explanations/leiner-2019-too-fast-too-straight-too-weird.md)).
- **Thresholds in use** (Greszki et al. 2014): more than 30%, 40% or 50% faster than the median page time, i.e.
  under 70%, 60% or 50% of the median. The choice changed the share flagged a lot (about 22%, 15% and 8% per page in
  one panel) but did not change substantive results in either of two opinion surveys. Raw medians flag young
  respondents more; medians within age or education groups balanced this
  ([note](../../raw/measuring-explanations/greszki-2014-impact-of-speeding.md)).
- **Reading-rate anchor** (Brysbaert 2019): adults read English non-fiction silently at 238 wpm on average; most
  fall between 175 and 300 wpm. Carver's skimming and scanning rates are 450 and 650 wpm; Brysbaert found evidence
  only for the step from reading to scanning. Second-language readers are slower (17% in one novel study)
  ([note](../../raw/measuring-explanations/brysbaert-2019-reading-rate-meta-analysis.md)).
- **Limits.** Leiner: completion time is not a valid indicator when the questionnaire asks for knowledge, because
  experts answer faster. For a reading task the same holds for readers who already know the topic (assumption).
  Reactive checks over-flag: an instructional manipulation check marked 41% of careful respondents as careless.

## What a 40%-of-median rule means

A rule of "below 40% of the median" equals a speed index above 2.5. It is **more lenient than every threshold
found**: Leiner's lenient cut-off (50%) and the strictest of Greszki's (50%). On word count, a reader at 40% of a
median reader's time who reads at 238 wpm moves at about 600 wpm, near scanning; at 50%, about 480 wpm, near
skimming. This is arithmetic on the averages, and it assumes the median reader reads at the meta-analytic rate
(assumption).

Pages with figures and interactive elements take longer than their word count predicts, and a plain-text baseline
does not. A single median across conditions would flag baseline readers more often. The median should therefore be
computed per text and condition.

## Recommendation for this project (assumption)

1. **Primary rule, fixed in advance:** exclude a reading when time on the text is under **50% of the median time
   for the same text and condition** (speed index above 2.0, Leiner's pragmatic cut-off). Compute medians on all
   recruited readers, before exclusions.
2. **Floor independent of the sample:** also exclude a reading whose prose word count divided by time exceeds
   **650 wpm** (Carver's scanning rate as reported by Brysbaert), so that a fast median cannot hide skimming. This
   rule only adds exclusions when the median itself is fast.
3. **Sensitivity:** report the main comparison with the primary rule, with the old 40% rule and with no
   time-based exclusion. Greszki et al. found that the choice rarely changed survey conclusions; if it changes this
   experiment's conclusions, that is a finding to report.
4. **No upper cut-off** for slow readers. Fluent non-native readers read more slowly, and slowness is not
   inattention. Record but do not exclude very long times (e.g. a tab left open).
5. **Do not apply time rules to the answering phase**: answering speed reflects knowledge as much as care.
6. **Within-subject design**: a reader excluded on one text keeps the other text; the mixed model handles the
   missing cell.

## Related

[Cheap reader studies](cheap-reader-studies.md) · [Learning gain and study design](learning-gain-and-study-design.md) ·
[Typography for long-form reading](typography-for-long-form-reading.md) ·
[Strand: measuring explanations](../syntheses/strand-measuring-explanations.md)
