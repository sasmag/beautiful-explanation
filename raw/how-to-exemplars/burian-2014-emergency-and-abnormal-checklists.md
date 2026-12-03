---
title: "Factors Affecting the Use of Emergency and Abnormal Checklists: Implications for Current and NextGen Operations"
author: Barbara K. Burian (NASA Ames Research Center)
year: 2014
url: https://ntrs.nasa.gov/api/citations/20190002686/downloads/20190002686.pdf
type: paper
accessed: 2026-12-03
fetched: partial
---
## Summary
NASA Technical Memorandum NASA/TM-2014-218382 (July 2014), sponsored by the FAA. A table-top analysis of the
emergency and abnormal checklists that airlines actually fly with: 11 sets of quick reference handbooks
(QRHs) from several North American carriers across five aircraft types (A320, B737NG, B777, CRJ700, EMB190),
plus two integrated electronic checklist systems (Boeing 777 ECL, Airbus A320 ECAM). Read in full: the
definitions of terms and the executive summary (pp. x-8 of a 96-page PDF). The detailed result chapters
(3.1-4.7) were not read; the figures (sample decision items with flow lines, nested decision items) were
seen only as captions. The author's 2006 HFES paper "Design guidance for emergency and abnormal checklists in
aviation" was found but every NASA host for it timed out.

This is the teardown of an admired how-to genre that must work under acute stress: the QRH and its quick
reference card. It complements Degani & Wiener's analysis of *normal* checklists
(raw/procedural-instructions/degani-wiener-1990-human-factors-of-flight-deck-checklists.md).

## Key points
**Structure of the genre (definitions section):**
- Three tiers of item by time pressure: **memory items** (performed from memory because there is no time to
  read), **immediate action items** (critical, but there is time to read them quickly; some carriers only),
  **reference items** (read-and-do from the printed list). A **quick reference card** collects all memory
  and immediate-action items in one place (QRH cover, a front section, or a separate card) and points to the
  full checklist for the rest.
- Every checklist opens with a **title that matches the cockpit text alert word for word** (industry
  standard), then a **condition statement** that lets the pilot confirm the right checklist has been opened.
- Decisions are written in two forms: **conditional items** ("If the alert message remains displayed...",
  followed by indented subordinate items; "then" usually omitted) and **decision items** (a statement or
  question). **Exclusive condition sets** list all variants of a condition to be evaluated against each other
  (e.g. "a) If on the ground ... b) If in the air ...").
- **Opt-out gates**: conditional items placed to pull attention to something more urgent (e.g. landing or
  ditching during a dual engine failure) so that crews do not tunnel into the checklist.
- **Get-in, stay-in**: everything needed for the rest of the flight is co-located with the emergency
  checklist, instead of jumping between several checklists.
- A procedure is "step-by-step guidance on how to do something"; a checklist is "a physical aid used to
  overcome the limitations of human memory" (FAA definitions quoted in the report).

**Findings (executive summary):**
- QRHs hold 162 to 383 checklists; 35 to 76 (13% to 36%) are **un-alerted** (no cockpit alert leads to them),
  so the pilot must remember that they exist. Some QRHs have no dividers, no grouping by system or no section
  tables of contents.
- Verification 2026-12-03 (PDF re-read): the 162-383 range counts the checklists a QRH holds; for two QRHs (378 and 383
  checklists) about 20 each sit in an "Additional procedures" section that is not strictly emergency or abnormal. The 13%-36%
  un-alerted range excludes the A320 QRH whose ECAM-only checklists are not printed (footnote in Table 4).
- Memory items: 1 to 87 per QRH; of 239 coded memory items, 79% were challenge-response action items, 8%
  sentence-form action items, and 12% were not actions at all but conditional items, timer items ("After 30
  seconds..."), critical notes or explanatory text; 24 of 190 challenge-response items require both pilots to
  confirm the correct lever before acting. Conclusion: memory items involve coordination, timing and
  judgement, not only recall.
- **Navigation is the hard part**: flow lines were hard to follow across pages, when several ran in parallel
  for nested decisions, and when they attached to both margins; exclusive sets were easiest to evaluate when
  presented *as a set*; conditional items near a page break ("checklist continued") were missed because the
  eye jumped to the indented subordinate items; compound conditions ("If XX exists and YY happens") are
  harder to evaluate under stress; some checklists send the pilot to a second checklist that immediately
  sends them to a third.
- Every checklist should let the user **undo a wrong evaluation** of a decision item: the subordinate items of
  all branches must stay reachable.
- **Unstated assumptions about time**: dual-engine-failure checklists with many relight items but no early
  opt-out to prepare for landing or ditching; fuel-leak checklists that place "divert to nearest suitable
  airport" in the middle or at the end.
- **Diagnosis before checklist**: for uncommanded yaw or roll, most QRHs require the pilot to diagnose the
  cause before the right checklist can be found; only two had a checklist titled by the symptom. The report
  asks whether a symptom-titled checklist with first corrective actions not requiring diagnosis would be
  better (further research needed).
- "The ease with which checklists and QRHs can be navigated is often best evaluated through their actual use."
- Nearly every design recommendation is phrased as "Further research needed": the report documents practice,
  not tested effects.

## Short quotes (optional, each < 40 words)
- "A checklist is a physical aid used to overcome the limitations of human memory." (FAA definition quoted, p. xi)
- "The ease with which checklists and QRHs can be navigated is often best evaluated through their actual use." (p. 4)

## Why it matters for this wiki
The most explicit vocabulary found for writing **decisions inside a procedure** for people under pressure:
trigger-matched titles, condition statements, conditional vs decision items, exclusive sets shown as sets,
opt-out gates, undo, tiers by time pressure (memory / quick / reference), and the warning against hidden
assumptions about available time. All transfer to job aids for stressful professional moments (a difficult
conversation that escalates, an incident call) as design hypotheses, not as tested effects (assumption).
