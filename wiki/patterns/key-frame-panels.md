---
title: Key-frame panels
type: pattern
tags: [visual-form, process, animation, comics, motion, reduced-motion, all-formats, action-knowledge, assembly, motor-skills]
sources: [raw/learning-science/tversky-2002-animation-can-it-facilitate.md, raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/learning-science/animation-meta-analyses-and-learner-control.md, raw/static-visual-formats/mccloud-understanding-comics-secondary.md, raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/aesthetics/heer-robertson-2007-animated-transitions.md, raw/aesthetics/webdev-prefers-reduced-motion.md, raw/accessible-and-inclusive-explanations/wai-specs-for-interactive-and-moving-content.md, raw/tooling/manim-ce-readme.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/procedural-instructions/agrawala-2003-step-by-step-assembly-instructions.md, raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md, raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md, raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md, raw/procedural-instructions/de-koning-tabbers-2011-movements-in-dynamic-visualizations.md, raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md, raw/how-to-exemplars/zhuang-2018-ikea-wordless-instructions.md]
updated: 2026-12-03
---
# Key-frame panels

Merges "Key-frame panels instead of animation", "Typed panel sequence", "Eased staged transition",
"Reduced-motion static twin" (both versions) and "Attention-verb vocabulary".

## Intent
Show a process as numbered stills at its conceptually significant states, with a constant frame and the
change highlighted in each, instead of motion. Use motion only where the change itself is the content, and
then as a reader-driven, eased, staged transition with a static twin.

## When to use / when not
- Default for any process, mechanism or algorithm in static, slide and HTML output.
- Add motion (or a scrubber) only when the manner of change is the point (trajectories, timing) or to keep
  the viewer oriented during a transition.
- Video is not a target format; video makers' craft transfers as the choice of frames.

## How it works
1. Cut the process into 3-8 panels at significant states (Tversky: people think of continuous processes as
   discrete steps).
2. Constant frame and layout; mark the changed element (accent, outline); a short text line says what
   changed.
3. Type each cut (McCloud's transitions): action-to-action for procedures, subject-to-subject for message
   passing, aspect-to-aspect for several views of one state; insert moment-to-moment panels exactly where the
   reader could not narrate the gap.
4. If animating: reader-triggered, ease-in/out, about one second per stage, valid intermediate frames,
   object constancy, stage only when needed; borrow attention verbs (indicate, circumscribe, transform,
   lagged reveal) as small CSS transitions.
5. Honour `prefers-reduced-motion`: cut plus emphasis on the changed element, before/after stills, the
   "what changed" line.

## Exemplars
- The Illustrated Transformer uses animation twice in 37 images; the rest are stills
  (https://jalammar.github.io/illustrated-transformer/).
- [Julia Evans](../entities/julia-evans.md)'s comics as stepwise panels (https://jvns.ca/teach-tech-with-cartoons/).
- [Manim](../entities/manim.md)'s animation vocabulary (https://github.com/ManimCommunity/manim).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Reuters draws a two-step harness procedure and a three-step rescue sequence as
  numbered panels with one sentence per step; on a phone the three steps are re-laid out vertically
  ([raw](../../raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md)). Distill GP sets a static three-panel strip (test points,
  covariance matrix, one sample) in a shared colour ramp between interactive figures, and a static kernel figure
  before the interactive one ([raw](../../raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md)). Ciechanowski's GPS signal
  section stacks waveform strips on one shared time axis ([raw](../../raw/exemplar-teardowns/ciechanowski-gps.md)).
- Correction: the rendered Illustrated Transformer has 36 content figures (34 PNG, 2 animated GIF); the count of 37
  above included the author avatar ([raw](../../raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md)).

## Evidence
- Tversky, Morrison and Betrancourt 2002 (read in full 2026-12-03): the early pro-animation results came from
  non-equivalent conditions (more information, or interactivity or prediction only in the animated arm);
  congruence and apprehension principles; continuous events are often conceived as discrete steps, and stills
  allow side-by-side comparison and re-inspection ([animation versus static graphics](../concepts/animation-versus-static-graphics.md)).
  The paper is a narrative review with no pooled effects; it says whether animation beats statics for
  microsteps and timing "is unknown".
- Meta-analyses: small benefit for animation, g = 0.23 [0.12, 0.33] (Berney and Betrancourt 2016); meaningful
  animation g = 0.40 but decorative animation g = -0.05 (Hoffler and Leutner 2007), both as quoted in Noetel et al.
  2022 (read in full). The reviews were not opened; moderator figures on the concept page remain snippet-level.
- Heer and Robertson 2007: simple staging helps; heavy staging hurts; about a second per stage
  ([motion and transition design](../concepts/motion-and-transition-design.md)).
- Comics grammar via secondary sources ([comics grammar](../concepts/comics-grammar-closure-and-transitions.md)).
- [Chartability](../entities/chartability.md)'s 2 s motion ceiling is stricter than Heer-Robertson timings
  ([strand: accessible and inclusive explanations](../syntheses/strand-accessible-and-inclusive-explanations.md)).

## Action knowledge: panels for doing, not only for understanding
Added 2026-12-03 from the procedural, how-to exemplars and motor/tool strands. When the panels are instructions to
perform (assembly, a hand skill, a device), five rules from assembly-instruction research tighten the general recipe
above:
1. **Action diagrams**, not structural ones: show the new part separated from the assembly with arrows or guidelines
   to where it attaches, rather than only the finished state of each step.
2. **One significant part per panel** (fasteners and small parts may come along); **every new part visible** - Agrawala
   et al. call visibility "perhaps the strongest design principle" - and the mode of attachment not hidden by the part.
3. **Every distinct step shown**, repeated operations collapsed after a few full showings ("repeat for each shelf").
4. **Constant viewpoint**; if it must change, make the change easy to follow; stable, physically possible orientations.
5. **Operator viewpoint**: draw or film the hands and work as the performer sees them, especially for complex steps
   ([operator-view demonstration](operator-view-demonstration.md)).

Evidence: generated instructions following these principles were assembled in 10.2 min vs 16.0 (factory) vs 18.9
(hand-drawn), errors 0.5 vs 0.6 vs 1.6, with 10 people per condition; the error gain over the factory set is negligible
([Heiser et al. 2004](../../raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md),
[Agrawala et al. 2003](../../raw/procedural-instructions/agrawala-2003-step-by-step-assembly-instructions.md)).
First-person video improved assembly accuracy (partial eta squared .06 and .08;
[Fiorella et al. 2017](../../raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md)). IKEA opens
the booklet with the finished product, general tips and a parts check before the steps
([note](../../raw/how-to-exemplars/zhuang-2018-ikea-wordless-instructions.md)).

**When motion is the content (narrowed).** For procedures, the case for motion is strongest where the action is a
**human movement** (first aid, knots, origami, as cited by de Koning & Tabbers): then a short clip plus a static twin
of key frames. **Contradiction**: Höffler & Leutner report d = 1.06 for procedural-motor knowledge (5 comparisons);
Berney & Bétrancourt find procedural g = 0.387, not significant (k = 15, video excluded)
([Höffler & Leutner](../../raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md),
[Berney & Bétrancourt](../../raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md),
[de Koning & Tabbers](../../raw/procedural-instructions/de-koning-tabbers-2011-movements-in-dynamic-visualizations.md)).
The page's default (stills) stands for non-human processes and most software steps.

## Generating it from text
Extract the states (before/after pairs) from process verbs; emit a panel list with {state, changed element,
transition type, caption}; check that every gap is narratable (else add a panel). If a transition is
requested, emit a duration token and the reduced-motion alternative together.

## Fits
Static: strip or grid of panels. Slides: one panel per slide or build. Interactive: stepper with optional
eased transition between frames.

## Related patterns
[One new thing per step](one-new-thing-per-step.md) · [One step list, many renders](one-step-list-many-renders.md) ·
[Cast and scene](cast-and-scene.md) · [Small multiples with shared scale](small-multiples-shared-scale.md) ·
[Operator-view demonstration](operator-view-demonstration.md) · [Do-see-fix step](do-see-fix-step.md)
