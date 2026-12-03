---
title: Checklists and job aids (performance support at the point of work)
type: concept
tags: [action-knowledge, checklists, job-aids, performance-support, quick-reference, aviation, surgery, procedures]
sources: [raw/procedural-instructions/atd-design-considerations-for-job-aids.md, raw/procedural-instructions/degani-wiener-1990-human-factors-of-flight-deck-checklists.md, raw/procedural-instructions/gawande-2007-the-checklist.md, raw/procedural-instructions/haynes-2009-surgical-safety-checklist.md, raw/procedural-instructions/urbach-2014-surgical-safety-checklists-ontario.md, raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md, raw/how-to-exemplars/slabe-2024-unfamiliar-aed-crossover-simulation.md, raw/how-to-exemplars/zhuang-2018-ikea-wordless-instructions.md, raw/how-to-exemplars/wikihow-how-to-illustrate-a-wikihow-article.md, raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md, raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md]
updated: 2026-12-03
---
# Checklists and job aids

Supporting performance **at the moment of work** instead of, or after, training. This is the perform-now side of
[perform now versus learn for later](perform-now-versus-learn-for-later.md) and the "procedural information" of
[4C/ID](four-component-instructional-design.md). The wiki had no page for it; the existing
[swimlane and step list](../patterns/swimlane-and-step-list.md) pattern mentions a job aid as an output.

## When to support performance rather than train

ATD's practitioner guidance names four candidate conditions: low frequency, high complexity with many steps, high
consequence of error, high probability of change. Formats: checklists, templates, step-by-step instructions,
flowcharts, infographics, lists of tips. "Job aids are not to educate people from scratch; instead, they serve as
reminders of workplace tasks people have already learned." One task per aid; short heading naming the task; chunked
so a reader can find their step without starting at the top; placed at the point of work and tested with users
([note](../../raw/procedural-instructions/atd-design-considerations-for-job-aids.md)).

## Checklist design (Degani & Wiener 1990, NASA)

Two ways of running a checklist, which must not be mixed ([note](../../raw/procedural-instructions/degani-wiener-1990-human-factors-of-flight-deck-checklists.md)):

| Type | How it runs | Trade-off |
|---|---|---|
| **Do-list** (call-do-response) | the list leads the work step by step | removes the redundancy of doing from memory; long; a mistake can pass unnoticed once the sequence is interrupted |
| **Challenge-response** | work from memory and flows, then the list verifies critical items; one reads, both verify, the other calls the status | two layers of redundancy |

"Read-do" and "do-confirm" are later labels attributed to Gawande's book (not read); they do not occur in the 1990
report or the 2007 essay (unverified).

Layout guidelines (numbers are the report's): (4) responses state the desired status or value, not "checked"; (6)
a completion call as the last item; (7) split long lists into task-checklists; (10) **the most critical items as
close to the beginning as possible**, so they survive interruptions; (12) avoid tightly coupled timing; (14) crews
should know that checklist use is susceptible to production pressure.

## Emergency and quick-reference aids (Burian 2014, NASA)

Document analysis of 11 airline quick reference handbook (QRH) sets ([note](../../raw/how-to-exemplars/burian-2014-emergency-and-abnormal-checklists.md);
read as definitions and executive summary):

- **Tiers by time pressure**: memory items, immediate action items, reference items, plus a **quick reference card**
  collecting the first two.
- **Title matches the trigger** (the cockpit alert word for word); a **condition statement** confirms the right
  checklist is open.
- **Decision typography**: conditional items ("If ...") with indented consequences; decision items; **exclusive
  condition sets** listed together; **opt-out gates** before long branches so crews do not tunnel; get-in, stay-in
  (everything for the rest of the flight in one place).
- Documented problems: 13% to 36% of checklists are un-alerted, so pilots must remember they exist; flow lines are hard
  to follow when nested or split across pages; decision items missed at page breaks. Most design recommendations are
  marked "further research needed"; navigation is "often best evaluated through ... actual use".

## Consistency across a family of aids

Lay users took 34 s to first shock with an unfamiliar AED vs 27 s with a familiar one (n = 123); confusion came from
different voice and picture prompts, and audio prompts and similarity between devices helped (interview mentions, not
experimental contrasts) ([Slabe et al. 2024](../../raw/how-to-exemplars/slabe-2024-unfamiliar-aed-crossover-simulation.md)).
IKEA uses one global visual system ([note](../../raw/how-to-exemplars/zhuang-2018-ikea-wordless-instructions.md));
wikiHow asks for consistent colours across an image set (not re-checked;
[note](../../raw/how-to-exemplars/wikihow-how-to-illustrate-a-wikihow-article.md)). Implication (assumption): generated
aids for one organisation should share one layout and vocabulary ([explanation design tokens](explanation-design-tokens.md)).

## Heuristic catalogues as job aids

For skills without a fixed order, a catalogue of specific moves can serve as the aid: readers printed the table of
contents of Julia Evans' 47 debugging strategies as a poster, and the author uses it mid-bug
([note](../../raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md); no controlled study).

## Does a checklist work? Contested

| Study | Design | Result |
|---|---|---|
| Haynes et al. 2009 (WHO surgical checklist) | 8 hospitals, uncontrolled before-after, 3733 vs 3955 patients | deaths 1.5% to 0.8%; complications 11.0% to 7.0% ([note](../../raw/procedural-instructions/haynes-2009-surgical-safety-checklist.md)) |
| Urbach et al. 2014 (Ontario mandate) | 101 hospitals, about 215,000 procedures, before-after | death OR 0.91 (0.80-1.03); complications OR 0.97 (0.90-1.03): no significant change ([note](../../raw/procedural-instructions/urbach-2014-surgical-safety-checklists-ontario.md)) |

Gawande's account of Pronovost's central-line checklist locates the effect in the **social routine** around the list:
nurses authorised to stop doctors who skipped a step, and an executive who fixed supply problems
([Gawande 2007](../../raw/procedural-instructions/gawande-2007-the-checklist.md); journalism, relayed figures not
checked). That implementation explains the Haynes/Urbach gap is an assumption; the outcome definitions also differ.

## Guided overlays as job aids

In-application guidance (a mask with a hole over the one control to use) sped the first run but did not improve
learning (Kelleher & Pausch 2005, [note](../../raw/motor-tool-and-behaviour/kelleher-pausch-2005-stencils-based-tutorials.md)):
good as an aid, to be faded in a lesson.

## What it means for generating

- Produce the aid as a **separate artefact** from the lesson; title it by the trigger or goal the user will meet.
- Checklists: one task, critical items first, state-naming responses, a completion line; say whether it is a do-list or
  challenge-response and who reads, who confirms, who may stop the work.
- Decisions inside aids: indented "If ..." items, exclusive conditions as a set, opt-out gates, a way back.
- Do not promise outcomes from the list alone.

Related: [minimalism](minimalism-in-instruction-design.md), [event segmentation and step structure](event-segmentation-and-step-structure.md),
[fast-and-frugal heuristics](fast-and-frugal-heuristics.md), [habit formation](habit-formation.md) (prompts and cues),
[knowledge-types hub](knowledge-types-for-explanation.md).
