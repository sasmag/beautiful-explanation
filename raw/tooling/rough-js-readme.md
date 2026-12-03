---
title: Rough.js README
author: Preet Shihn
year: 2026
url: https://github.com/rough-stuff/rough
type: docs
accessed: 2026-12-02
fetched: full
---
## Summary
README of the hand-drawn graphics library underlying Excalidraw's look (README shows Excalidraw as a sponsor logo only; secondary sources say Excalidraw uses Rough.js for rendering; not confirmed in Excalidraw docs).

## Key points
- "Create graphics with a hand-drawn, sketchy, appearance." Under 9 kB. MIT.
- Primitives: line, curve, arc, polygon, circle, ellipse, SVG path. Targets Canvas (`rough.canvas`) and SVG (`rough.svg`).
- Fill styles: hachure (default), solid, zigzag, cross-hatch, dots, dashed, zigzag-line. Options: roughness, bowing, stroke, strokeWidth, fill, fillWeight, hachureAngle, hachureGap.
- Install via npm or unpkg; ESM/CJS/IIFE bundles. About 21.5k GitHub stars at fetch time.

## Why it matters for this wiki
Gives a drop-in "sketch" aesthetic: signals "draft/model, not precise data", which suits flagged simplification (see wiki). Works in a single HTML file via CDN.
