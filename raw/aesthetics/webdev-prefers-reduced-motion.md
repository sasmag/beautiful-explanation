---
title: prefers-reduced-motion - Sometimes less movement is more
author: Thomas Steiner (web.dev)
year: n.d.
url: https://web.dev/articles/prefers-reduced-motion
type: article
accessed: 2026-12-02
fetched: partial
---
## Summary
Read the introduction (what the media query does and why). Code samples not read.

## Key points
- `prefers-reduced-motion` detects the OS setting asking to minimise motion.
- Some users get motion sickness from parallax scrolling, zooming effects and similar; a motion-reduced variant should be offered.
- The page also describes motion-triggered vestibular spectrum disorders and says scrolling animations can trigger them (second pass).
- Browser support listed from Chrome 74, Firefox 63, Safari 10.1 (as printed on page).

## Short quotes (optional, each < 40 words)
none

## Why it matters for this wiki
Any scrollytelling or animated-transition output must have a reduced-motion path; for explanation this means each animated step needs a static equivalent, aligning with [animation-versus-static-graphics](../../wiki/concepts/animation-versus-static-graphics.md).
