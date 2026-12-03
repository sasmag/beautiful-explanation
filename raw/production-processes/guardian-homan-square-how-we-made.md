---
title: How We Made "Homan Square: a portrait of Chicago's detainees" (OpenNews Q+A)
author: Guardian US interactive team (Kenan Davis, Rich Harris, Nadja Popovich, Kenton Powell), interviewed by Erin Kissane
year: 2015
url: https://source.opennews.org/articles/how-we-made-homan-square-portrait/
type: interview
accessed: 2026-12-02
fetched: partial (story/data and process-design sections read in full, tech section skimmed)
---
## Summary
Step-by-step account of a scroll-driven explainer about 7,185 arrests (Chicago police records covering 2004-08-05 to 2015-06-30; the count is arrests, not unique people; interactive published 2015-10-19, credited to Spencer Ackerman, Zach Stafford and the Guardian US interactive team; figure checked against press coverage in the fact-check).

## Key points
- Sequence: data analysis for a first story -> editors decide on a bigger explanatory interactive -> shared
  sketching of the bones -> build -> final tweaks gathered around one screen. About four weeks in all: two
  weeks up front, two weeks of build.
- Early design pivot: records first imagined as paper documents; rejected because document look dehumanised
  and data constrained; hired an illustrator for human icons; decision not to reveal names made at the start.
- Iteration style: one person proposes something "out there", the rest "impose a bit of restraint";
  "allow taste to triumph over possibility" (they cut many colours and odd camera angles).
- Text was called a "script" made of "scenes" (goalposts) to avoid bolting visuals onto a finished story; the
  layout was handed to the reporters who typed their own text in.
- Story structure changed during work, format (scroll with objects re-arranging) was fixed early.
- WebGL (Three.js) chosen over pre-rendered video: pre-rendering locks aspect ratio, forces linear flow and
  makes iteration slow; 7,185 squares drawn as one piece of geometry.

## Short quotes (optional, each < 40 words)
- "Trying to allow taste to triumph over possibility."

## Why it matters for this wiki
Shows scene-list-first writing and layout-handoff to authors; both are mirrorable by a generator that
emits scenes with state per step.
