---
title: "Strand overview: explanation structure"
type: synthesis
tags: [explanation-structure, strand-overview, synthesis]
sources: [raw/explanation-structure/curse-of-knowledge-camerer-newton-birch.md, raw/explanation-structure/schwartz-et-al-2011-practicing-vs-inventing.md, raw/explanation-structure/zemla-corral-2024-mechanistic-framing.md, raw/explanation-structure/gentner-1983-structure-mapping.md, raw/explanation-structure/glynn-twa-and-richland-2007-analogy-supports.md, raw/explanation-structure/heath-2007-made-to-stick.md, raw/explanation-structure/keil-2006-explanation-and-understanding.md, raw/explanation-structure/lakoff-johnson-1980-metaphors-we-live-by.md, raw/explanation-structure/loewenstein-1994-information-gap.md, raw/explanation-structure/lombrozo-explanation-research.md, raw/explanation-structure/miller-2019-explanation-social-sciences.md, raw/explanation-structure/minto-pyramid-principle.md, raw/explanation-structure/nng-inverted-pyramid-and-progressive-disclosure.md, raw/explanation-structure/olson-abt-and-parker-stone.md, raw/explanation-structure/pinker-2014-curse-of-knowledge.md, raw/explanation-structure/rozenblit-keil-2002-illusion-of-explanatory-depth.md, raw/explanation-structure/schwartz-bransford-1998-time-for-telling.md, raw/explanation-structure/tennyson-park-1980-examples-nonexamples.md, raw/explanation-structure/wired-5-levels-format.md, raw/explanation-structure/zinsser-on-writing-well.md, raw/explanation-structure/diataxis-explanation.md]
updated: 2026-12-03
---
# Strand overview: explanation structure

**Caveat on evidence (updated 2026-12-03).** The first pass on this strand rested on search excerpts. A second
pass on 2026-12-03 read primary text for these sources and rewrote their raw notes from it:

- **Read in full (`fetched: full`)**: Rozenblit & Keil 2002 (PMC author manuscript); Schwartz & Bransford 1998
  (publisher PDF); Gentner 1983 (scan, read page by page).
- **Read in large part (`fetched: partial`)**: Schwartz, Chase, Oppezzo & Chin 2011 (in-press manuscript;
  methods and results, not the discussion); Zemla & Corral 2024 (a new source; abstract, introduction and
  discussion); Tennyson & Boutwell 1973 and Park & Tennyson 1979 (ERIC full texts; the 1979 paper is the
  conference version of the 1980 JEP article); Ryskin & Brown-Schmidt 2014 (abstract and introduction)
  with Wikipedia's "Curse of knowledge" for Camerer et al. 1989, Newton 1990 and Birch & Bloom 2007
  (secondary).
- **Secondary-only checks**: Wikipedia for *Made to Stick* and for Randy Olson (no ABT evidence found).
- **Still snippet-level (`fetched: search-snippets-only`)**: Keil 2006, Lombrozo (all items), Miller 2019,
  Loewenstein 1994, Lakoff & Johnson 1980, Glynn / Richland et al. 2007, Alfieri et al. 2013 (inside the
  Schwartz note), Pinker 2014, Minto, Heath 2007 (book), Olson 2015, Zinsser, NN/g, WIRED, Diataxis, and the
  Tennyson & Park 1980 review. PMC and Europe PMC were intermittently blocked (reCAPTCHA or HTTP 500), many
  university PDF hosts returned 404 or an HTML shell, and no open full text of Newton's dissertation or Camerer
  et al. 1989 was reached. Treat claims resting on these as provisional.

**Corrections made on 2026-12-03:**

- The "critique" of the illusion-of-explanatory-depth paper that said its instructions left open which kind of
  knowledge to rate at T1, attributed to Silk-Eglit & Kurtz, was wrong: the cited paper (PMC11276545) is Zemla &
  Corral 2024, which says nothing of the sort; Rozenblit & Keil gave an explicit mechanistic example in the scale
  training. The real qualification is that "how does it work" can be read functionally.
- The IOED T1-T5 scheme and the device vs natural-phenomenon difference (marginal, p < .07) are now confirmed.
  Twelve-study structure and four contributors confirmed. Procedures and narratives show no drop; facts show a
  small drop.
- Schwartz et al. 2011: eighth grade, density/speed, d = .30 (deep structure), d = .11 (surface), d = .33 (delayed
  transfer) confirmed. Schwartz & Bransford: prediction task, cases-twice control and the week-long lag confirmed;
  the experiments are small (18-36 students) and report no effect sizes.
- Gentner 1983: "mere appearance" and the analogical-shift conjecture are in the paper (so no longer
  "(unverified, recalled)"), but the shift conjecture is an informal observation and the paper reports no learning
  experiment.
- Park & Tennyson: "response-sensitive" sequencing is in the 1979 paper (the earlier note assigned it to a
  1986 paper), and the claim that it beat a fixed order is confirmed for one high-school experiment (posttest 19.0
  vs 16.6 of 24).
- Curse of knowledge: Birch & Bloom's adult effect replicated at less than half its original size
  (Ryskin & Brown-Schmidt 2014). Newton's 3/120 versus 50% figures remain unverified.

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
- **Telling vs discovery.** Schwartz & Bransford (and Schwartz et al. 2011) show telling after cases beats telling alone or cases alone, not that telling is bad; the gain is on transfer and prediction, not on recognition or word problems, and costs some in-lesson accuracy; elsewhere in the wiki, expertise-reversal results say experts need less scaffolding ([expertise reversal](../concepts/expertise-reversal-effect.md)).
- **Practitioner frameworks vs experiments.** Made to Stick, ABT and the pyramid are synthesis and craft knowledge; contrasting cases, IOED and mechanistic/functional findings are experimental. Weight accordingly.
- **Taxonomies disagree in kind**: Keil's types by causation, Diataxis's by reader need; unified only by construction here.

## Open questions

- Can an LLM reliably classify paragraph-level explanation types with this taxonomy?
- Which structural rule wins when answer-first and ABT conflict for a given reader?
- Do analogy relation tables, generated by an LLM, actually improve comprehension compared with unstructured analogies?
- Primary-source verification of the remaining snippet-level notes (see the list above), above all Lombrozo, Keil 2006, Alfieri et al. 2013, Richland et al. 2007, Minto and the Heaths' book.
- Is the T1 "functional reading" of the rating question the main cause of the illusion, or a minor one? Zemla & Corral and Rozenblit & Keil point in different directions on visible parts.
- Does the contrasting-cases advantage hold outside physics and psychology, with experts, and without 80-minute analysis tasks?

## Candidate patterns (for the later catalogue stage)

Relation-table analogy; ABT spine; contrast-first panels; examples/non-examples grid; answer-first with expandable evidence; five-level switch; unpack-then-explain; prediction gate against fluency; question-and-foil framing; need-to-feature functional mapping.

## Entities in this strand

[Dedre Gentner](../entities/dedre-gentner.md), [Tania Lombrozo](../entities/tania-lombrozo.md), [Frank Keil](../entities/frank-keil.md), [Randy Olson](../entities/randy-olson.md), [Steven Pinker](../entities/steven-pinker.md), [Barbara Minto](../entities/barbara-minto.md), [Chip and Dan Heath](../entities/chip-and-dan-heath.md), [Daniel Schwartz](../entities/daniel-schwartz.md), [Diataxis](../entities/diataxis.md), [WIRED 5 Levels](../entities/wired-5-levels.md).
