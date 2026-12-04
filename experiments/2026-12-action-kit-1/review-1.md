# Review 1: action kit 1, "criticising performance" (inherited case)

Independent reviewer 1, 2026-12-04. First sight of the kit; earlier review files not read. Reviewed:
`lektion.html`, `arbeitshilfe.html`, `pruefung.html` (walked through end to end), `pruefung-schluessel.md`,
`trainer-pruefbogen.html` (+ `.md`), against `plan.md`, `interview.md` (expert source),
[quality rubric](../../wiki/processes/quality-rubric.md) groups A-I and owner decisions 6.1-6.4
([owner decisions](../../wiki/syntheses/owner-decisions.md#action-knowledge-first-decisions-2026-12-04)).
Kit files not edited.

**Browser method.** Playwright/Chromium, file URLs, 1280x900 and 390x844 at deviceScaleFactor 1, viewport slices
read one by one; JS off for lesson, job aid, trainer sheet and check; keyboard: Tab sequence of the lesson (first 45
stops), stepper with Enter, drill buttons with Enter; check walked on desktop and phone (wrong, keyed and floor
answers, open task, end screen, JSON, reload mid-item and after finishing); `page.pdf` A4 of job aid (1 page),
trainer sheet (2 pages) and lesson (14 pages), rasterised and read. Scripts and screenshots:
`/tmp/claude-0/-home-user/345a53a8-bfdd-5f60-8fb5-a7f1311f90b7/scratchpad/kit1/review1/`.

**Machine results.** Console errors: none on any page, either viewport, JS on or off. Horizontal overflow: none.
Dead link targets: `trainer-blatt.html` (every "Entwurf" badge in lesson and job aid) and `check.html` (lesson
scene 9) do not exist; the files are `trainer-pruefbogen.html` and `pruefung.html`. Check state survives reload
(mid-item and after finishing). Floor works: C4 option B gives `credited: false`, `floor_rule: person`; the floor
box shows. Options are shuffled per learner. Job aid prints on exactly one A4 page, no clipping, badges legible.
Cited numbers checked against the raw notes: Kluger & DeNisi praise .09 vs .34, self-esteem threat .08 vs .47;
Cochrane 17 RCTs, effects about 0.2 SD: all match.

## Verdict table

pass / doubt / fail / n.a. / not checkable. Location in brackets.

| ID | Verdict | Note |
|---|---|---|
| A1 | pass | One point: in the inherited case acknowledge, give your reason, offer transition; name withdrawal. |
| A2 | pass | Scope line names the reader (leaders who rarely hold such talks), R1-S5. |
| A3 | pass | Lesson, job aid, check, trainer sheet are separate artefacts. |
| A4 | pass | Thought track on a coping model plus cause drill is not the common format. |
| B1 | pass | Opens with the employee's question. |
| B2 | pass | Each scene says why it is there. |
| B3 | pass | |
| B4 | pass | Case before cause card; model before gallery. |
| B5 | pass | One new thing per scene; stepper segments the thought track. |
| B6 | pass | Gallery keeps belief first ("Es fühlt sich an, als ..."), heading states the rule. |
| B7 | pass | |
| B8 | n.a. | No derivation. |
| B9 | pass | Headings alone carry the route (S1-S9). Minor: S6 heading see C9. |
| C1 | pass | Phase map, dialogue, two-track, pair, cause card, drill. |
| C2 | pass | |
| C3 | pass | Pair side by side on desktop (stacks on phone, acceptable). |
| C4 | pass | |
| C5 | pass | V-IDs and cue marks sit at the words. |
| C6 | n.a. | No data graphics. |
| C7 | pass | |
| C8 | doubt | c2 "nicht wollen" (vermillion) and c5 employee voice (orange) are the pair the page system itself says nearly merge for deuteranopes (page-system.css comment, 4.2). In the drill an orange employee-quote border sits beside the vermillion "nicht wollen" stripe; semantically every employee line is tinted almost like "won't", including Jörg, who is a "can't" case. The check and trainer sheet use their own orange/brown for "Entwurf" markers. Labels exist, so no information is colour-only. |
| C9 | doubt | S6 heading "Hinter schwacher Leistung steckt nicht können, nicht wollen oder gehindert" states one expert's scheme as a fact about the world; qualifier only in the caption. |
| D1 | pass | |
| D2 | doubt | The trainer sheet is called "Trainer-Blatt" (lesson ledger, job-aid footer), "Bitte prüfen und ergänzen" (its title) and `trainer-pruefbogen` (file); "Check" (lesson) vs "Prüfung" (file). Pick one German name. |
| D3 | n.a. | |
| D4 | pass | Constructed cases, labelled. |
| D5 | pass | du-form consistent for learners; Sie between characters and on the trainer sheet. |
| D6 | fail | Lesson DOM text without ledger: about 3,570 words (script count, incl. stepper steps and reveals) against the plan's about 2,000; at a careful pace that is 18+ minutes before the drill, beyond the 12-15 minute budget. Plan's own fallback (cut scene 4 to four decision points) not taken. |
| E1 | pass | Every control serves a commit or a look-up. |
| E2 | n.a. | |
| E3 | n.a. | No motion. |
| E4 | pass | Commit prompts in scene 4 (step 4), scene 5, scene 7, scene 9. |
| E5 | fail | Scene 4 step 4: the prompt "Was bemerkt Miriam bei Zeile 8 zuerst?" sits under the heading "Miriam spricht den Rückzug an, statt sofort eine Zusage zu verlangen", next to Miriam's visible line 9 ("Sie stimmen zu, sind aber nicht wirklich dabei") and above the visible note "Ansprechen statt drängen oder Pause". Scene 5: caption of Abbildung 4 ("unterscheiden sich in drei Verhaltensweisen ... einmal gegen die Person, einmal zur Sache") stands above the commit field. Drill: pass (cue marks invisible until reveal). |
| F1 | doubt | Numbers match the raw notes. But (a) the drill verdicts are labelled "Einschätzung der erfahrenen Führungskraft" though the expert never saw these six constructed cases (agent's application presented as expert judgement); (b) C3 rationale "hat sie ausdrücklich nicht gewählt" overstates the interview ("not chosen" from four offered options). |
| F2 | pass | |
| F3 | pass | Scope line, check intro, key file. |
| F4 | doubt | Nine flag/badge tab stops before the first control (stepper). Badges are words, dashed, no hue: good. |
| G1 | fail | Dead links: 14 badge links plus the ledger link in the lesson and 12 badge links in the job aid to `trainer-blatt.html`, and "Check" to `check.html`. Phone: plan-form placeholders clipped (scene 9, "... und nenne meinen" cut off; "Mein Anlass" placeholder truncated). No console errors, no overflow, keyboard paths work (stepper keeps focus on "Weiter", moves to the heading when disabled; drill focus moves to the answer). |
| G2 | doubt | The check blocks paste in both text fields (`noPaste`), which hinders learners using dictation or an external editor. Contrast not measured by script; nothing looked low. |
| G3 | pass | |
| G4 | pass | Lesson, job aid, trainer sheet share the page system. |
| G5 | doubt | The check uses a different look (system serif/sans, blue filled buttons) from the rest of the kit. |
| H1-H4 | not checkable | Before a pilot. |
| I1 | pass | V1-V7 unchanged from R3-S1 on phase map, thought-track labels, pair labels, job aid, check keys, C5 rubric. |
| I2 | doubt | Phase moves are concrete with example lines. The three D4 moves ("Notieren, zurück zum Thema", "Den Einwand stehen lassen, zurück zur Beobachtung") have no example line and no visible result; "zurück zum Thema" fits any how-to. Flagged as draft, so not a fail. |
| I3 | pass | Job aid is one route, imperatives, one A4 page; lesson keeps the map. |
| I4 | pass | Cues per cause; validity line "eine erfahrene Führungskraft, nicht Studien". |
| I5 | doubt | Most gaps carry a badge with an addressee (good). Unflagged agent content: drill verdicts (see F1); phase-5 caution "Nicht die Vereinbarung selbst formulieren" / job aid "Dein Gegenüber formuliert sie, nicht du" (agent's reading of "has the agreement stated", R3-S1; D10 asks only about order and wording); Abbildung 3 caption ("Denkspur konstruiert") has no badge though the thought track is agent-written; gallery "Besser" lines and "innerhalb weniger Tage" (D12 covers why/cue/cost, not the better move). |
| I6 | pass | Whole conversation, thought track, coping slip at line 5. |
| I7 | pass | Weak version is a real temptation ("hätte man längst ansprechen müssen", "Punkt"), same question, comparison prompt. |
| I8 | pass | Three errors with early cue and better move. |
| I9 | doubt | Commit-before-feedback everywhere, neutral feedback ("Das ist die Antwort aus dem Schlüssel"). But drill case 4 (answer "noch nicht zu entscheiden") offers only the three cause buttons: every learner is told "die erfahrene Führungskraft sieht es anders" whatever they pick. In the check the keyed option is the longest in all four items (see fix 4). |
| I10 | pass | Why paired with how and the coping model. |
| I11 | n.a. | |
| I12 | pass | Job aid: before / before closing / after, short, state-worded. |
| I13 | doubt | If-then stems, say-aloud, who notices, calendar reminder: present. Time line is vague ("mit jedem weiteren wird es leichter", no weeks or occasions). The form says "die grauen Vorschläge kannst du übernehmen" but they are placeholders: they vanish on typing and are not copied or printed. |
| I14 | pass | Scope line and check intro say reading is not the skill. |
| 6.1 | doubt | Kit parts present; `contrast.md` (plan part E, the contrast the decision asks for) and `README.md` are not in the folder. |
| 6.2 | doubt | The trigger exists (trainer sheet with addressee, status boxes, D1 first). But every badge link is dead (G1); the key file the sheet sends the trainer to (D1 "Volltext", D15 "Antwort in pruefung-schluessel.md") is in English; the sheet tells the trainer to set `KEY_STATUS_C1` in the page's JavaScript, which a trainer will not do; drill verdicts are not on the sheet. |
| 6.3 | pass | Keys marked "Entwurf, vom Trainer noch nicht bestätigt"; rationale shown; floor never credited (tested); end score and JSON say keys are draft. Nit: "vom Trainer" where the kit otherwise writes "Trainer:in". |
| 6.4 | pass | No emotional story, social proof, identity appeal or fear. One borderline line, fix 10. Footer declares no persuasion. |

**Counts: pass 38, doubt 13, fail 3 (D6, E5, G1), n.a. 6, not checkable 4** (64 rows: 60 rubric items + 4 owner decisions).

## Expert fidelity (interview vs kit)

Said by the expert and rendered faithfully: inherited case and the critical question (R1-S1/S2); acknowledge, reason
without judging the predecessor, transition (R1-S2); four tipping cues, withdrawal most frequent, name it, with the
expert's own sentence (R1-S2/S3); three errors (R1-S3); goal (R1-S4); can't/won't/hindered and their cues (R2-S1/S2);
"das war nie so" resolved after the expectation is set (R2-S3); V1-V7 (R3-S1); check form (R3-S2). The agent's
misdiagnosis ranking is shown unranked and badged (D2); the D11 contradiction is shown to the learner. Good.

Presented as expert knowledge but not from the interview: the six drill verdicts ("Einschätzung der erfahrenen
Führungskraft"); "ausdrücklich nicht gewählt" (C3); "the employee formulates the agreement, not you" (phase 5,
job aid block 2 and 5). Everything else the agent added is badged or in the ledger as Entwurf/Annahme.

## Prioritised fixes

1. **Dead links (G1, 6.2).** Replace `trainer-blatt.html` by `trainer-pruefbogen.html` in `lektion.src.html`
   (14 badges plus ledger row L9) and `arbeitshilfe.src.html` (12 badges), and `check.html` by `pruefung.html`
   (lektion scene 9 "Weiter im Kit"); rebuild both pages. Rename "Trainer-Blatt" in lesson ledger and job-aid footer to
   the sheet's real name. Add a link check to the build.
2. **Drill case 4 cannot be answered right (I9).** `lektion.src.html` #f4: add a fourth, neutral (grey, `k-open`)
   button "noch nicht zu entscheiden" to every case (otherwise the button set gives away case 4), and make the intro
   sentence "Ein Fall passt zu keiner Ursache sauber" point to it. Check `NAMES.open` already exists in the script.
3. **Drill verdicts misattributed (F1, I5).** Rename the summary and verdict label in all six cases from
   "Einschätzung der erfahrenen Führungskraft" to "Nach den Hinweisen der erfahrenen Führungskraft" (or "Auflösung"),
   add one "Entwurf – Trainer:in prüft (D17)" badge to the drill intro, and add D17 to the trainer sheet: "Sind die
   sechs Übungsfälle und ihre Auflösungen richtig?" Same check in the intro sentence "erst dann siehst du die
   Einschätzung der erfahrenen Führungskraft".
4. **Check items answerable without judgement (I9, plan lint).** The keyed option is the longest in every item
   (characters: C1 B 137 vs 129/115/100; C2 D 207 vs 105/83/70; C3 A 114 vs 84/80/79; C4 C 123 vs 80/62/40). Equalise
   lengths (cut C2 D's "zum Beispiel damit die Nachtschicht ..." or give distractors equal detail). Also: C3 option B
   repeats the move the lesson's thought track rejects ("Also bis Freitag?") and C3's stem mirrors lesson scene 4
   step for step; C1 B mirrors job-aid block 1 ("eigener Termin", "mit Datum"). Give C3 a different withdrawal surface
   (e.g. agreement e-mailed back with "ok" only) and a distractor that is not a lesson line. Update the key file's
   lint note: a five-word-overlap script does not catch recognition by meaning or by length.
5. **Dialogue coherence and German (D3 for the trainer, I6).** (a) Line 1 and phase-2 example say "vereinbart sind
   zwei", while line 7 says "Weil das für Sie neu ist" and the step-3 thought says "Gesagt hat es ihm bisher niemand":
   contradictory. Use "Bei uns gelten zwei Tage" in line 1, or drop "neu" and the "nobody told him" reading.
   (b) Line 5 slip "vielleicht ist das ja nur eine Phase" does not fit a problem that has lasted years; use the job
   aid's own cue, e.g. "Ist ja auch nicht so schlimm, ich muss das halt weitergeben …". "Nein, ich sage es anders"
   sounds scripted; e.g. "Nein – Moment. Mir ist das wichtig." (c) Line 7 "Ab jetzt sind zwei Arbeitstage die
   Erwartung für alle Angebote im Team" is officialese; e.g. "Ab jetzt gilt für alle im Team: Angebote gehen innerhalb
   von zwei Arbeitstagen raus, auch Ihre." (d) Optional: the model never shows the phase-4 question ("Wie sehen Sie
   das?"); V5 is reached only through naming the withdrawal. Say so in the step-5 thought or add one line.
6. **Spoiled prompts (E5).** Scene 4 step 4: neutral heading until reveal (e.g. "4 · „Ja. Okay.“ – was bemerkt
   Miriam?"), hide line 9 and the "Ansprechen statt drängen" note inside the reveal; keep a no-JS path (details already
   works). Scene 5: move the second sentence of Abbildung 4's caption into the reveal.
7. **Trainer-facing text in English and an unrealistic answer route (6.2, language rule).** The trainer sheet sends
   the trainer to `pruefung-schluessel.md` (English) for the full key and the C5 rubric (D1, D15). Provide the key and
   the C5 rubric anchors in German (a section of the trainer sheet or a German `pruefung-schluessel` page) and keep the
   English file as build notes. Replace "Ihre Antwort geht nach: pruefung.html, `KEY_STATUS_C1` ..." with "Wir tragen
   Ihre Antwort ein" and move the code path to an HTML comment.
8. **Length (D6).** Cut the lesson toward the plan's about 2,000 words: scene 4 to four decision points (plan's own
   fallback; step 1 duplicates scene 5), drop the repeated V-ID explanations in phase map plus captions, shorten the
   ledger intro, merge the misdiagnosis table into one sentence with the D2 badge. Re-count with one script.
9. **Colour binding (C8).** Take the employee voice out of the orange hue next to "nicht wollen": make the employee
   bar neutral (`--context`/`--ink-soft`, names already label speakers) or swap c5 for a hue far from c2. Use no
   orange/brown for "Entwurf" markers in check and trainer sheet (word plus dashed border, as in lesson and job aid).
10. **Borderline framing (6.4).** Gallery card "Zu lange warten", "Was es kostet": "du wiederholst, was dein Vorgänger
   getan hat" casts the learner as the predecessor (identity/shame framing; also judges the predecessor the kit tells
   learners not to judge). Replace with the explanatory half only: "Je länger du wartest, desto mehr klingt es nach
   „plötzlich“." (still Entwurf D12).
11. **Unflagged agent rule (I5).** Phase 5 "Nicht die Vereinbarung selbst formulieren" and job aid "Dein Gegenüber
   formuliert sie, nicht du": badge with D10 and add to D10's question ("Muss die Mitarbeiterin die Vereinbarung
   selbst aussprechen?"). Add the D3 badge to Abbildung 3's caption.
12. **Hand-over form (I13, G1 phone).** Turn the "grauen Vorschläge" into real default text or a "Vorschlag
   übernehmen" button (placeholders vanish and are not copied/printed); give the textareas three rows on phones so the
   suggestion is not clipped. Add a concrete time line (e.g. "nach dem zweiten oder dritten Gespräch", marked Annahme).
13. **C3 rationale wording (F1).** "hat sie ausdrücklich nicht gewählt" -> "hat sie nicht gewählt"; the key file
   already says B and C are reasonable in other schools.
14. **Check details.** Allow paste (or explain why it is blocked and offer an alternative) (G2); "vom Trainer" ->
   "von deiner Trainer:in" in `MARKER_DRAFT`; consider the kit's page system for the check (G5).
15. **Job aid nits.** "Beruht auf der Erfahrung einer erfahrenen Führungskraft" (double "erfahr-"): "Beruht auf dem
   Interview mit einer erfahrenen Führungskraft"; the "Zwei Antworten" pointer on the "Verteidigung, Gegenangriff"
   row leads to a scene that shows the counter-attack but no move against it, so drop it or point to the D4 badge only.
16. **Missing kit parts (6.1).** Write `contrast.md` and `README.md` (plan parts E and 6) before the kit is called
   complete.

## What works and should be kept

The coping slip with a visible thought track; the withdrawal step with commit-then-compare; the pair with a real
temptation and the counter-attack cue from the interview; badges as words with an addressee; the "Fehlt noch" boxes
naming the trainer; the job aid on one clean A4 page with V-IDs and lesson pointers; the floor implemented and
tested in code; the honest C3 rationale ("schaden nicht nachweislich; sie sind nur nicht ihr Weg"); the scope line and
the check intro that refuse to promise the skill.
