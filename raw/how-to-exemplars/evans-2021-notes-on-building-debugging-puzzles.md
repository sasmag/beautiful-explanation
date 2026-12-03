---
title: "Notes on building debugging puzzles"
author: Julia Evans
year: 2021
url: https://jvns.ca/blog/2021/04/16/notes-on-debugging-puzzles/
type: article
accessed: 2026-12-03
fetched: full
---
## Summary
Blog post (16 April 2021) documenting the design of Julia Evans' choose-your-own-adventure "debugging
mysteries" for networking problems ("The Case of the Connection Timeout", "The Case of the Slow Website"),
later published at mysteries.wizardzines.com alongside the zine *The Pocket Guide to Debugging*. A making-of
of an interactive how-to for a **diagnostic skill**: deciding what to check next and reading the evidence.

## Key points
**Why not a flowchart.** She started from "a flowchart that will help you debug any DNS problem" and rejected
it: she has never found a debugging flowchart helpful, exhaustiveness is impossible, and a flowchart that fails
to give the answer disappoints. The model became "debugging a problem together with someone who knows things
that I don't".

**Design decisions (her list):**
1. **One specific bug per mystery**, ideally one she has hit in real life.
2. **Show the real output of the tools** instead of interpreting it for the player: the game asks which tool to
   use, shows the command and its output, asks the player to **interpret it in a free-text box**, then gives
   the "correct" interpretation and **highlights the relevant part of the output**. Reading tool output is
   the hard skill, learned "in bits and pieces by debugging real problems".
3. **Realistic output**: she reproduces each bug in a virtual machine and pastes the real output.
4. **Collect "knowledge"**: each new finding appears as a box and in a sidebar inventory ("what you know").
5. **You always figure out the bug**: unlike classic gamebooks, a wrong choice costs only time; she considers
   endings where the right resolution is to report the bug to someone else (writing a convincing bug report).
6. **Red herrings sometimes**: confusing output included on purpose, which lets her show how to prove what the
   cause is *not*.
7. **Free-text answers, no evaluation**: whatever is typed, the same page follows with the answer and the
   reasoning; "I don't know" is fine. Some players found this confusing ("why did it act like I answered
   correctly"), which she says needs work.
8. **Epilogue**: how likely this bug is in real life.

**Size and tooling**: about 5 minutes per mystery; she prefers many short mysteries to one long one. Built in
Twine (SugarCube story format), authored as text in .twee files with tweego and version control; output is one
self-contained HTML file of about 800 KB with base64-inlined images.

**Feedback after release**: "maybe 180" replies (her estimate) of the kind "I love this, I learned something"; people valued
learning to read tcpdump output and the "what you know" list. The most common critique: "In this situation I
would have done X but you didn't include X as an option" (ping the host, check the log, run netstat); some
found it too linear. Her fix: playtest and ask for the option people wished they had; because the bug is
reproduced, adding an option means running the real command.

**Goals she names**: learn the tools (what questions each answers, how to read its output), learn common
bugs (recognise them next time), and get better at the debugging process (gathering data, asking questions).
Her design question for every project: "what real-life experience does this reproduce?" (zines: a coworker
explaining clearly; mysteries: debugging with a knowledgeable coworker).

## Short quotes (optional, each < 40 words)
- "...I've ever seen a flowchart that I found helpful in solving a problem" (the sentence opens with a typo in the original)
- "immediately interpreting the output of a command for someone is extremely unrealistic"

## Why it matters for this wiki
A documented, playtested format for **diagnostic and judgement skills** that differs from the wiki's
[branching scenario](../../wiki/patterns/branching-scenario.md): one real case, real evidence, the learner
interprets before the reveal, the reveal points at the evidence, knowledge accumulates visibly, wrong paths
cost time rather than ending the game, and red herrings teach ruling-out. The transfer to leadership
conversations (the "evidence" being what the other person said, the interpretation being the learner's
reading of it) is an assumption. The free-text-without-evaluation choice is a known weak spot that an LLM
evaluator could fill (assumption).
