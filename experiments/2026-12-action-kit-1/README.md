# Action kit 1: "Leistung kritisieren", the inherited case

## Purpose

The first action-knowledge experiment (owner decision 6.1,
[owner decisions](../../wiki/syntheses/owner-decisions.md#action-knowledge-first-decisions-2026-12-04)): a small
worked-example kit for one difficult leadership conversation, criticising performance that the previous leader
tolerated ("Warum ist das plötzlich ein Problem?"), built from an owner interview instead of a published text, plus a
contrast with a plain "learning unit plus check". It tests whether the kit definition in the
[knowledge-types hub](../../wiki/concepts/knowledge-types-for-explanation.md) and the action-knowledge patterns can be
turned into material, and what that costs. Everything the learner or trainer sees is German; plan, build notes and
reviews are English. Version 3 (2026-12-04); earlier sources in [versions/v1/](versions/v1/) and
[versions/v2/](versions/v2/).

## Files

| Part | File (open this) | Source | For | Size |
|---|---|---|---|---|
| Expert source | [interview.md](interview.md) | - | authority for cues, decisions, errors, behaviours V1-V7 | three rounds |
| Plan | [plan.md](plan.md) | - | classification, behaviour list, parts, claims ledger, storyboard | - |
| A Lesson | [lektion.html](lektion.html) | `lektion.src.html` | learners | 3,222 visible words before the claims ledger, 9 sections, "etwa 20–25 Minuten" |
| B Job aid | [arbeitshilfe.html](arbeitshilfe.html) | `arbeitshilfe.src.html` | learners, before and right after the meeting | one A4 page |
| C Check | [pruefung.html](pruefung.html) | `pruefung.src.html` | learners | 4 judgement items + 1 open task, about 10 min (not timed with readers) |
| C Key (build notes) | [pruefung-schluessel.md](pruefung-schluessel.md) | - | maintainer | English; the trainer reads it in German in the trainer key |
| D Trainer sheet | [trainer-pruefbogen.html](trainer-pruefbogen.html) | `trainer-pruefbogen.md` | trainer; every learner badge links here | D1-D17 with exclusive status, answer fields, copy and download; no keys |
| D Trainer key | [trainer-schluessel.html](trainer-schluessel.html) | `trainer-schluessel.md` + `DATA` in `pruefung.src.html` | trainer only; no page links to it or names its file | Teil A check keys (drafts), Teil B C5 rubric, Teil C drill resolutions |
| F Role play | [rollenspiel.html](rollenspiel.html) | `rollenspiel-prompt.md` + `build/rollenspiel.template.html` (`build/build.py`) | learners; linked from the lesson's hand-over and the job aid's block 1 | prompt v5 for an AI counterpart (about 2,560 words) and a round-2 prompt; [test run](rollenspiel-testlauf.md) simulated by the agent against v1; simulated two-agent tests [1](rollenspiel-test-2agent-1.md) (v3) and [2](rollenspiel-test-2agent-2.md) (v4); none run in a real chat product; [review](rollenspiel-review.md) with v4 and v5 changes; earlier prompts in `versions/v2`-`v4` |
| E Contrast | [kontrast.md](kontrast.md) (German, owner) and [contrast.md](contrast.md) (English, full sources) | - | owner | what the kit adds to a plain unit plus check, with evidence and cost |
| Reviews | [review-1.md](review-1.md), [review-2.md](review-2.md), [rollenspiel-review.md](rollenspiel-review.md) | - | owner | independent reviews of v1 and v2, each with the fixes applied; part F was written in parallel and reviewed separately |

## How to open

Open the `.html` files directly in a browser (file URLs work; no server, no network requests). Start with
`lektion.html`; its last section links to the job aid, the check and the role play. The check needs JavaScript and
stores answers in the browser (`localStorage`); clear site data to start again. Print the job aid at A4 (one page).
The trainer sheet and the trainer key are meant to be sent to a trainer, not to learners.

Build: `python3 -I build/build_pages.py` (lesson, job aid, check, trainer sheet and key; checks every local link and
anchor, exits non-zero on a dead one) and `python3 -I build/build.py` (role play page; run it before `build_pages.py` so
the link check sees the current page). `node build/check.js` and `node build/paste.js` (Playwright) check the role
play page's form, copy buttons, overflow and no-JS view; run them from a scratch directory (they write screenshots). Never edit the generated
`.html` files by hand. Before sending the kit, fill `RETURN` in `build/build_pruefbogen.py` with the name, channel and
date the trainer's answers go back to.

## What is draft and waiting for the trainer

Everything the agent added to the interview carries a visible badge "Entwurf – Trainer:in prüft (Dn)" linked to the
[trainer sheet](trainer-pruefbogen.html) (owner decision 6.2, active trigger). Open, none confirmed:

- **D1**: the four check keys and their rationales (drafted from the interview; the check says "Schlüssel: Entwurf, von
  deiner Trainer:in noch nicht bestätigt" on every rationale, decision 6.3).
- **D2-D14**: misdiagnosis ranking (the agent's, shown unranked), dialogue and thought track, moves for three of the four
  tipping cues, next step per cause, transition length, phase order and German wording of V1-V7, errors' early cues,
  who follows up; **D6-D8** are content the interview does not have at all (emotional reactions, private causes, what
  follows if nothing changes) and are shown to learners as "Fehlt noch".
- **D15** C5 rubric, **D16** role play (Jörg's reactions, cause backgrounds, feedback rules), **D17** the six drill resolutions.
- `RETURN` (name, channel, date for the answers) is blank: the agent cannot know it.

## Review results

- **Review 1 (v1):** one fail (lesson about 3,570 words against a 2,000-word plan), dead links on every draft badge,
  drill case 4 unanswerable and drill verdicts misattributed to the expert, keyed option longest in every check item;
  all fixed except the length and the badge tab stops ([review-1.md](review-1.md)).
- **Review 2 (v2, blind to review 1):** one fail (length, 3,234 words), and the check keys were one click from the
  lesson through the badges, plus seven places where the kit said more than the expert; of 20 fixes 17 done, 3
  partly; the length stays an owner decision ([review-2.md](review-2.md)).

Both reviews found no console errors, no overflow at 1280 and 390 px, and the job aid on exactly one A4 page.
Rubric group H (effect on readers) is not checkable before a pilot.

## What the build taught about generating action-knowledge kits

1. **The kit does not fit the size budget.** The parts the kit adds to a plain unit (thought track, pair, drill,
   hand-over) are about 1,700 of 3,222 words; the plan's own fallback cut was not enough and every review fix added
   words. The hub defines the kit's parts but gives no length budget per part, and nothing says when to split the
   lesson into two pages (open question 6.18).
2. **Interviewing by draft-and-select does not discriminate.** Multi-select lists drew full agreement on every list
   ([interview.md](interview.md), method note); forced choices and "which cue misleads?" worked better. The
   [CTA page](../../wiki/concepts/cognitive-task-analysis-and-expert-omission.md) has no guidance on this (6.19).
3. **Expert scheme with overlapping cues.** "Fiel zu einem bestimmten Zeitpunkt" (hindered) and "Anforderungen
   geändert, früher ging es" (can't) describe the model case and a drill case alike; the tie-break rule is the agent's
   (D13). The [drill pattern](../../wiki/patterns/situation-recognition-drill.md)'s surface-swap check does not catch
   overlap between types (6.20).
4. **Generated keys are test-wise.** In v1 the keyed option was the longest in every item; in v2 it was the only
   option that asked a question in three of four. A five-word overlap lint misses recognition by meaning or length
   ([commit, then compare](../../wiki/patterns/commit-then-compare-with-expert.md)) (6.21).
5. **The active trigger leaks.** Linking learner badges to a sheet that held the keys put the check one click away;
   the kit now has a trainer-only key file. The return path needs a real addressee the generator cannot know, and
   badges cost tab stops (9 before the first control) and space on a one-page job aid (6.22).
6. **Agent content slips into "the expert says".** Drill verdicts labelled as the expert's judgement, the agent's
   misdiagnosis ranking inside a phase caution, a constructed consequence in a heading: rubric I5 failed at the seams
   between interview and draft, not in the drafts themselves (6.23).
7. **The skim rule pre-answers the prompts again.** Rule-stating headings (pipeline lesson) give away the pair's
   comparison prompt; the conflict known from the first build ([open questions 5.5](../../wiki/syntheses/open-questions.md#5-questions-opened-by-the-first-experiment-2026-12))
   recurs in action kits.
8. **Decision 6.3 needs two clarifications.** The floor's evidence shows praise and self-threat make feedback weaker
   (.09 vs .34), not harmful; and the check shows the rationale after each item, while the pattern recommends after
   the block for a check (6.24).

## Cost

Not metered. From the scratch directories and file times: the owner interview and plan in the main session, then
about nine agent tasks (role play, job aid, lesson, check, review 1, fixes 1, review 2, fixes 2, this finishing task),
from about 07:08 to 09:00 on 2026-12-04 (inferred, not logged). Tool calls were not recorded per task; this finishing task used about 60.
Tokens unknown. Trainer time to answer D1-D17 is the largest cost not yet paid.

## Status

Draft, version 3. Not piloted; no human learner or trainer has seen it. Open points after review 2 are listed at the
end of [review-2.md](review-2.md); questions for the wiki are in
[open questions, section 6](../../wiki/syntheses/open-questions.md#6-questions-opened-by-action-knowledge-2026-12-03).
