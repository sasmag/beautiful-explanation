---
title: "W3C/MDN specifications for interactive and moving content: WCAG 2.2 Understanding 2.3.3, 2.2.2, 2.5.7; ARIA APG Slider Pattern; MDN ARIA live regions"
author: W3C WAI (AG Working Group, ARIA Authoring Practices Task Force); MDN Web Docs contributors
year: n.d. (WCAG 2.2 Understanding documents and APG as current in 2026)
url: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html ; https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html ; https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html ; https://www.w3.org/WAI/ARIA/apg/patterns/slider/ ; https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Guides/Live_regions
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Five reference pages. Read in full: Understanding 2.3.3 (in brief, intent, benefits, examples, sufficient
techniques, key terms) and the APG slider pattern. Read the "In Brief" and SC text of 2.2.2 and the intent of 2.5.7.
Read the live-regions section, implicit-role table and aria-atomic examples of the MDN guide.

## Key points
WCAG 2.3.3 Animation from Interactions (Level AAA):
- SC: "Motion animation triggered by interaction can be disabled, unless the animation is essential to the
  functionality or the information being conveyed."
- Motion animation = "addition of steps between conditions to create the illusion of movement or to give a sense
  of a smooth transition". Essential = removing it would fundamentally change the information and it cannot be
  achieved another way.
- Vestibular reactions: dizziness, nausea, headaches, migraine, possibly bed rest. Parallax is named as typically
  non-essential. Scrolling itself is user-controlled and allowed; added scroll-linked motion is not.
- Ways to meet it: avoid unnecessary animation; a control to turn it off; honour the OS reduce-motion setting.
  Sufficient techniques: C39 (CSS `prefers-reduced-motion`), SCR40 (the same query in JavaScript).
- 2.3.3 covers user-initiated motion; 2.2.2 covers automatic motion; one animation can fail both.
WCAG 2.2.2 Pause, Stop, Hide (Level A): moving, blinking or scrolling information that starts automatically, lasts
more than five seconds and is shown in parallel with other content needs a way to pause, stop or hide it;
auto-updating information likewise (SC text partially read).
WCAG 2.5.7 Dragging Movements (Level AA, new in 2.2):
- "All functionality that uses a dragging movement for operation can be achieved by a single pointer without
  dragging", unless dragging is essential.
- Slider example: clicking/tapping the track moves the thumb; a text input next to the slider is also acceptable.
  Keyboard support alone does not satisfy it (touch users may have no keyboard).
APG Slider Pattern:
- Keys: Right/Up +1 step; Left/Down -1 step; Home = min; End = max; Page Up/Down optional larger steps. Focus sits on
  the thumb.
- Roles/properties: `role="slider"`, `aria-valuenow`, `aria-valuemin`, `aria-valuemax`; `aria-valuetext` when the
  number is not user-friendly (e.g. "Monday", a temperature with unit, "3 minutes of 10"); label via
  `aria-labelledby` (visible label) or `aria-label`; `aria-orientation="vertical"` if vertical.
- Warning: touch-based assistive technology may not generate the key events sliders need; test on touch devices.
MDN live regions:
- `aria-live="polite"` for most updates (announced when the user is idle); `assertive` only for time-critical
  messages because it interrupts; `off` announces only when focus is inside.
- **Establish the region empty first, then update its content** later; content present at insertion is usually not
  announced (role="alert" is the exception in practice).
- `aria-atomic="true"` reads the whole region (e.g. "The set year is: 1990") instead of only the changed fragment.
- Roles with implicit live behaviour: `status` (polite), `alert` (assertive), `log`, `timer`, `progressbar`.
  Announcements are plain text: links and buttons inside are not conveyed as such.
- Example: with polite, quickly moving through a list announces only the final selection.

## Short quotes (optional, each < 40 words)
- 2.3.3 persona: "Stop that extra movement! You are making me so dizzy I cannot concentrate."

## Why it matters for this wiki
These give the exact contracts for the three interactive elements explanations use most: sliders (reactive
documents, explorables), drag handles (2.5.7 requires a click or input alternative) and recomputed outputs (live
regions). Also the precise scope of the motion criterion. Used in
[accessible interactive figures](../../wiki/concepts/accessible-interactive-figures.md) and
[motion and transition design](../../wiki/concepts/motion-and-transition-design.md).
