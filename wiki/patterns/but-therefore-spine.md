---
title: But/therefore spine
type: pattern
tags: [structure, narrative, sequencing, transitions, all-formats]
sources: [raw/explanation-structure/olson-abt-and-parker-stone.md, raw/explanation-structure/loewenstein-1994-information-gap.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/explorable-explanations/case-evolution-of-trust.md, raw/slides-course-material/duarte-sparkline-structure.md, raw/production-processes/storybench-pudding-structures-stories.md]
updated: 2026-12-03
---
# But/therefore spine

Merges "BUT/THEREFORE chain", "ABT spine", "Cliffhanger transition", "Sparkline arc" and "Story shape by
funnel or widen-narrow".

## Intent
Join every step of an explanation causally, as problem -> therefore solution -> but new problem, never as
"and then". Each BUT is a designed surprise; each section ends on the question the next one answers.

## When to use / when not
- Use for any explanation read for understanding or persuasion: articles, explorables, talks, lesson decks.
- For look-up and decision readers, put the conclusion first ([main line plus details](main-line-plus-details.md));
  tension-first and answer-first are keyed to reader goal (assumption; no source tests the trade-off).
- Avoid the opposite failure: so many "however"s that no line can be followed.

## How it works
1. Write the whole piece as one ABT sentence: [known] AND [more known], BUT [problem/gap], THEREFORE
   [answer]. If no BUT can be found, the material is a list (AAA) and needs a question first.
2. Write the step chain: each link one sentence beginning with "But" or "Therefore".
3. End each section on an unfinished sentence or question that the next completes ("...more than once?").
4. For talks and decks, the sparkline variant: alternate what is / what could be, end in the payoff.
5. Lint: any adjacent pair joinable only by "and then" is merged, reordered or cut.

## Exemplars
- [The Evolution of Trust](../entities/evolution-of-trust.md): built to deliver a new counter-intuitive idea every few minutes, with
  cliffhanger transitions (https://ncase.me/trust/).
- [Distill](../entities/distill-pub.md) momentum: gradient descent works, but fails in badly scaled valleys, therefore momentum
  (https://distill.pub/2017/momentum/).
- Duarte's sparkline analysis of great talks (https://www.ted.com/talks/nancy_duarte_the_secret_structure_of_great_talks;
  full transcript read 2026-12-03; analysis of MLK and Jobs, not a test).

## Evidence
- Craft frameworks, not experiments: Olson's ABT and the Parker/Stone "therefore or but" rule
  ([and, but, therefore](../concepts/and-but-therefore.md)); Case's BUT/THEREFORE chain
  ([explorable narrative structure](../concepts/explorable-narrative-structure.md)); Duarte's
  [sparkline structure](../concepts/sparkline-structure.md).
- Mechanism proposed: curiosity from an information gap (Loewenstein) needs some knowledge plus a visible
  gap ([SUCCESs](../concepts/success-sticky-ideas.md)); excerpt-level.
- The visual-math strand reaches the same skeleton from flaw-and-fix motivation
  ([rediscovery path](../concepts/rediscovery-path.md)); agreement across independent practitioner
  traditions is weak evidence that it is medium-independent ([strand: visual math craft](../syntheses/strand-visual-math-craft.md)).

## Generating it from text
Generate the ABT sentence first and show it in the plan; reorder the source's points into a chain of
but/therefore links; generate one transition question per section boundary. Run the "and then" lint on the
draft. This is cheap for an LLM and directly checkable (assumption).

## Fits
All. Slides: the BUT is the slide transition; headlines read as the chain. Static: section headings as
questions. Interactive: each step's text opens with its connective.

## Related patterns
[Flaw-and-fix path](flaw-and-fix-path.md) · [Concrete hook](concrete-hook.md) ·
[Assertion-evidence slide](assertion-evidence-slide.md) · [Editorial lint pass](editorial-lint-pass.md)
