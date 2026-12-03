---
title: Failure modes of LLM-generated visual explanations
type: concept
tags: [failure-modes, quality, hallucination, layout]
sources: [raw/llm-generated-explanations/google-generative-ui.md, raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/diagrammergpt.md, raw/llm-generated-explanations/napkin-and-gamma-tools.md, raw/llm-generated-explanations/anthropic-frontend-design-blog.md, raw/how-to-exemplars/wikihow-writers-guide.md, raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md, raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md, raw/motor-tool-and-behaviour/peters-ruiter-kok-2013-threatening-communication.md]
updated: 2026-12-03
---
# Failure modes of LLM-generated visual explanations

A checklist assembled from the sources, grouped by where the failure arises. Items marked (assumption) are my inference.

**1. Does not run / does not render**
- API hallucination, syntax errors, inconsistent object references in generated [Manim](../entities/manim.md) (attribution of this list to ANVIL is unverified; Code2Video's Coder has auto-fix for it) ([Code2Video lineage](../../raw/llm-generated-explanations/code2video-manim-lineage.md)).
- Invalid renders must be scored zero or the critic is gamed ([ReLook](../../raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md)).

**2. Runs but looks wrong**
- Layout drift, overlap, misalignment; "executable correctness does not imply render quality" (OmniManim).
- Garbled text in image-model diagrams, the reason [DiagrammerGPT](../entities/diagrammergpt.md) draws labels separately.
- Missing responsive/focus/reduced-motion basics (the frontend-design quality floor).

**3. Works but behaves wrong**
- Interaction breakage - controls that do nothing or leave dead states ([ReLook](../../raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md)); the FSM view in [EE-Eval](evaluating-generated-explanations.md) targets this.

**4. Wrong content**
- Occasional inaccuracies in Google's generated UI (blog caveat). Visual polish can raise unearned trust (assumption); compare [illusion of explanatory depth](illusion-of-explanatory-depth.md).
- Hallucinated numbers in charts: Text2Vis scores answer correctness and chart accuracy separately for this reason ([benchmarks](../../raw/llm-generated-explanations/text2vis-chart-benchmarks.md)).

**5. Right content, wrong form**
- Generic "AI look" ([convergence](distributional-convergence-and-the-ai-look.md)); decoration without information.
- Dense paragraph in, confused visual out ([Napkin](../entities/napkin-ai-and-gamma.md) reviews, low-quality source).
- Too much interactivity or flourish for the idea (assumption; see [cost of interactivity](cost-of-interactivity.md)).

**6. Process failures**
- Speed: a minute or more per generation.
- Over-trusting a VLM judge, which only moderately matches human design preference.
- Skipping verification for speed (web-artifacts-builder says not to test upfront).

**Mitigations**: [plan-then-render](plan-then-render.md), [render-look-fix loops](render-look-fix-loops.md), per-query rubrics, human edit of the plan.

## Action knowledge failure modes

Added 2026-12-03 from the action-knowledge strands ([hub](knowledge-types-for-explanation.md)). When the input text
teaches someone to *do* something, these failures are expected in addition to those above. Each is an assumption about
LLM behaviour unless a source is given; the sources show that human authors make the same mistakes.

**7. Generic steps (the specificity failure).** Steps that would fit any task: "Stay calm", "Listen actively", "Be
rigorous". wikiHow bans them ("Be patient", "Be yourself") ([Writer's Guide](../../raw/how-to-exemplars/wikihow-writers-guide.md));
Julia Evans needed months to turn "Reproduce the bug! Be rigorous!" into "specific things that you can actually do"
([note](../../raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md)). The how-to strand names it the most likely
LLM failure (assumption). Lint: *could this sentence appear in a how-to for a different task?* If yes, demand a concrete
action, a sample line or an observable cue.

**8. Inherited expert omission.** Source text written by an expert leaves out decisions and cues: surgical experts
omitted on average 73% of decision steps when teaching ([Sullivan et al. 2014](../../raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md),
abstract). A generator that only reformats the input reproduces the gaps. Mitigation: ask for or flag the missing
"when", "how do I know" and "what if" ([cognitive task analysis](cognitive-task-analysis-and-expert-omission.md)).

**9. Rule without conditions.** A rule given without when it applies or when not, or a judgement taught as a fixed
procedure (see [perform now vs learn for later](perform-now-versus-learn-for-later.md) and the hub's routine/non-routine cut).

**10. Script instead of rule, or invented wording evidence.** Sample lines presented as the thing to memorise, or "say
X, not Y" without a source ([conversation analysis and teachable wording](conversation-analysis-and-teachable-wording.md)).

**11. Caricatured weak model.** A "bad example" no one would produce; the comparison then teaches nothing. Weak versions
should be a real temptation (interpersonal strand; assumption) ([modelling examples](modelling-examples-and-demonstrations.md)).

**12. Threat or values without a "how" and a "you can".** Consequences and appeals without a concrete behaviour and an
efficacy element; threat had a behaviour effect only under high efficacy ([Peters, Ruiter & Kok 2013](../../raw/motor-tool-and-behaviour/peters-ruiter-kok-2013-threatening-communication.md);
[intention-behaviour gap](intention-behaviour-gap-and-persuasion.md)). Invented consequences or statistics are the
fact-binding failure in its persuasive form.

**13. Explanation presented as sufficient.** No hand-over to practice, feedback, checklist or environment; confidence or
liking offered as evidence of skill ([measuring action knowledge](measuring-action-knowledge.md),
[transfer of training](transfer-of-training.md)).
