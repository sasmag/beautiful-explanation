---
title: The Pudding
type: entity
tags: [publication, visual-essay, scrollytelling, process, tools]
sources: [raw/data-storytelling/goldenberg-2017-responsive-scrollytelling.md, raw/data-storytelling/goldenberg-2017-how-to-implement-scrollytelling.md, raw/data-storytelling/pudding-scrollytelling-sticky.md, raw/data-storytelling/scrollama-readme.md, raw/data-storytelling/davis-2020-pitching-a-visual-essay.md, raw/data-storytelling/pudding-svelte-starter-and-process-secondary.md, raw/production-processes/pudding-pitching-gendered-descriptions.md, raw/production-processes/pudding-how-to-make-dope-shit-part-3.md, raw/production-processes/storybench-pudding-structures-stories.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md]
updated: 2026-12-03
---
# The Pudding

The Pudding (pudding.cool) describes itself as "a digital publication that explains ideas debated in
culture with visual essays" (footer text in a post read from its repository). For this wiki it matters
because it publishes its process: how-to posts, its code starter, its scroll library, and accounts of its
editorial decisions. Most of what this strand knows about the mechanics of
[scrollytelling](../concepts/scrollytelling.md) comes from here.

## Process posts read

| Post | What it gives |
|---|---|
| "How to implement scrollytelling with six different libraries" (Russell Goldenberg/Samora, Jan 2017) | Definition of scrollytelling vs scrolljacking; the scroll-to-trigger + fixed-graphic pattern |
| "Responsive scrollytelling best practices" (Goldenberg, Apr 2017) | Scroll or stack on mobile; no steppers; no `vh`; replace hover with annotation; keep it short |
| "Easier scrollytelling with position sticky" (Elaina Natario and Russell Samora, June 2018) | Pin the graphic with CSS; side-by-side and overlay layouts |
| "The Courage (and Disappointment) of Pitching a Visual Essay" (Erin Davis) | What gets accepted and rejected, with the editors' feedback |

Goldenberg's byline now reads Russell Samora (same person; the file names keep "goldenberg"). Ilia Blinderman's
three-part "Making Internet Things" (data, design, storytelling; headings "How to Make Dope Shit") was read on
2026-12-03. Still not read: "An Introduction to Scrollama.js"; "Continue, Pivot, or Put it Down"; the pitch
guidelines.

## How they work, as documented

- **Finding first.** A pitch with a good hook was turned down because the data did not yield "a stronger
  narrative" ([Finding before form](../concepts/finding-before-form.md)). Rejections come with considered
  feedback (Davis).
- **Long gestation.** Davis's accepted essay took a year from idea to publication, as a freelance side
  project, with an illustrator.
- **Copy in a document.** Text is written in Google Docs as ArchieML and pulled into the build
  ([Steps as data](../concepts/steps-as-data.md)).
- **A starter for every story.** The SvelteKit template bundles what recurs: a `Scrolly` helper, a
  swipe/tap slider, label-overlap handling, a motion-preference toggle, screen-reader-only text, static
  builds.
- **Scroll, with restraint.** Preserve the scroll-driven graphic only where "the transitions are truly
  meaningful"; otherwise stack static charts. Mobile is planned from the start.
- **Open tooling.** [Scrollama](scrollama.md) grew out of the library comparison.

## Positions worth noting

- Against steppers and against swipe/tap in 2017 (Goldenberg), while the current starter ships a
  slider-with-tap helper "especially useful for swipe/slide stories". Practice appears to have broadened
  (assumption; no post explaining the change was found).
- Agnostic about effectiveness: "Whether scrollytelling increases interest and comprehension is up for
  debate, but it doesn't hide content."

## Exemplars (URLs from the Scrollama README and Davis's post; the first two opened on 2026-12-03, see Teardown)

- "Women's Pockets are Inferior": https://pudding.cool/2018/08/pockets/
- "Life After Death on Wikipedia": https://pudding.cool/2018/08/wiki-death/
- Davis's essay on gendered physical descriptions in about 2,000 books (2020; process post: https://pudding.cool/process/pitching-gendered-descriptions/)

## Teardown (2026-12-03)

Two essays rendered and measured in a real browser (1280x900 and 390x844):
[pockets](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md) (Diehm and Thomas, 2018) and
[wiki-death](../../raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md) (Samora, 2018).

- **Scroll, then stack.** Each has exactly one sticky scroll sequence (3 and 6 steps) near the top, where
  the transitions carry the argument (grey crowd -> accent averages -> overlay; one person -> one death ->
  all deaths -> comparison events). Everything after it is stacked figures with light controls (click an
  object, filter, highlight, show more, annotation toggle). This matches Goldenberg's advice above.
- **One or two accent colours on grey.** Pockets: women red, men yellow, 80 pockets pale blue-grey, and the
  words "women" and "men" boxed in the figure colours. Wiki-death: one purple for callouts and comparison
  events, data in near-black and grey.
- **Typography differs per essay**, no single house text style: Publico 17px / 1.7 at 640px (about 66
  characters) on pale blue; Atlas Grotesk light 21px / 1.7 at 560px (about 49 characters) on light grey.
  Figures run 1.0x (scroll graphic in pockets) to 2.3x the text column (full-width sticky chart in
  wiki-death).
- **Reader's questions as headings** ("What about back pockets?"), anticipated objections answered in the
  prose, methods at the end with data or code links.
- **Accessibility move:** pockets offers a "jump ahead to the final state" link before its scroll sequence.
- **Absent:** prediction prompts, recall questions, reader inputs beyond selection.

## Related

- [NYT Graphics](nyt-graphics.md), [Reuters Graphics](reuters-graphics.md)
- [Scroller vs stepper](../concepts/scroller-vs-stepper.md)

## Process: question, data, shape, format (strand: production-processes)
Sequence stated across sources: idea or question, data, analysis, storyboard, design, build; a
Method section closes the piece. Editors reject pitches without a finding
([pitch note](../../raw/production-processes/pudding-pitching-gendered-descriptions.md)); focus is
question-first, format chosen by iteration cost
([storytelling guide note](../../raw/production-processes/pudding-how-to-make-dope-shit-part-3.md));
story shapes such as the V-funnel are chosen once the data is known
([interview note](../../raw/production-processes/storybench-pudding-structures-stories.md)).
The full sequence "questions, data, storyboard, design, development" comes from a search summary of a
course deck (unverified). See [question-first-story-planning](../concepts/question-first-story-planning.md).
