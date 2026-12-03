---
title: ciechanow.ski - stylesheet and page design of "Mechanical Watch"
author: Bartosz Ciechanowski
year: 2022 (article dated May 4, 2022 on page)
url: https://ciechanow.ski/mechanical-watch/ (CSS: /css/base.css, /css/watch.css)
type: example
accessed: 2026-12-02
fetched: partial
---
## Summary
Read (and re-verified against the downloaded files on a second pass) the two stylesheets and the first screen of text of the article HTML. The WebGL/canvas figures themselves were not rendered, so figure colours are known only from CSS classes and slider styles. (Note: the domain is ciechanow.ski; ciechanowski.me does not resolve.)

## Key points
- Page ground `#F8F8F8` (off-white, not pure white), body text `#444`, headings `#535353`; blue banner `#2052BB` with `#F8F8F8` title.
- Fonts via Google Fonts: body "IBM Plex Sans" (400/500/italic), headings and title "Inter" (variable, optical sizing, weight 600). Inline code: Menlo stack on `#eaeaea` pill.
- Measure: `.article > *` max-width 44rem with 3rem side padding; paragraph/list text `1.2em` with `line-height:1.6em`; paragraphs padded 0.7em top/bottom. Characters per line was not measured.
- Figures sit in `.drawer_container` blocks with per-figure `max-width` (300-600px) - each interactive keeps its natural size, centred in the text column; captions 0.8em, `#555`, centred. Images get a white 15px frame, 10px radius and a 3px `#eaeaea` ring.
- **Semantic colour classes** used in prose: `.color_red #E75B55`, `.color_orange #E48850`, `.color_yellow #d3a832`, `.color_green #6d9c37`, `.color_cyan #4bafa7`, `.color_blue #4590ce`, `.color_violet #ab70b6`, `.color_gray #999`, plus task-specific `.color_turn #D87070` and `.color_pull #738DC2`. Sliders are recoloured to match (`.slider_crown_turn` uses #D87070). I.e. a word in the text and the slider that controls it share one colour: confirmed in the page HTML, where `<span class="color_turn">` appears in prose and `slider_crown_turn` is the class on the matching slider. That the 3D model part uses the same colour remains an inference (assumption; WebGL figures not rendered).
- Sliders: 4px track, 40px circular knob, `#777`, touch-action none; right track at 20% opacity. Large touch target.
- Link colour `#0181eb`, visited `#356082`, underline offset .1em, thickness .06em, 0.15s colour transition.
- Loading state: pulsing "flicker" text (opacity 1 to 0.5, 2 s).

## Short quotes (optional, each < 40 words)
none

## Why it matters for this wiki
Most admired interactive-article site with a very small, readable token set: neutral ground, muted mid-saturation hues (not pure primaries), colour used as a binding between sentence and mechanism. Entity: [bartosz-ciechanowski](../../wiki/entities/bartosz-ciechanowski.md).
