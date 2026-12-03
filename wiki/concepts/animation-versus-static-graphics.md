---
title: Animation versus static graphics (congruence and apprehension)
type: concept
tags: [learning-science, animation, static-graphics, small-multiples, tversky, congruence, apprehension]
sources: [raw/learning-science/tversky-2002-animation-can-it-facilitate.md, raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/animation-meta-analyses-and-learner-control.md, raw/learning-science/sweller-2019-cognitive-load-theory.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md, raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md, raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md, raw/procedural-instructions/de-koning-tabbers-2011-movements-in-dynamic-visualizations.md, raw/motor-tool-and-behaviour/ashford-bennett-davids-2006-observational-modeling-meta-analysis.md, raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md]
updated: 2026-12-03
---
# Animation versus static graphics

Animation and video are not target formats for this wiki. This page records what the research
says we give up, and what replaces it.

## Tversky, Morrison & Betrancourt (2002): "Animation: can it facilitate?"

[Barbara Tversky](../entities/barbara-tversky.md) and colleagues reviewed the studies claiming
that animated graphics teach better than static ones and found the claim unsupported at the time (read in full on 2026-12-03; a narrative review with no
pooled effect sizes):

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
- Animation remains useful for other jobs, such as real-time reorientation in time and space (the
  abstract's wording); they also suggest it may suit qualitative aspects of motion and "microsteps"
  (exact sequence and timing), while saying whether it beats statics there "is unknown".
- Concrete studies behind the verdict (see the raw note): Baek & Layne's dashed-line speed animation
  beat a static *table*, so nothing follows about animation; Byrne et al. found algorithm animation
  no better than making predictions with static graphics; Palmiter & Elkerton found animation users
  faster in training but slower at test and worse after a week than text users.
- Design advice from the paper: animations should "lean toward the schematic and away from the
  realistic", be annotated (arrows, highlighting), and be learner-controllable. They add that arrows
  on a static diagram can indicate sequence and direction of motion, so clever statics "may be just
  as effective".
- The authors flag one counter-case to the discrete-steps claim: for atomic analog substeps such
  as turning gears, mental animation may itself be analog (Schwartz & Black 1996).

(Definitions are now taken from the paper's own text, not excerpts.)

## What later meta-analyses found

| Study | Scope | Result |
|---|---|---|
| Hoffler & Leutner 2007 | 26 studies, 76 comparisons | d = 0.37 for animation; 0.40 when representational (g = 0.40, k = 59, confirmed in Noetel et al. 2022); **g = -0.05 (k = 17) when merely decorational**; 0.76 for realistic video-based (snippet) |
| Berney & Betrancourt 2016 | 61 studies (Noetel) / 140 comparisons (snippet) | g = 0.23 [0.12, 0.33] (confirmed in Noetel et al. 2022); moderators 0.336 (audio), 0.309 (system pacing), 0.883 (no accompanying text) are snippet-level |
| Castro-Alonso et al. 2019 | 82 effect sizes | g = 0.23 |
| Ploetzner et al. 2021 | - | animation better when the *specifics of change* must be learned: simple features g = 0.340, complex g = 0.647 |

Noetel et al. (2022) summarise the three animation reviews (Berney & Betrancourt 2016, Hoffler &
Leutner 2007, Kaushal & Panda 2019) as "small benefits from adding animations ... and only if they
communicated meaning". So the 2002 scepticism was partly overturned: there is a small average advantage, concentrated
where **motion itself is the content** (how a mechanism moves, a trajectory, a procedure of
hand movements). Whether these comparisons meet Tversky's equivalence standard could not be
checked (unverified). Tversky's "interactivity fixes it" remains a hypothesis: see
[interactivity evidence](learner-control-and-interactivity-evidence.md).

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

## Human movement and procedural-motor knowledge

Added 2026-12-03 from the procedural and motor strands. Whether animation helps more when the content is **how to move
or handle something** is contested:

- Hoffler & Leutner 2007 (26 studies, 76 comparisons; abstract): overall d = 0.37; realistic video 0.76; **procedural-motor
  knowledge d = 1.06** (CI 0.72-1.40) ([note](../../raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md)).
  Per Berney & Betrancourt, that category rested on 5 comparisons.
- Berney & Betrancourt 2016 (full text): overall g = 0.226; **procedural g = 0.387, not significant** (k = 15, CI about
  -0.15 to 0.92); no evidence that the effect varies by knowledge type. They attribute the difference to more studies,
  excluded video studies, other outcome coding and a procedural category mixing cognitive and motor procedures
  ([note](../../raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md)).
- De Koning & Tabbers 2011 cite studies where dynamic beat static for **human movement** (first aid, origami, knot-tying)
  and van Gog et al.'s claim that dynamic visualisations help mainly for human, not mechanical, movement; they call the
  mirror-neuron explanation plausible but speculative ([note](../../raw/procedural-instructions/de-koning-tabbers-2011-movements-in-dynamic-visualizations.md)).
- Demonstrations change the **form** of a movement much more than its **outcome**: observational modelling effects
  0.77 on movement dynamics vs 0.17 on movement outcome ([Ashford et al. 2006](../../raw/motor-tool-and-behaviour/ashford-bennett-davids-2006-observational-modeling-meta-analysis.md), abstract).
- **First-person** video of an assembly improved accuracy over third-person (partial eta squared .06 and .08; one task,
  immediate test) ([Fiorella et al. 2017](../../raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md)).

Working position (our synthesis): for hand movements and body movements, a **reader-controlled video or key-frame
sequence from the performer's viewpoint** is the default; for stage-like procedures (assembly steps, software states)
the static and stepped substitutes above remain adequate. Neither form delivers the outcome without practice and
feedback ([modelling examples and demonstrations](modelling-examples-and-demonstrations.md),
[knowledge-types hub](knowledge-types-for-explanation.md)).

## Disagreement with craft sources

The visual-math strand ([Grant Sanderson](../entities/grant-sanderson-3blue1brown.md) and
others) rests on animation, and its practitioners would say continuous transformation carries
insight that stills cannot - e.g. watching a linear map deform a grid. That is exactly the
"motion is the content" case in which the meta-analyses also favour animation. The research
does not say animation is bad; it says it is unnecessary for stage-like processes and risky
when uncontrolled.
