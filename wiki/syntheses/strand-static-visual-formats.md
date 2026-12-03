---
title: "Strand overview: static and illustrated explanation formats"
type: synthesis
tags: [static-visual-formats, strand-overview, diagrams, comics, one-pager, illustration]
sources: [raw/static-visual-formats/lengler-eppler-periodic-table-of-visualization-methods.md, raw/static-visual-formats/novak-canas-2008-theory-underlying-concept-maps.md, raw/static-visual-formats/evans-2016-zines-and-cute-drawings.md, raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md, raw/static-visual-formats/evans-2020-how-i-write-useful-programming-comics.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md, raw/static-visual-formats/brown-c4-model.md, raw/static-visual-formats/systems-thinker-causal-loop-diagrams.md, raw/static-visual-formats/mccloud-understanding-comics-secondary.md, raw/static-visual-formats/roam-back-of-the-napkin-secondary.md, raw/static-visual-formats/isotype-wikipedia.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md, raw/static-visual-formats/lupi-data-humanism-secondary.md, raw/static-visual-formats/holmes-2023-policyviz-joyful-infographics.md, raw/static-visual-formats/wang-2020-cheat-sheets-for-data-visualization-techniques.md, raw/static-visual-formats/richards-engelhardt-framework-secondary.md, raw/static-visual-formats/munroe-what-if-and-thing-explainer.md, raw/static-visual-formats/sketchnoting-rohde-and-wikipedia.md]
updated: 2026-12-03
---
# Strand overview: static and illustrated explanation formats

Scope: explanation formats that are neither statistical charts nor interactive - diagrams with a
grammar (concept maps, causal loop diagrams, architecture and process diagrams), sequential art
(comics), single-page formats (one-page comics, zines, cheat sheets, sketchnotes), pictorial
statistics (Isotype), and illustrated long-form (xkcd/What If?, Wait But Why), plus the taxonomies
that try to order them.

**Source quality, stated first.** Primary and read in full or in the relevant parts: Julia Evans's
posts, the C4 model site, Novak and Cañas's report, Lengler and Eppler's paper, the Systems Thinker
articles, interviews with Tim Urban, Nigel Holmes and Randall Munroe, the cheat-sheets project site.
Secondary only: McCloud's "Understanding Comics", Roam's "The Back of the Napkin", Rohde's
"Sketchnote Handbook", the Richards-Engelhardt framework, Isotype (Wikipedia); Lupi's manifesto text
was read in the fact-check pass, but the list of her 13 principles rests on a research paper.
Claims resting on the second group are marked on the pages. A fact-check pass on 2026-12-03 re-read
the Evans posts, the C4 site, Novak and Cañas, Lengler and Eppler, the First Round interview, the
PolicyViz transcript, Lupi's manifesto and the Wikipedia articles; the Systems Thinker pages could not
be re-fetched (403), so the causal-loop claims were not re-checked.

## What this strand teaches

### 1. A format is a grammar plus a question it answers

The formats that hold up are those with explicit rules about what a mark means:

| Format | Answers | Node / unit | Link / sequence rule | Built-in check |
|---|---|---|---|---|
| [Concept map](../concepts/concept-map.md) | how do these ideas hang together? | concept (noun) | labelled link; node-label-node is a sentence | read each triple aloud |
| [Causal loop diagram](../concepts/causal-loop-diagram.md) | why does it grow / stall / oscillate? | variable | signed link; loops typed R or B | parity rule; talk through the loop |
| [C4](../entities/c4-model.md)-style set | what is it made of, at which zoom? | typed element | one-directional labelled arrow; one level per diagram | review checklist |
| Swimlane | who does what, and where are hand-offs? | step in an actor's lane | sequence; lane crossings | - |
| [Isotype](../entities/isotype.md) unit chart | how many of what? | pictogram = fixed amount | repetition, not scaling | count |
| [Comic strip](../concepts/comics-grammar-closure-and-transitions.md) | what happens between these agents? | panel | typed transition; reader closes the gap | can the reader narrate the gutter? |
| [Cheat sheet](../concepts/one-page-explainer-formats.md) | how do I read / use this thing? | slot (anatomy, build-up, patterns, pitfalls) | fixed slots | - |

Free-form boxes and arrows have none of this, which is why they fail silently
([self-explanatory diagram rules](../concepts/self-explanatory-diagram-rules.md)).

### 2. The value is created before drawing

Every practitioner who describes a process says the same thing in different words: Isotype's
*transformer*; Evans's "80%" on deciding what to say; Urban's "80% of the work" on understanding and
conceiving; Rohde's small page that forces choosing; Novak's focus question; Kim's theme and boundary
test for causal loops. Selection under a hard budget is the mechanism of all the single-page formats.
This joins [finding before form](../concepts/finding-before-form.md) from the data-storytelling
strand.

### 3. Crude is fine; unexplained is not

Stick figures, napkin sketches and handwriting recur among the most read explainers (Evans, Urban,
Munroe), and Roam's whole premise is that simple hand-drawn pictures suffice. What none of the
sources tolerate is a mark whose meaning the reader has to guess: C4 demands a key for every shape
and colour; Lupi's bespoke drawings come with a full legend; the Richards-Engelhardt study finds
meaningless gradients and sizes to be the typical defect of published diagrams.

### 4. Illustration must be the information

See [explanatory versus decorative illustration](../concepts/explanatory-versus-decorative-illustration.md).
The removal test (Evans), the table test (Urban) and the subject-and-audience rule (Holmes) converge.

## Strongest transferable techniques

1. **Route by question and relation type** to a format with a grammar
   ([format selection by question](../concepts/format-selection-by-question.md)).
2. **Triples as the intermediate representation.** Extract (thing, relation, thing) from the text;
   render as a concept map, signed as a causal loop diagram, or directed as an architecture diagram;
   verify by reading each triple back against the source.
3. **Zoom levels as separate static pictures** with identical naming and a stated scope
   ([C4 model](../entities/c4-model.md)).
4. **The diagram checklist**: title with type and scope, legend, typed and described boxes,
   one-way verb-labelled arrows, one level, one meaning per visual means.
5. **Cast and scene**: personify the few components that matter and stage the smallest situation that
   shows the point ([personification and staged scenes](../concepts/personification-and-staged-scenes.md)).
6. **Panel cutting with typed transitions**, slowing down (moment-to-moment) exactly where the
   reader's inference would fail ([comics grammar](../concepts/comics-grammar-closure-and-transitions.md)).
7. **One-page templates with budgets**: the surprising fact; the curated list; the slot-based cheat
   sheet; the labelled anatomy - tens of words, under ten items
   ([one-page explainer formats](../concepts/one-page-explainer-formats.md)).
8. **Function-first labels** (Thing Explainer): say what a part does, then its name.
9. **Unit pictograms for counts** with the unit stated in words.
10. **One-property metaphors, then leave them**
    ([limited analogy and visual metaphor](../concepts/limited-analogy-and-visual-metaphor.md)).
11. **Start level and target level** on Urban's 1-10 scale as an audience specification
    ([audience-specific explanation](../concepts/audience-specific-explanation.md)).
12. **Evans's 13 confusing patterns** as a lint pass over any generated explanation
    ([Julia Evans](../entities/julia-evans.md)).
13. **Re-pose the principle as a vivid question** with a real answer
    ([Randall Munroe](../entities/randall-munroe-xkcd.md)).

## Disagreements between sources

- **Standard forms versus bespoke notation.** Roam, Lengler/Eppler and C4 want the reader to
  recognise the form at once. [Giorgia Lupi](../entities/giorgia-lupi.md) wants to "move beyond
  standards" and accepts a legend the reader must study. Not resolved; depends on whether the
  audience will spend time.
- **Is there a natural visual grammar?** Roam (as reported) claims his picture types need no
  training because they follow human vision. His reviewer suspects cultural conditioning, and C4
  assumes the opposite - no notation is self-evident, so always add a key. McCloud's secondary
  summary likewise notes comics symbols are culturally specific.
- **Embellishment.** Tufte's minimalism (information-design strand) versus Holmes's friendliness and
  humour. Holmes's own concession - he overloaded some graphics - narrows the gap: the dispute is
  about where overload starts, and about audience.
- **Analogy.** The visual-math strand's [ADEPT method](../concepts/adept-method.md) starts from an
  analogy; Evans lists extended analogies among confusing patterns. Compatible if the analogy is
  limited to one idea and then dropped.
- **Humour and delight.** Urban and Evans believe fun aids attention and memory; the learning-science
  strand's [seductive details](../concepts/coherence-and-seductive-details.md) finding says
  interesting but irrelevant additions can harm learning. Compatible only when the amusing element
  carries the mechanism. No source here tests it.
- **Hierarchy in concept maps.** Novak and Cañas prescribe top-down hierarchy; Wikipedia's article
  reports that later users dropped strict hierarchy in favour of free-form maps.
- **McCloud's transitions as theory.** Used widely as vocabulary; criticised by Cohn (2010) as a
  model of comprehension (search-result abstract only; paper not opened).
- **Taxonomies disagree on the cut.** Lengler/Eppler classify by content area and thinking mode,
  Roam by question, Richards/Engelhardt by encoding relation. They are complementary lenses, and the
  periodic table's own authors call its arrangement a homage, not a law.

## Open questions

1. **Evidence.** Almost everything in this strand is documented practice, not measured effect. Which
   of these formats improve comprehension or retention over plain text for which learners? Concept
   mapping has a research literature not reviewed here; comics, personification and one-pagers need a
   targeted evidence search (link to the learning-science strand).
2. **Primary sources still to read**: McCloud (and "Making Comics"), Roam, Rohde,
   Engelhardt and Richards (2018) and Engelhardt's "The Language of Graphics", Neurath's
   "International picture language", Holmes's "Joyful Infographics", the cheat-sheets CHI paper.
3. **Not covered at all**: infographic poster layout as such; visual-metaphor catalogues;
   flowchart and BPMN conventions beyond swimlanes; sequence and state diagrams; data comics
   research (Bach et al.); graphic recording; Larry Gonick's cartoon guides; Lin Clark's code
   cartoons; mind maps and argument maps.
4. **Can an LLM do the transformer step?** The sources agree that selection needs real
   understanding (Evans will not draw topics she only half knows). What checks can substitute -
   reading triples back against the source, the key-idea test, a newcomer-simulation pass?
5. **Rendering crude-but-clear.** What is the right generated register: sketchy SVG, plain geometric
   shapes, or a small icon set? The sources suggest plainness helps, but none studied generated
   graphics.
6. **Budgets.** The word and item limits used on these pages come from one practitioner's examples.
   They need testing before becoming hard constraints.
7. **Static to interactive.** Each grammar here has an obvious interactive extension (step through a
   loop, zoom between C4 levels, reveal panels). When does the static version suffice? See
   [static-first visual storytelling](../concepts/static-first-visual-storytelling.md) and
   [cost of interactivity](../concepts/cost-of-interactivity.md).

## Pages from this strand

Concepts: [format selection by question](../concepts/format-selection-by-question.md),
[concept map](../concepts/concept-map.md), [causal loop diagram](../concepts/causal-loop-diagram.md),
[self-explanatory diagram rules](../concepts/self-explanatory-diagram-rules.md),
[comics grammar](../concepts/comics-grammar-closure-and-transitions.md),
[one-page explainer formats](../concepts/one-page-explainer-formats.md),
[personification and staged scenes](../concepts/personification-and-staged-scenes.md),
[explanatory versus decorative illustration](../concepts/explanatory-versus-decorative-illustration.md),
[limited analogy and visual metaphor](../concepts/limited-analogy-and-visual-metaphor.md).

Entities: [Julia Evans](../entities/julia-evans.md), [C4 model](../entities/c4-model.md),
[Isotype](../entities/isotype.md), [Tim Urban](../entities/tim-urban-wait-but-why.md),
[Randall Munroe](../entities/randall-munroe-xkcd.md), [Nigel Holmes](../entities/nigel-holmes.md),
[Giorgia Lupi](../entities/giorgia-lupi.md).

Extended: [finding before form](../concepts/finding-before-form.md),
[audience-specific explanation](../concepts/audience-specific-explanation.md).
