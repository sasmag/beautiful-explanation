---
title: Details on demand
type: concept
tags: [cognitive-load, interaction, tooltip, stretchtext, level-of-detail]
sources: [raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/case-2014-explorable-explanations-design-patterns.md]
updated: 2026-12-02
---
# Details on demand

Keep the default view simple and let the reader pull in more detail at the exact place they want it,
without leaving the page or losing the overview. Hohman et al. treat it as the main interactive means of
reducing cognitive load and trace it to Shneiderman's mantra "Overview first, zoom and filter, then
details-on-demand" ([note](../../raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md)).

The author's problem it solves: choosing one level of detail for readers with different backgrounds. With
details on demand the main line is written for the least prepared reader's working memory, and depth is
optional.

## Five places to apply it (after Hohman et al.)

| Where | Form | Example named in the survey |
|---|---|---|
| Data graphic | tooltip showing attributes not encoded visually | birdsong map with sound on hover |
| Illustration | tap or hover a region to get its explanation | "How does the eye work?", Earth Primer |
| Mathematical notation | hover a term to see its meaning, its geometric reading, or the arithmetic behind it | "Colorized Math Equations"; Setosa "Image Kernels"; annotated equations in "Why Momentum Really Works" |
| Text | expand in place to a longer version; slider for level of detail | StretchText (1960s); "On Variable Level-of-detail Documents" |
| Links | preview card on hover instead of navigation | Wikipedia page previews |

Setosa's Image Kernels shows the computational version well: instead of writing out a nine-term sum, the
page lets the reader hover any pixel and see that pixel's nine products and their total
([Setosa](../entities/setosa-explained-visually.md)).

## Cautions from the sources

- **Authoring burden for text.** Variable-detail text requires writing several versions; Hohman et al.
  name this as the reason the technique is rare. (For generated explanations this cost largely disappears;
  assumption.)
- **Hidden content may never be seen.** The survey reports uncertainty about how many readers interact at
  all ([cost of interactivity](cost-of-interactivity.md)). Nothing essential to the argument should sit
  behind a hover (inference; assumption).
- **Withholding can also be deliberate.** Case's "cognitive gates" hide content to make readers seek it or
  to stop them running ahead. That is a different use of the same mechanism, driven by sequencing and
  motivation, not by load
  ([2014 patterns](../../raw/interactive-articles/case-2014-explorable-explanations-design-patterns.md)).
- **Touch devices have no hover.** Tap-to-reveal must be designed in (assumption; the survey notes mobile
  as under-studied).
- **Lightweight feel matters**: previews should not obscure the source or require commitment (survey, on
  fluid links).

## Generating it from text

Split the source into a main line and three kinds of side material (assumption; our procedure):

1. definitions of terms the main line uses -> term tooltips or expandable inline notes;
2. derivations and arithmetic -> hover or expand on the formula or figure element they belong to;
3. caveats, history, references -> margin notes or footnotes.

The main line must read correctly with all side material closed. In static output the same split becomes
margin notes and a boxed "in detail" panel; in slides it becomes speaker notes or backup slides.

## Related

- [Affordances of interactive articles](affordances-of-interactive-articles.md)
- [Linked representations](linked-representations.md)
- [Interaction vocabulary](interaction-vocabulary.md)
- [Interaction as a cost](interaction-as-a-cost.md)
- [Visual information-seeking mantra](visual-information-seeking-mantra.md): the 1996 source of the phrase, its
  seven tasks, and what transfers from exploration to explanation
- [Text-figure integration](text-figure-integration.md): sidenotes and margin figures as the non-interactive form
