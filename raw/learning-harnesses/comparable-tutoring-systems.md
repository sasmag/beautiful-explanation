---
title: Comparable tutoring systems and learner-model designs (collected search results)
author: various
year: 2019-2026
url: https://mathacademy.com/how-our-ai-works
type: docs
accessed: 2026-12-04
fetched: search-snippets-only
---
Collected by a delegated web reader. Every item rests on search-result excerpts unless marked; none of the primary
pages was read in full. Treat each statement as (unverified).

## Summary

Systems that share at least one mechanism with LearnHarness, grouped by how they model the learner and where the
dependency structure comes from.

## Key points

**Expert-authored prerequisite graph with a mastery estimate per topic**
- Math Academy (mathacademy.com/how-our-ai-works; book draft justinmath.com/files/the-math-academy-way.pdf): a
  hand-built prerequisite graph of thousands of mathematics topics; an adaptive diagnostic uses the graph to find
  the learner's "knowledge frontier" in few questions; mastery gating and spaced repetition.
- ALEKS and knowledge space theory (Doignon and Falmagne; overview at arxiv.org/pdf/1511.06757): the learner's
  state is a feasible subset of items; adaptive assessment finds what the learner is ready to learn.

**Generated decomposition, explicit level per skill**
- Jane Street socratic-tutor skill (own note).
- MIT thesis "Personalization of AI Tutor Based on Knowledge Graphs" (dspace.mit.edu/handle/1721.1/162744): a
  student knowledge graph with a weight from -8 to 8 per node for understanding.

**Generated path, no stored ability**
- LearnHarness and its predecessor `learn` (own notes).

**Guided questioning without an explicit plan or persistent record (as far as the excerpts show)**
- ChatGPT study mode (openai.com/index/chatgpt-study-mode/; launched 2025-07-29 per press excerpts): guiding
  questions and knowledge checks driven by system instructions.
- Claude learning mode / Claude for Education (press excerpts): Socratic questioning instead of answers; a coding
  variant leaves parts for the user to write. Launch date conflicting between sources.
- Khanmigo (blog.khanacademy.org/how-we-built-ai-tutoring-tools): Socratic guide tied to Khan Academy exercises; a
  press report says students tried to extract answers and disliked its questions
  (kqed.org/mindshift/66662/...).

**Transforming a source text**
- Google Learn Your Way (research.google/blog/learn-your-way-reimagining-textbooks-with-generative-ai/;
  arXiv 2509.13348): a textbook chapter turned into several personalised representations; already in this wiki
  (raw/llm-generated-explanations/learn-your-way-google.md).
- Mnemonic medium / Orbit (notes.andymatuschak.org/Mnemonic_medium; Matuschak and Nielsen 2019): spaced-repetition
  prompts embedded in authored prose.

**Other**
- OpenTutor (github.com/zijinz456/OpenTutor): self-hosted workspace with notes, quizzes, flashcards, knowledge
  graph and Socratic tutor on local models.
- SocraticLM (Liu et al., NeurIPS 2024): a model fine-tuned on 35K Socratic dialogues; a model, not a harness.

## Why it matters for this wiki

The comparison isolates the two design decisions a learning harness has to take: who authors the dependency
structure (experts once, or a model per learner and goal) and whether the system stores an estimate of what the
learner can do.
