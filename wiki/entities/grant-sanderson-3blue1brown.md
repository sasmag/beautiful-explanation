---
title: Grant Sanderson / 3Blue1Brown
type: entity
tags: [person, visual-math-craft, video, animation, manim, process]
sources: [raw/aesthetics/3b1b-manim-palette-and-site.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/sanderson-2021-some1-announcement.md, raw/visual-math-craft/sanderson-2021-some1-results.md, raw/visual-math-craft/sanderson-2023-some3-results.md, raw/visual-math-craft/sanderson-2017-essence-of-calculus-ch1.md, raw/visual-math-craft/sanderson-2016-essence-of-linear-algebra-preview.md, raw/production-processes/sanderson-dwarkesh-interview-making-videos.md, raw/production-processes/3blue1brown-faq.md]
updated: 2026-12-02
---
# Grant Sanderson / 3Blue1Brown

Maker of the YouTube channel 3Blue1Brown: mathematics lessons in which, as far as it makes sense,
every statement is accompanied by a programmatically generated diagram or animation. Per the
introduction to his 2023 award lecture: Stanford graduate in mathematics and computer science
(2015), then content work at Khan Academy, then the channel full time; recipient of a JPBM
Communications Award. He wrote the animation library [Manim](manim.md) and released it as open source; a
community fork (Manim Community) exists. With James Schloss he ran the
[Summer of Math Exposition](summer-of-math-exposition.md).

For this wiki he matters less as an animator than as the explainer who has said most explicitly
what he checks for. Video is not one of our target formats; nearly all of his stated principles
are independent of it.

**How we read him.** The site 3blue1brown.com was unreachable from the research session. All
material comes from caption transcripts in the public repository github.com/3b1b/captions
(raw files), two of them read in full. No video was watched, so nothing here describes his visual
style at first hand.

## Principles, with where they are developed

| Principle | Short form | Page |
|---|---|---|
| Clarity needs a completion test like rigour has | binary checklist for pedagogy | [Pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md) |
| Motivation at two scales | hook the lesson; justify every idea | [Motivation, macro and micro](../concepts/motivation-macro-and-micro.md) |
| Concrete to abstract | instances one layer down, then the rule | [Concrete before abstract](../concepts/concrete-before-abstract.md) |
| Rediscoverable derivations | "you could have invented it"; discovery fiction | [Rediscovery path](../concepts/rediscovery-path.md) |
| Core ideas get diagrams; visuals come first | inside-out drawing of formulas | [Draw it from the inside out](../concepts/draw-it-from-the-inside-out.md) |
| Question before instruction | productive failure; pause and ponder | [Problem before instruction](../concepts/problem-before-instruction.md) |
| Good for whom? | no general-audience optimum; content is king | [Audience-specific explanation](../concepts/audience-specific-explanation.md) |
| Honest hand-waving | flag simplifications; no "obviously" | [Flagged simplification](../concepts/flagged-simplification.md) |

## Process observations
- **Topic selection is the filter.** He learns widely and makes a video only when there is a
  "cool thing to show", usually a different perspective - his "zeroth law".
- **Visual prototype before script**, at least sometimes: the zeta-function video grew out of an
  image he had not anticipated.
- **First drafts are abstract-first** and get restructured; he says this of every draft.
- **Series design**: *Essence of linear algebra* (2016) and *Essence of calculus* (2017) are
  short, "binge-watchable" sequences that aim at the intuition layer only and say so; released
  daily at launch.
- **Self-criticism he has voiced**: over-philosophising introductions; background music that
  competes with technical content; rarely getting viewers to attempt problems.
- **On tools**: programmatic animation is justified when the picture depends on loops, conditions
  or parameters; he admits having "walked myself into a certain corner" stylistically and tells
  others not to assume they need it.

## Works used as exemplars here
- *Essence of calculus*, chapter 1 - area of a circle as a route to integral and derivative.
- *Essence of linear algebra* preview - numeric versus geometric understanding.
- Riemann zeta / analytic continuation video and the Fourier transform video - as described by him
  in the 2023 lecture.
- Wordle video - an existing craze as vehicle for information theory (his description).

## Influences he names
Steve Strogatz, James Gleick and Matt Parker are named at the start of the 2023 lecture as
"personal heroes" and earlier recipients of the same award who inspired him to start; the Feynman Lectures for flagged simplification;
Michael Nielsen for an anecdote on text-and-diagram collaboration and, as "a friend", for the term
discovery fiction; Manu Kapur's productive-failure study. See
[Steven Strogatz](steven-strogatz.md), [Richard Feynman](richard-feynman.md),
[Michael Nielsen](michael-nielsen.md).

## Gaps
His podcast interviews with other explainers (started alongside SoME1), written FAQ and blog
posts, and long-form interviews were not accessible. His visual conventions (colour, pacing,
transformation of one object into another, the "pi creature" characters) are not documented here.

## Production and LLM comments (strand: production-processes)
The FAQ and a podcast transcript were read after the note above was written. Process: animations laid on a
timeline, voiceover recorded, editing about a day; Manim clips are edited together in conventional
software; advice "avoid pointless animations", each movement purposeful and reinforcing narration
([FAQ note](../../raw/production-processes/3blue1brown-faq.md)). He reports LLM code assistants failing on
his animation code because output must be judged visually
([interview note](../../raw/production-processes/sanderson-dwarkesh-interview-making-videos.md)).

## Colour system in manim (aesthetics strand)
manim's config defines five shades A-E per hue (BLUE_C #58C4DD, GREEN_C #83C167, YELLOW_D #F4D345, GOLD_C #F0AC5F, RED_C #FC6255 ...), greys #DDDDDD-#222222 and background `#333333`; layout gaps 0.1 / 0.25 / 0.5 / 1.0 units. The 3blue1brown.com site uses Source Serif 4, Figtree and Sometype Mono. See [colour for explanation](../concepts/colour-for-explanation.md) and [raw note](../../raw/aesthetics/3b1b-manim-palette-and-site.md).
