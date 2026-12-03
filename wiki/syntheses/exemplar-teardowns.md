---
title: Exemplar teardowns in a real browser - measured comparison
type: synthesis
tags: [teardown, exemplars, aesthetics, typography, colour, layout, interaction, mobile]
sources: [raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md, raw/exemplar-teardowns/ciechanowski-gps.md, raw/exemplar-teardowns/red-blob-and-distill-hexagons.md, raw/exemplar-teardowns/red-blob-and-distill-a-star.md, raw/exemplar-teardowns/red-blob-and-distill-momentum.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md, raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md, raw/exemplar-teardowns/explainer-blogs-seeing-theory.md, raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md, raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md, raw/aesthetics/ciechanowski-site-css.md, raw/aesthetics/distill-template-css.md, raw/aesthetics/red-blob-games-css.md]
updated: 2026-12-03
---
# Exemplar teardowns in a real browser

This is option (a) of [owner decision](owner-decisions.md) 5. Sixteen pages from nine admired sources were rendered
in headless Chromium on 2026-12-03 at 1280x900 and at 390x844 (phone). Values come from `getComputedStyle`, text and
figure order from the live DOM, and a sample of controls was operated. Where the two disagree, these measurements
replace the CSS-only reading in [explanation-site design teardowns](explanation-site-design-teardowns.md).

Not reached: NYT "You Draw It" (HTTP 403 and a bot wall; see [NYT Graphics](../entities/nyt-graphics.md)). So no
predict-then-reveal exemplar could be measured.

Limits: canvas content (in-figure fonts, 3D part colours) was judged from screenshots, not measured. Controls were
sampled, not all operated. Word counts are page `innerText` and include some UI text. Seeing Theory covers only the
landing page and chapter 1.

## 1. Measured values (desktop, 1280 px)

Abbreviations: cpl = characters per line, median over long paragraphs; col = text column; fig/kw = figures per 1,000
words; ctl/kw = explicit controls per 1,000 words. Controls counted are sliders, buttons, toggles, radios, checkboxes,
selects, and inline action links or buttons in the prose. Dragging and hovering on marks are not counted; "+drag"
marks pages where they matter. Rates are our arithmetic on the counts in the raw notes.

| Page | Body font | Size / leading | cpl | Col | Ground / ink | Colour roles | Figure width (x col) | Captions | fig/kw | ctl/kw |
|---|---|---|---|---|---|---|---|---|---|---|
| [Ciechanowski, Watch](../../raw/exemplar-teardowns/ciechanowski-mechanical-watch.md) | IBM Plex Sans 400; Inter 600 headings | 19.2 / 1.6 | ~72 | 704 | #F8F8F8 / #444 | 14 prose colour classes (490 uses) = part = slider knob; rest pale grey; ochre action links | 0.64 (450 px, 83 of 93) | none (labels in canvas) | 11.5 | 13.7 +drag |
| [Ciechanowski, Engine](../../raw/exemplar-teardowns/ciechanowski-internal-combustion-engine.md) | same | 19.2 / 1.6 | ~72 | 704 | same | 6 `ice_` hues (198 uses), more saturated; red traced curve on grey in plots | 0.64; plots 1.0 | none | 11.7 | 11.0 +drag |
| [Ciechanowski, GPS](../../raw/exemplar-teardowns/ciechanowski-gps.md) | same | 19.2 / 1.6 | ~71 | 704 | same | 33 classes + 36 inline colours; time knob = "our clock" red | 0.6-1.0; 2 full-bleed black bands | none | 6.4 | 11.5 +drag |
| [Red Blob, Hexagons](../../raw/exemplar-teardowns/red-blob-and-distill-hexagons.md) | Iowan Old Style serif; Avenir Next headings | 20 / 1.5 | ~70 | 660 | white / rgb(51,51,51) | q green, r blue, s magenta across prose, code, figure; chrome one red | 0.3-0.8, often floated | 7, short labels | 4.1 | ≥5.3 +hover |
| [Red Blob, A*](../../raw/exemplar-teardowns/red-blob-and-distill-a-star.md) | same | 20 / 1.5 | ~71 | 660 | same | frontier, neighbors, reached, cost_so_far, start, goal bound across prose, code, icons, canvas | 1.0; pairs and triples 0.5 / 0.33 | 13, titles above | 7.0 | 8.9 +drag |
| [Distill, Momentum (2017)](../../raw/exemplar-teardowns/red-blob-and-distill-momentum.md) | Georgia; Hoefler Text headings | 20 / 1.55 | ~66 | 648 | white / rgba(0,0,0,.8) | orange path on grey-blue contours; focus terms black, rest #AAA | 1.4-1.5 (hero 984 px) | 13 px grey sans, beside or above, swatches | 2.0 | n/c (custom SVG sliders) +drag |
| [Distill, Gaussian processes (2019)](../../raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md) | system sans | 16.96 / 1.7 | ~79 | 704 | white / rgba(0,0,0,.8) | magenta samples; pink-purple index ramp shared across panels | 1.0; hero full-bleed | 13 px grey sans, below, explain encoding and how to operate | 1.6 | 2.6 +8 handles |
| [Pudding, Pockets](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md) | Publico Text | 17 / 1.7 | ~66 | 640 | pale blue rgb(231,238,248) / rgb(40,40,40) | women red, men yellow over 80 blue-grey outlines; boxed word tags | 1.0 sticky; 1.4-1.6 tool and grid | none noted | ~1.5 | 5.5 |
| [Pudding, Wiki death](../../raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md) | Atlas Grotesk 300 | 21 / 1.7 | ~49 | 560 | grey rgb(233,233,233) / rgb(63,63,63) | one purple accent on near-black and grey | 1.3-2.3 (sticky full width) | italic notes, in-chart callouts | ~1.7 | ~1.3 |
| [Reuters, drone rescue](../../raw/exemplar-teardowns/data-journalism-reuters-drone-rescue.md) | Newsreader Text | 20.93 / 1.5 | ~66 | 660 | white / rgb(64,64,64) | yellow step circles on grey-and-white drawings | tiers 1.0 / 1.4 / 1.8 | 14.24 px #666; numbered step sentences on the art | 1.6 | 1.6 (header only) |
| [samwho, Load balancing](../../raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md) | Seravek / Gill Sans stack; serif headings | 18.67 / 1.5 | ~77 | 748 | white / warm near-black | 77 inline term chips with icon, coloured as in the simulation | 1.0 (all) | none | 9.2 | 22.0 |
| [samwho, Hashing](../../raw/exemplar-teardowns/explainer-blogs-samwho-hashing.md) | same | 18.67 / 1.5 | ~80 | 748 | same | murmur3 green vs stringSum orange in chips, lines and cells | 1.0; full-bleed asides | none | 5.3 | 15.6 (excl. 32-bit hero) |
| [Alammar, Illustrated Transformer](../../raw/exemplar-teardowns/explainer-blogs-alammar-illustrated-transformer.md) | Helvetica | 18 / 1.4 | ~105 | 940 | white / rgb(34,34,34) | q purple, k orange, v blue, x green in prose and figures | 0.44-1.0 (raster) | 18, 15.3 px #999 | ~8.6 | 0 |
| [Seeing Theory, ch. 1](../../raw/exemplar-teardowns/explainer-blogs-seeing-theory.md) | Assistant | 18 / 1.4 | ~50 | 435 | pale blue panel / black | theory blue, observed green, named in the prose | fixed side panel 1.6 | none | n/m | n/m (6 buttons, 8 drag bars, 10 cards) |
| [Parable of the Polygons](../../raw/exemplar-teardowns/explainer-blogs-ncase-polygons.md) | generic sans-serif | 22 / 1.36 | ~72 | 800 | #EEE / black | yellow triangles, blue squares; colour only in figures | 0.3-1.0 inline; playables 1.3x on full-bleed dark bands | none (bold centred instruction lines) | 19.0 | n/c (in iframes) +drag |
| [Setosa, Markov chains](../../raw/exemplar-teardowns/explainer-blogs-setosa-markov-chains.md) | Lato 300 | 18 / ~1.2 | ~104 | 1000 | white / rgb(34,34,34) | one d3 hue per state, prose silent | 1.0 | none | ~5.3 | 14.5 |

Word counts for Wiki death (about 2,300) and Alammar (about 4,200) come from the teardown script's output, not from the
raw notes; n/m = not measured, n/c = not countable from the DOM.

## 2. Phone (390 px)

| Handling | Pages | Result |
|---|---|---|
| Keep text size, shrink vector figures to the column | Ciechanowski (19.2 px, ~35 cpl, figures 352 px), samwho (18.67 px, 36-45 cpl), A*, GP | usable; side-by-side GPS views get small (352x211) |
| Font scales with the viewport | Red Blob (13.9 px, 47-61 cpl) | usable, small text; hexagons overflows (one 2,079 px SVG group) |
| Separate narrow artboards | Reuters (18.17 px, ~43 cpl; callouts restacked) | best observed |
| Stack and re-grid | Pockets (16 px, ~39 cpl, 80-card grid to 2 columns) | usable |
| Raster figures scaled | Alammar (figures at 0.39x, 20 px labels at about 8 px) | labels barely legible |
| Desktop figure widths kept | Momentum (figures 900-984 px on 390) | horizontal overflow; hero and slider cropped |
| Split screen kept | Seeing Theory (text column 133 px, ~20 cpl) | not usable |
| No responsive viewport | Polygons, Setosa (scaled to about 0.35-0.375x) | text at 6-8 px |

## 3. Shared traits

1. **Reading measure.** 14 of 16 pages have a median of 49-80 characters per line. The well-set pages cluster at
   66-80. The two outliers are Alammar (~105) and Setosa (~104).
2. **Leading 1.5-1.7.** 12 of 16 pages. The four below 1.5 are Alammar and Seeing Theory (1.4), Polygons (1.36) and
   Setosa (about 1.2).
3. **Body size about 17-22 px on desktop** on every page (Distill GP is the smallest at 16.96 px).
4. **Near-white ground.** No page sets body text on a dark ground. Dark appears only in bands: the GPS constellation,
   the Polygons playables, the Seeing Theory landing page. Tinted grounds exist (Pockets pale blue, Wiki death grey,
   Seeing Theory pale blue panel, Polygons #EEE).
5. **Colour-coded vocabulary** appears in some form on 14 of 16 pages. There are three strengths. (a) Inline chips
   with icon: samwho. (b) Coloured words matching the figure: Ciechanowski, Red Blob, Alammar, Seeing Theory,
   Pockets' boxed tags, GP and Momentum captions. (c) Colour only in the figures, consistent across views, with the
   prose silent: Polygons, Setosa. The two news pieces (Wiki death, Reuters) use an accent but no bound vocabulary.
6. **Grey context, few strong hues.** Context is pale grey and focus is coloured in Ciechanowski, the Engine plots,
   Momentum, Pockets, Wiki death and Reuters.
7. **The instruction sits in the sentence above the figure, not in a caption.** This holds for Ciechanowski, Red Blob,
   samwho, Polygons (as a bold centred line), Setosa, Pockets and Wiki death (a bold closing sentence naming the next
   measure). Distill GP and the Momentum hero are the exceptions.
8. **A recurring text-figure unit.** A sentence names the coloured parts and ends with a colon, then the figure, then
   a paragraph that says what to see. Ciechanowski starts that paragraph with "Notice" 25, 9 and 21 times;
   samwho and Setosa ask "did you notice"; Polygons reacts ("Daaaaang").
9. **Sequence driven by contrast or failure.** A naive version fails visibly and motivates the next step:
   Ciechanowski (all three), Momentum, samwho hashing (return 0, then stringSum), Setosa (coin flips versus a sticky
   chain), Polygons. A* and samwho load balancing add one change per run on the same scene.
10. **No predictions, recall questions or self-explanation prompts on any of the 16 pages.** Interaction is
    vary-and-watch, run-and-watch, step or scrub time, select-and-see, or scroll to the next state. The nearest
    things to a reader task are GPS's clock-bias figures (find the one value where all circles meet), Pockets'
    object test and Polygons' "what happens?" lines, which ask the reader to observe, not to commit first.
11. **Minimal frames.** Most figures have no frame at all, and none of the raw notes records a gradient (not
    checked systematically). samwho uses a 1 px hairline with a 16 px radius. Wiki death sets its scroll steps on
    soft-shadowed cards.

## 4. Real differences (no single rule)

- **Serif or sans body.** Five pages use a serif body (Red Blob twice, Momentum, Pockets, Reuters) and eleven use sans.
  Both groups include the most admired pages.
- **Figure width relative to the column** runs from 0.3x to 2.3x, in four strategies:
  (a) every figure at column width (samwho, A*, GP, Setosa);
  (b) narrower than the column, centred or floated (Ciechanowski 0.64x, hexagons 0.3-0.8x, Alammar 0.44-1.0x);
  (c) wide break-outs at 1.4-1.6x (Momentum, Pockets, Reuters, Seeing Theory's side panel);
  (d) full-bleed bands reserved for the hero or the main experiment (GPS, GP hero, Polygons playables, Wiki death's
  sticky chart). Newsrooms name width tiers (Reuters: 660 / 930 / 1,200 px).
- **Control density** runs from 0 (Alammar) to 22 per 1,000 words (samwho load balancing), in three clusters: static
  or newsroom, 2.6 or fewer (Alammar, Reuters, Wiki death, GP); moderate, 5-9 (Pockets, hexagons, A*); high, 11-22
  (Ciechanowski, samwho, Setosa).
- **Figure density** is a separate axis. Distill, Pudding and Reuters show 1.5-2 figures per 1,000 words. Ciechanowski
  Watch and Engine, Alammar, samwho load balancing and Polygons show 8.6-19. Alammar shows that high figure density
  works without any controls.
- **Captions.** Seven pages have none (three Ciechanowski, two samwho, Polygons, Setosa). Red Blob uses short titles.
  Distill captions explain the encoding and, in GP, how to operate. Alammar's captions carry simplification notes.
  Reuters writes numbered step sentences onto the art.
- **Untouched state.** samwho hashing grids start in their end state. samwho load-balancing simulations wait for play.
  Setosa and Polygons animate from load or wait for a drag.
- **Openings.** Some open with the finished object or a working demo (Ciechanowski three times, A*, the GP hero,
  samwho's heroes). Others open with a puzzle (Momentum), a relatable frustration or yardstick (Pockets, Wiki death),
  a story premise (Polygons) or an event (Reuters). Reference and textbook pages open with scope or a definition
  (hexagons, Seeing Theory, Setosa, Alammar).
- **Endings.** A sandbox (GP's constrained kernel playground, samwho load balancing, Polygons, Setosa); a reflective
  close without a recap (Ciechanowski); Q&A on trade-offs (A*); a methods box (Pudding); next steps (Alammar, Seeing
  Theory); a quote (Reuters).
- **Scroll.** There is one sticky sequence per Pudding essay (3 and 6 steps), placed early, followed by stacked figures.
  Seeing Theory has a fixed panel switched by scroll. The other pages, Reuters included, have no scroll-driven
  graphics.

## 5. Where the teardowns contradict the wiki

| Wiki claim | What was measured | Changed on |
|---|---|---|
| One reserved accent colour per view | Ciechanowski shows up to five part hues at once on grey; Pockets uses two accents. One accent holds in Momentum, Wiki death and the Engine plots | [accent on grey](../patterns/accent-on-grey.md) |
| At most 4-5 bound hues per page | Watch uses 14 prose colour classes, GPS 33 classes plus 36 inline colours; about five are visible at once | [colour-coded vocabulary](../patterns/colour-coded-vocabulary.md), [semantic colour binding](../concepts/semantic-colour-binding.md) |
| Coloured words pass the text-contrast gate | Ciechanowski's prose hues reach only 2.1-3.5:1 on #F8F8F8 (computed); Alammar's captions (#999) 2.7:1 on white | [colour for explanation](../concepts/colour-for-explanation.md) |
| Prediction is the interaction both camps endorse; Polygons' "what happens?" as an exemplar | No prediction prompt on 16 of 16 pages; Polygons asks the reader to observe, not to commit. "You Draw It" not reachable | [predict, then reveal](../patterns/predict-then-reveal.md), [open questions](open-questions.md) 1.6 |
| "The prose above says exactly what to do" | GP puts instructions in captions; the Momentum hero has only a question caption | [input-output figure](../patterns/input-output-figure.md) |
| A concrete hook as the default opening | Holds on roughly half; reference and textbook pages open with scope or a definition | [concrete hook](../patterns/concrete-hook.md) |
| Mobile: "wide figures reflow, not shrink" | Admired interactive pages shrink vector figures to the column and stay usable; only Reuters reflows; Momentum does neither | [page layout and figure-width ladder](../concepts/page-layout-and-figure-width-ladder.md), [page system from tokens](../patterns/page-system-from-tokens.md) |
| Distill tokens: 14-16 px root, leading 1.6 | Two template generations: 2017 Georgia 20/31 px with figures at 1.5x; 2019 system sans 16.96 px/1.7 with figures at 1.0x | [typography](../concepts/typography-for-long-form-reading.md), [Distill](../entities/distill-pub.md) |
| Ciechanowski: 44rem column, per-figure max-width 300-600 px (from CSS) | Confirmed and made precise: 44rem = 704 px; 83 of 93 Watch figures at 450 px (0.64x); figures shrink to 352 px on a phone while text stays 19.2 px | [page layout](../concepts/page-layout-and-figure-width-ladder.md) |
| Ciechanowski: 3D parts share the prose colours (assumption) | Confirmed in rendered figures (Watch date section) | [semantic colour binding](../concepts/semantic-colour-binding.md) |
| Butterick's leading ceiling of 1.45 | 12 of 16 admired pages set 1.5-1.7 | [typography](../concepts/typography-for-long-form-reading.md) |
| Inter, system fonts and rounded cards as "AI look" tells | Ciechanowski's headings are Inter, Distill 2019's body is a system stack, samwho frames have a 16 px radius. A single element alone does not signal the look; that the combination and uniformity do is an assumption | [distributional convergence](../concepts/distributional-convergence-and-the-ai-look.md) |
| Annotate the finding with a headline on every figure | Explorables put the finding in the "Notice ..." sentence, not on the figure; Engine plot titles name the quantity. Newsrooms annotate on the figure | [annotate the finding](../patterns/annotate-the-finding.md) |
| Seeing Theory: formula after the experiment | Chapter 1 puts the formula before the experiment | [Seeing Theory](../entities/seeing-theory.md) (entity already corrected) |
| Illustrated Transformer: 37 images | 36 content figures (34 PNG, 2 GIF) plus the author avatar | [key-frame panels](../patterns/key-frame-panels.md) |

## 6. Consequences for the generator (derived; assumption until tested)

1. **Reproduce the rhythm, not the WebGL.** The transferable parts are the sentence-colon-figure-"Notice" unit, colour
   binding across prose and figure, failure-driven sequencing, the instruction above the figure, and action links.
   Pages 55,000-75,000 px tall with 62-93 custom WebGL scenes each are not a target.
2. **Static first sits at the newsroom end of control density.** [Owner decision](owner-decisions.md) 2 (one or two
   interactive elements per page) gives about 1-2 controls per 1,000 words for a 1,000-2,000-word text. That matches
   Reuters, Wiki death and Distill GP, not Ciechanowski or samwho. Figure density can still be high, as Alammar
   shows with 36 static figures.
3. **Default tokens** derived from these measurements are proposed on
   [page system from tokens](../patterns/page-system-from-tokens.md#default-token-set-derived-from-the-teardowns).
4. **Learning prompts are our addition, not the exemplars' practice.** The admired pages earn their reputation without
   prediction or recall prompts. Whether adding them improves learning on such pages is untested here. The
   experiment measures learning separately from liking ([owner decision](owner-decisions.md) 1), so it can test it.

## 7. Research to plan: learning success

The most admired pages lack every prompt the learning-science pages recommend, and the project scores comprehension.
The questions below need reading or our own test before the contested defaults (open question 1.6) are set.
Candidate sources are leads to search, not checked references.

1. **Has any admired explorable or visual essay been tested for comprehension?** Search for evaluations of
   explorable explanations, Distill-style articles and scrollytelling against a static or text control. Start from
   the reference lists of Hohman et al. 2020 ([reactive document](../concepts/reactive-document.md)) and the
   [learner control evidence](../concepts/learner-control-and-interactivity-evidence.md) page.
2. **Does a prediction step inside an interactive figure beat vary-and-watch on the same figure?** Read Kim,
   Reinecke and Hullman (CHI 2017) in full (identified only from a reference list so far,
   [prediction before reveal](../concepts/prediction-before-reveal.md)). Search predict-observe-explain studies with
   simulations.
3. **Does text-figure colour matching measurably help?** Search for experiments on colour coding in multimedia
   learning (signaling, split attention, eye tracking). This is already an open question on
   [strand: aesthetics](strand-aesthetics.md).
4. **Do measure, leading and body size affect comprehension or only legibility and preference?** Search for
   line-length and screen-reading comprehension studies.
5. **Own test (no reading needed).** In the build-and-test experiment ([owner decision](owner-decisions.md) 5c), render
   one text twice: Ciechanowski-style vary-and-watch, and the same page with one prediction prompt. Score both with
   the 3-5 comprehension questions and, separately, on clarity and beauty.
