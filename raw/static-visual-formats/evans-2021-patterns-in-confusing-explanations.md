---
title: "Patterns in confusing explanations"
author: Julia Evans
year: 2021
url: https://jvns.ca/blog/confusing-explanations/
type: article
accessed: 2026-12-02
fetched: full
---
## Summary
Long post (about 4,300 words). Read in full (re-read in the fact-check pass, 2026-12-03, all 13
patterns including 10, 11 and 13; blog post dated 2021-08-19 in the page metadata). Evans lists 13 patterns that make
explanations hard for her to follow and gives a remedy for each. She frames them negatively on
purpose: positive rules ("avoid unnecessary jargon") sound so obvious that a writer assumes she is
already following them.

## Key points
The 13 patterns with her remedy:
1. Outdated assumptions about the audience's knowledge (a Git book comparing Git to older version
   control the reader never used). Instead: test the explanation on people who do not already know
   the concept - experts share the author's blind spots.
2. Inconsistent expectations of the reader (explains a for loop, then assumes malloc). Instead: pick
   one specific person and write for them.
3. Strained analogies (her parody: an event system as the Mississippi river, with fish and dams). The
   reader spends effort working out how far the analogy holds instead of learning facts. Instead:
   keep an analogy to a single idea - either an implicit metaphor inside ordinary wording (events
   "flow"), or a very limited analogy used for one point and then dropped (batching is like doing
   laundry in loads: low incremental cost per extra item).
4. Fun illustrations on dry explanations: the reader feels misled. Instead: make the design reflect
   the style of the explanation; a dry reference with utilitarian design is fine.
5. Unrealistic examples (a Bicycle interface). Instead: realistic examples taken from real use.
6. Jargon that doesn't mean anything ("cryptographically secure" with no stated meaning). Instead:
   avoid jargon where it is not needed, or say what is meant.
7. Missing key information (content-addressable storage explained without saying the key is a hash of
   the content). Hard for a reader to detect; needs a reviewer who knows the subject.
8. Introducing too many concepts at a time (five new concepts in one paragraph on linkers). Instead:
   give each concept space, with something the reader can run or see.
9. Starting out abstract (a Wikipedia-style definition of Unix signals). Instead: start concrete, from
   the reader's own experience ("have you used kill? you've used signals!").
10. Unsupported statements. Instead: prove that statements are true, e.g. with something to check.
11. No examples.
12. Explaining the "wrong" way without saying it is wrong. Instead, four honest ways to present a
    mistake: frame it as an experiment; state a belief the reader might hold; explain a common
    mistake; tell the story of a mistake you made.
13. "What" without "why" (feature lists). Instead: say why you use the technology.

Her own working cycle, stated at the top: try to learn a topic; read explanations that confuse her;
eventually understand; write the explanation that would have made sense to her.

## Short quotes (optional, each < 40 words)
- "I prefer to explain the analogy in one or two sentences to make a specific point and then leave
  the analogy behind."
- "Talking about mistakes is very important, just say up front that the thing is a mistake!"

## Why it matters for this wiki
A lint list for generated explanations, written from the reader's side. Patterns 3 and 4 bear
directly on visual metaphor and on decorative illustration; pattern 8 gives a countable check
(new concepts per paragraph or per panel).
