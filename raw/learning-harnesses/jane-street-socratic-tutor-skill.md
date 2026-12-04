---
title: Jane Street agent skill "socratic-tutor" (SKILL.md)
author: Jane Street
year: 2026
url: https://github.com/janestreet/agent_skills/blob/master/socratic-tutor/SKILL.md
type: docs
accessed: 2026-12-04
fetched: full
---
Fetched by a delegated web reader through a summarising tool; no verbatim quotes are kept here. The Hacker News
thread about it (item 50438261, 728 points as displayed) was read for reception only.

## Summary

A prompt-only tutor for coding agents with the same opening move as LearnHarness (diagnose before teaching) and the
opposite choice on the learner model: it keeps an explicit level per subskill.

## Key points

- Splits a topic into 4 to 10 subskills.
- Asks 3 to 5 diagnostic questions before teaching.
- Tracks a level from 0 to 5 per subskill.
- Asks one Socratic question at a time, often a prediction.
- Progress is saved and resumed manually; there is no persistent graph.
- Commenters on Hacker News criticised the missing curriculum and state (as summarised by the reader).

## Why it matters for this wiki

A second, independent instance of "diagnose, decompose, one question at a time", from an organisation that uses it
internally. Together with LearnHarness it shows the two available answers to the learner-model question: store a
level per skill, or store nothing and infer from the session.
