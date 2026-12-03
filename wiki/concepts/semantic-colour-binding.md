---
title: Semantic colour binding between text and figure
type: concept
tags: [colour, signaling, text-figure, interactive, aesthetics]
sources: [raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/3b1b-manim-palette-and-site.md, raw/aesthetics/wilke-color-in-dataviz.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/red-blob-and-distill-hexagons.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md]
updated: 2026-12-03
---
# Semantic colour binding

**Definition.** One concept, one colour, everywhere: the same hue marks the term in a sentence, the mark in the figure, the symbol in the equation and the control that changes it. The reader learns the mapping once and can then read prose and picture as one object. This is an applied form of [signaling](signaling-and-contiguity.md).

**Documented practice.**
- Ciechanowski's stylesheet defines colour classes for inline text (`color_red #E75B55`, `color_blue #4590ce`, `color_violet #ab70b6`, ...) and recolours sliders per concept (`.slider_crown_turn #D87070`, `.slider_crown_pull #738DC2`). Turning the crown vs pulling it are two actions, each with a persistent hue ([raw](../../raw/aesthetics/ciechanowski-site-css.md)). Text-to-slider binding is confirmed in the Mechanical Watch HTML (`color_turn` spans in prose, `slider_crown_turn` on the slider); that the 3D model part uses the same colours was inferred from the CSS and is now confirmed in the rendered figures: in the Watch date section the minute wheel, cannon pinion, driving gear and hour wheel carry the colours of their words and the slider is red for the red part, with the rest of the movement pale grey ([Watch teardown](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md)). In GPS the time slider's knob is the red of "our clock" in the prose ([GPS teardown](../../raw/exemplar-teardowns/ciechanowski-gps.md)).
- 3Blue1Brown's tooling exposes a named colour constant per hue and shade, so scripts can bind a symbol to a colour once (BLUE, YELLOW, RED ...); that equations are coloured by symbol is common in his videos (assumption from viewing knowledge, not verified in the files read) ([raw](../../raw/aesthetics/3b1b-manim-palette-and-site.md)).
- Measured on other admired pages (2026-12-03, [exemplar teardowns](../syntheses/exemplar-teardowns.md)): Red Blob Games binds the hexagon coordinates q, r, s in prose, code and figure and gives instructions by colour ("Try the same for q (green) and s (purple)"); A* binds frontier, neighbors, reached, start and goal by colour and inline icon. samwho sets 77 inline term chips with an icon in the simulation's colours. Alammar colours q, k, v and x in prose and figures. Pudding Pockets sets "women" and "men" as boxed tags in the figure colours, so the prose is the legend. Setosa and Polygons keep colours consistent across views but never name them in the prose. 14 of the 16 measured pages bind colour in some form.
- Wilke warns of the failure side: too many colours cannot be matched to a legend; use at most 3-5 and direct labels.

**Rules.**
1. Bind only things that *recur*; a one-off gets no colour.
2. Max 4-5 bound colours visible at once; reserve grey for context. Ciechanowski exceeds a per-page cap (14 prose colour classes in Watch, 33 plus 36 inline colours in GPS) but shows at most about five in one figure, so the budget is per view; a page-level cap is a soft limit (our reading of the measurements).
3. Define the binding at first appearance (coloured word next to the coloured mark), never in a separate legend alone.
4. Keep the binding stable across figures, sections and, for courses, across lessons.
5. Colour is redundant with a second cue (label, position, shape), see [colour for explanation](colour-for-explanation.md).
6. Do not reuse a bound hue for emphasis or links.

**Generating it from text.** Step 1: list the key terms the text uses repeatedly. Step 2: assign hues in token form (`--c-force`, `--c-mass`). Step 3: wrap the first and subsequent mentions in `<span class="c-force">`, render the figure from the same token. A linter can check that every figure colour appears in the text and vice versa.

**Open.** No controlled study in this strand measures the benefit of colour-matching beyond the multimedia-signaling literature in [signaling and contiguity](signaling-and-contiguity.md).
