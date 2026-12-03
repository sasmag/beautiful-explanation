---
title: Nicky Case's explorable explanation process
type: process
tags: [process, explorable, playtesting, interactive, but-therefore, sandbox]
sources: [raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/production-processes/nicky-case-how-i-make-explorable-explanations.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/explorable-explanations/case-i-do-and-i-understand.md, raw/explorable-explanations/case-neurotic-neurons-design-patterns.md, raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/non-stem-and-professional-explanation/ncase-wbwwb-postmortem.md]
updated: 2026-12-02
---
# Nicky Case's explorable explanation process

How [Nicky Case](../entities/nicky-case.md) makes explorables such as [Parable of the Polygons](../entities/parable-of-the-polygons.md)
and [The Evolution of Trust](../entities/evolution-of-trust.md). Case describes a *shape* rather than a
recipe and warns that the real process "involves a lot of backtracking and wrong turns" and that there are
"no plug-and-chug formulas".

**Source quality: good.** Four first-person posts and a talk transcript read in full from Case's public
repositories (2015-2022), plus a post-mortem read via a summarising fetch tool. Playtest results are
self-described as "semi-sorta-kinda-not-really-empirical".

## Steps and artefacts

| # | Step | What happens | Artefact | Source |
|---|---|---|---|---|
| 1 | Idea as cause and effect | "Think about an idea that compels you, in the form of 'Cause → Effect'" | causal chain | [I Do And I Understand](../../raw/explorable-explanations/case-i-do-and-i-understand.md) |
| 2 | Rules the reader proves to themselves | Derive a core rule set from the chain; make the model visible; start simple, add complexity, acknowledge simplifications | rule set (simulation spec) | same |
| 3 | The question | Pose the question the reader should "love" before answering it: as story, game or direct ask; "show what made you care" | opening question | [How I make](../../raw/explorable-explanations/case-how-i-make-explorable-explanations.md); [talk](../../raw/explorable-explanations/case-how-to-explain-things-real-good.md) |
| 4 | Outline up the ladder | First a concrete experience ("start on the ground"), then step up the ladder of abstraction, steps joined by BUT/THEREFORE, never "and then"; sometimes step back down | outline of beats | How I make |
| 5 | Ending | End with a question and usually a sandbox, so the reader explores their own questions | sandbox spec | How I make |
| 6 | Test the outline | "Do real tests, early & often": improvise it for friends with only an outline; they heckle at the first redundant or unclear moment; ask them to summarise and apply | test notes | talk |
| 7 | Prototype and playtest | Neurotic Neurons: nine months of discarded prototypes, one month for the released version; lessons from "dozens of playtesters" | prototypes; lessons list | [Neurotic Neurons](../../raw/explorable-explanations/case-neurotic-neurons-design-patterns.md) |
| 8 | Package and cut | Form follows function; characters and narrative where the mechanic is understood but not felt; write a draft, then cut 10% | released piece | I Do And I Understand; talk; [WBWWB post-mortem](../../raw/non-stem-and-professional-explanation/ncase-wbwwb-postmortem.md) |

## Iteration and testing points
- **Outline-stage tests** with people, before any build (talk, trick 5). Testers are asked to summarise and
  apply, to measure recall and transfer, not the feeling of having learned.
- **Prototype playtests** produced concrete negative results: three clickable things "felt like an obtuse
  animation"; clever mnemonics and a mascot metaphor confused testers; "more clarity =/= more exposition"
  (Neurotic Neurons).
- **Gating from observation**: Earth: A Primer added content gating after watching people skim and get lost
  ([2014 design patterns](../../raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md)).
- **Emotional investment**: WBWWB testers understood the mechanic but were not invested; three characters with
  interwoven storylines fixed that (post-mortem, via fetch tool).

## Hardest part
Not stated as a single step. The sources suggest two: finding the concrete experience that every later step
can build on, and the backtracking needed to discover the BUT chain (the pattern "is the output of
backtracking"). The nine-to-one ratio of discarded prototype time to release time in Neurotic Neurons is the
only effort figure.

## Disagreements
- **Always interactive vs interaction as cost.** Case keeps something interactive at almost all times; Victor
  treats interaction as a burden ([interaction as a cost](../concepts/interaction-as-a-cost.md)).
- **Sandbox value.** Case places it last because novices "could drown"; Hohman et al. rate the parameter sandbox a
  stand-out pattern ([strand: interactive articles](../syntheses/strand-interactive-articles.md)).
- **Charm vs coherence.** Characters and humour are deliberate in Case's work; the seductive-details literature
  warns against irrelevant interest ([coherence and seductive details](../concepts/coherence-and-seductive-details.md)).
  Compatible when the character carries the mechanism ([cast and scene](../patterns/cast-and-scene.md)).

## What transfers to generating explanations (assumption)
- The three-slot macro-structure (question, concrete experience then but/therefore chain, sandbox) can be filled
  from a text and checked mechanically ([but/therefore spine](../patterns/but-therefore-spine.md),
  [guided path, then sandbox](../patterns/guided-path-then-sandbox.md)).
- The cause-effect extraction is the precondition for [simulation as argument](../patterns/simulation-as-argument.md);
  texts without a simulatable model need other strategies
  ([explaining without a simulatable model](../concepts/explaining-without-a-simulatable-model.md)).
- The playtest lessons become review items: is every interaction a meaningful choice? are mechanics consistent?
  did a clever flourish cost clarity? ([editorial lint pass](../patterns/editorial-lint-pass.md)).
- The outline test with summarise-and-apply questions is the model for
  [test with questions, not ratings](../patterns/test-with-questions-not-ratings.md); whether a simulated
  reader can stand in for friends is untested.

## Related
[Common shape](common-shape.md) · [Red Blob Games process](red-blob-games-interactive-tutorial-process.md) ·
[Explorable explanation](../concepts/explorable-explanation.md) · [Ladder of abstraction](../concepts/ladder-of-abstraction.md)
