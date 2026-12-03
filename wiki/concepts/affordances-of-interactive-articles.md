---
title: Affordances of interactive articles (Hohman et al.)
type: concept
tags: [interactive-articles, learning-science, taxonomy, evidence]
sources: [raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/interactive-articles/case-2018-four-more-design-patterns.md, raw/interactive-articles/case-2014-explorable-explanations-design-patterns.md]
updated: 2026-12-02
---
# Affordances of interactive articles

"Communicating with Interactive Articles" (Hohman, Conlen, Heer, Chau; Distill 2020,
https://distill.pub/2020/communicating-with-interactive-articles/) surveys over sixty interactive articles
and sorts what interactivity can do for a reader into five affordances, each tied to research from
education, HCI, visualisation or journalism
([note](../../raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md)). It is the
nearest thing to an evidence map for the interactive-HTML target of this wiki.

The useful way to read the list: each affordance answers the question "what can an interactive element
do here that a static figure cannot?" If none applies, the element should be static
([cost of interactivity](cost-of-interactivity.md)).

## The five affordances

| Affordance | What the reader gets | Typical widgets | Evidence cited in the article |
|---|---|---|---|
| Connecting people and data | Feeling that the data is about someone; attention held | animation of transitions, unit visualisation (one mark per person), scroll or step sequencing, newsgames | aesthetics improve attitude and time spent, which predict learning; animation helps for state transitions, uncertainty, causality, narrative; scroller vs stepper results are mixed |
| Making systems playful | Intuition for how a system behaves | parameter sandbox, in-browser simulation or model, multiple simultaneous representations | active learning; Mayer's multimedia principle |
| Prompting self-reflection | Reader commits to a belief and compares | draw-your-guess chart, low-stakes quiz with feedback, embedded spaced-repetition cards | self-explanation effect; Kim et al. on prediction improving recall; testing effect |
| Personalizing reading | Content relates to the reader; reader sets the pace | "enter your town / job / income", branching, play-pause-scrub, segmented steps | personalisation raises engagement and learning; Mayer's segmenting principle |
| Reducing cognitive load | Overview stays clean, detail is one gesture away | tooltip, tappable diagram regions, hover-linked equation terms, level-of-detail slider for text, link preview cards | Shneiderman's "overview first, zoom and filter, then details-on-demand" |

## Notes on each

**Connecting people and data.** The article is careful about animation: there is "debate amongst
researchers" whether animation in general beats a good static graphic; the supported uses are specific
(transitions, uncertainty, causality, narrative). Person-shaped glyphs were found not to increase empathy;
photographs of people do help interest and recall. On layout: McKenna et al. found readers prefer scroll-
or step-based stories to static ones with no engagement difference between the two; Zhi et al. found
better comprehension with slideshow (stepper) than vertical scroll. Both were desktop studies.

**Making systems playful.** The pattern the survey highlights is the sandbox simulation in
which readers change parameters with no setup (the survey says this works when a system can be modelled in real time "without setup"; "stand-out" is our wording). The article's list of exemplars is long (Boids, t-SNE,
UMAP, particle physics). [Nicky Case](../entities/nicky-case.md) adds the caveat the survey lacks: a rich unguided sandbox (the Neural Network
Playground) was "information overload" for Case as a newcomer to the topic; a sandbox belongs at the end
or must be very simple
([four more patterns](../../raw/interactive-articles/case-2018-four-more-design-patterns.md)).

**Prompting self-reflection.** The mechanism is that the reader has to generate an explanation before
seeing the answer: "Only after readers make their prediction are they shown the actual data." Showing
other readers' guesses did not clearly improve recall. Quizzes work when low-stakes and followed by the
correct answer. Case calls the same move "Place Your Bets" and recommends it as the cheap alternative to
building a simulation, for topics with a clear right answer.

**Personalizing reading.** Two different things live here: content that uses facts about the reader, and
pacing control. Pacing is the one that transfers to every topic: break content into small segments and
let the reader step through them.

**Reducing cognitive load.** See [details on demand](details-on-demand.md).

## What the survey says is not known

- Whether readers actually use interactive elements. The one public data point, from The New York Times,
  was that only a fraction do; other research found readers engage when the interaction is central to the
  message. The NYT suggested designers move away from interactivity; the survey sets that against contrary findings and does not itself say designers over-learned it (an earlier draft of this page claimed so; corrected).
- When interactivity is worth its cost: "More research is needed".
- Effectiveness on mobile, and accessibility for readers with disabilities.

## Using the list when generating from text

A planning step can tag each passage of the source text with at most one affordance (assumption; this
procedure is ours, not the survey's):

- The passage describes a system with parameters or rules -> sandbox or
  [input-output figure](interaction-vocabulary.md).
- The passage states a surprising fact or a trend -> predict-then-reveal.
- The passage is a dense formula, diagram or term-heavy paragraph -> details on demand.
- The passage is a sequence of states -> stepper with one segment per state.
- The passage is about quantities that depend on who the reader is -> personal input.
- None of these -> static text or figure, following Case's "Do & Show & Tell" rule that text is best for
  abstract concepts and graphs for relationships at a glance
  ([2014 patterns](../../raw/interactive-articles/case-2014-explorable-explanations-design-patterns.md)).

## Related

- [Interaction vocabulary](interaction-vocabulary.md)
- [Cost of interactivity](cost-of-interactivity.md)
- [Explorable explanation](explorable-explanation.md)
- [Distill](../entities/distill-pub.md)
