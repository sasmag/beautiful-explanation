---
title: Responsive scrollytelling best practices
author: Russell Samora, credited as Russell Goldenberg when the filenames were set (The Pudding)
year: 2017
url: https://pudding.cool/process/responsive-scrollytelling/
type: article
accessed: 2026-12-02
fetched: full
---
Access note: first pass read the article text (dated April 2017) from its source repository (pudding.cool
was not reachable then); on 2026-12-03 the live page was re-read and all key points, the three quotes and
the closing pointer to Tony Chu's OpenVis talk were confirmed. Source repository: github.com/the-pudding/responsive-scrollytelling, files
src/html/partials/story/intro.hbs and content.hbs. Embedded example links and demo graphics were not
rendered, so the examples the article points to are not listed here.

## Summary
A practitioner's post on what to do with a scroll-driven story on small screens. It answers three
questions: when to start designing for mobile, whether to keep the scroll-driven graphic on mobile or
replace it with a stack of static charts, and which technical habits avoid the common breakages.

## Key points
- When to start on mobile: first or second, as long as it is planned from the beginning. Mobile-first
  forces the piece down to necessities and makes desktop the enhanced version; desktop-first allows bigger
  ideas, acceptable if there is a plan for scaling down.
- "To scroll or stack?" Two recommended mobile options:
  - Keep it scrolly: same behaviour for everyone, possibly with less flair. Justified when the transitions
    are meaningful, e.g. change over time or spatial movement.
  - Stack it: replace the scroll-driven graphic with a series of stacked charts. Better when performance
    would suffer from many animations; when the steps are understood equally well or better as stand-alone
    charts; when mobile needs a different chart type altogether; or when development time is the constraint
    (a static chart or image is quicker to build and debug on deadline).
- Two options he does not recommend:
  - Stepper: same function, but the reader must click through; the move to scrollytelling was to stop
    forcing clicks to reveal content.
  - Swipe/tap: works, but overrides default scrolling and browser behaviour.
- Technical practices:
  - Do not use the CSS unit vh for step heights: mobile browsers show and hide their toolbars while
    scrolling, which changes the viewport height and shifts the triggers. Compute pixel heights from
    window.innerHeight on load and resize.
  - Keep CSS media queries and JavaScript in sync with matchMedia and a single breakpoint flag.
  - Separate chart set-up from chart drawing, so a resize updates the chart instead of rebuilding it.
  - Rethink every mouse interaction for touch: limit them or put them into visible UI elements, because
    stray touches happen while scrolling. He removes hover events and replaces them with fixed text or
    annotation.
  - Pacing: what feels fine on desktop can be tiring on mobile. Keep it short: a few steps to hook the
    reader and make the point, then stop. He refers to Tony Chu's OpenVis talk for the reasoning.

## Short quotes
- "The most important reason to preserve the scroll is if the transitions are truly meaningful, and not
  just something to make it pop."
- "Whether scrollytelling increases interest and comprehension is up for debate, but it doesn't hide
  content."
- "I err on the side of short and sweet. A few steps to grab the user and make your point and then
  you're out."

## Why it matters for this wiki
It gives an explicit decision rule for degrading a scroll-driven explanation into static panels, which is
the same decision a generator must take when the target is slides or a static page instead of interactive
HTML: if each step stands alone as a chart, emit the stack. It also lists failure modes (vh units, hover
on touch, fatigue) that a generated page should avoid by construction.
