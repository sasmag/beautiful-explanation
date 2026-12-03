---
title: Motivation, macro and micro
type: concept
tags: [visual-math-craft, motivation, hooks, sequencing, sanderson, strogatz]
sources: [raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/sanderson-2023-some3-results.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/strogatz-2015-physics-today-qa.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/motor-tool-and-behaviour/sheeran-harris-epton-2014-risk-appraisals-meta-analysis.md, raw/motor-tool-and-behaviour/peters-ruiter-kok-2013-threatening-communication.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md]
updated: 2026-12-03
---
# Motivation, macro and micro

[Grant Sanderson](../entities/grant-sanderson-3blue1brown.md) splits "motivation" - the first of
his four judging criteria - into two different jobs (raw/visual-math-craft/sanderson-2022-some2-results.md):

- **Macro**: why should I give this piece my attention at all? (the hook)
- **Micro**: why is *this* idea being introduced *now*? (every step)

His framing of how it relates to clarity: motivation determines how much attention the reader
grants; clarity determines how fast it is spent.

## Macro: a catalogue of hook types
Each observed in a contest entry he singled out.

| Hook type | Example | Works when |
|---|---|---|
| Familiar phenomenon, usual explanation fails | pitch of an approaching plane falls - and it is not the Doppler effect | readers hold a ready-made explanation (see [misconceptions first](misconceptions-first.md)) |
| Application already in the reader's hands | how a phone stitches a panorama | the mechanism is non-trivial and hidden |
| "Nerd-snipe" puzzle | prisoners-and-hats riddle | audience enjoys puzzles for their own sake |
| Striking pattern that begs a question | last digits of 2^10, 2^100, 2^1000 line up - is that convergence? | the pattern can be shown at a glance |
| Three-way choice with a counter-intuitive answer | which path does a ball take when the rope is released? | a definite answer exists ([prediction before reveal](prediction-before-reveal.md)) |
| History: who struggled with this | history of calculus; the learner's own confusion is validated | the topic has a reputation for difficulty |
| One pattern behind several famous results | diagonalisation, halting problem and other paradoxes share a shape | readers know at least two of the results |
| Active role | reader writes a "random" sequence and the page tests it | the medium allows input |
| Existing interest outside the subject | Wordle as a way into information theory | something is in the zeitgeist |

Rules he attaches:
- Keep it short. He names over-philosophising in introductions as his own past mistake; broader
  themes belong at the end.
- Use an example, not a promise. A statement that the topic is important or beautiful is not a hook.
  [Steven Strogatz](../entities/steven-strogatz.md) makes the same point from the other side:
  insisting on beauty to someone who does not see it does not help.
- The same idea in [Nicky Case](../entities/nicky-case.md)'s words: show what made you care.

## Micro: templates for introducing an idea
1. **Intuition before expression.** Describe and visualise what the formula will say before
   showing it, so it "arrives only once it's articulating something that already exists".
2. **Desired properties first.** List what a generalisation ought to satisfy, then derive the
   object from the wish list (extending the factorial to non-integers).
3. **Flawed attempt, then repair.** Most obvious approach -> its flaw -> next approach -> its flaw
   -> the real construct. Sanderson's example is an article on automatic differentiation; the
   general form is the [rediscovery path](rediscovery-path.md).
4. **Wrong turns with reasons.** Show the dead ends and justify each next step by a general
   problem-solving principle, not by hindsight.
5. **Question in the reader's head.** Order sections so each ends on the question the next one
   answers (assumption: our generalisation; cf. Case's "therefore and but").

The micro test for a draft: for every definition, symbol, formula or diagram, can the reader say
what problem it was brought in to solve? If not, it is "handed down".

## Why it matters: the empathy argument
Strogatz, in a 2015 Physics Today interview (read 2026-12-03): when the audience does not appreciate the question,
the answer will not move them however clearly it is explained; he calls it "a matter of empathy"
(raw/visual-math-craft/strogatz-2015-physics-today-qa.md; page read 2026-12-03).

## Limits
- Hooks are audience-relative: a puzzle hook that works for enthusiasts does nothing for someone
  who needs the result for work ([audience-specific explanation](audience-specific-explanation.md)).
- One contest entry was praised although it barely motivated its problem, because its real subject
  was something else (the habit of keeping a "backburner problem")
  (raw/visual-math-craft/sanderson-2023-some3-results.md). The criterion applies to what the piece is actually about.

## Generating it from text
From the source text extract: the phenomenon or application that the topic explains; any common
wrong explanation; any surprising number or pattern. Choose one hook type from the table by what
was found and by the stated audience; render it as the first screen or slide in under roughly ten
percent of the piece (assumption: our budget, the sources say only "short"). Then, for each later
idea, generate the one-line "because we now need..." bridge and drop ideas for which none exists.

## Motivating action, not only attention (added 2026-12-03)

The hooks above win attention for an idea. When the goal is that people **do** something, the action-knowledge strands
add a constraint: a "why" (consequences, risk) moves intention more than behaviour, and works only beside a "how" and a
"you can". Raising risk appraisals alone moved behaviour by d = .23; with response efficacy and self-efficacy raised as
well, .45 ([Sheeran, Harris & Epton 2014](../../raw/motor-tool-and-behaviour/sheeran-harris-epton-2014-risk-appraisals-meta-analysis.md));
threat had a behaviour effect only under high efficacy ([Peters, Ruiter & Kok 2013](../../raw/motor-tool-and-behaviour/peters-ruiter-kok-2013-threatening-communication.md)).
A "cost of getting it wrong" hook therefore needs a concrete behaviour and an efficacy element close by
([intention-behaviour gap and persuasion](intention-behaviour-gap-and-persuasion.md), [self-efficacy](self-efficacy.md)).
Tutorials add a micro-level rule: deliver visible results early and often, so each step motivates the next
([Diataxis](../../raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md)).
