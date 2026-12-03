---
title: "Strand overview: LLM-generated visual and interactive explanations"
type: synthesis
tags: [strand, llm, generative-ui, evaluation, ai-look]
sources: [raw/llm-generated-explanations/google-generative-ui.md, raw/llm-generated-explanations/genui-salt-nlp-generative-interfaces.md, raw/llm-generated-explanations/learn-your-way-google.md, raw/llm-generated-explanations/diagrammergpt.md, raw/llm-generated-explanations/anthropic-frontend-design-blog.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/anthropic-artifact-and-canvas-skills.md, raw/llm-generated-explanations/claude-inline-visuals-announcement.md, raw/llm-generated-explanations/code2video-manim-lineage.md, raw/llm-generated-explanations/ee-eval-explorable-explanations.md, raw/llm-generated-explanations/screenshot-feedback-loops-web-coding.md, raw/llm-generated-explanations/text2vis-chart-benchmarks.md, raw/llm-generated-explanations/notebooklm-nano-banana-overviews.md, raw/llm-generated-explanations/napkin-and-gamma-tools.md]
updated: 2026-12-02
---
# Strand: LLM-generated visual and interactive explanations (2023-2026)

## Evidence quality, up front
Only GitHub and claude.com pages could be fetched in this session; arxiv.org, research.google, blog.google, huggingface.co, aclanthology.org and others did not resolve, although the task said the network was unrestricted. Of 14 raw notes, 5 are partly or fully read primary pages (Anthropic blog and skills, GenUI README, DiagrammerGPT README, Claude announcement); the rest are **search-snippets-only**. Treat all paper numbers as authors' claims seen second-hand. Fact-check pass 2026-12-02: arxiv.org, research.google, blog.google, aclanthology.org and huggingface.co still did not resolve from the fetch tool; WebSearch result summaries (which quote abstracts) and GitHub/claude.com pages were used instead. Corrected or confirmed this way: Learn Your Way numbers (n = 60, 78% vs 67%, 93% vs 67%), TeachQuiz definition, Text2Vis 26% to 42%, NotebookLM dates, GenUI venue and versions. Still unverified: ANVIL's specific focus, the 83% vs 78% [Manim](../entities/manim.md) study, the ~25% distillation figure, the Google paper date. A re-run with arxiv.org and research.google allowed would firm up the rest.

## What the strand teaches
1. **Text is no longer the default answer.** Generated interfaces beat markdown in human preference (Google; GenUI) - [Google generative UI](../entities/google-generative-ui.md), [GenUI](../entities/genui-salt-nlp.md). Preference is not understanding.
2. **Pipelines beat single prompts.** Every serious system plans first, renders second, checks third: [plan then render](../concepts/plan-then-render.md), [render-look-fix loops](../concepts/render-look-fix-loops.md).
3. **The enemy is the default.** [Distributional convergence](../concepts/distributional-convergence-and-the-ai-look.md) yields the "AI look"; the cure is naming defaults, grounding in the subject, and making structure carry information.
4. **Inspect the intermediate.** A plan, a storyboard, a state machine or a rubric can be audited; pixels cannot ([DiagrammerGPT](../entities/diagrammergpt.md), [EE-Eval](../concepts/evaluating-generated-explanations.md)).
5. **Two output tiers.** Ephemeral inline visual for the conversation vs durable artifact ([Claude](../entities/claude-inline-visuals-and-artifacts.md)); image-model slides vs code-rendered pages ([NotebookLM](../entities/notebooklm-visual-overviews.md)).
6. **Measure learning, not liking** - TeachQuiz (a VLM-as-learner proxy) and Learn Your Way (n = 60 humans) are the few attempts ([evaluation](../concepts/evaluating-generated-explanations.md), [Learn Your Way](../entities/learn-your-way.md), [Code2Video](../entities/code2video.md)).

## Strongest transferable techniques
- Plan artefact with claim, audience, form-with-reason, ordered steps, entities, emphasis, check question (assumption: synthesised).
- Per-input rubric generated from the plan (GenUI's adaptive reward).
- Banned-defaults list plus a forced plan-review step, rotated over time.
- Render in a real browser; zero score for broken renders; anchor critique to elements; keep best-so-far.
- Draw text in code, not in an image model.
- Offer several candidate visuals from the same text (Napkin) and let a human or judge pick.
- One source, many representations ([Learn Your Way](../entities/learn-your-way.md)).

## Disagreements and tensions
- **Test early vs ship fast**: frontend-design asks for screenshot review; web-artifacts-builder says to avoid testing upfront (confirmed on re-read) ([skills](../entities/anthropic-skills-for-visual-output.md)).
- **Text-light art vs text-bearing explanation**: canvas-design targets ~90% visual / 10% text and "Information lives in design, not paragraphs"; most explanations need labels and annotation ([text-figure integration](../concepts/text-figure-integration.md)).
- **Pixels vs code**: image-model decks look rich but are hard to edit; code renders are exact but converge to a template look.
- **Personalisation**: Learn Your Way adapts examples to interests; [coherence research](../concepts/coherence-and-seductive-details.md) warns that interest-bait can be a seductive detail. Not resolved here.
- **Judge reliability**: VLM critics drive the loops yet match human taste only moderately.

## Open questions
- Does a generated interactive explorable teach better than a generated static diagram plus text? No source compares them ([cost of interactivity](../concepts/cost-of-interactivity.md)).
- How large is the gain from planning alone? No ablation read.
- Do avoid-lists generalise from product UI to explanatory graphics?
- Can one rubric from this wiki's [pedagogical clarity checklist](../concepts/pedagogical-clarity-checklist.md) be automated reliably by a VLM?
- Verify: Google paper date (blog November 2025; arXiv listing reported as February 2026 although the ID 2604.09577 implies April), EE-Eval numbers beyond the abstract. Resolved: Learn Your Way study size (60 students).
