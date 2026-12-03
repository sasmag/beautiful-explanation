---
title: "ToolClips: An Investigation of Contextual Video Assistance for Functionality Understanding"
author: Tovi Grossman, George Fitzmaurice
year: 2010
url: https://research.autodesk.com/app/uploads/2023/03/toolclips-an-investigation-of.pdf_recbnW20cbxDanglq.pdf
type: paper
accessed: 2026-12-03
fetched: full
---
## Summary
CHI 2010, Atlanta (DOI 10.1145/1753326.1753552). Read as the PDF hosted by Autodesk Research. ToolClips extend ordinary
tooltips: hovering on a tool shows the tooltip plus icons for **short narrated video clips** and for text
documentation about that tool, inside the application. Two studies: a system-wide implementation in Paint.NET, and a
controlled comparison in AutoCAD.

## Key points
- Design goals include: contextual (reached from the tool itself), unobtrusive, and **segmented** - one initial clip
  giving a "bare minimum demonstration" of the tool, then up to three further clips on other lessons; preliminary
  tests led to clips of **10-25 seconds**.
- Study 1 (16 paid participants, Paint.NET novices; between-participants, 8 matched pairs, Help vs ToolClips): ordinary
  tooltips were used often (8.87 times per task on average) but mostly to locate functions, rarely to understand how
  to use a tool; ToolClips were integrated into the flow of the task; most participants preferred the video over the
  text. Study 1 was mainly a usage and design study; the experimenter helped stuck users, so completion time was not
  used as a measure.
- Study 2 (AutoCAD, 10 paid novices, within-participants, six single-tool tasks): in session 1 completion rate rose
  from **10% with the commercial online help to 70% with ToolClips** (only 3 of 30 tasks were completed in the help
  condition; F(1,9) = 25.1, p < .001) - the "7 times as many tasks" of the abstract.
- One week later (session 2), ToolClips tasks were done faster than in session 1 (306 s to 166 s, F(1,44) = 21.5,
  p < .001), which the authors read as video not harming retention. In session 2 the help condition was replaced by
  new **operative** static help written to mirror the ToolClip content (transcribed narration plus images): ToolClips
  still had a higher completion rate (83.3% vs 56.7%, F(1,9) = 3.27, p = .10, not significant) and shorter
  completion time (166 s vs 242 s, p < .05); 7 of 10 participants still preferred the video. The new static help
  (56.7%) also completed fewer tasks than ToolClips had in session 1 (70%), p = .34.
- The authors caution that the result does not show a dominant advantage of video over all static help: AutoCAD's
  help was function-oriented ("what the tool does"); static help should be **operative** (how to do the task).

## Why it matters for this wiki
Two transferable rules for tool skills: put the help where the action is, and cut demonstrations into very short,
single-purpose clips that start with the minimum needed to act. The study also separates two variables that are often
confused - medium (video vs text) and orientation (operative vs descriptive). Much of the gain may come from
operative content, which a generator can produce in text. Small samples (16 and about 10 participants).
