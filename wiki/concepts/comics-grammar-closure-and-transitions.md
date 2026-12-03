---
title: Comics grammar - panels, closure and transitions
type: concept
tags: [static-visual-formats, comics, sequence, mccloud, closure, panels, pacing]
sources: [raw/static-visual-formats/mccloud-understanding-comics-secondary.md, raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md]
updated: 2026-12-03
---
# Comics grammar: panels, closure and transitions

Comics are the static medium's answer to time: a sequence of still frames that the reader animates in
their head. The concepts below come from Scott McCloud's "Understanding Comics" (1993) **as reported
by secondary sources** - the book was not read
([note](../../raw/static-visual-formats/mccloud-understanding-comics-secondary.md)) - and from
[Julia Evans](../entities/julia-evans.md)'s practice notes.

## Core terms

- **Panel**: one framed image; one moment, place, thing or action.
- **Gutter**: the space between panels.
- **Closure**: the reader's inference of what happens in the gutter. The author shows two states; the
  reader supplies the change. Every static sequence relies on it - slide decks, step diagrams and
  scroll steps as much as comics.

## Six transitions

The types attributed to McCloud, with what each is good for in an explanation (the right-hand column
is this wiki's reading (assumption)):

| Transition | What changes between panels | Use in explanation |
|---|---|---|
| moment-to-moment | almost nothing; a tiny time step | slow down at the hard step; show a mechanism frame by frame |
| action-to-action | same subject, next action | the default for procedures: step 1, step 2 |
| subject-to-subject | same scene, different actor | message passing between components; dialogue |
| scene-to-scene | jump in time or place | "meanwhile on the server", "three weeks later"; compress |
| aspect-to-aspect | same moment, different view | several views of one state: code, memory, output |
| non-sequitur | no logical relation | avoid |

The secondary source (MediaSmarts) says action-to-action and subject-to-subject create efficient
linear time and are frequent in Western comics, that moment-to-moment and aspect-to-aspect slow time
(aspect-to-aspect being more used in Japanese comics), and that non-sequitur cuts risk breaking the
reader's ability to make meaning. It cites McCloud's 1993 book for the six types and his 2006 "Making
Comics" for the descriptions; the Western/Japanese frequency claim and the non-sequitur warning are
cited there to a MediaSmarts guest lecture, not to McCloud (checked in the fact-check pass).

**Sizing the gap** is the craft. A gap the reader closes easily goes unnoticed; a gap that is too wide
is a skipped step (assumption). For teaching, the rule that follows (assumption) is: spend
moment-to-moment transitions where the learner's inference is likely to fail, and use scene-to-scene
jumps over what they already know. This is the comics form of
[segmenting](segmenting-and-pre-training.md), and the reason
[animation is not automatically better than static frames](animation-versus-static-graphics.md):
static frames let the reader control the pace and compare states.

## Page-level devices

From the same secondary overview (various comics scholars):

- Panel size is duration and weight: a large, detailed panel reads as a longer, more important
  moment.
- The page is the unit. Larry Gonick is quoted as organising each page as a small story that lands in
  the lower right corner.
- Reading path: top-left to bottom-right in Western comics; eyelines, gestures and lines steer the
  eye.
- Invisible things get conventional marks (light bulb, sweat bead, motion lines). They are culturally
  specific and must attach to something in the panel.
- Iconic versus realistic: simple, cartoon-like characters are said to be easier to identify with
  ("masking" pairs them with detailed backgrounds). See
  [personification and staged scenes](personification-and-staged-scenes.md).

Evans on layout: an unstructured page is hard to follow; panels "help split up your drawing and make
it clear what order the comic should be read in"
([note](../../raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md)).

## What comics explain well, and their limits

Good for: interactions between a few agents over a few steps; a misconception and its correction
played out as a scene; motivation and tone.

Limits:
- **Capacity**. Evans's single-page comic carried about five points and 50 words
  ([note](../../raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md)).
- **Cost and rigidity**. She estimates five times the effort of prose and notes comics are hard to
  edit, so they should carry concepts that do not change. For a generator the cost argument weakens,
  but the capacity limit does not (assumption).
- **Charm without content**. See
  [explanatory versus decorative illustration](explanatory-versus-decorative-illustration.md).

## Disagreement

Neil Cohn's 2010 paper "The limits of time and transitions: challenges to theories of sequential image
comprehension" argues that linear panel-to-panel analyses such as McCloud's are inadequate (seen as a
search-result abstract; the paper itself was not opened). Abel and Madden are said to have added a
"symbolic" transition (unverified; one blog post is the only source found). The six types are used here as an authoring vocabulary,
not as a theory of comprehension.

## Generating a strip from text

1. Reduce the passage to its states and events. Decide the cast.
2. Cut into 3 to 8 panels (the range is an assumption). Give each panel one job.
3. Assign a transition type to each cut. If a cut is not one of the first five types, it is a
   non-sequitur: add a panel or a caption.
4. For each gutter ask: could the intended reader state what happened in between? If not, add a
   moment-to-moment panel.
5. Size panels by importance; end the page on the point.
6. Keep words per panel low; put the one sentence that must not be missed in a caption, not in a
   speech bubble.

The same procedure applies to slide sequences and to steps in a stepper
([scroller vs stepper](scroller-vs-stepper.md)).

## Related

- [Steps as data](steps-as-data.md).
- [Progressive construction](progressive-construction.md): aspect-preserving build-up of one picture,
  where comics change the picture.
- [One-page explainer formats](one-page-explainer-formats.md).
