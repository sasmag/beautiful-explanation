---
title: Learner feedback loops (beta readers, think-aloud, categorised comments)
type: concept
tags: [process, testing, user-testing, feedback, clarity]
sources: [raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/production-processes/nngroup-thinking-aloud.md, raw/production-processes/mom-test-site.md, raw/production-processes/distill-review-process-and-worksheet.md, raw/production-processes/addie-instructional-design.md, raw/measuring-explanations/nielsen-2000-five-users.md]
updated: 2026-12-03
---
# Learner feedback loops

How the documented explainers test whether an explanation works with someone who does not already
understand it.

## Method 1: beta readers with a constrained ask (Julia Evans)
Five steps ([source](../../raw/production-processes/evans-zine-beta-readers-and-feedback-site.md)):
recruit (300-600 emails gave 10-30 readers (unverified numbers); the post itself asked for 10-20 beta readers) -> say exactly what feedback is wanted (confusions,
questions, things learned; not guesses about others, not tech review; about six days) -> consolidate per
page -> look for patterns (same-place confusion by several readers is "a clear sign") -> change.
Disagreements are settled by who is closer to the target audience. The 2023 feedback site adds five
categories: *I learned something*, *I love this* (keep the page), *I have a question*, *I'm confused*
(readers often cannot formulate a question), *I have a suggestion*. Readers should be learners, not experts.
See [Julia Evans](../entities/julia-evans.md).

## Method 2: think-aloud (Nielsen)
Recruit representative users, give representative tasks, let them talk; reveals misconceptions and why they
arise; cheap (a day for a handful), usable on paper prototypes; risks are filtered speech and facilitator
bias; advice to spend budget on more iterations rather than statistics
([source](../../raw/production-processes/nngroup-thinking-aloud.md)).

## Method 3: peer review against a rubric (Distill)
Reviewers score structure, writing, diagram impact and readability 1-5; authors self-evaluate first
([source](../../raw/production-processes/distill-review-process-and-worksheet.md)); see
[explanation-quality-rubrics](explanation-quality-rubrics.md).

## "Mom test" (not verified)
The book's site was read only as a blurb ([note](../../raw/production-processes/mom-test-site.md)). The
transferable idea, (assumption): ask testers to restate the idea or do a task, not to say if they like it.

## Where the methods agree
- Ask for confusion, not praise or prediction about others.
- Several independent signals at the same spot beat single opinions.
- Test early on cheap artefacts (sketch pages, paper prototypes, draft PDFs).

## Application to generated explanations
A simulated naive reader that narrates per scene "what I think this means / where I got lost" can use the
Evans categories as output schema. Caveat: Evans's own warning that people (and by extension models that
know the answer) are poor at simulating confusion (paraphrase) suggests this should supplement, not
replace, a small human test. Related: [curse-of-knowledge](curse-of-knowledge.md),
[cheap-reader-studies](cheap-reader-studies.md) (how many readers: Nielsen's model gives about 85% of problems
found with five users and recommends three rounds of five, [source](../../raw/measuring-explanations/nielsen-2000-five-users.md);
pilot rounds find problems but do not measure effects),
[evaluating-generated-explanations](evaluating-generated-explanations.md),
[pedagogical-clarity-checklist](pedagogical-clarity-checklist.md),
[instructional-design-models-for-course-sequencing](instructional-design-models-for-course-sequencing.md)
(ADDIE puts formative evaluation in every phase, [source](../../raw/production-processes/addie-instructional-design.md)).
