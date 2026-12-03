---
title: "Base rate fallacy (excerpt: lead, False positive paradox, Example 1: Disease)"
source: English Wikipedia, article "Base rate fallacy"
url: https://en.wikipedia.org/wiki/Base_rate_fallacy
raw_endpoint: https://en.wikipedia.org/w/index.php?title=Base_rate_fallacy&action=raw
revision: 1389274478 (latest edit 20:09, 2 December 2026; https://en.wikipedia.org/w/index.php?title=Base_rate_fallacy&oldid=1389274478)
accessed: 2026-12-03
licence: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)
---

# Input text

**Attribution.** Text from the Wikipedia article "Base rate fallacy", revision 1389274478
(https://en.wikipedia.org/w/index.php?title=Base_rate_fallacy&oldid=1389274478), by Wikipedia contributors
(history: https://en.wikipedia.org/w/index.php?title=Base_rate_fallacy&action=history), licensed under
Creative Commons Attribution-ShareAlike 4.0 (https://creativecommons.org/licenses/by-sa/4.0/).
**Changes:** excerpt only (lead, section "False positive paradox", section "Example 1: Disease"); wiki markup,
links, the lead image and its caption, and reference tags removed; the two tables converted to Markdown; fractions
written inline. No words changed. The revision id was read from the article's `action=info` page because the
MediaWiki API answered with a rate-limit message; the raw text was fetched the same day.

Paragraph labels (P1 ...) are added for the plan's claims ledger.

## Lead

**P1.** The base rate fallacy, also called base rate neglect or base rate bias, is a type of fallacy in which people
tend to ignore the base rate (e.g., general prevalence) in favor of the information pertaining only to a specific
case. Base rate neglect is a specific form of the more general extension neglect.

**P2.** It is also called the prosecutor's fallacy or defense attorney's fallacy when applied to the results of
statistical tests (such as DNA tests) in the context of law proceedings. These terms were introduced by William C.
Thompson and Edward Schumann in 1987, although it has been argued that their definition of the prosecutor's fallacy
extends to many additional invalid imputations of guilt or liability that are not analyzable as errors in base rates
or Bayes's theorem.

## False positive paradox

**P3.** An example of the base rate fallacy is the false positive paradox (also known as accuracy paradox). This
paradox describes situations where there are more false positive test results than true positives (this means the
classifier has a low precision). For example, if a facial recognition camera can identify wanted criminals with 99%
accuracy, but analyzes 10,000 people a day (who are randomly selected and therefore mostly innocent), the high
accuracy is outweighed by the number of tests. Because the program analyzes so many true innocent people every day
and very few true wanted criminals, its list of faces matching wanted criminals will likely have far more innocents
(false positives) than criminals (true positives) simply because there are far more innocents than criminals
overall. The probability of a positive test result is determined not only by the accuracy of the test but also by
the characteristics of the sampled population. The fundamental issue is that the far higher prevalence of true
negatives means that the pool of people testing positively will be dominated by false positives, given that even a
small fraction of the much larger [negative] group will produce a larger number of indicated positives than the
larger fraction of the much smaller [positive] group.

**P4.** When the prevalence, the proportion of those who have a given condition, is lower than the test's false
positive rate, even tests that have a very low risk of giving a false positive *in an individual case* will give
more false than true positives *overall*.

**P5.** It is especially counter-intuitive when interpreting a positive result in a test on a low-prevalence
population after having dealt with positive results drawn from a high-prevalence population. If the false positive
rate of the test is higher than the proportion of the *new* population with the condition, then a test administrator
whose experience has been drawn from testing in a high-prevalence population may conclude from experience that a
positive test result usually indicates a positive subject, when in fact a false positive is far more likely to have
occurred.

## Example 1: Disease

### High-prevalence population

| Number of people | Infected | Uninfected | Total |
|---|---:|---:|---:|
| Test positive | 400 (true positive) | 30 (false positive) | 430 |
| Test negative | 0 (false negative) | 570 (true negative) | 570 |
| Total | 400 | 600 | 1000 |

**P6.** Imagine running an infectious disease test on a population *A* of 1,000 people, of which 40% are infected.
The test has a false positive rate of 5% (0.05) and a false negative rate of zero. The expected outcome of the 1,000
tests on population *A* would be:

> Infected and test indicates disease (true positive)
> 1000 × 40/100 = 400 people would receive a true positive
>
> Uninfected and test indicates disease (false positive)
> 1000 × (100 – 40)/100 × 0.05 = 30 people would receive a false positive
> The remaining 570 tests are correctly negative.

**P7.** So, in population *A*, a person receiving a positive test could be over 93% confident (400 / (30 + 400))
that it correctly indicates infection.

### Low-prevalence population

| Number of people | Infected | Uninfected | Total |
|---|---:|---:|---:|
| Test positive | 20 (true positive) | 49 (false positive) | 69 |
| Test negative | 0 (false negative) | 931 (true negative) | 931 |
| Total | 20 | 980 | 1000 |

**P8.** Now consider the same test applied to population *B*, of which only 2% are infected. The expected outcome of
1000 tests on population *B* would be:

> Infected and test indicates disease (true positive)
> 1000 × 2/100 = 20 people would receive a true positive
>
> Uninfected and test indicates disease (false positive)
> 1000 × (100 – 2)/100 × 0.05 = 49 people would receive a false positive
> The remaining 931 tests are correctly negative.

**P9.** In population *B*, only 20 of the 69 total people with a positive test result are actually infected. So, the
probability of actually being infected after one is told that one is infected is only 29% (20 / (20 + 49)) for a
test that otherwise appears to be "95% accurate".

**P10.** A tester with experience of group *A* might find it a paradox that in group *B*, a result that had usually
correctly indicated infection is now usually a false positive. The confusion of the posterior probability of
infection with the prior probability of receiving a false positive is a natural error after receiving a
health-threatening test result.
