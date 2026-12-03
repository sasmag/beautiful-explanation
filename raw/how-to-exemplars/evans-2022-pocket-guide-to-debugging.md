---
title: "New zine: The Pocket Guide to Debugging"
author: Julia Evans
year: 2022
url: https://jvns.ca/blog/2022/12/21/new-zine--the-pocket-guide-to-debugging/
type: article
accessed: 2026-12-03
fetched: full
---
## Summary
Release post (21 December 2022) for Julia Evans' zine *The Pocket Guide to Debugging* ("47 of my favourite
strategies for solving your sneakiest bugs"), with notes on why and how it was made. The zine itself was not
read; this note covers the author's account of its structure and making-of. Related posts she lists ("a
debugging manifesto", "some ways to get better at debugging", "reasons why bugs might feel impossible", "when
debugging, your attitude matters", "what does debugging a program look like?") were not read.

## Key points
- **Structure**: a catalogue of 47 strategies; the **table of contents is itself a usable tool** - offered as a
  printable poster (letter and A4) because readers were printing it. Format: twice the usual page count, half
  the height ("extremely pocket sized").
- **Use pattern she reports**: when frustrated in the middle of a bug, she reaches for the table of contents
  "and get[s] an idea for something to try"; her example sequence for a CSS bug: come up with one small
  question, write a tiny program, start writing a message asking for help, quickly read the docs, delete the
  unsent message because she had figured it out.
- **Two audiences, one artefact**: beginners learn the strategies "the easy way"; experienced programmers use it
  as a reference mid-bug. Her stated reason for the topic: debugging is a large part of programmers' time but
  "nobody teaches us how to do it"; the usual route is pairing with someone who explains their thinking.
- **Companion practice**: choose-your-own-adventure debugging mysteries apply some strategies to networking
  bugs (see the 2021 note in this folder).
- **The hardest part was making it specific**: the first drafts were high-level advice ("Reproduce the bug! Be
  rigorous! Try to divide the problem space in half! Print stuff out!"); turning these into "specific things
  that you can actually do" took six months of daily sessions (every weekday at 10am) with a collaborator,
  Marie Claire LeBlanc Flanagan. An older draft table of contents is linked (not read).
- **Beta readers**: 40 people read the draft and commented on what was confusing, what worked, and ideas.
- Writing took "on and off for 3 and a half years".

## Short quotes (optional, each < 40 words)
- "It's relatively easy to give high-level debugging advice."
- "Turning those high-level guidelines into specific things that you can actually do was a lot harder."

## Why it matters for this wiki
Two transferable findings for action knowledge. (1) A **strategy catalogue whose index is the job aid**: names
of moves short enough to scan when stuck, each expanded on its own page - a format for heuristic skills that
have no fixed order (debugging, but plausibly also conversation moves; assumption). (2) The documented
bottleneck is **specificity**, not drawing: generic advice is easy to produce and useless at the moment of
action. That is exactly the failure an LLM is prone to when generating how-to content from a trainer's text
(assumption; compare wikiHow's ban on generic steps such as "Be patient").
