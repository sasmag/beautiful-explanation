---
title: Main line plus details
type: pattern
tags: [structure, progressive-disclosure, sidenotes, audience, expertise-reversal, all-formats]
sources: [raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/explanation-structure/minto-pyramid-principle.md, raw/explanation-structure/nng-inverted-pyramid-and-progressive-disclosure.md, raw/explanation-structure/wired-5-levels-format.md, raw/learning-science/kalyuga-expertise-reversal-effect.md, raw/information-design/tufte-css.md, raw/aesthetics/tufte-css-source.md, raw/accessible-and-inclusive-explanations/plain-language-sources-digital-gov-iso-din.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md, raw/exemplar-teardowns/data-journalism-pudding-pockets.md, raw/exemplar-teardowns/ciechanowski-gps.md]
updated: 2026-12-03
---
# Main line plus details

Merges "Main line plus details on demand", "Main line plus appendix", "Plain names, precise notes",
"Collapsible scaffolding / fast path", "Answer-first with expandable evidence", "Margin-note page",
"Margin note / sidenote", "Five-level switch", "Language-level parameter", "Start-and-target level
specification" and the term half of "Gloss the coined term and the metaphor".

## Intent
Write one main line that reads correctly alone for the least prepared intended reader, with everyday names
for things; attach definitions, derivations, jargon, sources and caveats at the exact spot they apply, as
sidenotes, tooltips, expandable sections or an appendix. Where readers differ widely, offer explicit
levels instead of one compromise.

## When to use / when not
- Use whenever the audience is mixed or unknown. When unknown, err toward support: the benefit of support
  for novices is larger than the cost to experts (expertise-reversal asymmetry).
- Answer-first variant for look-up and decision readers: governing thought on top, supporting groups
  below, evidence on demand, at most two levels deep.
- Not a place to hide anything the argument needs: the main line must be complete
  ([zero-interaction check](input-output-figure.md)).

## How it works
1. State the reader as start level and target level (Urban's 1-10 scale) before choosing depth.
2. Main line: plain names in the text (Case's "Copycat"), one fixed word per concept, each new term glossed
   at first use.
3. Details layer: sidenotes at the height of their referent (static and wide screens), tooltips or
   expandable "nutshell" boxes (HTML), appendix (rigour, edge cases, derivations), speaker notes (slides).
4. Fast path on top: a one-paragraph summary plus the key figure, then the supported long path.
5. Levels switch where needed: the same concept as complete explanations for named audiences, differing in
   analogy, vocabulary and qualifications, not just length; a language-level switch (standard, plain,
   easy-read) with easy-read output flagged for human testing.

## Exemplars
- [Tufte CSS](../entities/tufte-css.md) sidenotes and margin notes, collapsing to toggles under 760px
  (https://edwardtufte.github.io/tufte-css/).
- [Distill](../entities/distill-pub.md) notes and Case's hover footnotes and nutshell explanations
  ([anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md)).
- WIRED 5 Levels ([WIRED 5 Levels](../entities/wired-5-levels.md)).
- GOV.UK step-by-step collapses steps by default ([process and procedure diagrams](../concepts/process-and-procedure-diagrams.md)).
- Measured 2026-12-03 ([exemplar teardowns](../syntheses/exemplar-teardowns.md)): Pudding Wiki death places a definition in a small italic note under the first chart and
  the full rules in "Data & Methods" ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md)); Pockets ends with a methods box
  and data download ([raw](../../raw/exemplar-teardowns/data-journalism-pudding-pockets.md)). Ciechanowski's GPS offers the maths as an aside
  ("it may be worth pausing for a second to show the math") and a units toggle (imperial / metric) for the whole prose
  ([raw](../../raw/exemplar-teardowns/ciechanowski-gps.md)).

## Evidence
- Expertise reversal: robust, medium-sized interaction in a 2025 meta-analysis known via summaries
  ([expertise reversal effect](../concepts/expertise-reversal-effect.md)).
- Details on demand as the main interactive means of reducing load (Hohman et al.)
  ([details on demand](../concepts/details-on-demand.md)); NN/g's two-level rule for progressive disclosure
  ([progressive disclosure](../concepts/progressive-disclosure.md)).
- Answer-first: Minto's pyramid, the inverted pyramid ([answer-first structures](../concepts/answer-first-structures.md)).
- Levels: [levels of explanation](../concepts/levels-of-explanation.md), [audience-specific explanation](../concepts/audience-specific-explanation.md);
  language levels: [plain language and easy read](../concepts/plain-language-and-easy-read.md).
- Page model: [text-figure integration](../concepts/text-figure-integration.md),
  [page layout and figure-width ladder](../concepts/page-layout-and-figure-width-ladder.md).
- Caution: authoring several text versions is a burden; tooltips are seen by few readers in newsroom
  experience ([static-first visual storytelling](../concepts/static-first-visual-storytelling.md)).

## Generating it from text
Classify every sentence of the draft as main line or detail; move details to anchored notes; replace jargon
with everyday names and push the term into a note; check that the main line alone answers the reader's
question. For levels, regenerate per level from the plan rather than shortening one text.

## Fits
Static: sidenotes, appendix. Interactive: tooltips, expandable sections, level switch. Slides: details in
speaker notes or a slidedoc.

## Related patterns
[Page system from tokens](page-system-from-tokens.md) · [Flagged simplifications and sources](flagged-simplifications-and-sources.md) ·
[Concrete hook](concrete-hook.md) · [Linked dual view](linked-dual-view.md)
