---
title: Scroller vs stepper
type: concept
tags: [data-storytelling, navigation, scrollytelling, stepper, slides, evidence]
sources: [raw/data-storytelling/tse-2016-why-we-are-doing-fewer-interactives.md, raw/data-storytelling/goldenberg-2017-responsive-scrollytelling.md, raw/data-storytelling/interactivity-and-scrolling-debate-secondary.md, raw/data-storytelling/mckenna-2017-visual-narrative-flow.md, raw/data-storytelling/zhi-2019-linking-and-layout.md, raw/data-storytelling/bostock-2014-how-to-scroll.md, raw/data-storytelling/vallandingham-2015-so-you-want-to-build-a-scroller.md, raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md]
updated: 2026-12-02
---
# Scroller vs stepper

Both present an explanation as an ordered sequence of states of one graphic, each with a short text. They
differ in the input that advances the sequence:

- **Scroller**: the reader scrolls; steps trigger as text passes a line ([Scrollytelling](scrollytelling.md)).
- **Stepper**: the reader clicks or taps "next" (buttons, numbered dots, arrow keys, swipe). A slide deck is
  a stepper.

## The practitioners' verdict: scroll

- **Tse (NYT)**: steppers are first on his list of things the desk does less. Readers "weren't getting to
  all of the content".
- **Goldenberg (The Pudding)**: does not recommend steppers. The move to scrollytelling was "to get away
  from forcing the user to click to reveal content"; scrolling "doesn't hide content". He also advises
  against swipe/tap because it overrides default browser behaviour.
- **Bostock**: rule one of "How To Scroll" is to prefer scrolling to clicking (unverified wording).
- Even the form's best-known critic, Kosara, wrote that he prefers scrolling to step-by-step clicking
  (search summary, unverified).

The argument is about **attrition**: each required click loses readers; scrolling is what they do anyway.

## The case for steps

Zan Armstrong, "Why choose? Scrollytelling & Steppers" (search summary, unverified wording):

- Steppers give "very clear context and very explicit navigation": the reader sees how many steps there
  are and where they are.
- The author controls the timing of each transition, so animation between steps is crisp: it is discrete
  and triggered, not smeared across a scroll gesture.
- Annotations are easier to tailor per step.
- The cost of the click can be small if clicking is "central and natural to the experience".
- Hybrids are possible: add to one form the affordances it lacks (chapter navigation on a long scroll;
  she cites Kennedy Elliot's wish to hybridise the two).

Vallandingham treats both as "guidance systems" for moving a reader through views and wrote tutorials for
each ([note](../../raw/data-storytelling/vallandingham-2015-so-you-want-to-build-a-scroller.md)).

## What the studies found

| Study | Compared | Result | Caveat |
|---|---|---|---|
| McKenna et al. 2017 | static, stepper, scroller variants | Readers preferred either over static; no engagement difference between the two (via Hohman et al.) | Desktop only; paper not read directly |
| Zhi, Ottley, Metoyer 2019 | vertical scroll vs slideshow; text-chart linking on/off | Comprehension significantly better with slideshow; linking raised engagement; slideshow + linking best for recall | Desktop; abstract-level only |

So the controlled evidence does **not** support the practitioners' preference on comprehension; if anything
it leans towards steps. The two are not in direct conflict: studies measure people who were paid to finish;
newsrooms observe who gives up (assumption). Field data on completion by format was not found in this
strand.

## Reconciling

What both sides want is the same three properties:

1. No content is lost if the reader never presses anything.
2. The reader always knows where they are and how much is left.
3. Each transition is clean, reversible, and at the reader's pace.

A scroller gets 1 for free and must work for 2 and 3 (progress cue, complete per-step states). A stepper
gets 2 and 3 for free and fails 1 unless the steps are also laid out in the page.

## Decision rule for generated explanations

- **Web page for unknown readers**: scroller, or simply a stack of static steps. Add a light progress cue.
- **Presented live, or slide deck requested**: stepper; that is what slides are. The Zhi et al. result says
  nothing is lost.
- **Small screens**: The Pudding's starter ships both a `Scrolly` helper and a slider with edge-of-screen tap
  navigation "especially useful for swipe/slide stories", so the swipe/tap story format is in use there
  despite Goldenberg's 2017 reservation
  ([note](../../raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md)).
- **In both cases** author the content once as an ordered list of steps
  ([Steps as data](steps-as-data.md)); the input method is then a rendering choice. Keyboard arrows can
  advance a scroller step by step, which gives a hybrid at little cost (assumption).
- Link the step text to the marks it mentions; that helped in the one study that tested it.

## Related

- [Scrollytelling](scrollytelling.md), [Static first](static-first-visual-storytelling.md)
- [Narrative visualisation design space](narrative-visualization-design-space.md) (interactive slideshow)
- [Progressive construction](progressive-construction.md)
