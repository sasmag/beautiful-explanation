---
title: Explanation types and strategy selection
type: concept
tags: [explanation-structure, taxonomy, classification, strategy, llm-generation]
sources: [raw/explanation-structure/keil-2006-explanation-and-understanding.md, raw/explanation-structure/lombrozo-explanation-research.md, raw/explanation-structure/miller-2019-explanation-social-sciences.md, raw/explanation-structure/diataxis-explanation.md, raw/explanation-structure/gentner-1983-structure-mapping.md, raw/explanation-structure/rozenblit-keil-2002-illusion-of-explanatory-depth.md, raw/explanation-structure/schwartz-bransford-1998-time-for-telling.md, raw/explanation-structure/olson-abt-and-parker-stone.md, raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md]
updated: 2026-12-03
---
# Explanation types and strategy selection

A working taxonomy for an LLM that receives a text and must decide *what kind of explanation it is* and *which explanatory moves to use*. The sources supply the dimensions (Keil's types by causal pattern, domain and stance - unverified against the paper; Lombrozo's mechanistic/functional split; Miller's contrastive question; Diataxis's reader-need axes). The merged taxonomy and the move-to-type table are **my synthesis (assumption)**; they have not been tested.

## Step 0: reader need (Diataxis cut)

Before typing the content, decide what the reader came to do ([Diataxis](../entities/diataxis.md)): learn by doing (tutorial), complete a task (how-to), look something up (reference), or understand (explanation). Only the last is the subject of this page. A mixed text should be **split** and each part given its own form; mixing is the documented commonest cause of confusing documentation. Visual consequence (assumption): reference becomes a table or annotated diagram, how-to a numbered [step sequence](steps-as-data.md), tutorial a [worked, faded example](worked-examples-and-fading.md), explanation everything below.

**Action knowledge (added 2026-12-03).** When the text teaches someone to *do* something - a procedure, a judgement, a
conversation, a movement, a habit - route it to the [knowledge-types hub](knowledge-types-for-explanation.md) before
Step 1: it classifies the kind of action knowledge, and the reader's situation decides the form. Diataxis' own
distinction between tutorial (the user at study) and how-to guide (the user at work), "the single most common
conflation" in software documentation ([note](../../raw/procedural-instructions/diataxis-tutorials-and-how-to-guides.md)),
is developed in [perform now vs learn for later](perform-now-versus-learn-for-later.md). Only the conceptual part of an
action text - the mental model behind a skill, 4C/ID's supportive information - continues with the steps below.

## Step 1: what question does the text answer?

| Type | Question | Signals in the text | Source of the type |
|---|---|---|---|
| **Mechanistic / causal** | How does it happen? | "because", "which causes", parts, forces, stages | Keil 2006 (causal patterns); Lombrozo |
| **Functional / teleological** | What is it for? Why is it built so? | "in order to", "so that", design, selection, purpose | Lombrozo & Gwynne 2014; Keil's design stance |
| **Contrastive (why P rather than Q)** | Why this and not that? | a stated or implied foil; "unlike", "instead of" | Miller 2019 |
| **Conceptual / definitional** | What is it? Where are its boundaries? | definitions, categories, "is a kind of" | (assumption); see [examples and non-examples](examples-and-non-examples.md) |
| **Structural / relational** | How are the parts organised? | containment, hierarchy, "consists of", topology | (assumption); see [concept map](concept-map.md), [C4-style layering](layering-and-separation.md) |
| **Procedural** | How do I do it? | imperative verbs, ordered steps | Diataxis how-to; Rozenblit-Keil treat procedures as well-calibrated knowledge |
| **Narrative / historical** | How did it come to be? | dates, sequence of events, agents | Rozenblit-Keil (narratives behave unlike mechanisms) |
| **Justificatory / argumentative** | Why should I accept it? | claims, evidence, objections | Keil 2006 notes explanations also justify |

Real texts mix types; classify each paragraph or section, not just the whole.

## Step 2: causal shape (for mechanistic and functional content)

Keil's causal patterns, as I recall them (unverified): **linear chain**, **common cause** (fan-out), **common effect** (fan-in), **homeostatic loop**. They map to diagram shapes (assumption):

- chain -> ordered stages, flow with one arrow type;
- fan-out -> hub with spokes, or one cause with several consequences ([small multiples](one-diagram-per-concept.md));
- fan-in -> converging arrows, a "why many things cause one" figure;
- loop -> [causal loop diagram](causal-loop-diagram.md) or an animation-free stepped cycle.

Mechanism with visible parts invites [cutaways and draw-it-from-the-inside-out](draw-it-from-the-inside-out.md).

## Step 3: choose moves by type

| Type | Primary moves | Check |
|---|---|---|
| Mechanistic | Write out every causal step; [progressive construction](progressive-construction.md); [prediction before reveal](prediction-before-reveal.md); interactive "what if this part changes?" | Could the reader answer a *what-if* about a part not shown? (Lombrozo's generalisation test; [IOED](illusion-of-explanatory-depth.md)) |
| Functional | Need -> feature mapping; with/without comparison; start from the problem ([problem before instruction](problem-before-instruction.md)) | Is there actually a function? Avoid teleology where none exists |
| Contrastive | Name the foil; side-by-side with one difference highlighted; [contrasting cases](contrasting-cases.md) before the rule | Does the text pick the one or two causes that explain the *difference*? ([contrastive question-driven](contrastive-question-driven-explanation.md)) |
| Conceptual | Examples *and* non-examples, varied irrelevant features, a boundary case ([examples and non-examples](examples-and-non-examples.md)); [ladder of abstraction](ladder-of-abstraction.md) | Can the reader sort a new instance? |
| Structural | Nested layers with zoom ([progressive disclosure](progressive-disclosure.md)); one view per level | Does each level summarise the one below? ([pyramid rules](answer-first-structures.md)) |
| Procedural | Strict sequence, one step per unit; [worked example, then fade](worked-examples-and-fading.md) | Are skipped expert steps restored? ([curse of knowledge](curse-of-knowledge.md)) |
| Narrative | And-But-Therefore spine ([ABT](and-but-therefore.md)); timeline | Are scenes linked by but/therefore, not "and then"? |
| Justificatory | Answer first, grouped arguments, evidence beneath ([pyramid](answer-first-structures.md)) | MECE groups, each node a summary of its children |

**Cross-cutting moves** (apply to every type): analogy only with an explicit relation table and a stated break point ([structure mapping](structure-mapping-and-analogy.md), [limited analogy](limited-analogy-and-visual-metaphor.md)); [concrete before abstract](concrete-before-abstract.md); [flag simplifications](flagged-simplification.md); an opening gap or "but" to create need ([information gap](success-sticky-ideas.md)); [levels](levels-of-explanation.md) when the audience is spread out.

## Step 4: audience and depth

Decide the reader's prior knowledge, then choose a level ([levels of explanation](levels-of-explanation.md), [WIRED 5 Levels](../entities/wired-5-levels.md)); reduce scaffolding for experts ([expertise reversal](expertise-reversal-effect.md)). Tellings work best after learners can see the relevant distinctions ([Schwartz & Bransford](../entities/daniel-schwartz.md)), so novices get cases first, experts the principle first.

## Failure checks (all types)

1. **Curse of knowledge**: unpack chunks and role-labels in the source.
2. **Hollow mechanism**: function or top-level story given where a mechanism was promised.
3. **False single cause**: readers prefer simple, broad explanations whether or not true; flag messiness.
4. **Fluency illusion**: a polished diagram can feel like understanding; add a prediction or what-if task.

## Open questions

- Whether "conceptual", "structural" and "narrative" deserve to be separate types or are better treated as modifiers (disagreement between psychology typologies, which centre on causation, and documentation typologies, which centre on reader need). No source reviewed here gives a unified taxonomy; this one is constructed.
- Validation: would an LLM classifier using this table agree with human labels? Untested.

## Addendum: no model to simulate

For procedure, norm, argument, history and judgement content, which strategy replaces the simulation is
set out in [explaining without a simulatable model](explaining-without-a-simulatable-model.md).

Strand context: [strand overview: explanation structure](../syntheses/strand-explanation-structure.md).
