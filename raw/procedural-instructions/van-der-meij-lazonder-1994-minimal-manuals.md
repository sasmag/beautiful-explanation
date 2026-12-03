---
title: "Het ontwerpen van 'minimal manuals' (Designing minimal manuals)"
author: Hans van der Meij, Ard W. Lazonder
year: 1994
url: https://dbnl.org/tekst/_tij009199401_01/_tij009199401_01_0018.php
type: article
accessed: 2026-12-03
fetched: full
---
## Summary
Dutch-language article in Tijdschrift voor Taalbeheersing 16 (1994), pp. 173-182, read in full on DBNL. It
summarises the principles of **minimalism**, the design approach John Carroll and colleagues developed at
IBM in the mid-1980s (Carroll 1984; Carroll, Smith-Kerker, Ford and Mazur-Rimetz 1987, "The minimal manual",
Human-Computer Interaction 3; Carroll 1990, *The Nurnberg Funnel*, MIT Press), and describes the minimalist
design process. The authors say Carroll's own texts had described minimalism too loosely and refer to the
then-forthcoming van der Meij and Carroll overview of principles and heuristics (published 1995 in Technical
Communication 42(2), 243-261; not read). Carroll's book and the 1995 paper could not be fetched; the
principles below are as relayed by this article (translated here).

## Key points
- Starting point: users of software mostly want to work quickly, in their own way, on meaningful tasks, and
  seldom want to understand the program's structure for its own sake.
- **Four principles** with their characteristic heuristics (Figure 1, translated):
  1. *Choose an action-oriented approach*: let users do something quickly; support and encourage
     exploration; respect the integrity of the user's actions.
  2. *Anchor the tool in the user's task domain*: choose or design realistic tasks; make the structure of the
     manual reflect the structure of the task.
  3. *Support error recognition and recovery*: prevent errors where possible; give error information where
     actions are error-prone and correction is hard; support detection, diagnosis and correction; give error
     information immediately.
  4. *Support reading to study, to do and to locate*: be brief, do not explain everything; make each chapter
     self-contained.
- Reported effects (as relayed; all numbers below checked against the DBNL text 2026-12-03): Carroll et al.
  1987 found, "in one study" (in een onderzoek), that novices needed 40% less learning time and
  completed 58% more tasks correctly after a minimal manual than after a state-of-the-art manual. The
  authors' own studies: error information at a rate of 1 per 5 actions had "just not" significant effects,
  1 per 3 did (Lazonder and Van der Meij 1994, then "submitted"; the reference list gives Interacting with
  Computers 6(1), 23-40; not read). Only these two rates are mentioned, so "one per three" is the lowest
  rate reported to work, not a tested optimum or a general rule; the article itself says only that a
  "fairly high frequency" of error information is needed. Manuals with error information gave 33% faster error recognition during training and 28% better
  diagnosis and 73% more successful correction afterwards. Users also deliberately made errors to practise
  correction.
- Carroll's rationale for error information: users spend on average 30-50% of their time detecting and
  correcting errors (as relayed; unverified at source).
- Minimal manuals were preceded by "guided exploration cards" (one goal and procedure per card, plus tips and
  error information); users complained about lack of direction and coherence, which led to the manual.
- Four information types in a minimal manual: background, action, error and coordinating information;
  action steps numbered, error information set in italics so they are recognisable at a glance.
- Leaving things out is a hypothesis to be tested: too little information gives inflexible behaviour (no
  mental model), too much makes users skip sections. Iterative formative testing with 5-8 users per round is
  reported as enough to see the main strengths and weaknesses.
- Boundaries: for a welding robot the team added warnings as an extra information type and did not encourage
  exploration, for safety reasons; dropping the index only works if headings name task-domain goals.

## Short quotes (optional, each < 40 words)
None recorded (source in Dutch).

## Why it matters for this wiki
Minimalism is the documented practice tradition for instructions that teach while the reader works: start
with action, real tasks, error recognition and recovery as first-class content, and brevity tested on real
users. Its error-information findings give a concrete rule (an error note roughly every third action at
error-prone steps) that a generator can apply to any procedure.
