---
title: LearnHarness – website, author's videos (secondary summaries) and public reception
author: various (learnharness.ai; AlphaSignal; explainx.ai; Bryce Watson; Podwise summary; Hacker News)
year: 2026
url: https://learnharness.ai
type: article
accessed: 2026-12-04
fetched: partial
---
Collected by a delegated web reader. Pages were read through a summarising fetch tool, so wording given in quotation
marks below is as reported by that tool and is (unverified) against the pages. The GitHub API was not reachable.

## Summary

The website repeats the README's positioning. The author's reasoning is public only in two YouTube videos, which
could not be watched and are known here through third-party summaries. Public discussion is thin: newsletter
write-ups, one user testimonial, no outcome data. The repository's star count grew fast in six weeks.

## Key points

**Website** (learnharness.ai, fetched)
- Positioning: effort focused on the material rather than on managing the learning process; the aim is to allocate
  effort better, not remove it.
- Teaching in three stages (probe, plan as a "minimal dependency tree", teach in a predict–teach–check cycle);
  practice with problems hard enough to require struggle and the smallest hint that unblocks.
- Free, AGPL-3.0, no subscription or markup; own keys; local files; the site warns that local storage does not mean
  offline processing.
- Links one video, "How I Learn Difficult Things With AI", as the full explanation of the idea. No blog, essay or
  research citation on the site.

**Repository page as displayed on 2026-12-04**: about 15.4k stars, 1.9k forks, 1,360 commits, 381 issues, 362 pull
requests.

**Author**
- The site footer names Amos Blomqvist; the GitHub profile of `amosblomqvist` shows the display name "Eero Alvar",
  location Finland, and links a YouTube channel of that name. No public biography was found.
- Other repositories on the profile: `learn` ("An AI learning system", the predecessor, see its own note),
  `pi-config`, `pi-subagents` and related tools for the pi coding agent.

**Videos (not watched; secondary summaries only)**
- "How I Use AI to Learn Things" (youtube.com/watch?v=kzcI5F4tGiU; dated 2026-08-14 by a podcast-summary site,
  podwise.ai/episodes/8751634). Argument as summarised: mass resources serve many learners and so cannot be optimal
  for one; the system probes with a multiple-choice quiz that narrows like a binary search, plans a Mermaid roadmap,
  teaches step by step with quizzes, logs to Obsidian; demo topic differential forms.
- "Agent Harness for Learning Things" (youtube.com/watch?v=nfTDljFG2g0). Known through Bryce Watson's note
  (brycewatson.com/research/learning-harness/), which dates the 23-minute talk 2026-10-23 and says its quotes were
  not verified. As reported there: long explanations are avoided because the tutor cannot see the learner during
  them; the author concedes that the graph records what was taught, not how well it is known, and plans to feed
  practice results back.

**Reception**
- Hacker News: two submissions of the repository with no comments (items 50243281 and 50477220). One user
  testimonial inside a thread on Jane Street's Socratic-tutor skill (item 50438261): a user who says they are not
  the developer reports having "already learned so much" with it. Anecdote.
- Reddit: no thread found (search access was limited, so absence is not established).
- AlphaSignal newsletter, 2026-11-04
  (alphasignal.ai/news/open-source-learnharness-turns-ai-agent-loops-into-a-smart-tutor): reports over 5,700 stars
  and one line of user feedback: praise for the live graph, and a complaint about being tested on new concepts
  before being taught. No source given for that feedback.
- explainx.ai blog, 2026-10-25
  (explainx.ai/blog/learnharness-open-source-agent-harness-for-learning-knowledge-graph-2026): about 1.5k stars
  then. Praise: predict-and-explain-first design, inspectable memory traceable to sessions. Criticism: no outcome
  study or benchmark; errors of a weak model get stored in the graph; many agent calls per session cost money;
  single-user only. The publisher sells a competing product.
- No published study, benchmark, systematic user data or third-party video review was found.

## Why it matters for this wiki

It fixes the evidence status: a fast-growing, widely starred design with no outcome measurement and almost no
written public critique. The one recurring user complaint reported (tested before taught) is aimed at the probe and
the prediction questions, the two mechanisms the design treats as central.
