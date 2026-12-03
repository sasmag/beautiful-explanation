---
title: A Ukrainian soldier severed his own foot to survive. Then came a dramatic rescue - browser teardown
author: Max Hunder, Vitalii Hnidyi and Mariano Zafra (Reuters Graphics)
year: 2026 (published Oct. 23, 2026 on the page)
url: https://www.reuters.com/graphics/UKRAINE-CRISIS/DRONE-RESCUE/znvngmqxzpl/
type: example
accessed: 2026-12-03
fetched: full
---
## Summary
Rendered in headless Chromium (Playwright, 1280x900 and 390x844), measured with `getComputedStyle`, text and
DOM structure read from the live page, the header control clicked. Chosen from the Reuters Graphics index
(https://www.reuters.com/graphics/) as its most explanatory recent story: a news narrative of one soldier's
evacuation by a heavy-lift drone, carried by three annotated Illustrator graphics (rendered with ai2svelte:
image artwork with HTML text labels on top), a three-clip video header, an inline video and photographs.
No scrollytelling: every graphic is a static figure in the flow, between paragraphs. Shown here for
contrast with the Pudding essays: a wire-service explanation of a mechanism (how the rescue worked)
inside a story of a person.

## Key points
- **Header as a three-frame story.** Above the headline: a 660x88 SVG route line labelled "15 km" with a
  small drawing of the drone carrying the soldier, and three looping clips (220px squares) labelled
  Takeoff / Flight / Landing. Clicking "Flight" highlighted that label in yellow and moved the drone marker
  along the line (screenshot). Each clip has its own alt text.
- **Graphic 1, the machine, annotated** (930px, wider than the 660px text column). The heavy-lift drone
  with Vlasenko hanging below in a yellow harness; point labels on the parts ("Battery", "Electric winch");
  three numbered callouts in yellow circles: (1) "A Ukrainian heavy-lift drone, the Ayudag-6, was adapted
  to evacuate a wounded soldier." (2) "An earlier drone delivery brought Vlasenko a harness." (3) "Three
  Vampire drones escorted the rescue drone to distract Russian drones." A circled detail notes "Vlasenko
  lost both feet after being wounded in a Russian drone attack." Callout sentences are complete sentences
  with the key phrase in bold (e.g. "A Ukrainian heavy-lift drone,", "a harness", "Three Vampire drones
  escorted"; read from the screenshot and the 700 weight of the label span).
- **Graphic 2, the procedure in two steps** (930px): (1) the evacuation triangle harness, front view, with
  arrows showing how it tightens; (2) a small drone side view with a box around the winch, enlarged below
  to show Vlasenko clipped to the carabiner. Labels: Harness, Rescue drone, Drone frame, Electric winch,
  Carabiner.
- **Graphic 3, the event in three steps** (1200px, the widest element): (1) the damaged boilerhouse with
  Vlasenko at its base, (2) the drone on the ground and lifting him (curved arrow up, with a circular inset
  that plays the real footage), (3) the drone flying off to the right carrying him. Numbered yellow circles
  and one-sentence captions per step.
- **Long text alternatives.** Each illustration has a screen-reader description of about 690-730
  characters that walks through the numbered parts ("Annotated three-step illustration of ... In step 1,
  ...").
- **Graphics placed after the paragraph that needs them.** Graphic 1 follows the paragraph that states the
  rescue; graphic 2 follows "a strange harness and a phone with instruction videos saved"; graphic 3
  follows "zoomed up to a height of 70 metres (230 ft)".
- **Verification flagged in the prose:** "Vlasenko's story of his ordeal and rescue was corroborated by the
  Ukrainian military and video footage from a camera mounted on the drone that saved him, although Reuters
  could not independently verify all elements of his account."

## Measurements
- Ground white. Body text Newsreader Text 400, 20.93px / 31.39px (1.5), `rgb(64,64,64)`, column 660px,
  about 66 characters per line, 20.93px between paragraphs (one line-height's worth of font size).
- Headline Knowledge 700, 51.2px / 51.2px (line-height 1.0), `rgb(64,64,64)`, 660px; section heads (h2)
  Knowledge 700, 32.67px / 37.57px, 63px above, 11px below. Byline and dateline Knowledge 14.24px
  `rgb(102,102,102)`.
- Photo captions Knowledge 14.24px `rgb(102,102,102)` with credit in capitals ("REUTERS/Vitalii Hnidyi").
- Illustration labels: Knowledge 16px / 18px, weight 300 for part names, 400-700 for callouts, colour
  `rgb(64,64,64)`; step numbers 21px weight 900 in yellow circles (screenshot).
- Links in prose: text colour, underlined with a 1px `rgb(102,102,102)` line.
- Widths: text 660px; figures 660px (video), 930px ("wide": graphics 1 and 2, photo pair 2x463px), 1200px
  ("wider": graphic 3). Graphics carry 6 units of vertical margin (`fmy-6` class).
- Controls: 3 header buttons, video pause and sound toggles; 10 `<video>` elements. No sliders, no hover.
- Document height about 9,000px at 1280px; about 1,900 words of page text including footer.
- Mobile 390x844: body 18.17px / 27.25px, about 43 characters per line, headline 30.4px. The Illustrator
  graphics switch to separate narrow artboards: callouts stacked above and below the drawing and the
  three-step graphic re-laid out vertically (screenshots); photos stack; no horizontal overflow.

## Structure
- **Opening move:** the three-clip header showing the rescue itself, then a headline in two sentences
  (ordeal, then turn), then a lede on the most extreme moment ("he came to a terrifying conclusion: To
  survive, he needed to amputate his only remaining foot"), then "He survived." as a one-line paragraph,
  then the rescue in one paragraph and its significance ("the first known aerial drone rescue of a soldier,
  Ukrainian commanders said").
- **Sequence:** lede and nut graf -> graphic 1 (the machine and the three facts that made the rescue
  possible) -> context of the "kill zone" and the verification note -> video teaser and inline video quote
  -> "'I no longer had either of my legs'" (the injury, chronological) -> photos -> "A giant new heavy-lift
  drone" (why other evacuations failed; the drone's capacity: "can lift up to 90 kg for up to 25 km") ->
  "Dangling from a big black insect" (harness delivery, graphic 2; the rescue, graphic 3; escort and
  suppression) -> landing -> a closing quote.
- **How each figure is introduced:** not by a pointer sentence ("see below") but by placement: the
  paragraph before states the event, the graphic then shows how it worked, with its own numbered captions.
- **Where interaction appears and what it asks:** only in the header (pick a phase) and in video controls.
  The explanation itself is static.
- **How it ends:** on the soldier's own words about his fear during the flight ("I was afraid of falling
  into the water, because I can't swim."), then credits for video and editing.

## Short quotes (optional, each < 40 words)
- "Three Vampire drones escorted the rescue drone to distract Russian drones."

## Why it matters for this wiki
Confirms [annotate the finding](../../wiki/patterns/annotate-the-finding.md) (numbered full-sentence
callouts on the artwork), [key-frame panels](../../wiki/patterns/key-frame-panels.md) (two-step and three-step
illustrations), [layered figure description](../../wiki/patterns/layered-figure-description.md) (long alt
text per graphic), [black-box zoom](../../wiki/patterns/black-box-zoom.md) in miniature (boxed winch
enlarged), [concrete hook](../../wiki/patterns/concrete-hook.md) and
[flagged simplifications and sources](../../wiki/patterns/flagged-simplifications-and-sources.md) (what
could not be verified is stated). Strongly supports the static-first position
([static-first visual storytelling](../../wiki/concepts/static-first-visual-storytelling.md)): the only
interaction is optional. Confirms the ai2html/ai2svelte workflow described for the desk (separate artboards
per screen width). Silent on [predict, then reveal](../../wiki/patterns/predict-then-reveal.md) and on any
reader task. Note the yellow of the harness and the yellow of the step circles: one accent colour on a
grey-and-white drawing ([accent on grey](../../wiki/patterns/accent-on-grey.md), assumption that the match is
deliberate).
Entity: [Reuters Graphics](../../wiki/entities/reuters-graphics.md).
