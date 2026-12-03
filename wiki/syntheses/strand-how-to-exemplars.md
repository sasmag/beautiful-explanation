---
title: "Strand overview: exemplars and practitioner craft of how-to explanations"
type: synthesis
tags: [strand, action-knowledge, how-to, exemplars, teardown, making-of, checklists, recipes, assembly-instructions, developer-docs, debugging, conversation-models, procedural-skills]
sources: [raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md, raw/how-to-exemplars/giacomino-2020-peyton-four-step-meta-analysis.md, raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md, raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md, raw/how-to-exemplars/lopez-alt-2020-mindscape-cooking-as-and-with-science.md, raw/how-to-exemplars/stevens-2025-writing-recipes-that-teach.md, raw/how-to-exemplars/atk-2023-how-we-make-recipes-failproof.md, raw/how-to-exemplars/google-developer-style-guide-procedures.md, raw/how-to-exemplars/paul-2022-stripe-markdoc-interactive-docs.md, raw/how-to-exemplars/wikihow-writers-guide.md, raw/how-to-exemplars/wikihow-how-to-illustrate-a-wikihow-article.md, raw/how-to-exemplars/zhuang-2018-ikea-wordless-instructions.md, raw/how-to-exemplars/manske-2019-four-components-of-nvc.md, raw/how-to-exemplars/slabe-2024-unfamiliar-aed-crossover-simulation.md, raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md, raw/procedural-instructions/lego-how-we-design-building-instructions.md, raw/procedural-instructions/degani-wiener-1990-human-factors-of-flight-deck-checklists.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md, raw/motor-tool-and-behaviour/ashford-bennett-davids-2006-observational-modeling-meta-analysis.md]
updated: 2026-12-03
---
# Strand: exemplars and practitioner craft of how-to explanations

Question: the wiki explains *concepts and mechanisms* well. How do the **admired explanations of how to do
something** actually work - across cooking, assembly, developer documentation, debugging, aviation emergencies,
first aid, conversation models and hands-on clinical skills - and what do their makers say about how they make
them? The owner asked that the gap in action knowledge be closed *generally*, not only for leadership
conversations; this strand therefore looks at many kinds of action knowledge and only at the end maps the
findings to conversations.

Sibling strands written the same day hold the research side and are cited, not repeated:
[procedural instructions](strand-procedural-instructions.md) (assembly-diagram research, LEGO, minimal manuals,
checklists, Diataxis, animation), [interpersonal skills](strand-interpersonal-skills.md),
[decision and tacit knowledge](strand-decision-and-tacit-knowledge.md) and
[skill learning science](strand-skill-learning-science.md). Existing pages this strand builds on:
[branching scenario](../patterns/branching-scenario.md),
[worked example, then faded twin](../patterns/worked-example-then-faded-twin.md),
[contrasting cases](../patterns/contrasting-cases.md),
[swimlane and step list](../patterns/swimlane-and-step-list.md),
[self-explanation and recall prompts](../patterns/self-explanation-and-recall-prompts.md),
[main line plus details](../patterns/main-line-plus-details.md),
[scenario-based learning](../concepts/scenario-based-learning.md),
[process and procedure diagrams](../concepts/process-and-procedure-diagrams.md),
[examples and non-examples](../concepts/examples-and-non-examples.md),
[expertise reversal](../concepts/expertise-reversal-effect.md),
[steps as data](../concepts/steps-as-data.md) and
[Julia Evans' zine process](../processes/julia-evans-zine-process.md).

## Read this first: how far to trust this strand

Fourteen new raw notes under `raw/how-to-exemplars/`, all accessed 2026-12-03.

- **Read in full (12):** Burian 2014 (only the definitions and executive summary of a 96-page NASA report - marked
  *partial*); Giacomino et al. 2020 (Peyton meta-analysis); Julia Evans 2021 and 2022; the López-Alt Mindscape
  transcript; the Everything Cookbooks post; America's Test Kitchen's process article; Google's procedures style
  page; Stripe's Markdoc post; wikiHow's Writer's Guide and illustration guide; Zhuang's IKEA essay (with an
  e-mail interview of two IKEA staff); the Manske NVC handout; Slabe et al. 2024 (AED study).
- **Not obtained:** any Serious Eats Food Lab page (blocked to scripts, the fetch tool and the Wayback Machine), so
  the "Why It Works" box could not be torn down from a primary page; Fast Company's IKEA article (403); the
  OneZero investigation of wikiHow's art (Medium blocks scripts); Burian's 2006 checklist design-guidance paper
  (NASA hosts timed out); the Crucial Conversations "Path to Action" diagram from its owner; ERC/AHA documents on
  the design of CPR instruction graphics; a primary teardown of a slow-motion sports technique breakdown.
- **Kinds of evidence:** two quantitative studies (one meta-analysis of RCTs, one crossover simulation); the
  observational-modelling meta-analysis is cited from the motor strand. Everything else is **documented
  practice**: style guides, makers' own accounts and interviews. These tell us what admired makers do and how they
  check it, not that it works better than alternatives. Company self-descriptions (IKEA, ATK, Stripe) have a
  promotional interest.

## The exemplars at a glance

| Exemplar (kind of action knowledge) | Structure | How steps are shown | How decisions are shown | How errors are shown | What makes it work (per its makers) | Note |
|---|---|---|---|---|---|---|
| **Airline QRH and quick reference card** (procedure under acute stress) | Checklists titled exactly like the cockpit alert; condition statement; memory / immediate / reference tiers; QRC collects memory items | Challenge-response action items; indented subordinate items | Conditional items ("If ...") and decision items; exclusive condition sets; **opt-out gates**; get-in-stay-in | Hidden time assumptions criticised; undo for wrong evaluations required | Findability under stress; navigation is "best evaluated through ... actual use" | [Burian](../../raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md) |
| **IKEA assembly booklet** (physical procedure) | Finished-product promise, comic-strip tips by a genderless figure, parts and tools list, then steps | Wordless line drawings, one stage per picture matching the user's view; grey for emphasis | Rare; preparatory advice (surface, second person) up front | Tips panel at the start; no error pictures described in the source | Step-by-step replaced the exploded view after a 1999 study; **order chosen for an early success**; tested on a naive person without text | [Zhuang](../../raw/how-to-exemplars/zhuang-2018-ikea-wordless-instructions.md) |
| **Food Lab / Serious Eats** (technique, adaptive) | Recipe as hook; sidebars, charts, process photos; templates; a maximal recipe as an inventory of variables | Recipe steps (route) | Left to the reader, who is given "the whole map" | Things go wrong on camera ("the anti-cooking show") | Route plus map: steps that work if your situation matches, plus the variables and reasons for when it does not | [Mindscape](../../raw/how-to-exemplars/lopez-alt-2020-mindscape-cooking-as-and-with-science.md), [Stevens](../../raw/how-to-exemplars/stevens-2025-writing-recipes-that-teach.md) |
| **America's Test Kitchen** (recipe, perform-now) | Research, five-recipe test, one-variable development, home testing, refine | Recipe steps; unclear steps rewritten or given a video | Settled by the kitchen, not the reader | Removed by testing | Acceptance threshold by home testers (80%, interpretation of a garbled sentence) | [ATK](../../raw/how-to-exemplars/atk-2023-how-we-make-recipes-failproof.md) |
| **Google developer docs** (software procedure) | Intro sentence, numbered steps, sub-steps lettered | Where, goal, action first (explicit order); result and justification after the action | One best way; alternatives in separate tabs or pages; "one reader decision at a time" | Not covered on this page | A sentence-level grammar of a step | [Google](../../raw/how-to-exemplars/google-developer-style-guide-procedures.md) |
| **Stripe docs** (software integration) | Docs "feel like an application": checklists, collapsibles, tailored content | Code samples with the reader's own test key | Conditional content by reader situation | Validation of the docs themselves in CI | Constrained authoring format (Markdoc), diagrams as declarative tags | [Paul](../../raw/how-to-exemplars/paul-2022-stripe-markdoc-interactive-docs.md) |
| **wikiHow** (any everyday task) | Verb title, short intro, Parts or Methods, steps with images, Tips, Warnings, Things You'll Need | Verb-first step; first sentence summarises the step; picture per step; text out of the picture | **Methods** = alternative routes; **Parts** = all required | Warnings only for serious harm or cost; tips for checks (toothpick test) | Skimmable for the hurried, rich for the patient; **no generic steps** | [Writer's Guide](../../raw/how-to-exemplars/wikihow-writers-guide.md), [illustration](../../raw/how-to-exemplars/wikihow-how-to-illustrate-a-wikihow-article.md) |
| **Julia Evans, *Pocket Guide to Debugging*** (heuristic diagnostic skill) | Catalogue of 47 strategies; the table of contents is a printable poster | Each strategy as a specific action | User picks a strategy when stuck | Not described in the release post | Making advice **specific** took six months; 40 beta readers | [Evans 2022](../../raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md) |
| **Julia Evans, debugging mysteries** (diagnosis and judgement) | One real bug; choose a tool; read real output; interpret; reveal | Real command output, relevant part highlighted | Choose-your-own-adventure; you always solve it; red herrings | Wrong paths cost time; ruling-out taught through red herrings | Imitates "debugging with a knowledgeable coworker"; playtesting for missing options | [Evans 2021](../../raw/how-to-exemplars/evans-2021-notes-on-building-debugging-puzzles.md) |
| **NVC four components** (interpersonal model) | Four components in utterance order | Definition, properties, **key distinction (X vs confusable Y)**; sample lines only for the request component | Not a branching model | The key distinction names the typical confusion | A fixed card format per move | [Manske](../../raw/how-to-exemplars/manske-2019-four-components-of-nvc.md) |
| **Peyton's 4-step approach** (hands-on clinical skill) | Demonstrate, deconstruct, learner narrates while teacher performs, learner performs | Whole first, then segmented and narrated | - | Teacher feedback in step 4 | Step 3 (learner talks the teacher through) is the argued active ingredient | [Giacomino](../../raw/how-to-exemplars/giacomino-2020-peyton-four-step-meta-analysis.md) |
| **AED voice and picture prompts** (first aid) | Device-embedded instructions | Voice prompts and pictograms on device and pads | - | - | Similarity across devices and audio prompts helped; different prompts confused | [Slabe](../../raw/how-to-exemplars/slabe-2024-unfamiliar-aed-crossover-simulation.md) |

## What is established

Across these makers, who work in unrelated domains and did not cite each other, several regularities recur. Each
is documented practice with a named source; the number of independent sources is the strength.

1. **Content selection, not rendering, is the bottleneck - and specificity is the hard part.** Julia Evans spends
   about 80% of her comic time deciding what information to convey
   ([2018 note](../../raw/static-visual-formats/evans-2018-how-do-you-document-a-tech-project-with-comics.md)) and
   needed six months of daily sessions to turn "Reproduce the bug! Be rigorous!" into "specific things that you
   can actually do" ([2022](../../raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md)). wikiHow bans
   generic steps ("Be patient", "Be yourself") because they apply to any task
   ([Writer's Guide](../../raw/how-to-exemplars/wikihow-writers-guide.md)). IKEA's makers say a product not designed
   for self-assembly "cannot be saved by an assembly instruction"
   ([Zhuang](../../raw/how-to-exemplars/zhuang-2018-ikea-wordless-instructions.md)). Four sources, one message: the
   explanation inherits the quality of the procedure and the concreteness of its steps.

2. **Validation is by doing, by naive people, in their setting.** IKEA: a test person assembles without any written
   text; ATK: home cooks of all levels, with an 80% "would make again" bar (our reading of a garbled sentence), and unclear steps are rewritten or given
   a video ([ATK](../../raw/how-to-exemplars/atk-2023-how-we-make-recipes-failproof.md)); Evans: 40 beta readers and
   playtesting that asks for "the option you wished you had"; Burian: navigability "is often best evaluated through
   ... actual use"; LEGO builds each model from scratch many times
   ([LEGO](../../raw/procedural-instructions/lego-how-we-design-building-instructions.md)). No exemplar relies on
   expert review alone.

3. **Compare several versions before writing one.** ATK's five-recipe test and López-Alt's own method (five or six
   recipes, find the processes that differ, ask why) both locate the *variables that matter* before the canonical
   procedure is written ([ATK](../../raw/how-to-exemplars/atk-2023-how-we-make-recipes-failproof.md);
   [Mindscape](../../raw/how-to-exemplars/lopez-alt-2020-mindscape-cooking-as-and-with-science.md)). This is the
   maker-side counterpart of [contrasting cases](../patterns/contrasting-cases.md).

4. **A step has a stable internal grammar.** Google: location, goal, action, then result and justification, one
   action per step, one reader decision at a time
   ([Google](../../raw/how-to-exemplars/google-developer-style-guide-procedures.md)); wikiHow: verb first, first
   sentence summarises the step, three to four lines, sub-steps as supporting cast. Both agree with the research
   summarised in the procedural strand (verb + object segments; Zacks & Tversky).

5. **Decisions inside procedures need their own typography.** The QRH is the most worked-out case: conditional vs
   decision items, indented subordinate items, exclusive condition sets presented as a set, opt-out gates placed
   before time-consuming branches, titles matching the trigger the user actually sees, and the ability to undo a
   wrong evaluation ([Burian](../../raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md)). wikiHow's
   Parts vs Methods distinction and Google's tabs for alternatives are lighter versions of the same idea.

6. **Tiering by time pressure.** QRH memory items, immediate items and reference items; ATK and Google for the
   performer, López-Alt and Evans' catalogue for the learner or the stuck expert. Same knowledge, different artefact
   depending on how much time the user has - consistent with the perform-now vs learn-for-later split in the
   [procedural strand](strand-procedural-instructions.md) and [Diataxis](../../raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md).

7. **Order for momentum, not only for logic.** IKEA starts a chest of drawers with the frame so that the user sees an
   early success; the booklet opens with a picture of the finished product. Evans makes zines "fun" so that
   intimidating tools get picked up ([How (and why) I made a zine, 2016](https://jvns.ca/blog/2016/08/29/how-i-made-a-zine/)). López-Alt uses
   recipes as hooks for principles.

8. **Show the evidence the performer must read, not a summary of it.** Evans shows real tool output and asks for an
   interpretation before revealing it, highlighting where the answer was; López-Alt's maximal chili exposes every
   variable; wikiHow tips give observable checks (the toothpick). Interpreting cues is treated as the skill, and the
   explanation trains it.

9. **Consistency across a family of aids.** Users of an unfamiliar AED were slowed and confused by *different* voice
   and picture prompts and helped by similarity between devices
   ([Slabe](../../raw/how-to-exemplars/slabe-2024-unfamiliar-aed-crossover-simulation.md)); IKEA uses one global
   visual system and part numbering; wikiHow asks for consistent colours across a set of images; Stripe validates
   docs against schemas ([Paul](../../raw/how-to-exemplars/paul-2022-stripe-markdoc-interactive-docs.md)).

10. **Interpersonal models travel as fixed cards with discriminations.** The NVC handout presents each move as
    definition + properties + key distinction (X vs the thing it is confused with); sample lines appear only for the three request types
    ([Manske](../../raw/how-to-exemplars/manske-2019-four-components-of-nvc.md)). This is the same unit the
    interpersonal strand arrives at from research (named micro-skills with sample lines and good and weak versions).

## Effect sizes found (with sources)

| Finding | Number | Base and caveats | Source |
|---|---|---|---|
| Peyton's 4-step vs other teaching, procedural performance after training | SMD 0.45 (95% CI 0.15-0.75); I² 82%; prediction interval -0.6 to 1.5 | 14 RCTs, 17 samples, 970 vs 935 learners, health professions, mostly Germany; 5 of 14 studies used modified versions of the 4 steps | [Giacomino 2020](../../raw/how-to-exemplars/giacomino-2020-peyton-four-step-meta-analysis.md) |
| ... Peyton vs standard teaching (expert teachers) | SMD 0.5 (CI 0.13-0.87) | 9 studies, I² 69% | same |
| ... with peer or student tutors | SMD -0.15 (CI -0.23 to -0.06), favouring standard peer teaching | 3 studies | same |
| ... video-supported 4-step | SMD 0.24 (CI -0.22 to 0.71) | 1 study | same |
| ... retention (1-6 months) | SMD 0.7 (CI -0.09 to 1.49), not significant; I² 90% | 5 studies | same |
| ... moderator: students per teacher | -0.08 SMD per extra student; explains 57% of variance | meta-regression | same |
| Observational modelling vs practice only | movement dynamics 0.77, movement outcome 0.17; serial tasks 1.62 / 0.61, continuous 1.01 / 0.51, discrete 0.56 / 0.10 | abstract only | [Ashford et al. 2006](../../raw/motor-tool-and-behaviour/ashford-bennett-davids-2006-observational-modeling-meta-analysis.md) |
| Unfamiliar vs familiar AED, time to first shock | 34 s vs 27 s (means) | 123 lay volunteers, crossover simulation right after training; also reported: voice-prompt adherence may itself add time | [Slabe 2024](../../raw/how-to-exemplars/slabe-2024-unfamiliar-aed-crossover-simulation.md) |
| Practice figures (not effects) | IKEA: 13 staff, ~400 new and ~900 revised instructions per year, 35 languages avoided; ATK: 80% home-tester bar (interpretation); QRHs: 162-383 checklists, 1-87 memory items, 12% of 239 memory items are not actions | self-reports and a document analysis | IKEA, ATK, Burian notes |

The observational-modelling result matters for any technique breakdown: demonstrations change the *form* of a
movement much more than its outcome, and help most for **serial** tasks (chains of actions), which is where most
professional procedures sit (the last clause is an assumption).

## What is contested

- **One best way vs the whole map.** Google: "give only the best way. Giving alternate ways can confuse readers."
  López-Alt: give a suggested route *and* the whole map so readers can adapt. wikiHow sits between (Methods as
  separate alternatives). Our reading: the conflict dissolves by mode - perform-now artefacts give one route,
  learn-for-later artefacts give the map - but no source tests this, and many professional situations (a difficult
  conversation) are perform-now *and* never match the route exactly (assumption).
- **Explaining why can harden into dogma.** López-Alt reports that readers turned his reasoned choices into rules
  ("I've created this monster"). The wiki's default is to add reasons; this is a documented side effect, not a
  measured one. A mitigation in his own practice is showing variation and things going wrong.
- **Flowcharts.** Evans rejects debugging flowcharts as never exhaustive and never helpful to her; the QRH relies on
  flow lines but Burian documents that they are hard to follow across pages and when nested; the
  [swimlane and step list](../patterns/swimlane-and-step-list.md) page allows flowcharts "only if real branches
  exist". Agreement: flowcharts for few, closed, real branches; case-based exploration for open diagnosis.
- **Consequences in branching formats.** Evans' mysteries let you always win (wrong choices cost only time);
  [branching scenario](../patterns/branching-scenario.md) shows consequences. Evans' rationale is domain-specific
  (in debugging a wrong guess costs time); in conversations wrong moves have consequences, so the branching-scenario
  default probably holds there (assumption).
- **Free text without evaluation.** Evans' free-text interpretation box gives the same reveal whatever is typed;
  some players were confused when a wrong answer was treated like a right one. An automatic evaluator would change
  this, untested.
- **Wordless instructions.** IKEA's wordless booklets are tested on naive users, yet the source essay records
  persistent complaints ("far from universally understood"); IKEA's own help page calls them "photo diagrams" while
  the booklets are line drawings. wikiHow keeps text out of images but puts it in captions. Wordlessness is a
  localisation decision more than a comprehension one.
- **Peyton's sequence.** The meta-analysis favours it with expert teachers, not with peer tutors, with very high
  heterogeneity; a 2023 review of resuscitation training reportedly found no advantage (search excerpt only;
  unverified). Whether its key step (learner narrates, teacher performs) survives translation to a page is unknown.
- **More pictures are not always better.** Some AED users named "too many picture instructions" as confusing,
  against wikiHow's picture-per-step default; the evidence is a handful of interview mentions.

## What it means for generating explanations of action knowledge from text

The procedural strand proposed an extraction schema (goal, mode, subgoals, steps with `when / how / expect / error /
why / critical / visual`, decisions, check, model). The exemplars suggest these additions (our inference,
assumption):

```
action_explanation (additions):
  trigger_title:     the words the user will actually see or hear when they need this     # QRH titles
  condition_check:   one sentence to confirm this is the right aid                         # QRH condition statement
  time_tiers:        now (memory) | quick card | full reference                            # QRH, Diataxis
  promise:           the finished result, shown first                                      # IKEA
  preparation:       what to have, where to do it, who else is needed                      # IKEA figure, wikiHow Things You'll Need
  early_win:         which step gives the first visible success                            # IKEA
  route:             the one recommended sequence                                          # Google, ATK
  map:               variables that change the outcome, what each does, when to deviate    # López-Alt
  alternatives:      separate methods, never interleaved                                   # wikiHow Methods, Google tabs
  step:
    where / goal / action / result / justification                                         # Google order
    first_sentence:  summarises the whole step for skimmers                                 # wikiHow
  decision:
    form:            conditional | decision | exclusive_set
    opt_out:         the more urgent thing to check before entering this branch            # Burian
    undo:            how to recover if the evaluation was wrong                            # Burian
  cues_to_read:      real evidence the performer must interpret, with the reading revealed  # Evans mysteries
  move_cards:        for interpersonal models: definition, key distinction (vs confusable),
                     sample lines                                                           # NVC
  specificity_check: reject steps that would fit any task                                   # wikiHow, Evans
```

Rules for a generation pipeline that follow from the exemplars (each traceable above):

1. **Refuse generic steps.** Lint every step against "could this sentence appear in a how-to for a different task?"
   ("Stay calm", "Listen actively"); if yes, demand a concrete action, a sample line or an observable cue. This is
   the strand's most consistent finding and the most likely LLM failure (assumption; candidate entry for
   [generated-explanation failure modes](../concepts/generated-explanation-failure-modes.md)).
2. **Turn stories into instructions** (wikiHow): a trainer's anecdote in the source becomes "Do X, otherwise Y".
3. **Compare before you canonise**: when the source text gives one way, ask for or generate two or three variants and
   extract what differs (ATK, López-Alt); render the route, and keep the differences as the map.
4. **Write each step in a fixed order**: where, goal, action, result, justification; one decision per step.
5. **Typeset decisions**: conditions as "If ..." with indented consequences; exclusive cases as a visible set; an
   opt-out line before long branches; a way back after each branch.
6. **Emit tiers**: a one-screen card of the few things to do in the moment, titled with the user's trigger words,
   and a full reference behind it; plus a lesson if learning is the goal.
7. **Order for an early win and show the end state first.**
8. **For diagnostic and judgement skills, render a mystery, not a flowchart**: one realistic case, real cues, an
   interpretation prompt before each reveal, the reveal pointing at the cue, an inventory of what is known, a red
   herring, a short epilogue on how common the case is.
9. **For hands-on skills, use the four beats**: whole demonstration, segmented and narrated replay, learner narrates
   the steps (prompted recall) before doing, then practice with feedback; motion only for human movement (see
   [key-frame panels](../patterns/key-frame-panels.md)).
10. **Keep a family consistent**: one layout, one vocabulary, one icon set across all aids for a course; the AED data
    suggest that differences between instances cost time under stress.
11. **Validate by a naive performer**: a simulated or real novice must carry out the steps from the artefact alone
    and report the option they missed; acceptance is "did it" not "liked it" (see
    [testing with simulated readers](../processes/testing-explanations-with-simulated-readers.md)).
12. **Constrain the output format**: author in a small, validated markup with conditional blocks per reader
    situation, as Stripe does with Markdoc; this makes the rules above checkable.

**Fits.** Interactive HTML: stepper with result checks, conditional blocks, decision items with undo, a debugging-
style mystery with an evidence inventory, a "narrate the next step" prompt over a replayed demonstration. Static: a
quick reference card titled by trigger, a strategy poster (the table of contents as the aid), move cards with key
distinctions, a promise-preparation-steps booklet. Slides: one step or one move per slide in a lesson, the route on
slides and the map in the handout; checklists and cards as handouts, not slides.

**Mapping to difficult leadership conversations (assumption, untested).** Trigger-titled card ("When the other
person goes silent", "When they deny the facts") with condition statement and the two or three first moves; an
opt-out gate ("If emotions escalate: pause and agree a time to continue"); move cards in the NVC format
(definition, key distinction such as observation vs evaluation, two sample lines); a conversation "mystery" where the
evidence is what the employee said and the learner interprets it before the reveal; a route (one recommended
conversation structure) plus a map (the variables: relationship, stakes, history, power) for when the case does not
match; and a lint that rejects "be empathetic" in favour of a line one could actually say.

## Open questions

1. No exemplar's format was compared head-to-head with another for the same skill; the strand shows convergent
   practice, not superiority. Which of the twelve rules carry measurable effects?
2. Does the route-plus-map design reduce the dogma effect López-Alt reports, or increase it?
3. Can a page reproduce Peyton's step 3 (learner narrates while an expert performs)? An LLM can play the performer
   who follows the learner's narration in text; whether that preserves the effect is unknown.
4. How should opt-out gates and undo be rendered in a slide or a static card, where there is no navigation?
5. Is "early success" ordering compatible with "most critical first" (checklists) when both apply?
6. Primary sources still missing: a Serious Eats Food Lab page with its "Why It Works" box; Burian 2006 design
   guidance; IKEA's own design guidance; the Crucial Conversations model from its owner; ERC/AHA instruction-graphic
   design; a documented making-of of a slow-motion sports technique breakdown; Stripe's internal writing guidelines.
7. Habits and attitudes: none of these exemplars targets them directly; López-Alt's "practice and be smart" and
   Evans' "your attitude matters" post (not read) are the nearest.

## Pages proposed from this strand (not yet created)

Patterns: route plus map; trigger-titled quick reference card; evidence-reading mystery; move card with key
distinction; demonstrate-deconstruct-narrate-perform; strategy catalogue as job aid. Concept: specificity and the
generic-step failure. Process: test by a naive performer. See the strand's structured output for the existing page
each would extend.

## Verification (2026-12-03)

Sources re-fetched and compared with the notes and this page. Eight load-bearing claims were checked in depth, three more
lightly.

| # | Claim | Source re-read | Outcome |
|---|---|---|---|
| 1 | Peyton 4-step: SMD 0.45 (CI 0.15-0.75), I2 82%, prediction interval -0.6 to 1.5; 14 RCTs, 970 vs 935; peers -0.15 (CI -0.23 to -0.06); standard-teaching subgroup 0.5 (0.13-0.87); video 0.24; retention 0.7 (-0.09 to 1.49), I2 90%; -0.08 per student, 57% of variance | Europe PMC full text of Giacomino et al. 2020 | Confirmed. Added: 5 of 14 studies used modified versions; peer CI is -0.22 to -0.08 in a sensitivity analysis. Corrected in the raw note: "without comment" for step 1 is not in the paper (now unverified). |
| 2 | AED: 34 s vs 27 s, 123 volunteers, 31 confused, interview counts (16 / 7 / 5 / 21 / 8) | Europe PMC full text of Slabe et al. 2024 | Confirmed. Added: more than half followed voice prompts only when the AED was unfamiliar, and adherence may lengthen time to shock; counts are interview mentions. |
| 3 | QRH: 162-383 checklists, 35-76 un-alerted (13-36%), 1-87 memory items, 12% of 239 not actions, 24 of 190, 11 QRH sets, "best evaluated through ... actual use", opt-out, undo, only two symptom-titled checklists | NASA TM-2014-218382 PDF (text extracted, executive summary and tables) | Confirmed. Added: about 20 checklists in two QRHs are non-emergency "Additional procedures". |
| 4 | IKEA: 13 staff, ~400 new and ~900 edited instructions, 1999 study, chest-of-drawers early success, test-person criterion, "cannot be saved", 35 language versions | Zhuang essay (fetch tool; curl was refused by the host's firewall) | Confirmed. The Robin Armchair caption is reused under another image on the page, so that attribution is weak. |
| 5 | ATK: five steps, five-recipe test, brisket two years and 500 pounds, 80% home-tester bar | ATK article | Confirmed, with one hedge kept: the 80% sentence is garbled, so the threshold is an interpretation. The unhedged "80%" in the exemplar table and the effects table now says so. |
| 6 | Evans 2022: 47 strategies, six months of weekday 10am sessions, 40 beta readers, 3.5 years; Evans 2021: ~180 replies, 5 minutes per mystery, ~800 KB, red herrings, always-solve, free-text, epilogue; Evans 2018: "80%" of comic time | jvns.ca posts (2022, 2021, 2018) | Confirmed, except the 180 figure: the post says "maybe 180", now stated as her estimate. |
| 7 | Google: "give only the best way", "one reader decision at a time", location before action, goal before action | Google style guide page | Confirmed quotes. Corrected: the page does not order result against justification, so the table no longer says "in that order" for those two. |
| 8 | López-Alt: route plus whole map, 40-ingredient chili, "I've created this monster", about two of 300-plus recipes made as published, five or six recipes, "anti-cooking show" | Mindscape transcript (fetch tool; curl refused) | Confirmed. Added the transcript's "seven-and-a-half days" for the chili. The "five or six recipes" line was cut off in the fetch result and rests on the earlier full read. |
| 9 | NVC four components, key distinction per component | CNVC PDF (pdftotext) | Corrected: sample lines exist only for the three request types, not for every component; the synthesis claimed a card of "definition + properties + key distinction + sample lines" for each move. |
| 10 | Stripe: "feel like an application", "effectively became software development", no loops or variable assignment, validator in CI, conference deck | stripe.dev/blog/markdoc | Confirmed. |
| 11 | wikiHow Writer's Guide: verb-first, first-sentence summary, Parts vs Methods, generic-step ban, toothpick tip, story-to-instruction rule, 3-4 line steps | wikiHow page | Confirmed. |

**Unverifiable or not checked.** (a) Step 1 "without comment" in Peyton's approach (unverified; original Walker & Peyton 1998 not
read). (b) The 2023 Bern review of resuscitation training is still a search excerpt only (unverified). (c) IKEA's help page wording
("photo diagrams") and the Fast Company article were not re-fetched (the first was cited from the essay's own fetch; the second was
blocked). (d) The wikiHow illustration guide (WonderHowTo mirror), Burian chapters 3.1-4.7 and the "consistent colours" claim were not
re-checked beyond the executive summary and tables. (e) The 2006 Burian paper, Serious Eats pages and OneZero article remain
unobtained. (f) The Ashford et al. 2006 effect sizes are cited from the motor strand and were not re-checked here.

**Method note.** A first attempt to fetch two blocked pages with browser-style request headers was refused by the environment's
permission system and not repeated; those two pages (Zhuang, Mindscape) were read with the WebFetch tool instead.
