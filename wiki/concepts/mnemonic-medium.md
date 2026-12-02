---
title: Mnemonic medium
type: concept
tags: [tools-for-thought, spaced-repetition, retention, course-material, quantum-country]
sources: [raw/explorable-explanations/matuschak-nielsen-transformative-tools-for-thought.md, raw/explorable-explanations/matuschak-why-books-dont-work.md, raw/explorable-explanations/matuschak-orbit-readme.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md]
updated: 2026-12-02
---
# Mnemonic medium

A text with spaced-repetition review prompts embedded in it, so that readers "can easily remember
all the key details" (Orbit readme). Developed by Andy Matuschak and
[Michael Nielsen](../entities/michael-nielsen.md); the reference implementation is the quantum
computing text Quantum Country (https://quantum.country), the generalised platform is Orbit
(https://github.com/andymatuschak/orbit).

**Source status: weak.** Neither "How can we develop transformative tools for thought?" nor "Why
books don't work" could be fetched; this page rests on search snippets, the Orbit readme and Hohman
et al.'s description. No quantitative results are stated here because none were verified.

## The diagnosis: "Why books don't work"
(From snippets and secondary summaries.) Books and lectures embody an unexamined model in which
knowledge is transmitted by exposure - "transmissionism". Readers often cannot tell how little they
retained. Books work for readers who supply their own metacognition (self-questioning, checking
against what they know); the medium gives no help with that. The proposal is to design media that
carry this support themselves.

## The mechanism
- An ordinary narrative explanation, written with care.
- After each section, a handful of short question/answer prompts on its key points, written by the
  **authors** (not the reader) - the essay flags this as an initial concern and treats prompt writing
  as a craft (snippets).
- Prompts return on an expanding schedule; reader accounts keep state (Hohman et al.).
- Claimed scope: not only facts but support for conceptual understanding (snippets; unverified).

Research backing cited by Hohman et al. for the components: the testing effect (recall practice
improves later recall, more with feedback) and repetition spaced over time; the embedding of these
"directly into ... web-based writing" is noted as recent experimentation.

## Why it belongs in this strand
It is the main **disagreement** with the explorables canon about what a good explanation must
achieve. Explorables optimise the moment of understanding (seeing why). The mnemonic medium assumes
that moment fades and optimises what is still available weeks later. They are complementary: a
reader can grasp an idea in a simulation and still lose its terms and conditions. Case's talk makes a
related distinction - testing "actual learning" (recall, transfer) rather than "the feeling of
learning" - and Case's wish list includes explorables "you can come back to again and again over
time".

## What an author must produce
For each section: three to six prompts (assumption about the number) that are specific, answerable
in a few seconds, and cover the points later sections depend on. This is close to
[prediction before reveal](prediction-before-reveal.md) in form but placed *after* the explanation
and repeated.

## For generation from text
Review prompts are derivable from a text by an LLM and are format-independent: an interactive page
can embed them (Orbit ships a web component), a static page can end each section with "check
yourself" questions, a course can use them as recap slides at the start of the next session
(assumption). Open issues before building a pattern on this: read the primary essay; check the
current status of Orbit and Quantum Country; find independent evaluations.
