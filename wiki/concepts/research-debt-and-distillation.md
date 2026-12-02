---
title: Research debt and distillation
type: concept
tags: [explanation-theory, interpretive-labor, distill, notation]
sources: [raw/interactive-articles/olah-carter-2017-research-debt.md, raw/interactive-articles/distill-2021-hiatus.md]
updated: 2026-12-02
---
# Research debt and distillation

"Research Debt" (Chris Olah and Shan Carter, Distill 2017, https://distill.pub/2017/research-debt/) is the
founding essay of [Distill](../entities/distill-pub.md). It gives this wiki its clearest statement of why
an explanation deserves large investment, and of what the work of explaining actually consists of
([note](../../raw/interactive-articles/olah-carter-2017-research-debt.md)).

## The argument

1. Reaching the frontier of a field is like climbing a mountain that every newcomer climbs again. People
   treat the climb as a rite of passage. The essay calls it debt: "The climb isn't progress: the climb is a
   mountain of debt."
2. The debt has forms:
   - **Poor exposition**: no good explanation exists.
   - **Undigested ideas**: the idea has not yet been polished into its right analogies and language.
   - **Bad abstractions and notation**: "the user interface of research" is stuck with first drafts.
   - **Noise**: too much work, no summaries.
3. **Interpretive labor** is the trade between effort spent explaining and effort needed to understand.
   An explanation is written once and read many times, so every unit of effort the explainer saves is paid
   again by each reader.
4. **Distillation** is the opposite of debt, and it is not polish: "good explanations often involve
   transforming the idea." It needs the same depth of understanding as the original work.
5. Nobody does it because it has no career path and is not counted as a contribution.

## What "transforming the idea" means in practice

The essay names the levers: analogies, language, abstractions, notation, visualisations. Read together
with the exemplars in this strand, distillation shows up as concrete choices (the mapping to exemplars is
our reading, an assumption):

- **Pick a better model to think with.** "Why Momentum Really Works" drops the rolling-ball story for the
  convex quadratic, where everything can be computed exactly
  ([note](../../raw/interactive-articles/goh-2017-why-momentum-really-works.md)).
- **Re-order the idea.** Jay Alammar presents the Transformer outside-in although the paper presents it as
  equations ([Jay Alammar](../entities/jay-alammar.md)).
- **Change the notation.** Colour-coded variables, annotated equations
  ([linked representations](linked-representations.md)).
- **Find the smallest example that still shows the behaviour.** Two-state Markov chain, two-word sentence.

## Consequences for generating explanations from text

- **Rendering is the last step, not the first.** If a system only adds figures to the source text's own
  structure and vocabulary, it produces illustrated debt. A distillation step has to come first: what is
  the idea, what is the best model and smallest example, which notation.
- **Effort scales with audience.** For a page read by many, a long generate-critique loop is cheap
  relative to reader time saved. The essay's own illustration: a post read by 100,000 people that saves
  each one second saves about 30 hours in total.
- **Explaining tests understanding.** "If we can't explain an idea well, that's often a sign that we don't
  understand it as well as we could." A generator that cannot produce the small example or the but/therefore
  chain for a passage has probably not modelled the content, and should say so instead of decorating it.

## What happened next

Four years later the Distill editors concluded that a journal was the wrong instrument: the bottleneck is
"the amount of effort it takes to produce these articles and the unusual combination of scientific and
design expertise required" ([hiatus note](../../raw/interactive-articles/distill-2021-hiatus.md)). The
diagnosis of the essay stands; the proposed cure did not work. See
[cost of interactivity](cost-of-interactivity.md).

## Tension to keep in view

The essay says distillation cannot be outsourced to non-experts because it needs deep understanding. This
wiki's goal, generating explanations from text with an LLM, is a bet against a strong reading of that
claim, or at least a bet that the expert's understanding can be captured in the source text plus review.
This is an open question, recorded in the
[strand overview](../syntheses/strand-interactive-articles.md).

## Related

- [Distill](../entities/distill-pub.md)
- [Cost of interactivity](cost-of-interactivity.md)
- [Progressive construction](progressive-construction.md)
