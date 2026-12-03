---
title: "Stencils-Based Tutorials: Design and Evaluation"
author: Caitlin Kelleher, Randy Pausch
year: 2005
url: https://www.cs.cmu.edu/~caitlin/kelleherCHI05.pdf
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
CHI 2005, 541-550 (DOI 10.1145/1054972.1055047). Read as the author PDF linked from Kelleher's CMU research page.
Introduces **Stencils**: tutorial steps shown *inside* the running application as a translucent coloured overlay with
a hole over the one control the learner should use next; the overlay intercepts clicks elsewhere, and a "sticky note"
on the overlay carries the step's text. Evaluated in Alice (a 3D programming environment for novices).

## Key points
- Problems addressed (from the authors' user testing): learners cannot find the component pictured in the
  instructions, lose their place when switching between instructions and application, skip steps, and make
  unintended changes that put the application into a state the tutorial did not foresee.
- Study: 22 Cadette Girl Scouts aged 12 to 16 (18 of 22 aged 12-13) from three troops, 11 per condition, same
  tutorial on paper vs Stencils.
- Stencils users finished the tutorial **26% faster (mean 47 min 22 s vs 59 min 22 s; p = .057, not significant at
  .05, although the abstract states the 26% without a p value)**, skipped fewer steps (p = .012) and made fewer
  erroneous changes to the worlds (p = .023). Fewer erroneous changes to the interface (p = .069) and less need for
  human help (p = .08) were **not significant at .05**. Mean skipped steps 1.27 vs 3.82; world errors 1.00 vs 5.09;
  interface errors 1.36 vs 4.55 (Stencils vs paper). So errors were reduced, not eliminated.
- **Learning was statistically similar** in both conditions (quiz after the tutorial: 4.82 vs 5.00 of 6 correct,
  p = .746; quiz time p = .721). Quiz timing data came from only 8 Stencils and 6 paper users who performed all steps.
- Stencils users were *more* confident that they had completed the tutorial steps correctly (4.55 vs 3.64, p = .029).
- Stencils users rated their confidence in building a world on their own slightly lower (3.55 vs 4.18 on a 5-point
  scale, p = .051; borderline, not significant at .05; the authors call it "unexpected" and say it needs more
  research).
- The authors expect the technique to help most in highly spatial, mainly point-and-click interfaces. Implementation
  lessons: the tutorial must verify that objects needed later were created and not deleted, and the application must
  report layout changes to the tutorial.

## Why it matters for this wiki
In-context guidance for tool skills makes the first run fast and error-free but did not make learners learn more, and
may have made them feel less able to work alone. That is the assistance dilemma in miniature: constraint removes
errors and also removes the evidence of one's own competence (link to self-efficacy, see
[bandura-1977-self-efficacy.md](bandura-1977-self-efficacy.md); the link is our interpretation). For generated tool
tutorials: overlay-style "do this now" guidance suits a job aid or first exposure; for learning, it must be faded
into unguided attempts. Small sample, children, one application.
