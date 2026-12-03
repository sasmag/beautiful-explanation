---
title: Manim (ManimCE)
type: entity
tags: [tooling, animation, math, python]
sources: [raw/tooling/manim-ce-readme.md]
updated: 2026-12-02
---
# Manim and ManimCE

"An animation engine for explanatory math videos", created by [Grant Sanderson](grant-sanderson-3blue1brown.md); ManimCommunity maintains the recommended fork. Python scenes of Mobjects and animations (Create, Write, FadeIn, Transform, LaggedStart, Indicate, Circumscribe, Flash, FocusOn).

Video is not a target here. Relevant parts: (1) the **vocabulary of attention and change**: transform figure A into B, indicate, circumscribe, reveal in sequence, which map to CSS/JS transitions and [progressive construction](../concepts/progressive-construction.md); (2) a scene's last frame can be a static figure (background knowledge, unverified); (3) needs Python, Cairo and LaTeX, so it is not portable to a single HTML file. For browser-native analogues see [JSXGraph and Idyll](jsxgraph-and-idyll.md); the Motion Canvas TypeScript analogue was not evaluated beyond its README stub (unverified).
