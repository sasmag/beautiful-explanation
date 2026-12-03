---
title: Quality rubric for explanations (traceable criteria)
type: process
tags: [process, rubric, evaluation, critic, review, checklist, action-knowledge]
sources: [raw/learning-science/noetel-2022-multimedia-design-overview-of-reviews.md, raw/production-processes/distill-review-process-and-worksheet.md, raw/interactive-articles/distill-reviewer-worksheet.md, raw/visual-math-craft/sanderson-2023-maths-pedagogical-curse.md, raw/visual-math-craft/sanderson-2022-some2-results.md, raw/visual-math-craft/sanderson-2023-some3-results.md, raw/learning-science/mayer-2017-using-multimedia-for-e-learning.md, raw/learning-science/mayer-2021-principle-tables-secondary.md, raw/learning-science/mayer-research-meta-analysis-and-noetel-2021.md, raw/learning-science/sundararajan-adesope-2020-seductive-details.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/explorable-explanations/case-neurotic-neurons-design-patterns.md, raw/interactive-articles/patel-2017-making-of-line-drawing.md, raw/interactive-articles/patel-2022-making-of-circle-drawing.md, raw/production-processes/corum-see-think-design-produce-3.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/accessible-and-inclusive-explanations/chartability-workbook.md, raw/static-visual-formats/brown-c4-model.md, raw/other-traditions-and-critiques/carpenter-2013-fluency-illusion.md, raw/interpersonal-skills/fukkink-trienekens-kramer-2011-video-feedback-meta-analysis.md, raw/measuring-performance/ilgen-2015-checklists-vs-global-rating-scales.md, raw/how-to-exemplars/wikihow-writers-guide.md, raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md, raw/procedural-instructions/eiriksdottir-catrambone-2011-procedural-instructions-principles-examples.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md, raw/decision-and-tacit-knowledge/klein-1995-naturalistic-decision-making-and-rpd.md, raw/decision-and-tacit-knowledge/kahneman-klein-2009-conditions-for-intuitive-expertise.md, raw/decision-and-tacit-knowledge/marewski-gigerenzer-2012-heuristic-decision-making-in-medicine.md, raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md, raw/skill-learning-science/taylor-russ-eft-chan-2005-behavior-modeling-training.md, raw/interpersonal-skills/loewenstein-thompson-gentner-1999-analogical-encoding-negotiation.md, raw/interpersonal-skills/baldwin-1992-positive-and-negative-models.md, raw/skill-learning-science/keith-frese-2008-error-management-training.md, raw/decision-and-tacit-knowledge/klein-borders-2016-shadowbox-training.md, raw/interpersonal-skills/gilligan-2021-cochrane-medical-student-communication.md, raw/interpersonal-skills/kluger-denisi-1996-feedback-intervention-meta-analysis.md, raw/motor-tool-and-behaviour/sheeran-harris-epton-2014-risk-appraisals-meta-analysis.md, raw/motor-tool-and-behaviour/peters-ruiter-kok-2013-threatening-communication.md, raw/motor-tool-and-behaviour/ashford-bennett-davids-2006-observational-modeling-meta-analysis.md, raw/motor-tool-and-behaviour/fiorella-2017-first-person-video-modeling.md, raw/procedural-instructions/degani-wiener-1990-human-factors-of-flight-deck-checklists.md, raw/motor-tool-and-behaviour/sheeran-listrom-gollwitzer-2024-implementation-intentions-642-tests.md, raw/skill-learning-science/blume-2010-transfer-of-training-meta-analysis.md, raw/motor-tool-and-behaviour/lally-2010-how-habits-are-formed.md, raw/skill-learning-science/moore-2018-cochrane-communication-skills-training.md, raw/measuring-performance/davis-2006-physician-self-assessment-accuracy.md, raw/measuring-performance/shavelson-gao-baxter-1993-sampling-variability-performance-assessments.md, raw/measuring-performance/mcdaniel-2007-sjt-response-instructions-meta-analysis.md]
updated: 2026-12-03
---
# Quality rubric for explanations

A rubric for judging one explanation (an HTML page, a static figure set or a deck), assembled from the sourced
criteria elsewhere in this wiki. Every criterion names the wiki page it comes from; the pages carry the sources.
**The assembly, grouping, gates and weights are this wiki's proposal (assumption)**; no source validates the rubric
as a whole. It is meant both for human review and as a set of separate critic prompts in the
[text-to-explanation pipeline](text-to-explanation-pipeline.md).

## Where the criteria come from
- **[Distill](../entities/distill-pub.md) Reviewer Worksheet v0.3**: separate 1-5 scores for structure, writing, diagram/interface style, impact of
  diagrams, readability; integrity block ([Distill process](distill-article-and-review-process.md),
  [explanation quality rubrics](../concepts/explanation-quality-rubrics.md)).
- **SoME** (Sanderson): motivation and clarity weighted most, then novelty and memorability, judged for a named
  audience ([Summer of Math Exposition](../entities/summer-of-math-exposition.md)); and his binary
  [pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md).
- **Mayer's multimedia principles** (coherence, signaling, contiguity, segmenting, pre-training, multimedia,
  personalization) ([cognitive theory of multimedia learning](../concepts/cognitive-theory-of-multimedia-learning.md)).
- **Practitioner checklists**: Evans's 13 confusing patterns, Case's tricks and playtest lessons, Patel's
  one-concept-per-diagram, Corum's clear thought, C4 diagram rules, [Chartability](../entities/chartability.md) and WCAG thresholds.
- **Evaluation research**: felt clarity is not learning ([test with questions, not ratings](../patterns/test-with-questions-not-ratings.md)).
- **Action-knowledge research and practice** (group I and H4, added 2026-12-03): behaviour modelling, video feedback
  with observation forms, analogical encoding, error management, cognitive task analysis, recognition-primed decisions,
  if-then plans, self-efficacy, checklists, how-to makers (wikiHow, Evans, Google, Diataxis), and performance
  measurement ([knowledge types for explanation](../concepts/knowledge-types-for-explanation.md),
  [action knowledge](../syntheses/action-knowledge.md)).

## How to apply
- **Unit of judgement**: section, step or figure, not the whole piece, where the item allows; answer yes/no and point
  to the location (Sanderson's binary test; the [editorial lint pass](../patterns/editorial-lint-pass.md) schema
  {location, check, pass/fail, fix}).
- **Gates** (marked G) block shipping. **Scored** items use 1-5 like Distill. Do not sum preference-type scores
  with outcome scores (group H).
- **Named reader**: every item is judged for the reader stated in the plan (SoME3; [audience-specific explanation](../concepts/audience-specific-explanation.md)).
- **Check method**: A = automatic in a headless browser; J = LLM/VLM judge with screenshot and DOM text;
  H = human reviewer; R = reader test. Judges align only moderately with humans
  ([render, look, fix loops](../concepts/render-look-fix-loops.md)); treat J as triage.
- **Evidence column**: *research* = controlled studies (strength varies, see page); *practice* = documented
  practitioner rule; *assumption* = this wiki's inference; *project* = observed in this project's own first
  experiment (four pages, model reviewers and simulated readers, no human readers yet;
  [experiment notes](#experiment-notes-2026-12) below).
- **Review protocol** (project, assumption beyond it): two independent reviews, the second after the revision and
  blind to the first critique, and the whole rubric re-run after every fix pass. In the first experiment the second
  review still found real defects on all four pages, and on all four at least one of them was caused by an earlier
  fix ([text-to-explanation pipeline](text-to-explanation-pipeline.md#recurring-defect-classes)).
- **Tag system-level findings**: when a finding is about the shared page system (flag style, breakpoints, control
  sizes), say so; it is fixed once in the system, not per page.

## A. Point and reader
| ID | Criterion | Check question | Method | Evidence | Pages |
|---|---|---|---|---|---|
| A1 (G) | A finding worth showing | Can the main point be stated as one sentence with a verb, and is it more than a restatement of the topic? | J, H | practice | [finding before form](../concepts/finding-before-form.md), [pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md) (zeroth law), [The Pudding process](the-pudding-visual-essay-process.md) |
| A2 | Named reader who would care | Is the reader's prior knowledge stated, and is there a reason this reader cares? | J | practice | [audience-specific explanation](../concepts/audience-specific-explanation.md), checklist #7 |
| A3 | Form matches reader need | Is understanding-content kept apart from how-to, reference and tutorial content? | J | practice | [explanation types and strategy selection](../concepts/explanation-types-and-strategy-selection.md), [Diataxis](../entities/diataxis.md) |
| A4 | Novelty of substance | Is there a perspective or treatment hard to find elsewhere? (SoME; Distill "advancing the dialogue") | H | practice | [Summer of Math Exposition](../entities/summer-of-math-exposition.md), [Distill process](distill-article-and-review-process.md) |

## B. Motivation and structure
| ID | Criterion | Check question | Method | Evidence | Pages |
|---|---|---|---|---|---|
| B1 | Motivating opening | Does it open with a question, puzzle or concrete phenomenon rather than a promise of importance? | J | practice; research on problem-first is mixed | [motivation, macro and micro](../concepts/motivation-macro-and-micro.md), [concrete hook](../patterns/concrete-hook.md), [problem before instruction](../concepts/problem-before-instruction.md) |
| B2 | Micro-motivation | Does each new idea have a stated reason to be there? | J | practice | [motivation, macro and micro](../concepts/motivation-macro-and-micro.md) |
| B3 | Causal spine | Are steps joined by "but"/"therefore", not "and then"? | J | practice | [but/therefore spine](../patterns/but-therefore-spine.md), [and-but-therefore](../concepts/and-but-therefore.md) |
| B4 | Concrete before abstract | Is every definition, rule or formula preceded by an example or picture? | J | research + practice | [concrete before abstract](../concepts/concrete-before-abstract.md), [instances before the rule](../patterns/instances-before-the-rule.md), checklist #2-3, Evans pattern 9 |
| B5 | One new thing per step | How many new concepts per step for this reader? Are key terms pre-trained? | J | research (segmenting, pre-training) | [segmenting and pre-training](../concepts/segmenting-and-pre-training.md), [one new thing per step](../patterns/one-new-thing-per-step.md) |
| B6 | Misconception confronted | If the reader likely holds a wrong model, is it stated fairly and shown to fail? In a refutation paragraph, does the belief come first and the correction second, with the heading stating the correct rule? Is a first sentence that voices the belief marked as a belief? | J, R | research; project (order) | [misconceptions first](../concepts/misconceptions-first.md), [refutation text](../concepts/refutation-text-and-conceptual-change.md), [wrong model made to fail](../patterns/wrong-model-made-to-fail.md) |
| B7 | Focused structure | Organised and focused, no rambling (Distill "article structure") | J, H | practice | [explanation quality rubrics](../concepts/explanation-quality-rubrics.md) |
| B8 | Rediscoverable steps | Do derivations or mechanisms feel like moves the reader could have made? Is every condition a step relies on introduced before it (heat pump: pressure never introduced, so the stations "feel stipulated")? | H, J | practice | [rediscovery path](../concepts/rediscovery-path.md), checklist #5 |
| B9 | Skim test | Read only the headings, figure titles, captions, bold annotations and the first sentence of each paragraph: does each scene's point survive, and does nothing in this layer state a misconception as the page's claim? | J (a simulated hurried reader listing what it kept and lost), R | practice (headline test, inverted pyramid); project | [assertion-evidence slide](../patterns/assertion-evidence-slide.md) (headlines alone tell the argument), [main line plus details](../patterns/main-line-plus-details.md), [text-to-explanation pipeline, skim rule](text-to-explanation-pipeline.md#the-skim-rule) |

## C. Visual form
| ID | Criterion | Check question | Method | Evidence | Pages |
|---|---|---|---|---|---|
| C1 | Core ideas have figures | Does each core idea have a diagram (words plus pictures, not words alone)? | J | research (multimedia) | [cognitive theory of multimedia learning](../concepts/cognitive-theory-of-multimedia-learning.md), checklist #4 |
| C2 | Each figure carries one idea | Name the one concept per figure; would removing the figure lose anything (removal test)? Distill "impact of diagrams" | J, H | practice + research (coherence) | [explanatory versus decorative illustration](../concepts/explanatory-versus-decorative-illustration.md), [one diagram per concept](../concepts/one-diagram-per-concept.md), [Red Blob Games process](red-blob-games-interactive-tutorial-process.md) |
| C3 | Form fits the relation | Is the form chosen from the question or relationship (comparison, change, part-whole, process, structure)? | J | practice; perception research for charts | [form from the question](../patterns/form-from-the-question.md), [visual form decision rules](../concepts/visual-form-decision-rules.md), [graphical perception ranking](../concepts/graphical-perception-ranking.md) |
| C4 | Emphasis on the point | Does the strongest visual weight sit on what the sentence is about, with context muted? | J | research (signaling) | [signaling and contiguity](../concepts/signaling-and-contiguity.md), [accent on grey](../patterns/accent-on-grey.md) |
| C5 | Words at the parts | Direct labels and annotations next to the marks they describe; finding stated in the title? | A (label distance), J | research (spatial contiguity) | [annotate the finding](../patterns/annotate-the-finding.md), [text-figure integration](../concepts/text-figure-integration.md) |
| C6 (G) | Graphical integrity | Proportional ink, honest baselines, uncertainty shown, causal language only where causal | J, H | practice | [graphical integrity and proportional ink](../concepts/graphical-integrity-and-proportional-ink.md) |
| C7 | Diagram stands alone | Typed title, legend for every visual variable, labelled one-directional arrows, one abstraction level | J | practice | [self-explanatory diagram rules](../concepts/self-explanatory-diagram-rules.md) |
| C8 | Consistent colour vocabulary | One entity, one colour across prose, figure, formula and control; colour never the only cue. Also: does a hue mean one quantity (the whole bar or the remainder, not both)? Is a state colour ("at limit") used only where the state holds? Are hues checked at the opacity they are rendered (a translucent band shifts hue)? | A, J | practice; project (the extra checks) | [colour-coded vocabulary](../patterns/colour-coded-vocabulary.md), [semantic colour binding](../concepts/semantic-colour-binding.md), [colour for explanation](../concepts/colour-for-explanation.md) |
| C9 | Titles true on their own | Is every heading, figure title and annotation true as it stands, without a qualifier stated elsewhere? Does the caption carry the qualifier (conditions, scope) and describe the encoding, instead of repeating the title? | J | project; practice (finding headlines) | [annotate the finding](../patterns/annotate-the-finding.md), [text-to-explanation pipeline, skim rule](text-to-explanation-pipeline.md#the-skim-rule) |

## D. Coherence and language
| ID | Criterion | Check question | Method | Evidence | Pages |
|---|---|---|---|---|---|
| D1 | No seductive details | Is there anything interesting but irrelevant, especially at the top or beside the core figure (ornament, fun facts, music, gratuitous motion)? | J | research (coherence; size contested) | [coherence and seductive details](../concepts/coherence-and-seductive-details.md), SoME "clarity" |
| D2 | Jargon handled | Every term defined at first use or avoided; same word for the same thing ("knee" or "bend", not both); no pipeline vocabulary on the page ("the input", "the source text") | J | practice; project (pipeline vocabulary on 3 of 4 pages) | Distill "writing style"; [cognitive accessibility](../concepts/cognitive-accessibility.md), [plain language and easy read](../concepts/plain-language-and-easy-read.md) |
| D3 | Bounded analogy | Is each analogy limited to one property with its breaking point stated? | J | research (structure mapping) + practice | [bounded analogy](../patterns/bounded-analogy.md), [structure mapping and analogy](../concepts/structure-mapping-and-analogy.md), Evans pattern 3 |
| D4 | Realistic examples, why with what | Are examples from real use; does each feature come with why it matters? | J | practice | Evans patterns 5, 13 ([Julia Evans process](julia-evans-zine-process.md)) |
| D5 | Personal voice | Conversational, a person speaking | J | research (personalization) + practice | [cognitive theory of multimedia learning](../concepts/cognitive-theory-of-multimedia-learning.md), checklist #6 |
| D6 | Concise | Could 10% be cut without loss? "more clarity =/= more exposition" (Case). Is any claim stated more than twice (title, caption, "Notice" paragraph, description)? Name the cut, with a word count from one shared script | J, A (count) | practice; project (requested on 4 of 4 pages, reached on none) | [Nicky Case process](nicky-case-explorable-process.md), [editorial lint pass](../patterns/editorial-lint-pass.md) |

## E. Interaction, motion, active processing (when present)
| ID | Criterion | Check question | Method | Evidence | Pages |
|---|---|---|---|---|---|
| E1 | Interaction buys thinking | Does each control serve a prediction, a goal, a personal look-up or a simulation? Does the untouched default state show the point? No click-to-continue without a choice | J, A (default-state screenshot) | practice; research equivocal on learner control | [input-output figure](../patterns/input-output-figure.md), [interaction as a cost](../concepts/interaction-as-a-cost.md), [learner control and interactivity evidence](../concepts/learner-control-and-interactivity-evidence.md) |
| E2 | Explanation, not just output | Does the live figure show why, or only the algorithm's result? | J | practice | [Red Blob Games process](red-blob-games-interactive-tutorial-process.md) |
| E3 | Motion only for change | Is motion used only where change is the content; is there a static twin and a reduced-motion path? | A, J | research (mixed for animation) | [animation versus static graphics](../concepts/animation-versus-static-graphics.md), [motion and transition design](../concepts/motion-and-transition-design.md), [key-frame panels](../patterns/key-frame-panels.md) |
| E4 | Generative activity | Is there at least one prediction, self-explanation or recall prompt at a key point? Does a step the page needs live only inside a prompt's collapsed answer (a skimmer passes over it)? | J | research; project (Kanban scene 7) | [predict, then reveal](../patterns/predict-then-reveal.md), [self-explanation and recall prompts](../patterns/self-explanation-and-recall-prompts.md), [ICAP framework](../concepts/icap-framework.md) |
| E5 | Prompt not given away | Does anything the reader sees before committing (title, standfirst, scope line, headings, visible annotations, text under the buttons) state the answer? Is a goal's finding (label, headline) hidden until the goal is reached, with a no-JS path that shows it? Does the reveal land in view, with the reader's pick drawn against the truth? | J, A (DOM text above the prompt) | project (spoiled on 2 of 2 prompted pages); research on drawn gaps | [predict, then reveal](../patterns/predict-then-reveal.md), [prompt-item overlap](../concepts/prompt-item-overlap.md) |

## F. Integrity
| ID | Criterion | Check question | Method | Evidence | Pages |
|---|---|---|---|---|---|
| F1 (G) | Claims traceable | Is every factual claim tied to a source passage (claims ledger); are numbers in figures equal to numbers in the source? Are paraphrases no stronger than the source ("four in five" for 78.4 %)? Is arithmetic in rendered sentences recomputed (limits 4 + 2 + 5 do not hold 8)? | A (number match), J | practice; project (overreach or contradiction on 4 of 4 pages) | [source sheets and method sections](../concepts/source-sheets-and-method-sections.md), [flagged simplifications and sources](../patterns/flagged-simplifications-and-sources.md), Distill integrity block |
| F2 | Simplifications flagged | Are simplifications and conjecture labelled where they occur; are "obviously"/"clearly" absent? | J | practice | [flagged simplification](../concepts/flagged-simplification.md), checklist #8 |
| F3 | Limits stated | Are limitations of the explanation or evidence stated? | J | practice | Distill "limitations critically evaluated" |
| F4 | Flags readable | One flag per claim, at the end of the clause that carries the added claim, not mid-sentence; flags for added facts and simplifications, not for explanatory devices (owner decision 3); a back link from each ledger row; how many flag tab stops come before the first control? | J, A (count, position) | project (flag clutter on 4 of 4 pages) | [flagged simplifications and sources](../patterns/flagged-simplifications-and-sources.md), [owner decisions](../syntheses/owner-decisions.md) |

## G. Craft and accessibility
| ID | Criterion | Check question | Method | Evidence | Pages |
|---|---|---|---|---|---|
| G1 (G) | It works | Renders without console errors; no overlap or clipping at 1280, 640, 390 and 320 px; controls do something, including reset and keyboard paths, and leave the page in a consistent state | A, J | practice; project (640 px and state bugs) | [render, look, fix loop](../patterns/render-look-fix-loop.md), [generated explanation failure modes](../concepts/generated-explanation-failure-modes.md) |
| G2 (G) | Accessibility floor | Contrast 4.5:1 text / 3:1 marks; keyboard operable; figures named; reduced motion respected; reflow at 200% | A | standards | [accessibility checks for generated explanations](../concepts/accessibility-checks-for-generated-explanations.md) |
| G3 | Figure description | Short alt, visible long description in fixed order, data table for charts, claim separate. Does the description match the rendered figure (ranges, widths, labels), checked against the DOM after the last change? | A, J | practice + user studies; project (mismatch on 3 of 4 pages) | [layered figure description](../patterns/layered-figure-description.md), [describing explanatory figures](../concepts/describing-explanatory-figures.md) |
| G4 | Reading system | Measure, leading, figure-width ladder, a few tokens applied consistently | A, J | practice | [page system from tokens](../patterns/page-system-from-tokens.md), [typography for long-form reading](../concepts/typography-for-long-form-reading.md) |
| G5 | Not the default look | One register, one deliberate variation axis; no banned convergent defaults | J, H | practice | [distributional convergence and the AI look](../concepts/distributional-convergence-and-the-ai-look.md) |

## H. Outcome (outranks everything above)
| ID | Criterion | Check question | Method | Evidence | Pages |
|---|---|---|---|---|---|
| H1 | Readers can answer | Do readers answer questions that separate the target model from the common wrong one, without the page, ideally after a delay? | R (proxy: model quiz) | research | [test with questions, not ratings](../patterns/test-with-questions-not-ratings.md), [evaluating generated explanations](../concepts/evaluating-generated-explanations.md) |
| H2 | Confusion hotspots | Where do several readers report "I'm confused" or a question at the same place? | R (proxy: simulated reader) | practice | [learner feedback loops](../concepts/learner-feedback-loops.md), [Julia Evans process](julia-evans-zine-process.md) |
| H3 | Memorability | Is there a question or aha that stays? (SoME; subjective) | H, R | practice | [Summer of Math Exposition](../entities/summer-of-math-exposition.md) |
| H4 | Readers can do (action knowledge) | Do readers perform better on several short tasks with different surfaces ("what would you say next", "do it on this new case"), scored against the I1 behaviour list, and on "what should you do" judgement items with an expert key? Reported per level, never pooled with confidence or liking | R (proxy: model scoring of written responses, agreement with humans unmeasured) | research (one task gives G .12-.32, Shavelson et al.; SJT validity about .26, McDaniel et al.; self-assessment fails, Davis et al.) | [measuring action knowledge](../concepts/measuring-action-knowledge.md), [test with questions, not ratings](../patterns/test-with-questions-not-ratings.md), [situational judgement tests](../concepts/situational-judgement-tests.md) |

## I. Action knowledge (when the input teaches a performance)
Added 2026-12-03. Apply when step 0 of the [pipeline](text-to-explanation-pipeline.md#step-0-classify-the-knowledge-types-in-the-input)
classified any section as a procedure, judgement, interpersonal, motor or tool skill, habit or attitude (hub rows 2-6 of
[knowledge types for explanation](../concepts/knowledge-types-for-explanation.md)). The unit of judgement is the **kit**
(lesson, job aid, practice, hand-over), not one page. Sources are the research and practice named per row; the evidence
comes from training that included practice, never from a page alone, and no criterion has been tried on a generated kit
(cross-cutting caveats in [action knowledge](../syntheses/action-knowledge.md)).

| ID | Criterion | Check question | Method | Evidence | Pages |
|---|---|---|---|---|---|
| I1 (G) | Observable target | Is the target written as four to eight observable behaviours (plus a few global qualities), and do the model, the contrast, the practice feedback and the check all use that same list? | J | research (observation form 0.55 vs 0.21 between studies, Fukkink et al.; checklist and global ratings agree, Ilgen et al.) + practice ([Calgary-Cambridge](../entities/calgary-cambridge-guide.md)) | [observable behaviour checklist](../patterns/behaviour-checklist.md), [observation checklists and performance scoring](../concepts/observation-checklists-and-performance-scoring.md) |
| I2 (G) | Steps are executable | Is every step one action on one object, with where, what and the visible result? Would any step fit a how-to on a different task ("stay calm", "listen actively", "be rigorous")? If yes, it fails | J | practice (wikiHow bans generic steps; Evans; Google developer style; Diataxis expected results) | [do-see-fix step](../patterns/do-see-fix-step.md), [event segmentation and step structure](../concepts/event-segmentation-and-step-structure.md), [failure mode 7](../concepts/generated-explanation-failure-modes.md#action-knowledge-failure-modes) |
| I3 | Now vs later separated | Is the material for the moment of work (one route, imperatives, no teaching) a separate artefact from the lesson (principles, variants, the map)? | J | research (specific instructions best for first performance, general ones for transfer; Eiriksdottir & Catrambone, abstract) + practice (Diataxis) | [lesson plus job aid](../patterns/lesson-plus-job-aid.md), [perform now versus learn for later](../concepts/perform-now-versus-learn-for-later.md) |
| I4 | Conditions and cues explicit | Does each judgement step name the cue that triggers it ("how do I know"), when it does not apply, and, for a decision rule, the environment in which it was validated? | J | research (RPD cue learning, Klein; intuition valid only in regular environments with feedback, Kahneman & Klein; ecological rationality, Marewski & Gigerenzer) | [if-then decision card](../patterns/if-then-decision-card.md), [recognition-primed decisions](../concepts/recognition-primed-decisions-and-intuitive-expertise.md), [fast-and-frugal heuristics](../concepts/fast-and-frugal-heuristics.md) |
| I5 (G) | Omissions flagged, not filled | Where the input lacks decisions, cues or the *how* of an action, is the gap flagged or asked about, rather than invented? | J, H | research (experts omit about 70% of decisions; 73% of decision steps in one surgical study, Sullivan et al., abstract) | [cognitive task analysis and expert omission](../concepts/cognitive-task-analysis-and-expert-omission.md), [flagged simplification](../concepts/flagged-simplification.md) |
| I6 | A model performance is shown | Is the skill shown done once as a whole, in a realistic case, with what the performer notices, intends and rejects made visible (not only the outcome)? For habits and self-efficacy, is the model a coping model, not a polished expert? | J | research (behaviour modelling, 117 studies, Taylor et al., abstract; modelling examples, van Gog & Rummel; coping models, Bandura 1977) + practice (cognitive apprenticeship) | [modelled performance with visible thinking](../patterns/modelled-performance-with-visible-thinking.md), [modelling examples and demonstrations](../concepts/modelling-examples-and-demonstrations.md), [cognitive apprenticeship](../concepts/cognitive-apprenticeship.md) |
| I7 | Contrast with a comparison prompt | Is there a weak version or a second case, differing only in the target behaviours, on the same screen, with an explicit "what do they share / what differs" prompt? Is the weak version a real temptation, not a caricature? | J | research (comparing two cases: 48% vs 16% used the principle a week later, Loewenstein et al.; negative models aid generalisation, Baldwin, abstract) | [good and weak model pair](../patterns/good-and-weak-model-pair.md), [contrasting cases](../patterns/contrasting-cases.md), [failure mode 11](../concepts/generated-explanation-failure-modes.md#action-knowledge-failure-modes) |
| I8 | Errors and recovery shown | Are the typical errors of action shown with how to notice them and how to recover, at the steps where they occur? | J | research (error management d = 0.44, adaptive transfer 0.80, software training, Keith & Frese) + practice (error notes in minimal manuals) | [mistake gallery and error-framed practice](../patterns/mistake-gallery-and-error-framed-practice.md), [error management](../concepts/error-management-and-learning-from-errors.md), [do-see-fix step](../patterns/do-see-fix-step.md) |
| I9 | Commit before feedback | In practice items, does the learner commit (choose, rank, write a line) before seeing the expert answer and its rationale? Is feedback about the task and specific to the behaviour list, without praise or comparison to others? | J | research (ShadowBox d = .38-.63 on agreement with experts, Klein & Borders, vendor-affiliated; specific feedback SMD 0.58, Gilligan et al.; over a third of feedback effects negative, Kluger & DeNisi) | [commit, then compare with the expert](../patterns/commit-then-compare-with-expert.md), [feedback interventions](../concepts/feedback-interventions.md) |
| I10 | Why next to how and you can | Is every risk, cost or value statement paired with one concrete behaviour and one efficacy element? Are no consequences, statistics or testimonials invented? | J | research (risk plus efficacy: behaviour d .45 vs .23, Sheeran et al. 2014; threat only works under high efficacy, Peters et al.; abstracts) | [why, how, you can](../patterns/why-how-you-can.md), [intention-behaviour gap and persuasion](../concepts/intention-behaviour-gap-and-persuasion.md), [failure mode 12](../concepts/generated-explanation-failure-modes.md#action-knowledge-failure-modes) |
| I11 | Form shown from the operator's view (motor and tool) | Are manual and software actions shown from the performer's position, one control per step, with cues worded as the effect on the world, and practice on a matching start state? | J | research (demonstration changes form 0.77 more than outcome 0.17, Ashford et al., abstract; first-person view, Fiorella et al.; external-focus effect contested, Chua vs McKay) | [operator-view demonstration](../patterns/operator-view-demonstration.md), [attentional focus of instructions](../concepts/attentional-focus-of-instructions.md) |
| I12 | Verification lists fit the pause | Is a checklist for known steps short, read at a named pause point, critical items first, each response naming a state? | J | practice + field studies (Degani & Wiener; Gawande; outcome evidence contested, Haynes vs Urbach) | [pause-point checklist and trigger card](../patterns/pause-point-checklist-and-trigger-card.md), [checklists and job aids](../concepts/checklists-and-job-aids.md) |
| I13 (G) | Practice hand-over present | Does the kit end by naming the first real occasion as an if-then plan the learner rehearses aloud, who will notice or give feedback, what in the environment reminds, and a realistic time line (weeks to months for habits)? | J | research (if-then plans d = .36, bias-adjusted .15-.35, rehearsed > written, Sheeran et al. 2024; work environment matters most for open skills, Blume et al., second-hand; habits 18-254 days, Lally et al.) | [hand-over close](../patterns/hand-over-close.md), [implementation intentions](../concepts/implementation-intentions.md), [transfer of training](../concepts/transfer-of-training.md), [habit formation](../concepts/habit-formation.md) |
| I14 | Promise matches evidence | Does the material avoid claiming that reading it produces the skill, and does it say what needs practice and the workplace? Are confidence and liking kept out of the evidence of success? | J | research (communication training moves micro-behaviours by about SMD 0.2 in RCTs, Cochrane 2018; self-assessment barely tracks observed skill, Davis et al.) | [measuring action knowledge](../concepts/measuring-action-knowledge.md), [failure mode 13](../concepts/generated-explanation-failure-modes.md#action-knowledge-failure-modes) |

Which rows apply by kind (assumption): 2a: I2, I3, I5, I8, I11 (tools); 2b: I1-I3, I5, I6, I8, I9, I13; 2c: I12;
3a: I4, I5; 3b and 3c: I1, I4-I7, I9, I13; 4: I1, I4-I7, I9, I10, I13, I14; 5: I1, I2, I8, I11, I13; 6: I6 (coping
model), I10, I13, I14.

## Known tensions inside the rubric
- **Clarity felt vs learning**: a fluent explanation can raise confidence, not scores (Carpenter 2013 digest; Muller).
  So H outranks B-D, and judges should not reward ease for its own sake
  ([critiques of the explainer canon](../concepts/critiques-of-the-explainer-canon.md)).
- **Coherence vs charm** (D1 vs memorability, Case's characters, Evans's cute drawings): pass D1 when the charming
  element carries the mechanism ([strand: learning science](../syntheses/strand-learning-science.md)).
- **Minimal vs dense** (C2, D6 vs Tufte's "to clarify, add detail"): resolve by reader expertise
  ([expertise reversal effect](../concepts/expertise-reversal-effect.md)).
- **Mayer effect sizes** are smaller in self-paced settings such as web pages (pooled g = 0.27 learner-paced vs 0.41
  system-paced, Noetel et al. 2022) and larger for complex material (0.70 vs 0.20); expect C4, C5, D1 to prevent
  damage more than to produce gains ([cognitive theory of multimedia learning](../concepts/cognitive-theory-of-multimedia-learning.md)).
- **Rubric fit**: Distill's worksheet is for research articles; its fit to slides and school material is an (assumption).
- **Skim-first vs refutation order** (B9 vs B6): putting the key sentence first can put the correction before the
  belief, which weakens a refutation. Resolved in the first experiment by letting the heading carry the rule and the
  paragraph keep belief first (project, two pages).
- **Errors in the material** (I8 vs I6): error management and negative models help transfer; error-free modelling and
  positive self-modelling are the other tradition. Pass I8 when errors are framed and recovery is shown; the choice for
  novices is open ([error management](../concepts/error-management-and-learning-from-errors.md)).
- **Rules vs exact wording** (I2, I6 for interpersonal skills): behaviour modelling favours rule codes over scripts;
  conversation analysis shows single words matter. Sample lines pass when they illustrate a rule and are not offered as
  the thing to memorise, unless a wording study backs them ([conversation analysis and teachable wording](../concepts/conversation-analysis-and-teachable-wording.md)).
- **One route vs the map** (I3): one best way in the job aid (Google style) and the route plus map in the lesson
  (López-Alt) is this rubric's reading, not a tested rule ([lesson plus job aid](../patterns/lesson-plus-job-aid.md)).
- **Skim headings vs length and calm** (B9, C9 vs D6, G5): point-stating headings and titles added about 3-5 % text
  and two-line headings, which one second reviewer counted against beauty (project, opportunity cost).

## Experiment notes (2026-12)

This project's observations from applying the rubric eight times (a first and a second independent review on each
of four pages) in the [first experiment](../../experiments/2026-12-first-four/README.md); critiques in each folder's `critique.md`
([heat pump](../../experiments/2026-12-first-four/heat-pump/critique.md), [legislation](../../experiments/2026-12-first-four/german-federal-legislation/critique.md),
[opportunity cost](../../experiments/2026-12-first-four/opportunity-cost/critique.md), [Kanban](../../experiments/2026-12-first-four/kanban-wip-limits/critique.md)). Model reviewers,
no human check of which findings matter to readers.

- **Criteria that kept producing findings** on all four pages: B5, C2, C8, D6 and F1 (doubt or fail in at least one
  review per page). The criteria added or sharpened above (B9, C9, D2, D6, E5, F1, F4, G1, G3) are the checks those
  findings needed and the rubric did not name.
- **The skim test was not in the rubric** and was found by the simulated hurried reader of the machine round, which
  lost one transfer item on each page ([heat-pump machine round](../../experiments/2026-12-first-four/heat-pump/results/machine-round.md)). Reviewers
  had flagged its symptoms (repeated slogans, buried points) under D6 and B1 without naming the cause.
- **A pass in one review was not a pass in the next.** Opportunity cost B1 and heat pump B8 passed the first review
  and were doubts in the second; heat pump C8 went the other way after its fixes. The pages changed in between, so
  this does not measure reviewer agreement; it does show that a single review misses conceptual defects.
- **H1-H3 could not be judged by reviewers** ("not checkable before the pilot" in all eight); their notes named
  likely confusion hotspots, which the pilot can test.
- **Fails were few and fixable**: the first reviews failed E1 (a spoiled prompt), C8, D2 and the prose's
  desktop-only directions on a phone, all fixed in one revision; the second reviews failed nothing except heat pump
  E4, which has no prompt by owner decision G11. No gating criterion failed in either review; the gates C6 and F1
  were doubts on most pages.

## Format-specific additions
- **Slides**: headlines alone tell the argument; one claim per slide; titles unique
  ([assertion-evidence slide making](assertion-evidence-slide-making.md)).
- **Static one-pagers**: one surprising fact or a curated list under a hard budget ([one-page explainer](../patterns/one-page-explainer.md)).
- **Scroll stories**: each step states what changed; every step reachable by keyboard ([scrollytelling](../concepts/scrollytelling.md)).
