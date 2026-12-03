---
title: "Heuristic decision making in medicine"
author: Julian N. Marewski, Gerd Gigerenzer
year: 2012
url: https://doi.org/10.31887/DCNS.2012.14.1/jmarewski
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
Dialogues in Clinical Neuroscience 14(1) (2012); open access, PMC3341653. Read in full via the Europe PMC
full-text XML; figures were read from their captions only. A review for clinicians of the fast-and-frugal heuristics
programme: what heuristics doctors and patients use, when ignoring information beats information-greedy models
(ecological rationality), and why simple heuristics are useful tools - accurate, transparent, quick, cheap. Used here
as the accessible stand-in for Gigerenzer & Gaissmaier (2011, Annual Review of Psychology 62, 451-482), which was not
obtained.

## Key points
- **Coronary care example** (Green & Mehr): in a rural Michigan hospital doctors sent 90% of patients with severe chest
  pain to the coronary care unit. The Heart Disease Predictive Instrument (a chart of about 50 probabilities and a
  logistic regression on a pocket calculator) is described by the authors in general terms ("charts and calculators
  tend to be dropped the moment the researchers leave the hospital"), not as an observed outcome in that hospital;
  of the roughly 90% sent to the unit, only roughly 25% actually had a myocardial infarction. A **fast-and-frugal tree** asks at
  most three yes/no questions: ST-segment change? -> coronary care unit; else, chief complaint chest pain? no ->
  regular bed; else one composite question (any of five other predictors). In the reported comparison it had higher
  sensitivity and a lower false-positive rate than both the instrument and the physicians (figure caption; exact
  values not in the text).
- **Structure of a fast-and-frugal tree:** ordered binary cues, an exit after each question, n + 1 exits for n cues
  (Bayes' rule as a tree would need 2^n). Heuristics are built from a search rule, a stopping rule and a decision
  rule.
- **Why less can be more:** with noisy data, complex models overfit past cases and predict new ones worse; simple
  models that ignore information can predict better (Brighton's comparisons of take-the-best with CART and C4.5 are
  cited). Box 4 adds the limit: ignoring too much underfits; predictive power is often an inverted U over complexity.
- **Transparency and teachability:** "Because heuristics are simple, they are transparent and generally easy to teach
  and to use"; the tree can be explained to a patient. Further examples: START triage after 11 September 2001; a
  two-question tree (age, days of fever) for macrolide prescription in children, 72% vs 75% sensitivity of a
  logistic scoring system; a three-test bedside exam (a tallying heuristic: alarm if at least one test is positive) for stroke in emergency patients with dizziness, reported to have higher sensitivity than MRI with a slightly higher false-positive rate.
- **Natural-frequency trees** as a teaching aid: 160 gynaecologists given sensitivity 90%, false-positive rate 9%,
  prevalence 1%; 60% thought 8-9 of 10 women with a positive mammogram have cancer (best answer about 1 in 10);
  representing the numbers as natural frequencies in a tree helps (87% of the gynaecologists then understood).
- **Ecological rationality:** whether a heuristic is good depends on the environment; "trust your doctor" or "if there
  is a default, do nothing" (organ donation opt-in vs opt-out) are rational only where the environment supports them.
- Box 2: a heuristic should be tested by prediction on new data with fixed parameters, not by fit.

## Short quotes (optional, each < 40 words)
- "Because heuristics are simple, they are transparent and generally easy to teach and to use in applied settings"

## Why it matters for this wiki
Gives the representational grammar for teaching a decision as a rule of thumb: few ordered cues, an exit at each, the
action at each exit, and the environment in which it works. A generator can render a fast-and-frugal tree from a text
that names cues and actions, and must state the conditions under which the rule holds. The coronary and macrolide
trees are statistically derived; heuristics of professional practice in leadership have no such validation, so the
same visual form would carry much weaker warrant there (assumption).
