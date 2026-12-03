---
title: "Cognitive Task Analysis-Based Training: A Meta-Analysis of Studies"
author: Colby Tofel-Grehl, David F. Feldon
year: 2013
url: https://doi.org/10.1177/1555343412474821
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
Journal of Cognitive Engineering and Decision Making 7(3), 293-304. Read in full from a third-party PDF copy
(typeset.io) of the published article, including all tables. Meta-analysis of training whose content was elicited
from experts with cognitive task analysis (CTA) versus training built from other content sources (behavioural task
analysis, unguided expert self-report, "business as usual"). 20 studies, 56 comparisons. Overall Hedges' g = 0.871
(SD = 0.846). The paper's argument: experts cannot fully report how they do what they do, because practised skill
becomes automatic; CTA recovers the missing decisions and cues, and instruction built on the fuller content works
better.

## Key points
- **Why CTA is needed (the omission argument).** Experts recall domain concepts well but procedures poorly; as skills
  automate, decision points become hard to notice and articulate. "Across multiple studies, the rate of omission is
  approximately 70%" (citing Clark 2009). Examples cited: Sullivan et al. (2007): of 26 steps of a surgical procedure,
  individual expert surgeons articulated only 46% to 61% when teaching it; Feldon & Stowe (2009): instruction from
  unguided expert report was less specific than CTA-based instruction in nearly 40% of shared content; Cooke &
  Breedin (1994): trajectories computed from physics experts' explanations did not correlate with their own predictions.
- CTA yields 12% (Chao & Salvendy 1994) to 43% (Clark & Estes 1996; Crandall & Getchell-Reiter 1993) more
  performance-relevant information than non-CTA approaches (as cited in the paper).
- **Five generic CTA steps** (quoting Clark et al. 2008, p. 580): collect preliminary knowledge; identify knowledge
  representations; apply focused knowledge elicitation methods; analyse and verify data; format results for the
  intended application.
- **CTA families** (Cooke 1994; Wei & Salvendy 2004): observation and interview; process tracing (incl. think-aloud);
  conceptual techniques (card sorting, concept mapping); formal models. Named methods: critical decision method
  (CDM; Klein, Calderwood & MacGregor 1989) - cues and strategies in one atypical or highly challenging incident;
  PARI (precursor, action, result, interpretation; Hall, Gott & Pokorny 1995) - elements of tasks as typically performed.
- **Inclusion.** 467 database hits plus snowballing (contacts included Clark, Sullivan, Hoffman, Schraagen, Crandall,
  Calderwood, Pokorny, Klein); only studies with a control group or non-CTA historical baseline; longest delayed
  post-test used; where only "p < .05" was reported, p = .05 was used (so effects may be underestimated).
- **Results.**
  - Overall g = 0.871 across k = 56 comparisons.
  - By method (only 15 of 56 comparisons reported their CTA method): CDM g = 0.329 (k = 4), PARI g = 1.598 (k = 11),
    unreported g = 0.729 (k = 41); PARI differed significantly from CDM.
  - By setting: military 1.439 (k = 14), industry 1.062 (k = 6), medical 0.732 (k = 25), academic 0.666 (k = 7),
    government (non-military) -0.171 (k = 4).
  - By outcome: no significant difference; declarative 0.926, procedural 0.830 in Table 4 (the text says 0.872),
    self-efficacy 0.883 (k = 1), time 0.611 (k = 2).
- The four government comparisons all come from one project report (Feldon et al. 2009, evaluation of a CTA-based
  "SNAP" training programme for the South Carolina Department of Social Services) and are all slightly negative. What
  the programme trained is not described in the paper.
- **Limitations stated by the authors:** few experimental studies; reliabilities of outcome measures rarely reported;
  divergent reporting, some data obtained by e-mail from authors. Moderator analyses are one-way fixed-effects ANOVAs over
  the comparison-level effect sizes; the paper does not say that effect sizes were weighted by sample size, and no
  random-effects model is reported (weighting unverified). Several comparisons come from the same study.
- A prior unpublished meta-analysis (Lee 2005) reportedly found gains triple those of non-CTA training.

## Verification (2026-12-03)
Re-checked: overall Hedges' g = 0.871 and the statement that effects vary substantially by CTA method and training
context (abstract via OpenAlex). Not re-checkable in this pass: all subgroup values, the "approximately 70%" omission
figure, the cited Sullivan 2007 range and the 0.872 vs 0.830 inconsistency, because the open repository copy (Utah
State University digital commons) answered with a bot-challenge page and the third-party copy read earlier was not
re-fetched; these remain as read on the first pass (unverified in this pass).

## Short quotes (optional, each < 40 words)
- "as decision making in these situations becomes automatic, it also becomes more difficult to notice and articulate
  the decision points and strategies used."
- "Across multiple studies, the rate of omission is approximately 70% (Clark, 2009)."

## Why it matters for this wiki
The strongest quantitative argument that the *content* of action-knowledge instruction (the expert's decisions and
cues, not just the visible steps) matters more than its form. Direct consequence for a text-to-explanation generator:
a source text written by an expert from free recall will usually lack most decision steps, so a generator that renders
"the steps in the text" faithfully will still teach an incomplete skill. Caveats for transfer to the owner's domain:
almost all comparisons are surgery, military troubleshooting and similar technical tasks; the only social-services
comparisons were negative; the 70% figure is a summary of a narrow set of mostly procedural-skill studies.
