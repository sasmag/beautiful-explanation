# Action kit 1: "Leistung kritisieren", the inherited case

The first action-knowledge experiment: a small worked-example kit for one difficult leadership conversation,
criticising performance that the previous leader tolerated ("Warum ist das plötzlich ein Problem?"). Everything the
learner or trainer sees is German; plan, build notes and reviews are English. Version 3 (2026-12-04): fixes from
[review-1.md](review-1.md) and [review-2.md](review-2.md) applied, see their sections "Fixes applied". Earlier sources:
[versions/v1/](versions/v1/), [versions/v2/](versions/v2/).

## Parts

| Part | File (open this) | Source | For | Size |
|---|---|---|---|---|
| Expert source | [interview.md](interview.md) | - | authority for cues, decisions, errors, behaviours V1-V7 | three rounds |
| Plan | [plan.md](plan.md) | - | classification, behaviour list, parts, claims, storyboard | - |
| A Lesson | [lektion.html](lektion.html) | `lektion.src.html` | learners | about 3,200 visible words before the claims ledger (review 2, D6), 9 scenes, "etwa 20–25 Minuten" |
| B Job aid | [arbeitshilfe.html](arbeitshilfe.html) | `arbeitshilfe.src.html` | learners, before and after the meeting | one A4 page |
| C Check | [pruefung.html](pruefung.html) | `pruefung.src.html` | learners | 4 judgement items + 1 open task, about 10 min |
| C Key (build notes) | [pruefung-schluessel.md](pruefung-schluessel.md) | - | maintainer | English; the trainer reads it in German on the sheet |
| D Trainer sheet | [trainer-pruefbogen.html](trainer-pruefbogen.html) | `trainer-pruefbogen.md` | trainer; every learner badge links here | D1-D17 with exclusive status, answer fields, copy and download; no keys |
| D Trainer key | [trainer-schluessel.html](trainer-schluessel.html) | `trainer-schluessel.md` + `DATA` in `pruefung.src.html` | trainer only; no page links to it | Teil A check items with draft keys verbatim, Teil B C5 rubric, Teil C drill resolutions |
| Role play | [rollenspiel.html](rollenspiel.html) | `rollenspiel-prompt.md` (`build/build.py`) | learners | prompt for an AI counterpart; test run in [rollenspiel-testlauf.md](rollenspiel-testlauf.md) |
| E Contrast note | [contrast.md](contrast.md) | - | owner | what the kit adds to a plain unit, sourced |
| Review | [review-1.md](review-1.md), [review-2.md](review-2.md) | - | owner | independent reviews of v1 and v2, each with the fixes applied |

## Build

```
python3 -I build/build_pages.py     # lesson, job aid, check, trainer sheet; then checks every local link and anchor
python3 -I build/build.py           # role play page from rollenspiel-prompt.md
```

`build_pages.py` inlines fonts and the page system from `experiments/2026-12-first-four/shared/` with `inline.py`,
builds the trainer sheet and the trainer key with `build/build_pruefbogen.py` (which reads the check items from
`pruefung.src.html`, so the trainer sees the learners' exact wording; before sending the kit, fill `RETURN` there with
the name, channel and date the trainer's answers go back to), and exits non-zero on any dead local link. Never edit the generated
`.html` files by hand.

## Rules the kit follows (owner decisions 6.1-6.4)

- **Gaps go to the trainer by an active trigger** (6.2): every agent draft carries a visible badge "Entwurf –
  Trainer:in prüft (Dn)" linked to the trainer sheet, which names the addressee, the question and where the answer
  goes. Missing content ("Fehlt noch") is shown to the learner, not hidden.
- **Keys** (6.3): drafted from the interview, marked "Schlüssel: Entwurf, von deiner Trainer:in noch nicht
  bestätigt" until confirmed; the rationale is shown after each item; a platform floor (praise sandwich, judging the
  person) is never credited, whatever the key.
- **No persuasion** (6.4): explanation and practice only; no emotional stories, social pressure, identity appeals,
  fear or framing.
- Claims carry a source, an interview reference, or a mark (Entwurf, Annahme, konstruiert); see the claims ledger at
  the end of the lesson.

## Status

Draft. All four keys, the rubric of the open task and seventeen trainer items are open. Not piloted (rubric group H
not checkable). Known open points after review 2 are listed at the end of [review-2.md](review-2.md).
