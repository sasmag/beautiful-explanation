# Log

## [2026-12-02] setup | Repository scaffold and schema

## [2026-12-02] ingest | Strand: learning science
17 raw notes in `raw/learning-science/`, all search-snippets-only (abstracts and secondary summaries). Feeds about 40 pages, among them cognitive load theory, CTML, ICAP, worked examples, self-explanation, retrieval practice and the learner-control evidence page. Overview: [strand: learning science](syntheses/strand-learning-science.md).

## [2026-12-02] ingest | Strand: explanation structure
18 raw notes in `raw/explanation-structure/`, all search-snippets-only. Feeds about 35 pages (answer-first structures, And-But-Therefore, curse of knowledge, examples and non-examples, explanation types). Overview: [strand: explanation structure](syntheses/strand-explanation-structure.md).

## [2026-12-02] ingest | Strand: explorable explanations
19 raw notes in `raw/explorable-explanations/` (11 full, 8 partial). Victor, Case, Nielsen, Matuschak, explorabl.es. Overview: [strand: explorable explanations](syntheses/strand-explorable-explanations.md).

## [2026-12-02] ingest | Strand: interactive articles
18 raw notes in `raw/interactive-articles/` (9 full, 9 partial). Distill, Red Blob Games, Ciechanowski, Setosa, Alammar, Hohman et al. Overview: [strand: interactive articles](syntheses/strand-interactive-articles.md).

## [2026-12-02] ingest | Strand: data storytelling
21 raw notes in `raw/data-storytelling/` (8 full, 12 partial, 1 snippets). NYT, The Pudding, Reuters, FT, scrollytelling. Overview: [strand: data storytelling](syntheses/strand-data-storytelling.md).

## [2026-12-02] ingest | Strand: information design
16 raw notes in `raw/information-design/` (1 full, 6 partial, 9 snippets). Tufte, Bertin, Cleveland and McGill, Munzner, Shneiderman, Few, Draco. Overview: [strand: information design](syntheses/strand-information-design.md).

## [2026-12-02] ingest | Strand: static visual formats
19 raw notes in `raw/static-visual-formats/` (7 full, 12 partial). Diagrams with a grammar, comics, one-pagers, timelines, Isotype. Overview: [strand: static visual formats](syntheses/strand-static-visual-formats.md).

## [2026-12-02] ingest | Strand: visual math craft
16 raw notes in `raw/visual-math-craft/` (5 full, 10 partial, 1 snippets). 3Blue1Brown, SoME, Veritasium, Strogatz, Freya Holmer. Overview: [strand: visual math craft](syntheses/strand-visual-math-craft.md).

## [2026-12-02] ingest | Strand: aesthetics
13 raw notes in `raw/aesthetics/` (1 full, 12 partial). Served CSS of admired sites, typography, palettes, contrast, motion. Overview: [strand: aesthetics](syntheses/strand-aesthetics.md); teardown: [explanation site design teardowns](syntheses/explanation-site-design-teardowns.md).

## [2026-12-02] ingest | Strand: slides and course material
12 raw notes in `raw/slides-course-material/`, all search-snippets-only (no host could be fetched). Assertion-evidence, slidedocs, Presentation Zen, course sequencing. Overview: [strand: slides and course material](syntheses/strand-slides-course-material.md).

## [2026-12-02] ingest | Strand: tooling
15 raw notes in `raw/tooling/` (2 full, 12 partial, 1 snippets). Vega-Lite, Observable Plot, Mermaid, D2, Penrose, Bluefish, Rough.js, slide tools, LLM chart/TikZ generation papers. Overview: [strand: tooling](syntheses/strand-tooling.md).

## [2026-12-02] ingest | Strand: LLM-generated explanations
14 raw notes in `raw/llm-generated-explanations/` (2 full, 4 partial, 8 snippets; most paper hosts did not resolve). Generative UI, GenUI, Learn Your Way, Code2Video, DiagrammerGPT, Anthropic skills, screenshot-feedback loops. Overview: [strand: LLM-generated explanations](syntheses/strand-llm-generated-explanations.md).

## [2026-12-02] ingest | Strand: accessible and inclusive explanations
15 raw notes in `raw/accessible-and-inclusive-explanations/` (4 full, 9 partial, 2 snippets). Figure description, Chartability, Olli, COGA, plain and easy-read language, accessible slides. Overview: [strand: accessible and inclusive explanations](syntheses/strand-accessible-and-inclusive-explanations.md).

## [2026-12-02] ingest | Strand: non-STEM and professional explanation
22 raw notes in `raw/non-stem-and-professional-explanation/` (12 full, 9 partial, 1 snippets). Legal design, process diagrams, scenarios, argument maps, Wardley maps, C4. Overview: [strand: non-STEM and professional explanation](syntheses/strand-non-stem-and-professional-explanation.md).

## [2026-12-02] ingest | Strand: other traditions and critiques
23 raw notes in `raw/other-traditions-and-critiques/` (8 full, 12 partial, 3 snippets). Wagenschein, Sendung mit der Maus, Metaplan, zukai and bansho, French TV explainers, critiques of the explainer canon. Overview: [strand: other traditions and critiques](syntheses/strand-other-traditions-and-critiques.md).

## [2026-12-02] ingest | Strand: production processes
17 raw notes in `raw/production-processes/` (11 full, 5 partial, 1 snippets) plus 1 note in `raw/process-layer/` (Alley's assertion-evidence tutorial, partial). Documented processes of Kurzgesagt, 3Blue1Brown, Distill, The Pudding, Nicky Case, Red Blob Games, Julia Evans, newsroom desks. Overview: [strand: production processes](syntheses/strand-production-processes.md).

## [2026-12-02] synthesis | Pattern catalogue, process layer, open questions
- [Pattern catalogue](patterns/README.md): 46 pattern pages merged from about 230 candidate patterns proposed by the strands; all carry the schema's eight sections.
- Process layer: 12 pages in `processes/`, eight documented maker processes plus [common shape](processes/common-shape.md), [text-to-explanation pipeline](processes/text-to-explanation-pipeline.md), [quality rubric](processes/quality-rubric.md) and [assertion-evidence slide making](processes/assertion-evidence-slide-making.md).
- [Open questions](syntheses/open-questions.md): contradictions, research gaps and prioritised decisions for the owner.

## [2026-12-02] lint | Whole-wiki lint and index rebuild
Checked mechanically (script, re-run until clean): front matter (title, type, tags, sources, updated) on all 316 pages, type matches folder, every `sources:` path exists, every relative link resolves (3,888 relative links after fixes, 0 broken), orphans, pattern sections.
Fixed:
- Merged duplicate concept page `render-validate-repair-loop` into [render, look, fix loops](concepts/render-look-fix-loops.md) (content, sources and tags folded in; 8 pages relinked).
- Added about 190 cross-links where a page named an entity that has its own page without linking it (first mention per page).
- Linked three orphans: [Jean-luc Doumont](entities/jean-luc-doumont.md), [Napkin.ai and Gamma](entities/napkin-ai-and-gamma.md), [strand: explanation structure](syntheses/strand-explanation-structure.md).
- Rebuilt [index](index.md): every page with a one-line summary, grouped by type, Start here section, raw-note counts per strand (276 notes).
Left as is:
- Concept/pattern pairs on the same subject (e.g. assertion-evidence slide, contrasting cases, plan then render / plan before render) are kept: concept pages hold the evidence, pattern pages the recipe, and they link each other.
- [Interaction as a cost](concepts/interaction-as-a-cost.md) and [cost of interactivity](concepts/cost-of-interactivity.md) overlap but split reader cost from author cost explicitly; kept, already cross-linked.
- Overlapping chooser pages (format selection by question, visual form decision rules, chart choice by relationship) and rubric pages (explanation quality rubrics, evaluating generated explanations, quality rubric) are not merged; candidates for a later consolidation.
- 4 entity mentions remain unlinked because they occur only in headings or inside existing link text.
- Unsourced-claim audit was not done page by page; three strands (learning science, explanation structure, slides) rest wholly on search snippets.

## [2026-12-03] ingest | Deepening: primary sources for the three snippet-only strands
The first pass left learning science, explanation structure and slides resting wholly on search snippets. One agent
per strand re-read primary sources (full-text PDFs via direct download) and upgraded raw notes, concept pages and the
Evidence sections of the affected patterns. Snippet-only notes now: learning science 12/26, explanation structure
13/21, slides and course material 1/17.
Main corrections:
- Mayer 2021 median effect sizes confirmed from his 2023 chapter; several earlier figures (coherence 23/23, signaling
  24/28 at 0.41, segmenting 0.82) are not in it and stay unverified. PMC7940870 is Castro-Alonso et al. 2021, not Mayer.
- Independent meta-analyses give smaller effects than Mayer's own: signaling g 0.43, segmenting g 0.34, seductive-detail
  removal g 0.33, modality g 0.38 (0.20 after bias adjustment); verbal redundancy mildly positive, against the CTML
  prediction.
- Refutation text g 0.41, 0.28 after trim-and-fill. Tversky et al. 2002 is a methodological critique, not a verdict
  against animation. ICAP rests on one new lab study plus re-readings.
- Concreteness fading: Kaminski et al. 2008 counter-result confirmed. Problem-first vs instruction-first depends on prior
  knowledge in the opposite direction to the simple prediction (He, Fiorella & Lemons 2025).
- Slides: Garner & Alley 2013, Mayer et al. 2018 slideshow study, Kosslyn et al. 2012 and Merrill 2002 read in full.
Still unreachable (paywalled): Sweller et al. 2019, Fyfe et al. 2014, several principle-level meta-analyses, Kapur.

## [2026-12-03] lint | Link and source-path check after deepening
Mechanical check over 611 markdown files: relative links, `sources:` paths, front matter. Fixed what was broken.

## [2026-12-03] query | Owner decisions on success measure, format, fact binding, plan review, next step
Recorded in [owner decisions](syntheses/owner-decisions.md). Next: exemplar teardowns and a first four-text experiment, in parallel.

## [2026-12-03] ingest | Exemplar teardowns, measuring explanations, first experiment plans
- Browser teardowns of Ciechanowski, Red Blob Games, Distill, data-journalism pages and explainer blogs in
  `raw/exemplar-teardowns/`; comparison and proposed default token set in
  [exemplar teardowns](syntheses/exemplar-teardowns.md) and [page system from tokens](patterns/page-system-from-tokens.md).
- New strand [measuring explanations](syntheses/strand-measuring-explanations.md): comprehension items, perceived vs
  actual learning, aesthetics and load scales, simulated readers, minimal protocol.
- First experiment planned in `experiments/2026-12-first-four/` (heat pump, German federal legislation, opportunity
  cost, Kanban WIP limits): inputs, plans awaiting owner review, protocol README, German review sheet.

## [2026-12-03] synthesis | First experiment built: four pages, critique, machine round, pilot package

Workflow first-four-build (28 agents). RB1 misconception research per topic, RB2 (prompts and interaction) and
RB3 (measurement gaps) written to raw/experiment-research/, raw/measuring-explanations/ and
wiki/syntheses/strand-measuring-explanations.md. Shared page system (Literata, OFL, embedded) in
experiments/2026-12-first-four/shared/. Plans finalized, added claims sourced, items frozen (items.md).
Four single-file pages rendered, independently reviewed in the browser and revised once (critique.md per text;
no console errors). Simulated machine round per text (results/machine-round.md): careful readers at ceiling,
hurried readers miss one transfer item each, misconception holders 2-4/4. No-text screen answered nearly all
items, but it was not blind (keys visible in items.md): items are likely too easy for a frontier model and the
screen must be repeated with a stripped, shuffled item sheet and a weaker model. RB2: predicting helps mainly on
items close to the prompt; interaction without a question shows no comprehension gain. RB3: no validated clarity
scale for written explanations; Leppink load items stay as a proxy. Pilot package: four questionnaire.html files
and a German pilot-guide.md.

## [2026-12-03] synthesis | First experiment: polish pass, second review, blind no-text screen

Polish pass front-loaded each scene's key sentence and made headings and figure titles state the full point;
second independent browser review (one remaining fail: heat-pump E4 generative activity) and one fix round per
page, logged in each critique.md. Stripped, shuffled item sheets (results/blind-sheet.md, blind-key.md). First
blind run invalid (answerers never saw the sheet); rerun: no-text Haiku and Sonnet score at or near ceiling on all
four texts (heat-pump 4/2 both; legislation 3/2 and 4/2; opportunity cost 4/2 both; Kanban 4/2 both), the same as
the hurried skim of the polished pages. Conclusion: the frozen items leave no model-level headroom for a page
effect; whether they discriminate for humans is open until the pilot. Reserve swaps proposed per text in
results/blind-round.md, not applied.

## [2026-12-03] synthesis | Lessons of the first build folded in; lean ad-hoc build test

Pipeline (still DRAFT) gains "What the first build showed": 16 recurring defect classes counted over four pages,
the skim rule with its refutation exception, cost as this project's measurement (about 11 million subagent tokens
and about 4 h for four pages including polish). Rubric gains B9 skim test, C9 titles true on their own, E5 prompt
not given away, F4 flags readable, and a two-independent-reviews protocol. New process page
testing-explanations-with-simulated-readers.md. Experiment notes on nine pattern pages; 11 new open questions.
Heat-pump page: two self-explanation prompts added for rubric E4 (conflicts with owner answer G11 in the plan;
owner to decide). Ad-hoc test (experiments/2026-12-adhoc-1, "Base rate fallacy"): one lean pass with the updated
wiki; independent review 31 pass, 11 doubt, 0 fail, about on par with the full-process pages on most blocks
(confounded: simpler topic, shorter page, lessons already in the wiki); losses are the missing review-and-fix
pass, no evidence beyond the input, no outcome check. Gaps found: no pattern for conditional-probability content
(natural frequencies, icon arrays, frequency trees).

## [2026-12-03] ingest | Action knowledge: seven strands

Owner request: close the wiki's gap in action knowledge (knowing how to do something), generally and not only for
conversations. Seven research strands with 106 new raw notes (59 full, 47 partial, none snippet-only):
skill-learning-science 16, procedural-instructions 16, decision-and-tacit-knowledge 13, interpersonal-skills 15,
motor-tool-and-behaviour 16, how-to-exemplars 14, measuring-performance 16; one strand overview each in
wiki/syntheses/. Concept synthesis: hub concepts/knowledge-types-for-explanation.md (six kinds of action knowledge,
recognition cues, forms, hand-over to practice, measurement) plus 27 further concept pages and 5 entities (Klein,
Bandura, van Merriënboer, Ericsson, Calgary-Cambridge guide); 16 concept and 3 entity pages extended. Pattern
synthesis: 15 new patterns in catalogue section 7 (now 61 patterns) and a selection guide by kind of knowledge; 13
existing patterns extended. Integration: pipeline (still DRAFT) gains step 0 "classify the knowledge type(s)" with
default patterns and hand-over per kind; quality rubric gains group I (14 action-knowledge criteria, each with source)
and H4 (readers can do); new synthesis syntheses/action-knowledge.md (ten findings, what transfers from concept
patterns and what does not, page vs practice, contradictions, measuring skills as assumption about the owner's
marketplace); open-questions section 6 (17 questions); hub linked to the new patterns. Core finding: a page reaches at
most the declarative stage of a skill, so the output is a kit (show, train, aid, hand over, check); no source tests a
written or generated explanation of action knowledge on its own. Lint of all pages dated 2026-12-03 (242): no dead
links, anchors or sources: paths; no orphans. Fixed an unsupported "Bandura-based" attribution in
strand-interpersonal-skills.md (the Fukkink note names Dowrick and Hosford).

## [2026-12-04] synthesis | Action kit 1 built: "Leistung kritisieren" (inherited case)

First worked-example kit for action knowledge (owner decision 6.1), in
[experiments/2026-12-action-kit-1/](../experiments/2026-12-action-kit-1/README.md): owner interview, plan, lesson,
job aid (one A4 page), check with draft SJT keys and an open next-turn task, trainer sheet D1–D17 (active trigger,
decision 6.2), German contrast note against a plain "unit plus check", and part F, a copy-paste AI role-play prompt
(owner request). Two independent reviews of the kit, one of the role play. Three simulated two-agent role-play runs
(won't ×2, hindered) drove the prompt from v3 to v5: facts aligned with the lesson, a defined "klare Ansage",
withdrawal vs reluctant agreement, pretext checking, learner relativising as a tipping point, V7 per part. Two
feedback defaults are set pending owner/trainer decision (D11: standard never stated → C = V4; D16: indirect
predecessor criticism caps V3). Lessons filed as experiment notes on five pattern pages and open questions 6.18–6.25.
Not yet done: a real chat-model run, a human pilot, trainer confirmation of D1–D17; lesson length (about 3,200
words) is still over the 12–15-minute budget.

## [2026-12-04] ingest | LearnHarness repository and the idea of a learning harness

Owner request: research <https://github.com/amosblomqvist/learnharness> (research only, overnight run). New strand
`raw/learning-harnesses/` with 12 notes (6 full, 4 partial, 2 search-snippets-only): README, the author's theory of
teaching, prober/teacher/shared prompts, practice doctrine, artefact sub-agents, architecture and knowledge graph,
design history with flashcards and plugins, site and reception, the predecessor `learn` skill, Jane Street's
socratic-tutor skill, comparable systems, research pointers. Repository read from a clone at commit 3b57d21
(0.8.0); prompts and theory read in full, architecture and history by delegated readers with quotes re-checked;
web pages through a summarising tool; research evidence beyond what the wiki held is search excerpts only. New
pages: [entities/learnharness.md](entities/learnharness.md), [concepts/learning-harness.md](concepts/learning-harness.md)
(page, kit and harness compared; seven parts; two decisions),
[syntheses/learnharness-teardown.md](syntheses/learnharness-teardown.md). Findings: a worked-out design with no
outcome evidence and no cited research; most mechanisms agree with the wiki's sources; three contradictions recorded
(felt obviousness as end condition, a check after every step for everyone, checks on still-active material); the
author removed every stored state of the learner's understanding and lists the learner model as unsolved; teaching
part fits derivable knowledge, practice part looks reusable for action-knowledge kits, nothing for narrative; no
counterpart to this wiki's work on presentation. Open questions section 7 (12 items). Not obtained: the author's
videos and essays, GitHub API data, issue discussions. Unchanged and still open from the previous entry: real
chat-model run of role-play prompt v5, trainer confirmation of D1–D17, lesson length.

