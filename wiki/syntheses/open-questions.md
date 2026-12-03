---
title: Open questions, contradictions and decisions for the owner
type: synthesis
tags: [open-questions, contradictions, decisions, research-gaps, lint]
sources: []
updated: 2026-12-03
---
# Open questions, contradictions and decisions for the owner

What the research so far could not settle. Collected from the open-question and disagreement sections of the
strand overviews ([syntheses](./)), the [pattern catalogue](../patterns/README.md) and the process layer
([processes](../processes/common-shape.md)). The prioritisation is this page's judgement (assumption): items that block
building the [text-to-explanation pipeline](../processes/text-to-explanation-pipeline.md) come first.

## 1. Decisions the owner has to take next (prioritised)

1. **What counts as success: learning or liking?** Every documented human process checks taste, correctness or
   confusion; none measures learning. Generated-UI studies measure preference. Decide whether the project's metric is
   comprehension on held-out questions ([test with questions, not ratings](../patterns/test-with-questions-not-ratings.md)),
   reader preference, or both reported separately. This sets how the [quality rubric](../processes/quality-rubric.md) is
   weighted and what a test harness must contain.
2. **First output format to build.** Single-file interactive HTML, static figure set, or slide deck. The tooling,
   render checks and rubric additions differ ([strand: tooling](strand-tooling.md),
   [LLM output format spectrum](../concepts/llm-output-format-spectrum.md)). The sources favour static-first defaults
   with interaction only where it buys thinking ([static-first visual storytelling](../concepts/static-first-visual-storytelling.md),
   [cost of interactivity](../concepts/cost-of-interactivity.md)).
3. **May the generator add facts that are not in the input text?** Restricting it to the input keeps the claims ledger
   checkable; allowing it needs expert sign-off the pipeline cannot supply ([Kurzgesagt process](../processes/kurzgesagt-video-process.md),
   [LLM mirror of human production](../concepts/llm-mirror-of-human-production.md)).
4. **Human in the loop at plan stage?** Every human process reviews the cheap artefact (script, scene list, sketch).
   Decide whether the owner or user reviews the plan before rendering, or whether the plan review is fully automated
   ([plan before render](../patterns/plan-before-render.md)).
5. **Real-reader testing budget.** How many readers, which audiences, how often (Evans used 10-20 beta readers per
   zine; think-aloud needs "a handful")? Needed to validate simulated-reader critics and the pattern catalogue
   ([learner feedback loops](../concepts/learner-feedback-loops.md)).
6. **Defaults for the contested pattern pairs** (section 3): answer-first vs tension-first, analogy-first vs
   instance-first, worked example vs attempt-first, scroller vs stepper, grey context vs removing context for novices.
   Proposed rule on each page is "key it to reader goal and expertise" (assumption); the owner should confirm or pick.
   New evidence (2026-12-03): none of 16 admired pages measured in a browser uses predict-then-reveal, recall or
   self-explanation prompts, and only some end in a sandbox; the concrete hook holds on about half
   ([exemplar teardowns](exemplar-teardowns.md)). The learning-science side and the admired-practice side therefore
   disagree on prompts; the research plan in that page's section 7 and an A/B in the first experiment address it.
7. **Aesthetic policy.** One house style from tokens versus per-document variation to avoid convergence; register
   (precise vs hand-drawn) by topic or fixed ([page system from tokens](../patterns/page-system-from-tokens.md),
   [distributional convergence and the AI look](../concepts/distributional-convergence-and-the-ai-look.md)).
8. **Languages.** English only, or German output too (the localisation pages exist:
   [localising generated explanations](../concepts/localising-generated-explanations.md)).
9. **Next research round.** Choose between (a) exemplar teardowns (Ciechanowski, NYT stories, SoME non-video entries,
   3Blue1Brown frames), (b) re-reading snippet-level primary sources (Mayer, Alley, Muller, Kapur, McKenna and Zhi),
   (c) a first build-and-test experiment of the pipeline on a few texts. Option (c) answers more of section 2 than
   further reading (assumption).

## 2. Research questions the sources do not settle (prioritised for the pipeline)

1. **Does a generated interactive explanation teach better than a generated static diagram plus text?** No source
   compares them; no study of explorables against equally good static versions was found
   ([strand: LLM-generated](strand-llm-generated-explanations.md), [strand: explorable explanations](strand-explorable-explanations.md)).
2. **Do simulated-learner critics find the same confusions as real readers?** Untested; Evans warns people are poor at
   simulating others' confusion ([learner feedback loops](../concepts/learner-feedback-loops.md)).
   First machine runs (2026-12): simulated skimmers located lost points to single sentences, but at a score ceiling;
   the comparison with human readers is still open (section 5;
   [testing explanations with simulated readers](../processes/testing-explanations-with-simulated-readers.md)).
3. **Can an LLM predict real misconceptions** for a topic and audience, not just plausible ones? Needs concept
   inventories ([strand: learning science](strand-learning-science.md)).
4. **Can a VLM apply the rubric reliably?** Reported judge-human alignment is moderate; no metric for "clear" or
   "beautiful" was found ([render, look, fix loops](../concepts/render-look-fix-loops.md), [strand: tooling](strand-tooling.md)).
5. **How much does planning alone help?** No ablation was read ([plan then render](../concepts/plan-then-render.md)).
6. **Can an LLM recover the model behind a text** (rules, formulas) without inventing one? Precondition for simulations
   and reactive documents ([strand: explorable explanations](strand-explorable-explanations.md)).
7. **Do the multimedia principles hold, and at what size, for self-paced web pages read voluntarily?** Evidence suggests
   smaller effects in self-paced settings ([cognitive theory of multimedia learning](../concepts/cognitive-theory-of-multimedia-learning.md)).
8. **Does visual polish or a distinctive look improve learning, or only perceived quality, reach and trust?** Not
   addressed by any source read ([strand: aesthetics](strand-aesthetics.md), [strand: visual math craft](strand-visual-math-craft.md)).
9. **How is the right representation or visual metaphor found?** Every process sketches it; none says how
   ([common shape](../processes/common-shape.md), [find the representation](../patterns/find-the-representation.md)).
10. **What replaces the simulation for content with no model** (law, history, management, interpersonal skills)?
    Partial answers only ([explaining without a simulatable model](../concepts/explaining-without-a-simulatable-model.md)).
11. **Which tool does a current model get right first time** for the same figure (SVG vs [Observable Plot](../entities/observable-plot.md) vs [Vega-Lite](../entities/vega-lite.md))?
    No head-to-head benchmark ([strand: tooling](strand-tooling.md)).
12. **Does convergence across many generated documents reduce learning, or only novelty?**
    ([strand: other traditions and critiques](strand-other-traditions-and-critiques.md)).
13. **How should bespoke interactive figures degrade** on phones and for screen readers, and how do screen readers handle
    scroll steps? ([strand: interactive articles](strand-interactive-articles.md),
    [strand: accessible and inclusive explanations](strand-accessible-and-inclusive-explanations.md)).
14. **Estimating reader expertise cheaply**: one diagnostic question, self-report, or inference from the request?
    ([strand: learning science](strand-learning-science.md)).
15. **Do the admired pages teach, and would learning prompts make them teach better?** The most admired explanation
    pages use no prediction, recall or self-explanation prompts, yet those are the best-supported moves in the
    learning-science pages. Planned research (reading list and an own A/B test) is in
    [exemplar teardowns, section 7](exemplar-teardowns.md#7-research-to-plan-learning-success).

## 3. Contradictions between sources (recorded, not resolved)

| Topic | Position A | Position B | Where recorded |
|---|---|---|---|
| Script frozen before visuals? | [Kurzgesagt](../entities/kurzgesagt.md), Guardian, Alley: script/messages first | Sanderson's zeta video started from a picture; Guardian's story changed while format stayed fixed; a snippet says Sanderson revises after animation (unverified) | [script-first pipeline](../concepts/script-first-pipeline.md), [3Blue1Brown process](../processes/3blue1brown-video-process.md) |
| Question first or data first | Blinderman: start from a question | Davis and the Pudding editors explore data first; a trap only without a finding | [The Pudding process](../processes/the-pudding-visual-essay-process.md) |
| Ease vs effort | Cognitive load, Mayer, Sanderson's clarity: minimise effort | Desirable difficulties, productive failure, Muller: clearer-feeling versions can teach less | [strand: learning science](strand-learning-science.md), [strand: visual math craft](strand-visual-math-craft.md) |
| Example first or problem first | Worked examples for novices | Productive failure: attempt first | [strand: learning science](strand-learning-science.md) |
| Coherence vs charm | Seductive details harm learning | Case, Evans, Urban, Holmes use humour, characters, delight on purpose | [coherence and seductive details](../concepts/coherence-and-seductive-details.md) |
| Minimal vs dense | Tufte data-ink; Reynolds and Alley minimal slides | Wilke and Bateman against over-minimal; Tufte wants dense slides | [strand: information design](strand-information-design.md), [strand: slides](strand-slides-course-material.md) |
| Analogy first or instance first | ADEPT opens with an analogy | Sanderson opens with instances; Evans lists strained analogies as confusing | [strand: visual math craft](strand-visual-math-craft.md) |
| Interaction amount | Case: something always interactive | Victor: interaction is a burden; NYT: readers just scroll | [interaction as a cost](../concepts/interaction-as-a-cost.md) |
| Scroller vs stepper | Practitioners prefer scroll | Zhi et al.: better comprehension with a slideshow; McKenna: no engagement difference | [scroller vs stepper](../concepts/scroller-vs-stepper.md) |
| Sandbox value | Hohman et al.: stand-out pattern | Case: novices "could drown"; put it last | [strand: interactive articles](strand-interactive-articles.md) |
| Size of Mayer's effects | Medians d 0.4-1.7 | Pooling of his own studies g = 0.37; tallies disagree (redundancy 0.87 vs 0.10) | [cognitive theory of multimedia learning](../concepts/cognitive-theory-of-multimedia-learning.md) |
| Test before delivery? | frontend-design skill: screenshot review | web-artifacts-builder: avoid testing upfront | [render, look, fix loops](../concepts/render-look-fix-loops.md) |
| Can distillation be delegated? | Research Debt: needs research-level understanding | This wiki's premise: a model can do much of it from text | [strand: interactive articles](strand-interactive-articles.md) |
| Tester: expert or learner? | Kurzgesagt, [Distill](../entities/distill-pub.md): experts | Evans: learners, not experts | [common shape](../processes/common-shape.md) |
| Interpretation in figure descriptions | Blind readers mostly wanted none | Sighted readers wanted a story | [strand: accessible and inclusive explanations](strand-accessible-and-inclusive-explanations.md) |
| Motion duration | [Chartability](../entities/chartability.md): 2 s ceiling | Heer-Robertson transition timings used elsewhere | same |
| Leading and fonts | Butterick 120-145%, no system fonts | Admired sites 150-170% (12 of 16 measured), Distill 2019 uses system fonts | [strand: aesthetics](strand-aesthetics.md), [exemplar teardowns](exemplar-teardowns.md) |
| Learning prompts | Learning science: prediction, recall, self-explanation prompts | No admired page measured uses any of them | [predict, then reveal](../patterns/predict-then-reveal.md), [exemplar teardowns](exemplar-teardowns.md) |
| Colour budget and contrast | Wiki rules: at most 4-5 bound hues, text at 4.5:1 | Ciechanowski binds 14-33 hues per article (about 5 per figure) with prose hues at 2.1-3.5:1 | [colour-coded vocabulary](../patterns/colour-coded-vocabulary.md), [colour for explanation](../concepts/colour-for-explanation.md) |
| Phone figures | "Reflow, don't shrink" | Admired interactive pages shrink vector figures and stay usable; only Reuters reflows | [page layout](../concepts/page-layout-and-figure-width-ladder.md) |
| Kapur's study as described | Sanderson: basketball, middle school | Kapur 2015: soccer, ninth grade, Singapore | [problem before instruction](../concepts/problem-before-instruction.md) |
| Explanation taxonomies | Keil: by causal pattern | [Diataxis](../entities/diataxis.md): by reader need | [explanation types and strategy selection](../concepts/explanation-types-and-strategy-selection.md) |

## 4. Known gaps in the evidence base
- Many learning-science numbers and most LLM-paper figures are **search-snippet level** (the slide strand was upgraded on 2026-12-03: 16 of its 17 notes now rest on full or partial reading of primary or open secondary texts; only the Reynolds note is still snippet-level, see [strand: slides](strand-slides-course-material.md)); see the
  `fetched:` fields and the evidence warnings on [cognitive theory of multimedia learning](../concepts/cognitive-theory-of-multimedia-learning.md)
  and [strand: LLM-generated](strand-llm-generated-explanations.md).
- **Exemplars were read, not looked at**: partly closed on 2026-12-03, when 16 pages (Ciechanowski, Red Blob Games,
  Distill, Pudding, Reuters, samwho, Alammar, Seeing Theory, Polygons, Setosa) were rendered, measured and sampled in a
  browser ([exemplar teardowns](exemplar-teardowns.md)). Still open: NYT stories (bot wall), 3Blue1Brown or Kurzgesagt
  videos frame by frame, SoME non-video entries.
- **Processes not documented**: Ciechanowski, Quanta's illustration desk, SAM / course-design teams, Vox; Kurzgesagt's
  script and metaphor design; 3Blue1Brown's own written process ([common shape](../processes/common-shape.md)).
- **Slide making** rests on one tutorial read through a summarising tool; the headline rules were rechecked against Alley's ASEE
  papers in the 2026-12-03 pass, the 15-words-per-minute figure was not
  ([assertion-evidence slide making](../processes/assertion-evidence-slide-making.md)).
- **Not covered at all**: emotional design and aesthetics-learning research; data comics research; MathML speech; mind
  maps; sequence and state diagrams.

## Lint 2026-12-03 (experiment)

Scope: the 104 raw notes in `raw/experiment-research/` (60) and `raw/measuring-explanations/` (44) and the 15 concept
pages created or changed by the first experiment (measurement concepts and the four misconception pages with their
two flow pages), plus the 3 older concept pages they touch. Checks: index listing, citation of raw notes, front matter,
cross-links, duplicates, unsourced claims. Fixed in the same pass: 18 concept pages and 2 syntheses added to
[the index](../index.md) (measurement concepts that were also missing), the raw-note table extended with the three
newer strands, 16 raw notes that only the experiment plans cited now cited from the topic misconception pages
("Fact sources" sections), cross-links from [misconceptions first](../concepts/misconceptions-first.md),
[comprehension test design](../concepts/comprehension-test-design.md) and the measuring strand, one arithmetic slip in
[cheap reader studies](../concepts/cheap-reader-studies.md) (83%, not 84%, for a 30% problem with 5 readers), and two
unmarked search-snippet figures (Lazonder and Harmsen d = 0.50, Chernikova g = 0.85) now marked unverified. No
duplicate concept pages found: [perceived clarity scales](../concepts/perceived-clarity-scales.md) and
[measuring liking and aesthetics](../concepts/measuring-liking-and-aesthetics.md) overlap on clarity but the second
points to the first.

Still open:

- **Snippet-only notes carry claims.** Six notes in scope are `search-snippets-only`:
  `raw/experiment-research/poe-simulations-and-inquiry-guidance-search.md`,
  `raw/experiment-research/second-chamber-misconceptions-search-2026-12-03.md` (a negative search result),
  `raw/measuring-explanations/adams-wieman-2011-instrument-development.md`,
  `.../judd-2012-stimuli-as-random-factor.md`, `.../obrien-2018-user-engagement-scale-short-form.md` (superseded by the
  full-text UES-SF note) and `.../rodriguez-2003-2005-item-format-evidence.md`. Upgrade to primary text where reachable.
- **Partial reads.** `openstax-university-physics-2-3-6-adiabatic-processes`, `pound-bell-spearman-2014-factory-physics-for-managers-excerpt`,
  `wikipedia-en-absolute-zero` and `wikipedia-en-kelvin` were read in part; the Wikipedia notes for absolute zero, kelvin and
  coefficient of performance have no revision ID (API rate-limited), so those facts cannot be pinned to a version.
- **Misconception evidence is mostly prediction, not measurement.** No study of lay misconceptions of the Bundesrat was
  found; the Kanban practitioner beliefs (M1 output half, M2, M4, M5) and the heat-pump lay models rest on FAQs,
  abstracts or expert argument ([Bundesrat](../concepts/bundesrat-and-second-chamber-misconceptions.md),
  [Kanban](../concepts/kanban-and-flow-misconceptions.md), [heat pump](../concepts/heat-and-heat-pump-misconceptions.md)).
  The pilot's open answers are the intended evidence; until then the plans' misconception lists stay hypotheses.
- **Unsourced-claim check was a paragraph-level scan, not a line-by-line audit.** Paragraphs with numbers and no link
  or assumption mark were read (about 15 hits, spot-checked against the raw notes: 7.4/17.2 %, 15 of 34, 38.7/8.8 %,
  3.58/3.68 all match). The remaining text of the 15 concept pages and the 104 raw notes was not re-verified against
  the sources.
- **Opportunity-cost convention dispute stays open** (net versus gross benefit forgone; Ferraro and Taylor versus
  Potter and Sanders), recorded on [opportunity-cost misconceptions](../concepts/opportunity-cost-misconceptions.md).
- **Index sorting.** The Concepts list was re-sorted alphabetically by title when the 18 entries were merged; entries
  that were previously in a different order may have moved.

## 5. Questions opened by the first experiment (2026-12)

From building and machine-testing four pages
([experiment README](../../experiments/2026-12-first-four/README.md); lessons in the
[text-to-explanation pipeline](../processes/text-to-explanation-pipeline.md#what-the-first-build-showed-2026-12-n--4-pages-simulated-readers-only)).
Everything they rest on is this project's observation on four pages with model reviewers and simulated readers.

1. **Do human skimmers lose what simulated skimmers lose, and does the skim rule help them?** The simulated hurried
   reader lost one transfer item per page and kept it after the polish pass, but no-text models scored the same. The
   pilot's confusion marks per section and its T3 answers are the first test
   ([skim rule](../processes/text-to-explanation-pipeline.md#the-skim-rule)).
2. **Can any model stand in for a lay reader's no-text baseline on well-known topics?** Frontier and weaker models
   both sat at ceiling without the page on all four texts. Open whether less-known topics, harder items or a
   different elicitation would leave headroom, or whether the human no-text group is the only baseline
   ([testing explanations with simulated readers](../processes/testing-explanations-with-simulated-readers.md)).
3. **Do the frozen item sets discriminate for humans?** Ceiling items were flagged on all four texts and reserve swaps
   proposed on three; the reserves are untested and some look as guessable as the items they replace.
4. **How many independent reviews are worth their cost, and when to stop?** A second review found real defects on all
   four pages, some caused by the first round of fixes. Unknown: what a third finds, how far two model reviewers agree
   on the same version, and which findings matter to readers ([quality rubric](../processes/quality-rubric.md#experiment-notes-2026-12)).
5. **How to title a page that asks a prediction question?** A title that states the finding (rubric A1) gave the
   prediction away on both prompted pages (E5); neutral titles fix the prompt but weaken the skim layer
   ([predict, then reveal](../patterns/predict-then-reveal.md)).
6. **Refutation order for skimmers.** Belief first protects the refutation; key sentence first protects the skimmer.
   The heading-carries-the-rule compromise is untested with readers ([wrong model made to fail](../patterns/wrong-model-made-to-fail.md)).
7. **How should added facts be flagged without clutter?** Boxed inline flags were criticised on all four pages; quiet
   raised marks were not criticised as clutter, but whether readers notice or use either is unknown
   ([flagged simplifications and sources](../patterns/flagged-simplifications-and-sources.md)).
8. **Should the revision step be allowed to change the plan?** Plan-level findings declined under the one-revision
   rule came back in the second review. Open: who decides, and how such changes are logged for the automatic plan
   critic (owner decision 4).
9. **What does a run cost per step, and which steps can be cut?** About 11 million tokens and about 4 hours for four
   pages in total (this project's measurement), with no per-step split; which steps find the defects that matter is
   unknown until reader data exist.
10. **Where do system-level fixes go?** Flag style, the 640 px shrink, a 320 px rule and the slider size were found on
    several pages and declined per page; the page system needs a versioned place for them
    ([page system from tokens](../patterns/page-system-from-tokens.md)).
11. **Do revisions that add text cost readers?** Polish and fixes grew pages by a few percent while every reviewer
    asked for about 10 % less in the first review; whether length, two-line headings and repeated claims change reading time or
    comprehension is untested.

