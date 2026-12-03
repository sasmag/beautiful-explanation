---
title: "Strand overview: procedural instructions and step-by-step visuals (action knowledge)"
type: synthesis
tags: [strand, action-knowledge, procedures, instructions, checklists, job-aids, minimalism, diataxis, animation, behaviour-modelling, assembly-instructions]
sources: [raw/procedural-instructions/agrawala-2003-step-by-step-assembly-instructions.md, raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md, raw/procedural-instructions/zacks-tversky-2003-structuring-interfaces-for-procedural-learning.md, raw/procedural-instructions/eiriksdottir-catrambone-2011-procedural-instructions-principles-examples.md, raw/procedural-instructions/van-der-meij-lazonder-1994-minimal-manuals.md, raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md, raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md, raw/procedural-instructions/de-koning-tabbers-2011-movements-in-dynamic-visualizations.md, raw/procedural-instructions/haynes-2009-surgical-safety-checklist.md, raw/procedural-instructions/urbach-2014-surgical-safety-checklists-ontario.md, raw/procedural-instructions/gawande-2007-the-checklist.md, raw/procedural-instructions/degani-wiener-1990-human-factors-of-flight-deck-checklists.md, raw/procedural-instructions/atd-design-considerations-for-job-aids.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md, raw/procedural-instructions/taylor-russ-eft-chan-2005-behavior-modeling-training.md, raw/procedural-instructions/lego-how-we-design-building-instructions.md]
updated: 2026-12-03
---
# Strand: procedural instructions and step-by-step visuals

Question: the wiki explains *concepts and mechanisms* well (how something works, why a rule holds). How do
the best explanations of **action knowledge** work, that is knowing *how to do* something: procedures,
decisions and judgement, interpersonal and communication skills, motor and tool skills, habits? And what
must an LLM extract from plain text to generate them as HTML, static visuals or slides?

Sixteen sources were read for this strand: 10 in full, 6 partially (abstracts or a summarising tool). The
partial ones are marked in the tables. Pages this strand builds on and does not repeat:
[swimlane and step list](../patterns/swimlane-and-step-list.md),
[process and procedure diagrams](../concepts/process-and-procedure-diagrams.md),
[key-frame panels](../patterns/key-frame-panels.md),
[worked example, then faded twin](../patterns/worked-example-then-faded-twin.md),
[worked examples and fading](../concepts/worked-examples-and-fading.md),
[branching scenario](../patterns/branching-scenario.md),
[scenario-based learning](../concepts/scenario-based-learning.md),
[contrasting cases](../patterns/contrasting-cases.md),
[examples and non-examples](../concepts/examples-and-non-examples.md),
[expertise reversal](../concepts/expertise-reversal-effect.md),
[animation versus static graphics](../concepts/animation-versus-static-graphics.md),
[steps as data](../concepts/steps-as-data.md) and the
[non-STEM strand](strand-non-stem-and-professional-explanation.md).

## 1. The first cut: will the reader do it now, or learn it for later?

Three independent sources converge on one branching decision that precedes every format choice:

| Source | "Do it now" | "Learn it for later and in variants" |
|---|---|---|
| Eiriksdottir & Catrambone 2011 (abstract only) | specific procedural instructions and examples that closely resemble the task: best **initial performance** | more general instructions, principles, problem solving: better **learning and transfer**; fading and combining types can get both ([note](../../raw/procedural-instructions/eiriksdottir-catrambone-2011-procedural-instructions-principles-examples.md)) |
| Diataxis | **how-to guide**: user at work, competent, goal-titled, conditional imperatives, no teaching | **tutorial**: user at study, one reliable path, visible results, "narrative of the expected" ([note](../../raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md)) |
| Job-aid practice (ATD; Rossett via excerpts) | **job aid / checklist**: reminder of a task already learned, used at the point of work | training ([note](../../raw/procedural-instructions/atd-design-considerations-for-job-aids.md)) |

Heiser et al. make the same distinction explicitly: they set aside Black, Carroll and McGuigan's argument that
letting users infer steps deepens understanding, because one-time assembly is a performance goal
([note](../../raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md)).
The wiki already holds the course-level version (4C/ID: supportive information in the lesson, procedural
information just in time; secondhand) in [swimlane and step list](../patterns/swimlane-and-step-list.md).

Practical consequence for generation: the same source text about, say, a feedback conversation should yield
**two artefacts**: a lesson (tutorial with worked and faded cases, principles, practice) and a one-page aid
(checklist or step card for the moment of the conversation). Mixing them is Diataxis's "most common
conflation".

## 2. Kinds of action knowledge and what the sources say works

| Kind | Representation | Evidence in this strand | Wiki pages that already cover part of it |
|---|---|---|---|
| **Fixed procedure, done now** (assemble, configure, fill in) | Numbered steps; one diagram per major step; **action diagram** (new part separated, guidelines and arrows to its attachment point) rather than structural diagram; constant viewpoint | Agrawala 2003, Heiser 2004 (generated instructions beat factory ones: 10.2 vs 16.0 min; errors 0.5 vs 0.6, a negligible gap; n = 30, 10 per condition) | [swimlane and step list](../patterns/swimlane-and-step-list.md) |
| **Procedure to be learned** | Hierarchical steps (subgoal, then actions); worked example then faded; principle stated beside steps | Zacks & Tversky 2003 (hierarchy helped order recall directionally, n.s., for the saxophone and hurt significantly for the toy; read: use it only when it matches natural segmentation); Eiriksdottir & Catrambone 2011 | [worked example then faded twin](../patterns/worked-example-then-faded-twin.md) |
| **Verifying known steps under pressure** | Short checklist at a pause point; critical items first; completion call; response names the state | Degani & Wiener 1990; Gawande 2007; Haynes 2009 vs Urbach 2014 (contested, see 4) | none (gap) |
| **Decision and judgement within a task** | Conditional steps ("If you want x, do y"); flowchart only where real branches exist; for open judgement, scenario | Diataxis (how-to guides include "thinking and judgement"); van der Meij & Lazonder (error diagnosis as content) | [branching scenario](../patterns/branching-scenario.md), [scenario-based learning](../concepts/scenario-based-learning.md) |
| **Interpersonal and communication skill** | Learning points as short **rule codes**, shown before or after (not during) a **model**; positive and negative model side by side; rehearsal on scenarios the learner brings | Taylor et al. 2005, 117 studies (abstract plus summary only) | [contrasting cases](../patterns/contrasting-cases.md), [branching scenario](../patterns/branching-scenario.md) |
| **Motor and tool skill** | Video or realistic animation of the **human movement** (hands, body); key frames for non-human motion | Hoffler & Leutner 2007 (procedural-motor d = 1.06, 5 comparisons); de Koning & Tabbers 2011; contradicted for "procedural" in general by Berney & Betrancourt 2016 | [key-frame panels](../patterns/key-frame-panels.md) |
| **Habits and attitudes** | No instruction format found that changes them on its own; sources point to the surrounding routine: who checks, who may stop the work, goal setting, supervisor involvement, rewards | Gawande 2007 (nurses empowered to stop doctors); Taylor 2005 (transfer moderators); attitude effects modest | none (gap) |

## 3. What is established (with effect sizes and their sources)

**Step design for physical procedures** (Agrawala, Heiser, LEGO practice; one task family, but a full
production-to-validation loop):

- Show **every** step in its own diagram with **one significant new part** per step (fasteners may be
  grouped); number the steps or keep reading order; never leave the order to inference. Single exploded views
  frustrated users because order and attachment points were hidden ([Heiser](../../raw/procedural-instructions/heiser-2004-cognitive-design-principles-assembly-instructions.md)).
- **Visibility** is "perhaps the strongest" principle: new parts visible, attachment point not occluded,
  some earlier parts visible as context ([Agrawala](../../raw/procedural-instructions/agrawala-2003-step-by-step-assembly-instructions.md)).
- **Action diagrams beat structural diagrams** where attachments differ; LEGO's structural style works because
  most LEGO parts fasten the same way (Agrawala).
- **Keep the viewpoint**; if it must change, make the change followable; show physically stable
  orientations (Heiser).
- **People with busy hands skip text** (Heiser, stage 3): the picture must carry the action; text is for what
  pictures cannot show.
- LEGO's documented process decides step granularity, pieces per step and camera angle, and derives the order
  by **building the model many times from scratch** ([LEGO](../../raw/procedural-instructions/lego-how-we-design-building-instructions.md); partial read,
  second-hand through a summarising tool; the page could not be re-fetched on re-check: unverified).
- Measured gain from principle-driven generated instructions: assembly time 10.2 min vs 16.0 (factory) and
  18.9 (best hand-drawn); errors 0.5 vs 0.6 vs 1.6; reported by the authors as "35% time, 50% errors" on
  average; n = 30, 10 per condition (Heiser). Checked against the PDF: the time gain is 36% against the factory
  set and 46% against the hand-drawn set; the error gain is real only against the hand-drawn set (0.5 vs 0.6
  for factory), so "50% fewer errors" is not a gain over factory instructions. One multivariate test on time
  and errors, p < .05; a small single-task study.

**Segmentation** ([Zacks & Tversky](../../raw/procedural-instructions/zacks-tversky-2003-structuring-interfaces-for-procedural-learning.md)):
people chunk activity into discrete, hierarchical units; coarse units change with the object or large part,
fine units with the action on it; over 90% of segment descriptions were actions on objects. So a step is
"verb + object", and steps group under subgoals named by object or result.

**Pictures plus text** improved recall of assembly text by up to 21% (mean 12%; possibly partly study time)
(Zacks & Tversky). Corrected on re-check: in the saxophone task only text plus **video** differed
significantly from text alone; text plus still pictures was not significantly different from either, and the
21% is the video-vs-text gain in one layout (in the other layout stills were no better than text). The
paper's "animation" in both tasks was video clips of the steps.

**Minimalism** ([van der Meij & Lazonder](../../raw/procedural-instructions/van-der-meij-lazonder-1994-minimal-manuals.md);
relays Carroll): action first, real tasks, error recognition and recovery as content, brevity, self-contained
chapters. Relayed effects (checked against the Dutch text): Carroll et al. 1987, in one study, 40% less
learning time and 58% more tasks correct than a state-of-the-art manual; error information at **one note per
three actions** was effective (one per five "just" not significant; only these two rates are reported, from a
study still unpublished when the article was written, so one per three is the lowest rate known to work, not
an optimum); with error information, 33% faster error recognition, 28% better diagnosis, 73% more
successful correction.

**Behaviour modelling for interpersonal skills** ([Taylor et al.](../../raw/procedural-instructions/taylor-russ-eft-chan-2005-behavior-modeling-training.md);
abstract and secondary summary): effects largest on learning, smaller on job behaviour (d = 0.27 per a
secondary review; unverified), smaller on results; skill effects stable or growing over time while
declarative knowledge decays; skill best with **rule-code learning points** (abstract); transfer best with **mixed
positive and negative models**, **trainee-generated practice scenarios**, goal setting, trained supervisors
and consequences at work.

**Animation for action** ([Hoffler & Leutner](../../raw/procedural-instructions/hoffler-leutner-2007-instructional-animation-vs-static-pictures.md),
[Berney & Betrancourt](../../raw/procedural-instructions/berney-betrancourt-2016-does-animation-enhance-learning.md),
[de Koning & Tabbers](../../raw/procedural-instructions/de-koning-tabbers-2011-movements-in-dynamic-visualizations.md)):

| Comparison | Effect | Base | Source |
|---|---|---|---|
| Animation vs static, overall | d = 0.37 (CI 0.25-0.49) | 26 studies, 76 comparisons | Hoffler & Leutner 2007 (abstract) |
| ... video-based / highly realistic | d = 0.76 (CI 0.39-1.13) | subset | same |
| ... procedural-motor knowledge | d = 1.06 (CI 0.72-1.40) | 5 comparisons (per Berney & Betrancourt) | same |
| Animation vs static, overall (video excluded) | g = 0.226 (CI 0.12-0.33) | 61 studies, 140 comparisons | Berney & Betrancourt 2016 |
| ... procedural knowledge | g = 0.387, not significant | k = 15 (text says 16) | same |
| Animated (video clips) vs static assembly graphics | no significant advantage; worse memory in one task (toy, p < .05) | 2 tasks, 35 and 32 participants | Zacks & Tversky 2003 |
| Generated principle-based vs factory assembly instructions | 10.2 vs 16.0 min; 0.5 vs 0.6 errors | n = 30 | Heiser et al. 2004 |
| Checklist introduction, 8 hospitals (before-after) | death 1.5% to 0.8%; complications 11.0% to 7.0% | 3733 vs 3955 patients | Haynes et al. 2009 (abstract) |
| Mandated checklists, Ontario (before-after) | death OR 0.91 (0.80-1.03); complications OR 0.97 (0.90-1.03) | 101 hospitals, about 215,000 procedures | Urbach et al. 2014 (abstract) |

Reading across them: the robust animation advantage is for **watching a person perform a movement** (first
aid, origami, knots; mechanism by mirror neurons is speculative per de Koning & Tabbers). For cognitive
procedures and for machine or object motion, static, step-by-step key frames are at least as good and can be
re-inspected.

**Checklists as a form** ([Degani & Wiener](../../raw/procedural-instructions/degani-wiener-1990-human-factors-of-flight-deck-checklists.md),
[Gawande](../../raw/procedural-instructions/gawande-2007-the-checklist.md)): short, scoped to one failure-prone task, for steps experts
know but skip; two uses that must not be mixed: the **do-list** (call-do-response: the list leads the work; long, fragile
under interruption) and **challenge-response** (work from memory, then verify; two layers of redundancy).
These are Degani and Wiener's terms; "read-do" and "do-confirm", used in an earlier draft of this page, are
Gawande's later labels for the same split (not in either source read here; unverified). Layout: most
critical items first (they survive interruptions), long lists split by task, responses name the state
("flaps 15", not "checked"), a completion call as the last line. Gawande's cases show the list working
through a social rule (nurses may stop the doctor) and an executive who fixes supplies.

## 4. What is contested

1. **Animation for procedures.** Hoffler & Leutner (d = 1.06 for procedural-motor, on 5 comparisons) vs
   Berney & Betrancourt (procedural g = 0.39, n.s.; no moderation by knowledge type; video excluded) vs Zacks
   & Tversky (no advantage, worse memory where manner mattered; their "animation" was video clips of the
   steps, a category Berney & Betrancourt exclude and Hoffler & Leutner count as highly realistic, so the three
   do not test the same thing). Partly reconciled by the human-movement
   boundary (motor vs cognitive procedures, real vs abstract motion); not resolved. The wiki's
   [key-frame panels](../patterns/key-frame-panels.md) default stands; the exception needs narrowing to human
   movement.
2. **Checklists and outcomes.** Haynes 2009 (large reductions, 8 hospitals, uncontrolled before-after) vs
   Urbach 2014 (no significant change under a provincial mandate, 101 hospitals). Gawande's account suggests
   the difference lies in implementation (empowered checkers, supplies, measurement); that is an inference
   (assumption), not a tested explanation in what was read. The outcome measures also differ (Haynes:
   prospectively collected clinical data, complications 11.0% at baseline; Ontario: administrative data,
   complications 3.86%), so the two sets of figures are not directly comparable; that the definitions differ
   is our inference from the two abstracts (assumption).
3. **Omit or show every step?** Heiser: no step omitted. Agrawala: skip repetitive operations after a few
   detailed showings. Minimalism: be brief, do not explain everything, leave screen details for the user to
   discover. Black, Carroll and McGuigan (via Heiser): inferring steps may deepen understanding. Likely
   resolution by goal (section 1): show every *distinct* step for one-time performance; collapse repeats;
   omit to provoke inference only in a lesson. Not tested as such.
4. **Hierarchy helps or hurts.** Zacks & Tversky: hierarchical structuring lowered order errors in recall for
   the saxophone (obligatory order, hierarchy from people's own segmentation; the effect approached but did not
   reach significance, n = 35) and significantly worsened order of performance and recall for the toy (several
   possible orders, manufacturer's hierarchy; n = 32). The "hurt" is the firmer result; the "help" is
   directional.
5. **Preference vs performance.** Heiser's raters agreed almost perfectly (r = .97), but the four
   preference-based instruction sets did not differ in assembly time in stage 3 (participants could still use a photo of the finished stand, which
   the authors say they relied on heavily); the generated set later did beat others once the photo was
   withheld. Same warning as Passera's "felt slower, was faster" in the
   [non-STEM strand](strand-non-stem-and-professional-explanation.md).
6. **Scripts vs rules for interpersonal skill.** Taylor et al. (abstract): learning points presented as rule
   codes gave the best skill development; the summary adds, citing Decker 1980 ("e.g."), that rules are worth
   more than exact scripts of what to say, so rules-over-scripts rests on one 1980 study as relayed; mixed
   models hurt rule learning but help transfer. Practitioner material for
   difficult conversations often hands out phrase scripts (assumption; no source read here).
7. **Wording of job aids.** ATD advises "favor nouns over verbs" and keywords; minimalism and Diataxis are
   action-first with imperatives ("First, do x"). Possibly a difference between labels on a reference aid and
   step text (assumption).
8. **Diataxis accessibility.** The earlier note `raw/explanation-structure/diataxis-explanation.md` and
   [entities/diataxis](../entities/diataxis.md) say the site could not be reached; on 2026-12-03 three pages
   were read in full. The entity page should cite the new note.

## 5. What it means for generating action knowledge from text

A proposed extraction schema (our inference, assumption; extends the step object in
[steps as data](../concepts/steps-as-data.md)):

```
action_explanation:
  goal:            what the reader will be able to do (titled "How to ..." for a how-to)
  mode:            perform-now | learn-for-later        # section 1; decides lesson vs aid
  reader:          competence assumed, setting (hands busy? under time pressure? at a desk?)
  subgoals:        coarse units, named by object or result            # Zacks & Tversky
    - steps:
        - action:    verb + object, one significant new thing      # Agrawala, Heiser
          when:      precondition or trigger (if ..., then ...)     # Diataxis how-to
          how:       manner cue the picture or model must show
          expect:    visible result that confirms success           # Diataxis tutorial, minimalism
          error:     likely error, how to notice it, how to fix it  # minimalism, ~1 per 3 steps where error-prone
          why:       one clause or a link, never a paragraph        # Diataxis, minimalism
          critical:  true if skipping it causes harm                # Degani & Wiener
          visual:    action-diagram | key-frame | human-movement clip | none
  decisions:       branch points with the judgement criteria
  check:           do-confirm checklist of critical items for the aid
  model:           for interpersonal skills: rule-code learning points,
                   positive model, negative model, rehearsal prompt on the reader's own case
```

Rules this strand licenses for an LLM pipeline (each traceable to the notes above):

1. **Classify before rendering**: perform-now vs learn-for-later; then procedure, judgement, interpersonal,
   motor. Emit a lesson and an aid as separate artefacts when the text serves both.
2. **Segment as verb + object**, group under subgoals; impose a hierarchy only when the order is obligatory
   or the text gives natural subgoals.
3. **One significant new thing per step**, every distinct step shown, repeats collapsed after two or three
   full showings, order made explicit by numbers.
4. **Pictures carry the action, text carries what pictures cannot** (conditions, reasons, tolerances); for
   physical tasks use action diagrams with guidelines and arrows from a stable viewpoint.
5. **Write the expected result and the likely error into the step**, not into an appendix (error notes: the
   one-in-three rate comes from one software-manual study and is the lowest rate reported to work; whether it
   transfers is open, see section 6).
6. **Motion only for human movement**; key frames for everything else; a static twin always
   ([key-frame panels](../patterns/key-frame-panels.md)).
7. **Checklists**: one task, critical items first, state-naming responses, completion line; say whether it
   is a do-list (the list leads) or challenge-response (verify after doing) and who confirms. Do not claim outcome effects for the list alone.
8. **Interpersonal skills**: rule codes as learning points (before or after, not during the model), good and
   bad model side by side, practice on the learner's own situations, a transfer goal at the end. This
   complements [branching scenario](../patterns/branching-scenario.md), which trains the decision; behaviour
   modelling trains the execution.
9. **Validate by doing, not by liking**: LEGO builds from scratch many times; Heiser's preferences did not
   predict time; minimalism tests with 5-8 users per round. For generated output, the cheapest analogue is a
   simulated "follow-the-steps" run (assumption; see
   [testing with simulated readers](../processes/testing-explanations-with-simulated-readers.md)).

Fits: **interactive HTML** (stepper with expected-result checks, collapsible error notes, a printable
checklist view, embedded short clips for motor steps); **static** (numbered action diagrams, one-page job
aid, do-confirm card); **slides** (one step or one subgoal per slide in a lesson; models as two-column
good/bad comparisons; the checklist as a handout, not a slide).

## 6. Open questions

- No source read compares formats for **interpersonal** procedures directly (e.g. modelled video vs
  annotated transcript vs branching scenario for a difficult conversation). Taylor et al.'s moderators are
  the best available; the full text and its effect sizes were not obtained.
- Does the "one error note per three actions" result (software manuals, 1990s) transfer to conversational or
  managerial procedures?
- **Habits and attitudes**: none of the sources show an explanation format that changes them; the levers found
  are organisational. Does this strand need a follow-up on implementation intentions, habit formation and
  coaching (not searched)?
- Subgoal labelling (Catrambone; Margulieux) is the obvious bridge between steps and principles for
  learn-for-later procedures; not read in this strand.
- Video tutorials for software (van der Meij and van der Meij's guidelines) and screen-recorded demonstrations
  were not obtained (repository behind a bot check).
- IKEA's design guidance, Mijksenaar and Westendorp's *Open Here*, Carroll's *The Nurnberg Funnel* and van der
  Meij & Carroll (1995) were not obtained; minimalism rests on a 1994 Dutch summary by van der Meij and
  Lazonder.
- Full texts of Eiriksdottir & Catrambone (2011), Hoffler & Leutner (2007), Haynes (2009), Urbach (2014) and
  Taylor et al. (2005) would upgrade five partial notes; their effect sizes beyond the abstracts are not
  verified.
- Cognitive task analysis (how experts' tacit steps get into text in the first place) is upstream of all of
  this and not covered: a generator can only render the steps the source text contains.

## Verification (2026-12-03)

The sources were re-fetched with curl and eight load-bearing claim groups were checked against them. Where a
source could be read in full the checks used the primary text; for the partial notes they used the abstract
(Europe PMC, IPN page) because PubMed served a proof-of-work page.

Checked and confirmed (numbers, quotes and structure match the source):

- Heiser et al. 2004 (PDF): 10.2 / 16.04 / 18.9 min, errors 0.5 / 0.6 / 1.6, F(2,24), n = 30, the quote "35% ...
  50%", r = .97 among 21 raters, 43 producers, SA/E time 7.29 vs 12.76 min, 86% vs 12% instruction errors,
  photo glances 9.13 vs 3.4, 98% with diagrams, no stage-3 time difference between four sets.
- Zacks & Tversky 2003 (PDF): the quote "In no cases ...", more than 90% of segment descriptions were actions on
  objects, up to 21% / mean 12% recall gain, animation no significant advantage, worse memory for the toy.
- Agrawala et al. 2003 (PDF): "Perhaps the strongest design principle ...", one significant part per diagram,
  skip repeated operations after a few showings (default: first two), action over structural diagram, LEGO
  explanation, two-level hierarchy, no study of generated output, 22(3) pp. 828-837 (Crossref).
- Hoffler & Leutner 2007 (abstract, IPN page): 26 studies, 76 comparisons, d = 0.37 (0.25-0.49), 0.40 (0.26-0.53),
  0.76 (0.39-1.13), 1.06 (0.72-1.40).
- Berney & Betrancourt 2016 (full text): 50 papers, 61 studies, N = 7036, 140 comparisons, g = 0.226 (0.12-0.33),
  procedural g = 0.387, SE 0.273, k = 15, QB = 2.535, p = .28, text says 16 comparisons, video excluded,
  7 video studies dropped, 5 comparisons in Hoffler & Leutner.
- Haynes et al. 2009 (abstract): 3733 / 3955 patients, deaths 1.5% to 0.8% (P = 0.003), complications 11.0% to
  7.0% (P < 0.001), 19 items, 8 cities, the quote.
- Urbach et al. 2014 (abstract): 101 hospitals, 109,341 / 106,370 procedures, 0.71% to 0.65% (OR 0.91, 0.80-1.03,
  P = 0.13), 3.86% to 3.82% (OR 0.97, 0.90-1.03, P = 0.29), the quote.
- Taylor et al. 2005 (abstract) and the QIC-WD summary: 117 studies, six outcomes, effect ordering, decay of
  declarative knowledge, rule codes, mixed models, trainee-generated scenarios, goals, superiors trained,
  rewards and sanctions, before-or-after rule for learning points.
- van der Meij & Lazonder 1994 (DBNL text): 40%, 58%, 1 in 5 vs 1 in 3, 33%, 28%, 73%, 30-50% of time on
  errors (relayed), 5-8 users per test round, four information types, welding-robot exception.
- Gawande 2007 (New Yorker page): 178 actions, 1% error, five-step line checklist, more than a third skipped a
  step, nurses authorised to stop doctors, 11% to zero in ten days, chlorhexidine in fewer than a third of
  ICUs, 66% drop in three months, the quote, Model 299 story.
- Degani & Wiener 1990 (NTRS PDF): the challenge-response / do-list distinction and the layout guidelines.
- Eiriksdottir & Catrambone 2011 (abstract), de Koning & Tabbers 2011 (PDF, including the mirror-neuron quote and
  the cited human-movement studies), ATD job-aid text and quote (PDF, created May 2025), Diataxis quotes (three
  pages).

Corrected in place (raw notes and this page):

- Zacks & Tversky: the hierarchy benefit for the saxophone was not significant (it "approached" significance);
  only the hierarchy cost for the toy was significant. Only video plus text, not still pictures plus text,
  differed significantly from text alone; the 21% is the best cell. Their "animation" was video clips.
- Heiser et al.: 10 participants per condition; the "50% fewer errors" holds against the hand-drawn set only
  (0.5 vs 0.6 against factory); stage-3 null result happened with the product photo available.
- Agrawala et al.: "hand-tuned visibility weights" was wrong; the score is a plain sum with empirically
  chosen minimum thresholds (50% / 10% / 25%).
- Degani & Wiener: "read-do" and "do-confirm" are not their terms and do not appear in them or in the Gawande
  essay; replaced by do-list and challenge-response; guideline numbers added.
- Taylor et al.: the rules-over-scripts claim is attributed in the summary to Decker 1980, not to Hogan et al.
  1986, and is not a result of the meta-analysis as far as seen.
- van der Meij & Lazonder: the one-in-three error-note rate is the lowest of two rates reported, from one
  study, not a tested optimum; the 40% / 58% result is from one study.
- Berney & Betrancourt: the procedural CI (about -0.15 to 0.92) restored by arithmetic; crosses zero.
- Hoffler & Leutner: abstract now read directly; the "1973-2003" study period is not in the abstract.
- Contested items 2, 4, 5 and 6 above were sharpened accordingly (outcome definitions differ; hierarchy "help"
  not significant; photo available in stage 3; rules-over-scripts provenance).

Not verifiable (kept as unverified or partial):

- Taylor et al. job-behaviour d = 0.27 (secondary review by Aguinis and Kraiger; not reachable) and the full-text
  effect sizes of Taylor, Haynes, Urbach, Hoffler & Leutner and Eiriksdottir & Catrambone beyond the abstracts.
- The 1973-2003 period of the studies in Hoffler & Leutner; the 5-comparison base of the 1.06 is known only
  through Berney & Betrancourt.
- The LEGO page (Cloudflare block; Wayback copy unreachable through the proxy): the "many, many times"
  practice and the decisions list remain second-hand through a summarising tool.
- Carroll et al. 1987 (40% / 58%), Lazonder & van der Meij 1994 (error-note rates) and the 30-50% error-time
  figure: relayed by van der Meij & Lazonder, not checked at the primary source.
- The relayed figures in Gawande's essay (Israeli ICU study, Pronovost and Keystone results) are journalism and
  were not checked against the underlying studies.
