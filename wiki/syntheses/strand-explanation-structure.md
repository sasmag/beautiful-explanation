---
title: "Strand overview: explanation structure"
type: synthesis
tags: [explanation-structure, strand-overview, synthesis]
sources: [raw/explanation-structure/gentner-1983-structure-mapping.md, raw/explanation-structure/glynn-twa-and-richland-2007-analogy-supports.md, raw/explanation-structure/heath-2007-made-to-stick.md, raw/explanation-structure/keil-2006-explanation-and-understanding.md, raw/explanation-structure/lakoff-johnson-1980-metaphors-we-live-by.md, raw/explanation-structure/loewenstein-1994-information-gap.md, raw/explanation-structure/lombrozo-explanation-research.md, raw/explanation-structure/miller-2019-explanation-social-sciences.md, raw/explanation-structure/minto-pyramid-principle.md, raw/explanation-structure/nng-inverted-pyramid-and-progressive-disclosure.md, raw/explanation-structure/olson-abt-and-parker-stone.md, raw/explanation-structure/pinker-2014-curse-of-knowledge.md, raw/explanation-structure/rozenblit-keil-2002-illusion-of-explanatory-depth.md, raw/explanation-structure/schwartz-bransford-1998-time-for-telling.md, raw/explanation-structure/tennyson-park-1980-examples-nonexamples.md, raw/explanation-structure/wired-5-levels-format.md, raw/explanation-structure/zinsser-on-writing-well.md, raw/explanation-structure/diataxis-explanation.md]
updated: 2026-12-02
---
# Strand overview: explanation structure

**Caveat on evidence.** All 18 raw notes in this strand were built from search excerpts, abstracts and secondary summaries; none is a full read of a primary source (each says `fetched: search-snippets-only`). The network was restricted when the strand was completed. Treat specific numbers as provisional and re-verify before relying on them. A fact-check pass on 2026-12-03 could still not fetch diataxis.fr, pmc.ncbi.nlm.nih.gov or arxiv.org (DNS did not resolve) and so used search excerpts only; it corrected or marked unverified: Park & Tennyson 1980 title and claim, Schwartz 2011 effect sizes and setting, Alfieri 2013 details, Minto's publication year, NN/g user-research claim, WIRED figures, Pinker's functional fixity, Lombrozo 2009/2014 details, the Glynn 43-textbook figure, the Parker/Stone NYU year; it confirmed the Pinker quote, the Loewenstein quote, the Rozenblit & Keil twelve-study structure, the NN/g two-level rule and the Diataxis axis labels.

## What the strand teaches

Medium-independent structure comes down to five decisions, each with a source and a check an LLM can run on its own output.

1. **Classify before you explain.** Reader need ([Diataxis](../entities/diataxis.md)), the question the text answers, and its causal shape determine the strategy: [Explanation types and strategy selection](../concepts/explanation-types-and-strategy-selection.md).
2. **Pick the question, then the few causes.** People ask "why P rather than Q" and expect one or two selected causes (Miller): [contrastive question-driven explanation](../concepts/contrastive-question-driven-explanation.md); and choose mechanism vs function by the generalisation you want ([Lombrozo](../concepts/explanatory-virtues-and-mechanistic-vs-functional.md)).
3. **Order for the reader.** Answer first ([pyramid, inverted pyramid](../concepts/answer-first-structures.md)) for readers who want a conclusion; tension first ([And-But-Therefore](../concepts/and-but-therefore.md), information gap in [SUCCESs](../concepts/success-sticky-ideas.md)) for readers who must be drawn in; cases before telling for novices ([contrasting cases](../concepts/contrasting-cases.md)); two-level depth ([progressive disclosure](../concepts/progressive-disclosure.md)).
4. **Build bridges with discipline.** Analogy as an explicit relation table with a stated break ([structure mapping](../concepts/structure-mapping-and-analogy.md)); metaphors are everywhere and carry entailments ([conceptual metaphor](../concepts/conceptual-metaphor.md)); concepts need examples and non-examples ([examples and non-examples](../concepts/examples-and-non-examples.md)).
5. **Guard against the two blind spots.** The writer's ([curse of knowledge](../concepts/curse-of-knowledge.md)) and the reader's ([illusion of explanatory depth](../concepts/illusion-of-explanatory-depth.md)). Fluent text and polished diagrams feel understood; only a prediction reveals the gap.

## Strongest transferable techniques

- **Relation table for analogies**: base item, target item, shared relation, non-transferring relations. Reject analogies that share only attributes.
- **ABT one-sentence test** as a generation step and a lint (sections joined by but/therefore, not "and then").
- **Unpacking pass** over expert input: list terms, abbreviations, chunked units, role-labels and skipped steps; restore them.
- **Write out every causal step** to detect a hollow mechanism.
- **Two or three matched cases** differing in one respect, shown before the rule.
- **Level switch**: five named readers ([WIRED 5 Levels](../entities/wired-5-levels.md)), each a full explanation, differing in analogy, vocabulary, qualifications and, at the top, in topic (what is open) ([levels](../concepts/levels-of-explanation.md)).
- **Flag simplifications** instead of silently choosing the tidy story ([flagged simplification](../concepts/flagged-simplification.md)).

## Disagreements and tensions

- **Answer first vs suspense first.** Minto and the inverted pyramid put the conclusion at the top; Olson and the Heaths (and Loewenstein's gap theory) delay it to create curiosity. Not a real contradiction if keyed to reader goal (look-up/decision vs learning/persuasion), but no source in this strand tests it (assumption).
- **Simplicity preference.** Lombrozo 2016 reports a preference for simple, broad explanations; Zemla et al. 2017 found the opposite in some settings. Unresolved.
- **Telling vs discovery.** Schwartz & Bransford show telling after cases beats telling alone, not that telling is bad; elsewhere in the wiki, expertise-reversal results say experts need less scaffolding ([expertise reversal](../concepts/expertise-reversal-effect.md)).
- **Practitioner frameworks vs experiments.** Made to Stick, ABT and the pyramid are synthesis and craft knowledge; contrasting cases, IOED and mechanistic/functional findings are experimental. Weight accordingly.
- **Taxonomies disagree in kind**: Keil's types by causation, Diataxis's by reader need; unified only by construction here.

## Open questions

- Can an LLM reliably classify paragraph-level explanation types with this taxonomy?
- Which structural rule wins when answer-first and ABT conflict for a given reader?
- Do analogy relation tables, generated by an LLM, actually improve comprehension compared with unstructured analogies?
- Primary-source verification of all 18 notes.

## Candidate patterns (for the later catalogue stage)

Relation-table analogy; ABT spine; contrast-first panels; examples/non-examples grid; answer-first with expandable evidence; five-level switch; unpack-then-explain; prediction gate against fluency; question-and-foil framing; need-to-feature functional mapping.

## Entities in this strand

[Dedre Gentner](../entities/dedre-gentner.md), [Tania Lombrozo](../entities/tania-lombrozo.md), [Frank Keil](../entities/frank-keil.md), [Randy Olson](../entities/randy-olson.md), [Steven Pinker](../entities/steven-pinker.md), [Barbara Minto](../entities/barbara-minto.md), [Chip and Dan Heath](../entities/chip-and-dan-heath.md), [Daniel Schwartz](../entities/daniel-schwartz.md), [Diataxis](../entities/diataxis.md), [WIRED 5 Levels](../entities/wired-5-levels.md).
