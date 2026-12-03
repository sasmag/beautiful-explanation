# Pilot results (round 1)

One JSON file per reader and text, as downloaded from the questionnaire:
`pilot_<folder>_<reader code>_<date>.json` (20 files for 5 readers x 4 texts). The no-text control group (codes C1,
C2; `questionnaire-notext.html`, no page) uses `pilot-notext_<folder>_<code>_<date>.json` (up to 8 files); each JSON
carries `"mode": "read"` or `"mode": "notext"`. Think-aloud notes go in `notes/` as
`<reader code>-<folder>.md`. Reader codes only; no names, no recordings. How the files are collected:
[pilot guide](../../pilot-guide.md), section 8. Protocol: [README](../../README.md), section 5.3.

Answers are stored with the option letters of each folder's `items.md` (frozen 2026-12-03), with the order in which
the options were shown.
