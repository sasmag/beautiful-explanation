---
title: Animation versus static graphics (congruence and apprehension)
type: concept
tags: [learning-science, animation, static-graphics, small-multiples, tversky, congruence, apprehension]
sources: [raw/learning-science/tversky-2002-animation-can-it-facilitate.md, raw/learning-science/animation-meta-analyses-and-learner-control.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md]
updated: 2026-12-02
---
# Animation versus static graphics

Animation and video are not target formats for this wiki. This page records what the research
says we give up, and what replaces it.

## Tversky, Morrison & Betrancourt (2002): "Animation: can it facilitate?"

[Barbara Tversky](../entities/barbara-tversky.md) and colleagues reviewed the studies claiming
that animated graphics teach better than static ones and found the claim unsupported at the time:

- Where animation won, the two conditions were **not informationally equivalent** - the animation
  showed more (e.g. intermediate states the static version omitted), or the animated condition
  also included interactivity or prediction, each of which helps on its own.
- Two principles for any effective graphic:
  - **Congruence** - the structure and content of the graphic should correspond to the structure
    and content of what is to be understood. Change over time *looks* congruent with animation.
  - **Apprehension** - the graphic must be accurately perceived and appropriately conceived.
    Animation often fails here: too fast, too much moving at once, gone before it is understood.
- People tend to think of continuous processes as **sequences of discrete steps**. A series of
  stills matches that mental structure, and lets the eye compare states side by side - which an
  animation makes impossible because the earlier state has vanished.
- **Interactivity** - stopping, replaying, controlling speed, zooming, changing viewpoint - may
  overcome animation's problems.
- Animation remains useful for other jobs, such as keeping the viewer oriented during a
  transition or reorientation.

(Definitions paraphrased from excerpts; see the raw note.)

## What later meta-analyses found

| Study | Scope | Result |
|---|---|---|
| Hoffler & Leutner 2007 | 26 studies, 76 comparisons | d = 0.37 for animation; 0.40 when representational; 0.76 for realistic video-based |
| Berney & Betrancourt 2016 | 140 comparisons | g = 0.226; larger with audio commentary (0.336), system pacing (0.309), no accompanying text (0.883) |
| Castro-Alonso et al. 2019 | 82 effect sizes | g = 0.23 |
| Ploetzner et al. 2021 | - | animation better when the *specifics of change* must be learned: simple features g = 0.340, complex g = 0.647 |

So the 2002 scepticism was partly overturned: there is a small average advantage, concentrated
where **motion itself is the content** (how a mechanism moves, a trajectory, a procedure of
hand movements). Whether these comparisons meet Tversky's equivalence standard could not be
checked (unverified). Tversky's "interactivity fixes it" is not clearly borne out either:
system-paced animation did at least as well in Berney & Betrancourt.

Strength: several meta-analyses agree on "small positive, heavily moderated".

## The transient-information explanation

[Cognitive load theory](cognitive-load-theory.md) names the cost: animation is *transient*; the
viewer must hold earlier frames in working memory to relate them to the current one. Static
sequences externalise that memory.

## Design implication: static and stepped substitutes

For each thing an animation would show, pick the congruent static form:

| Content | Substitute |
|---|---|
| Process with discrete stages | numbered panels / small multiples, same viewpoint, one change per panel, change highlighted |
| Continuous motion or trajectory | one image with ghosted intermediate positions and a motion arrow; onion-skin |
| Change of a quantity over time | a time axis - plot it instead of animating it |
| Cause-effect chain | arrows on a single diagram, numbered in order |
| Before / after | two aligned panels, or an interactive toggle or slider wipe |
| Motion that *is* the content (gait, gear meshing, a wave) | reader-driven scrubber over key frames; scroll-linked stepping |
| Transition between two layouts | the one place a short tween earns its keep: object constancy |

Rules that carry over from the research:

1. **Choose the key frames deliberately.** The stills should be the states at which something
   conceptually changes, not evenly spaced samples.
2. **Hold the frame constant** across panels so that only the content changes.
3. **Mark the change** in each panel ([signaling](signaling-and-contiguity.md)).
4. If motion is used at all on an interactive page, make it **reader-driven and reversible**
   (scrub, step back), never auto-playing, and keep the previous state visible or recoverable.
5. Slide builds are stepped stills by construction - use builds, not slide transitions.

Related: [progressive construction](progressive-construction.md),
[static-first visual storytelling](static-first-visual-storytelling.md),
[segmenting](segmenting-and-pre-training.md).

## Disagreement with craft sources

The visual-math strand ([Grant Sanderson](../entities/grant-sanderson-3blue1brown.md) and
others) rests on animation, and its practitioners would say continuous transformation carries
insight that stills cannot - e.g. watching a linear map deform a grid. That is exactly the
"motion is the content" case in which the meta-analyses also favour animation. The research
does not say animation is bad; it says it is unnecessary for stage-like processes and risky
when uncontrolled.
