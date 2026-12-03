---
title: Manim Community Edition README
author: ManimCommunity (forked from Grant Sanderson's 3b1b/manim)
year: 2026
url: https://github.com/ManimCommunity/manim
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
README (first 5 kB) plus reference-manual index of animation classes.

## Key points
- "An animation engine for explanatory math videos"; creates "precise animations programmatically", as in 3Blue1Brown videos; ManimCE is the community-maintained fork, recommended over 3b1b/manim for docs and maintenance.
- Python; scenes composed of Mobjects and animations (Create, Write, FadeIn, Transform, Indicate, Circumscribe, Flash, LaggedStart ...). Reference list seen: indication animations such as Indicate, Circumscribe, Flash, FocusOn are attention-guiding primitives.
- Output is video; stills via last-frame/image render flags are background knowledge (unverified here). Needs Python, Cairo and a LaTeX install (unverified: the README only says dependencies must be installed and points to the docs). README confirms the fork from 3b1b/manim, created by Grant Sanderson.

## Why it matters for this wiki
Not a target format, but its vocabulary (transform one figure into the next, indicate/circumscribe) is a catalogue of attention devices reusable as CSS/JS transitions. See [grant-sanderson-3blue1brown](../../wiki/entities/grant-sanderson-3blue1brown.md).
