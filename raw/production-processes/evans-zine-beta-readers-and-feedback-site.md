---
title: Julia Evans on getting feedback on zines (beta readers 2020, feedback site 2023, how I made a zine 2016)
author: Julia Evans
year: 2016, 2020, 2023
url: https://jvns.ca/blog/2020/11/07/a-new-way-i-m-getting-feedback-on-my-zines--beta-readers-/
type: article
accessed: 2026-12-02
fetched: full for the 2020 beta-reader post; partial for https://jvns.ca/blog/2023/03/31/zine-feedback-site/ (problems and the five categories read) and https://jvns.ca/blog/2016/08/29/how-i-made-a-zine/ (motivation and tools read; production script skimmed)
---
## Summary
A working explainer's documented learner-feedback loop for comic-style technical explanations.

## Key points
- Feedback channels used on a zine: post single pages publicly; hire a person to find what is confusing; a
  technical reviewer; casual friend reads; partner; copy editor near the end.
- 2020 process (5 steps): (1) email part of mailing list (300-600 people, about 5% reply, so 10-30 readers; these numbers could not be re-found in the fact-check (unverified); the post itself is dated November 2020 and asked for 10-20 beta readers, and the stacking-contexts example is confirmed);
  (2) state exactly what feedback is wanted: things found confusing, questions, specific things learned;
  explicitly NOT wanted: guesses about what others might find confusing ("people aren't great at simulating
  what someone else might find confusing") and tech review; short deadline of about six days; (3)
  consolidate per page (one Trello card per page); (4) look for patterns: places where everyone is confused
  at the same place are clear signals; resolve disagreements by asking which reader is closer to the target
  audience; (5) make changes, including replacing an impossible-to-explain concept (stacking contexts in
  100 words / 6 panels) with a simpler one that fits.
- 2023: custom feedback site built with Marie Flanagan because email/PDF was inefficient (max 10 readers) and
  unstructured feedback is ambiguous. Five categories chosen from past feedback: "I learned something", "I love
  this" (signal to keep the page), "I have a question" (questions the zine should answer), "I'm confused"
  (added after noticing readers cannot always formulate a question), "I have a suggestion". Readers
  should be learners, not experts ("we listen to learners, not experts").
- 2016: reason for zines: fun, accessible format makes advanced topics approachable; early drafts are hand
  drawn then scanned; later drawn on a tablet; drawing first, layout to PDF later.

## Short quotes (optional, each < 40 words)
(No verbatim quotes recorded; the post is paraphrased throughout.)

## Why it matters for this wiki
Most concrete documented method for testing explanations with real learners at low cost; the category set
(learned / confused / question) is a ready rubric for an LLM simulated-learner critic. Also shows the
"compress or replace" repair when a concept does not fit the format.
