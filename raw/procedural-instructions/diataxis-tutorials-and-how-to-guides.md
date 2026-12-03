---
title: "Diataxis: Tutorials; How-to guides; The difference between a tutorial and how-to guide"
author: Daniele Procida
year: 2026
url: https://diataxis.fr/tutorials/
type: docs
accessed: 2026-12-03
fetched: full
---
## Summary
Three pages of the Diataxis documentation framework read in full on 2026-12-03:
https://diataxis.fr/tutorials/ , https://diataxis.fr/how-to-guides/ and
https://diataxis.fr/tutorials-how-to/ . Year is the access year; the pages carry no date (copyright
Daniele Procida). The site resolved this time; the earlier note
`raw/explanation-structure/diataxis-explanation.md` could only use search excerpts. This note covers the two
action-oriented kinds of documentation.

## Key points
- **What tutorials and how-to guides share**: both are practical guides with directions to follow, ordered
  sequences of actions, for a user "with their hands on the machinery"; neither is there to explain.
- **The difference is the user's situation**: a tutorial serves the user at study (acquiring skill; "a
  lesson"); a how-to guide serves the user at work (applying skill to a real task). Worked example: a medical
  student learning to suture on skin pads under a tutor (tutorial) versus a clinical manual for an
  appendectomy with if-this-then-that steps and checks (how-to guide). Called the single most common
  conflation in software documentation.
- **Tutorial principles**: show where the learner is going (not "you will learn..."); deliver visible
  results early and often, every step producing a comprehensible result; maintain a "narrative of the
  expected" ("You will notice that...", show expected output, flag likely signs of going wrong); point out
  what the learner should notice; target the "feeling of doing"; permit repetition; ruthlessly minimise
  explanation and link to it instead; focus on the concrete (general patterns emerge from concrete
  examples); ignore options and alternatives; aspire to perfect reliability, found only by watching users.
  The exercise must be meaningful, successful, logical and usefully complete.
- **How-to principles**: addressed to a human goal or problem, not to the tool's operations ("To shut off the
  flow of water, turn the tap clockwise" is given as non-guidance); assume a competent user who knows what
  they want; action and only action, link to reference and explanation; address real-world complexity so the
  user can adapt; omit the unnecessary (start and end at meaningful places, not end to end); a logical
  sequence that seeks flow (minimise context switches and how long thoughts must be held open); titles that
  say exactly what is shown ("How to integrate..."); conditional imperatives ("If you want x, do y").
- **How-to guides are not merely procedures**: real problems fork and overlap, have several entry and exit
  points, and need judgement; "actions" include thinking and judgement, so a guide should address how the
  user thinks as well as what they do.
- Recipe as the model how-to guide; cooking with a child as the model tutorial (what the child learns matters,
  not the dish).

## Short quotes (optional, each < 40 words)
- "A tutorial serves the user’s acquisition of skills and knowledge - their study."
- "How-to guides are about goals, projects and problems, not about tools."
- "“Actions” in this context includes physical acts, but also thinking and judgement"

## Why it matters for this wiki
Gives the generator's first branch for action knowledge: is the reader at study (build a tutorial: one
reliable path, visible results, expected-result narration) or at work (build a how-to or job aid: goal-titled,
conditional steps, no teaching)? It also explicitly extends "action" to judgement, which is where the
owner's interpersonal topics sit.
