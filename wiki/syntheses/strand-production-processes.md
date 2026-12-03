---
title: "Strand overview: production processes of the best explainers"
type: synthesis
tags: [strand, process, production, testing, llm-pipeline]
sources: [raw/production-processes/kurzgesagt-our-video-process.md, raw/production-processes/kurzgesagt-1200-hours-video.md, raw/production-processes/pudding-pitching-gendered-descriptions.md, raw/production-processes/pudding-how-to-make-dope-shit-part-3.md, raw/production-processes/storybench-pudding-structures-stories.md, raw/production-processes/nicky-case-how-i-make-explorable-explanations.md, raw/production-processes/sanderson-dwarkesh-interview-making-videos.md, raw/production-processes/3blue1brown-faq.md, raw/production-processes/distill-review-process-and-worksheet.md, raw/production-processes/corum-see-think-design-produce-3.md, raw/production-processes/storybench-nyt-graphics-ebola.md, raw/production-processes/guardian-homan-square-how-we-made.md, raw/production-processes/evans-zine-beta-readers-and-feedback-site.md, raw/production-processes/redblobgames-making-of.md, raw/production-processes/nngroup-thinking-aloud.md, raw/production-processes/addie-instructional-design.md, raw/production-processes/mom-test-site.md]
updated: 2026-12-02
---
# Strand overview: production processes

17 raw notes cover documented end-to-end processes. Depth varies: [Kurzgesagt](../entities/kurzgesagt.md), Pudding, Evans, Nielsen,
[Distill](../entities/distill-pub.md) and the NYT/Guardian pieces were read in full or substantial part; 3Blue1Brown, Red Blob Games and
Corum are partial; the Mom Test and ADDIE are thin (see the `fetched:` fields).

Fact-check 2026-12-02: web fetch was still blocked (DNS), so checks used search snippets and cross-strand raw notes only; the primary sources were not re-read. Corrections are recorded in the affected raw notes (Dwarkesh year, [Nicky Case](../entities/nicky-case.md) quote, 3Blue1Brown FAQ quotes) and unconfirmed figures are marked (unverified).

## The common spine
Across media (video, data essay, zine, interactive tutorial, journal article) the sequence is similar:

1. **Question / opportunity**: pick a topic with a finding or a reason to care
   ([question-first-story-planning](../concepts/question-first-story-planning.md)).
2. **Research and evidence artefact**: read primary sources, consult experts, keep a sourcesheet or method
   ([source-sheets-and-method-sections](../concepts/source-sheets-and-method-sections.md)).
3. **Script / scene list**: the argument as ordered scenes
   ([script-first-pipeline](../concepts/script-first-pipeline.md)).
4. **Cheap sketches** of the clear thought per scene ([sketch-before-build](../concepts/sketch-before-build.md)).
5. **Build** (illustrate, animate, code); for interactives: controls, algorithm, view
   ([Red Blob Games](../entities/red-blob-games.md)).
6. **Test with learners and review against a rubric**
   ([learner-feedback-loops](../concepts/learner-feedback-loops.md),
   [explanation-quality-rubrics](../concepts/explanation-quality-rubrics.md)).

## Strongest transferable techniques
- Settle the argument as text/scenes before drawing; review at that stage.
- Extract "one clear thought" per graphic; sketch it ugly first.
- Gate on a finding: "no matter the results, something interesting".
- Constrain tester feedback to confusions, questions, things learned, from learners not experts.
- Keep a claims ledger beside the output.
- Pick format by iteration cost (stacked charts, stepper, scroller).
- Use rubric items as critic prompts.

## Disagreements and tensions
- **Is the script frozen before visuals?** Kurzgesagt describes script then sketch then illustrate (the
  official page does not describe loops back); Guardian says the story changed while the visual format was
  fixed early; a search summary (unverified) says Sanderson revises the script after seeing animation.
  Resolution suggested here: scenes are the stable unit, text stays editable.
- **Explore data or start from a question?** Blinderman favours question-first; the failed Pudding pitch
  shows the cost of data-first, yet the successful author also says she often starts by collecting data
  ("figure the story out later") and calls it a trap only when no finding emerged. [The Pudding](../entities/the-pudding.md)'s editors
  themselves explore data to find insights before shaping a story.
- **Team versus solo.** Sanderson does production alone because the detail work is how he thinks;
  Kurzgesagt and Guardian run specialised teams with review rituals. Tooling for an LLM pipeline looks
  more like the solo case (one loop) but needs the review rituals of the team case.
- **How hard is explaining?** Sources agree it is the script and the clear thought, not the rendering;
  none gives measured evidence that their testing improves learning (all practitioner reports).

## Open questions
- No source read documents Ciechanowski's, Quanta's illustration, Explorable-jam or SAM process; the first
  searches returned no first-person account (Ciechanowski) and Wikipedia has no SAM page. Gaps.
- 3Blue1Brown's manim demo video and Vox/Nicky Case team practices not watched or read in detail.
- Do simulated-learner critics find the same confusions as real beta readers? Untested
  (assumption in [llm-mirror-of-human-production](../concepts/llm-mirror-of-human-production.md)).
- How do hours per video change when an LLM drafts the script? Unknown.
- Mom Test principles need a direct read of the book.

## Candidate patterns (to be built later)
See the structured output of this strand; concepts feeding them:
[where-effort-goes](../concepts/where-effort-goes.md),
[llm-mirror-of-human-production](../concepts/llm-mirror-of-human-production.md).
