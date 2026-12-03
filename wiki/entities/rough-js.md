---
title: Rough.js
type: entity
tags: [tooling, hand-drawn, svg, canvas, single-file]
sources: [raw/tooling/rough-js-readme.md]
updated: 2026-12-02
---
# Rough.js

Preet Shihn's library for "graphics with a hand-drawn, sketchy, appearance" (under 9 kB, MIT). Draws lines, curves, arcs, polygons, circles, ellipses and SVG paths onto Canvas or SVG; fill styles hachure, solid, zigzag, cross-hatch, dots, dashed; knobs `roughness`, `bowing`, `hachureGap`, `hachureAngle`.

Use: wrap a normal shape in `rough.svg(svg).rectangle(...)` and get a sketchy equivalent. Works from a CDN in one HTML file. Excalidraw uses it for its sketchy look (secondary sources; the README shows Excalidraw only as a sponsor; unverified in Excalidraw docs). tldraw and Excalidraw are whiteboard apps whose scene JSON an LLM could emit, but I did not verify their formats.

See [hand-drawn style](../concepts/hand-drawn-style.md).
