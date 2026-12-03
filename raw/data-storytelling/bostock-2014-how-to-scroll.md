---
title: How To Scroll
author: Mike Bostock
year: 2014
url: https://bost.ocks.org/mike/scroll/
type: article
accessed: 2026-12-03
fetched: full
---
Access note: first note (2026-12-02) was written from search snippets only. Re-read in full on 2026-12-03 from
the page itself (HTML downloaded with curl). The page is dated 3 November 2014. The rule headings and
all points below now come from the essay; the earlier "(unverified wording)" marks are resolved. The
embedded examples (Huge, Apple Mac Pro, Shark and Minnow, Ted Ligety Sochi preview, Stack, Derek Jeter piece)
were not opened.

## Summary
Five rules for employing scroll-based interaction, written while Bostock was at the New York Times
(his NYT role per Wikipedia; the essay itself says "our preview of Ted Ligety for Sochi 2014" without naming
the paper). It opens: scrolling "is
surprisingly nuanced and easy to break". The rules are headings in the essay.

## Key points
Rule headings, verbatim:
1. Prefer scrolling to clicking.
2. Allow rapid, incremental, reversible scrolling.
3. Provide instantaneous, consistent feedback.
4. Avoid unwanted disruptions.
5. Support standard keyboard controls.

Content of each rule:
1. Scrolling is ubiquitous and almost effortless; clicking a tab or stepper "requires greater deliberation".
   Scrolling suits narrative because it is linear and one-dimensional: a single track, forward or back. It is
   still better not to hide content in the first place (the eye scans faster than scrolling). Beware
   full-screen designs with no scrolling affordance; show partly visible content or an explicit prompt.
2. Two schools: constrain scrolling to fixed positions at content boundaries (swipe-like, relying on guessing
   from wheel events) or keep native scrolling and adapt the display with position-fixed elements and
   scroll-thresholds. He lists the problems of the first (over-sensitivity: one pixel of wheel = one window
   height; queued or dropped swipes; no control of speed; lost scroll bar, keyboard controls and rubber-banding)
   and is "a strong proponent of the second approach". Position-based transitions adapt to scroll speed;
   triggered time-based transitions avoid being stuck mid-transition; either way the reader keeps control.
3. Instant feedback: keep at least some content scrolling normally at all times; do not make everything
   position-fixed (Shark and Minnow keeps text scrolling over the video; the Jeter piece zooms a looped
   animation while text scrolls). Applies to any altered scrolling.
4. Avoid unwanted disruptions: do not autoplay animation or video (especially audio) merely because it
   scrolled into view, since the viewport is far larger than foveal vision; isolate video so it fills the
   viewport, or cue it.
5. At least twelve standard keyboard shortcuts for scrolling; it is fine to override some (e.g. arrows to jump
   between screens) but do not break others, and above all not browser history navigation.

## Short quotes
- "Rapid, incremental, reversible scrolls are more usable than slow, animated swipes."
- "I would rather scroll the page myself than hand-wave a butler to advance the page on my behalf."

## Why it matters for this wiki
These five rules are the acceptance test for any generated scroll-driven page: scroll is the only required
input, every state is reachable both ways at the reader's own speed, something always moves, nothing
hijacks the wheel or autoplays, and the keyboard works. Note the essay is about reader-controlled
scrolling; its first rule is stated against tabs and steppers, which is the origin of the scroller side of
[scroller vs stepper](../../wiki/concepts/scroller-vs-stepper.md).
