---
title: "Strand overview: interactive long-form articles"
type: synthesis
tags: [strand-overview, interactive-articles, distill, structure, interaction, process]
sources: [raw/interactive-articles/hohman-2020-communicating-with-interactive-articles.md, raw/interactive-articles/olah-carter-2017-research-debt.md, raw/interactive-articles/distill-2021-hiatus.md, raw/interactive-articles/distill-reviewer-worksheet.md, raw/interactive-articles/goh-2017-why-momentum-really-works.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/interactive-articles/patel-redblobgames-secondary.md, raw/interactive-articles/case-2017-how-i-make-explorable-explanations.md, raw/interactive-articles/case-2014-explorable-explanations-design-patterns.md, raw/interactive-articles/case-2018-four-more-design-patterns.md, raw/interactive-articles/case-faq-accessible-explanations.md, raw/interactive-articles/alammar-2018-illustrated-transformer.md, raw/interactive-articles/setosa-explained-visually.md, raw/interactive-articles/seeing-theory.md, raw/interactive-articles/ciechanowski-articles-secondary.md, raw/interactive-articles/rose-samwho-visualisations.md, raw/interactive-articles/explorabl-es-faq.md]
updated: 2026-12-02
---
# Strand overview: interactive long-form articles

Scope: articles in which a column of prose carries the argument and embedded figures, many of them live,
carry the evidence. Covered: Distill, Bartosz Ciechanowski, Red Blob Games, Setosa "Explained Visually",
Seeing Theory, Jay Alammar, Sam Rose, with Nicky Case's process writing as a bridge to the neighbouring
explorable-explanations strand.

## Evidence base and its limits

The research sandbox could reach only raw GitHub content and web search. This shaped the strand:

- **Read in primary source** (via public repositories): three Distill articles and the momentum article in
  part; both Red Blob Games making-of pages; four Nicky Case texts; The Illustrated Transformer; two Setosa
  pages; one Seeing Theory chapter; the samwho.dev code README.
- **Search snippets only** (first pass): everything about Ciechanowski's articles; the Distill reviewer
  worksheet; Patel's "little things" and retrospective posts; Sam Rose's interviews.
- **Fact-check pass 2026-12-03** (network unrestricted): distill.pub articles and journal page, the reviewer
  worksheet, the three Ciechanowski articles and archive, three Red Blob Games pages and the ten-year post,
  setosa.io, seeing-theory.brown.edu, jalammar.github.io, ncase.me pages, [explorabl.es](../entities/explorabl-es.md) FAQ and one Sam Rose
  interview were re-read; corrections are marked on the pages and raw notes. Still unchecked: the Brown Daily Herald
  article (host not reachable), most Sam Rose posts.
- **Not seen at all**: any rendered figure. Statements about how figures look or behave are inferred from
  markup, captions and prose.

The Ciechanowski material is the weakest part and the one most worth redoing.

## What this strand teaches

1. **The work is in the transformation, not the rendering.** "Good explanations often involve transforming
   the idea" ([research debt](../concepts/research-debt-and-distillation.md)). In every exemplar the
   decisive choices were made before any figure existed: which toy model, which order, which quantity to
   show.
2. **Quality came from iteration with a second pair of eyes.** Distill editors spent 50 or more hours per
   early article; a designer rebuilt the momentum widgets; Patel redesigned a diagram a year after
   publishing; Case playtests ([Distill](../entities/distill-pub.md),
   [cost of interactivity](../concepts/cost-of-interactivity.md)).
3. **Structure is remarkably uniform.** Whole phenomenon first, minimal model throughout, units of short
   text plus one figure, consolidation, open ending
   ([anatomy](../concepts/interactive-article-anatomy.md)).
4. **The interaction repertoire is small.** About a dozen types cover the exemplars, and one of them,
   reader changes the input and sees the output, covers most figures
   ([interaction vocabulary](../concepts/interaction-vocabulary.md)).
5. **Interactivity is optional.** The Illustrated Transformer uses none
   ([Jay Alammar](../entities/jay-alammar.md)).

## Strongest transferable techniques

Ranked by how often they recur across independent exemplars and how directly they can be produced from
text (the ranking is ours; assumption).

| Technique | One-line description | Works in | Page |
|---|---|---|---|
| Progressive construction | add one part per step to a constant scene, each motivated by a shortcoming; or zoom into a black box one level per step | HTML, static, slides | [progressive construction](../concepts/progressive-construction.md) |
| Minimal running example | the smallest instance that shows the behaviour, kept through the whole piece | all | [anatomy](../concepts/interactive-article-anatomy.md) |
| One diagram per concept | each figure is about one named thing, and only that thing gets the accent colour | all | [one diagram per concept](../concepts/one-diagram-per-concept.md) |
| Linked representations | same colour for a term in prose, formula and figure; hover in one view highlights the other | all (colour); HTML (hover) | [linked representations](../concepts/linked-representations.md) |
| Input-output figure | reader changes two or three inputs, output updates continuously | HTML | [interaction vocabulary](../concepts/interaction-vocabulary.md) |
| Familiar story and its gap | state what the reader believes, show where it fails | all | [anatomy](../concepts/interactive-article-anatomy.md) |
| Intuition pass, then mechanics pass | hard ideas are explained twice at two levels | all | [progressive construction](../concepts/progressive-construction.md) |
| Watch, then touch, then play | control is handed over gradually; sandbox last, with presets | HTML | [interaction vocabulary](../concepts/interaction-vocabulary.md) |
| Run once / run many | single trial shows mechanism, batch shows the law | HTML; static as paired panels | [Seeing Theory](../entities/seeing-theory.md) |
| Details on demand | main line readable alone; definitions, arithmetic and caveats one gesture away | HTML; static as margin notes | [details on demand](../concepts/details-on-demand.md) |
| Predict, then reveal | reader commits before seeing the answer | HTML; slides as a question slide | [prediction before reveal](../concepts/prediction-before-reveal.md) |
| But / therefore chaining | steps joined by "but" and "therefore", never "and then" | all | [explorable narrative structure](../concepts/explorable-narrative-structure.md) |

## A production process, assembled from the practitioners

No single source gives this end to end; it merges Patel's making-of steps, Case's shape, the Distill
editing practice and the Hohman survey (assumption as a whole, each step sourced on its page):

1. **Distil.** State the idea, the reader's likely prior belief and where it fails, the smallest example,
   the notation to use.
2. **Order.** Choose assembly or zoom; write the chain of steps joined by but/therefore.
3. **Plan figures.** One per concept; name the concept and the quantity that shows it; define the constant
   scene and the layer each figure adds; assign colours to entities.
4. **Decide interaction per figure**, defaulting to none. Add it where a system has parameters, a claim is
   surprising, or detail would overload.
5. **Write** two to five sentences per unit with the figure instruction in the prose.
6. **Build** as plain HTML and SVG with no build step; sliders first.
7. **Critique** against a rubric with separate scores for structure, prose and diagrams/interface. Ask of
   each figure: is this interactive, or is it an explanation?
8. **Polish** from a checklist: affordances, touch targets, degenerate inputs, default states, captions.

## Disagreements between sources

- **Is a venue or the effort the bottleneck?** Research Debt (2017) proposes a journal, a prize and tools.
  The Distill hiatus note (2021) retracts the journal theory: effort and skill mix are the bottleneck.
- **Can distillation be delegated?** Research Debt: not to non-experts; it needs as much understanding as
  the research. This wiki's premise assumes a model can do much of it from text. Unresolved.
- **Do readers interact?** NYT anecdote: only a fraction. Other research cited by Hohman et al.: yes, when
  interaction is core. Hohman et al. note that publishers do not share metrics and lab studies may not generalise; no decisive data.
- **Scroll or step?** McKenna et al.: no engagement difference. Zhi et al.: stepper better for
  comprehension. Both desktop only (via Hohman et al.).
- **Is animation better than static?** Contested in general; supported for transitions, uncertainty,
  causality, narrative (Hohman et al.). Alammar uses it twice in 37 images.
- **Reusable library or one-offs?** Patel: one-offs; early abstraction makes diagrams worse. Sam Rose:
  shared component base. Distill: shared page template, bespoke figures. Idyll: a language for it.
- **Toolchain or none?** Patel: minimal build steps, for ten-to-twenty-year updatability (not strictly none). Setosa and Idyll: build pipelines;
  the Setosa build has since rotted.
- **Sandbox value.** Hohman et al. call the parameter sandbox a stand-out pattern. Case warns it can drown
  novices and places it last.
- **Narrative arc or uniform template?** Distill, Case, Ciechanowski versus Seeing Theory and Setosa.
- **Playful tone.** Case builds on play; Sam Rose reportedly got "infantilising" feedback on playful
  characters (unverified).

## Open questions

1. What do Ciechanowski's articles actually do, figure by figure? Section structure, dates and article count were
   checked on 2026-12-03; the figures themselves were not operated. Run them and update the page.
2. ~~What exactly are Distill's published review criteria and the worksheet questions?~~ Answered 2026-12-03: see [Distill](../entities/distill-pub.md) and the worksheet note.
3. Is there any process documentation by Ciechanowski at all? None was found.
4. Which of the techniques above have controlled evidence, beyond prediction prompts, segmenting and the
   multimedia principle? Belongs to a learning-science strand.
5. How much of the editorial critique that Distill supplied can a model supply to its own draft? What
   rubric and how many rounds?
6. If implementation becomes cheap, is diagram design the new bottleneck, as Patel wrote on his Diagram Design page (3 Nov 2022; checked)? What does a "diagram design" step need as input?
7. How should bespoke interactive figures degrade on phones and for screen readers? Called open by Hohman
   et al.; not answered by any exemplar read.
8. Does Sam Rose's component library, which he invites agents to use, suffice as a style base, and what
   does his claim that the prose is the protected part imply for generated text?
9. Does the uniform Seeing Theory template teach as well as a narrative article? No evidence in the strand.
10. Remaining unread sources: Patel's A* making-of page; Sam Rose's posts; the full reference list of Hohman et al.

## Pages from this strand

Entities: [Distill](../entities/distill-pub.md), [Bartosz Ciechanowski](../entities/bartosz-ciechanowski.md),
[Red Blob Games](../entities/red-blob-games.md), [Jay Alammar](../entities/jay-alammar.md),
[Setosa "Explained Visually"](../entities/setosa-explained-visually.md),
[Seeing Theory](../entities/seeing-theory.md), [Sam Rose](../entities/sam-rose-samwho.md).

Concepts: [affordances of interactive articles](../concepts/affordances-of-interactive-articles.md),
[research debt and distillation](../concepts/research-debt-and-distillation.md),
[cost of interactivity](../concepts/cost-of-interactivity.md),
[anatomy of an interactive explainer](../concepts/interactive-article-anatomy.md),
[progressive construction](../concepts/progressive-construction.md),
[one diagram per concept](../concepts/one-diagram-per-concept.md),
[linked representations](../concepts/linked-representations.md),
[interaction vocabulary](../concepts/interaction-vocabulary.md),
[details on demand](../concepts/details-on-demand.md).

Neighbouring pages written by the explorable-explanations strand:
[Nicky Case](../entities/nicky-case.md), [Bret Victor](../entities/bret-victor.md),
[explorable explanation](../concepts/explorable-explanation.md),
[ladder of abstraction](../concepts/ladder-of-abstraction.md),
[interaction as a cost](../concepts/interaction-as-a-cost.md).
