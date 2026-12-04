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

## Fixes applied

2026-12-04, kit version 2. v1 sources are kept in [versions/v1/](versions/v1/). All pages are now built by
`python3 -I build/build_pages.py`, which also checks every local link and anchor (`59 local links in 5 pages, 0 dead`).
Status per item: **done**, **partly** (with the reason) or **skipped** (with the reason).

### Fails

- **G1 – done.** The lesson and job aid now link every badge and the ledger to `trainer-pruefbogen.html`. Scene 9
  links to `pruefung.html`. The visible name is "Trainer-Prüfbogen" everywhere. The link check runs in the build and
  exits non-zero on a dead link or a missing `#Dn` anchor. On phones the plan form no longer clips: textareas have
  `rows=3`, and the suggestions are visible text (see fix 12).
- **E5 – done.** Scene 4 step 3 (formerly step 4) has the neutral heading "3 · „Ja. Okay.“ – was bemerkt Miriam?" and
  shows only line 8. The learner writes first (`#e3-own`). The thought track, line 9 and the note "Ansprechen statt
  drängen …" open only in the reveal; without JS the reveal is a `details` element. The caption of Abbildung 4 is
  neutral ("Gleiche Frage, zwei Antworten, und jeweils Jörgs nächster Satz. Konstruiertes Beispiel."). The comparison
  is only in the reveal.
- **D6 – partly.** The measures from fix 8 were taken, and the lesson was trimmed further. DOM words without the
  ledger went from 3,487 (the same script measured 3,570 for v1 in the review) to 3,313. Prose words without buttons,
  badges, flags or V-chips: 3,138. That is still above the plan's ~2,000. Reaching 2,000 would mean cutting content
  the review lists as worth keeping (drill cases, gallery). v2 also adds content the review asked for: a fourth drill
  button, D17, visible plan suggestions and example lines for D4. Still open for the owner: cut two drill cases and
  one gallery card, or accept a ~15-18 minute lesson. The scope line still says "etwa 15 Minuten" (assumption, not
  measured with readers).

### Doubts

- **C8 – done.** The employee voice is now neutral grey (`--context` bar, `--ink-head` name, neutral quote border).
  c2 "nicht wollen" no longer sits next to orange. The check and trainer sheet use no hue for "Entwurf": the marker is
  a word with a dashed neutral border.
- **C9 – done.** The S6 heading now attributes the scheme: "Die erfahrene Führungskraft unterscheidet drei Ursachen –
  nicht können, nicht wollen, gehindert – und erkennt jede an eigenen Hinweisen".
- **D2 – done.** The sheet is "Trainer-Prüfbogen" (title, file, all links). The learner-facing name of the test is
  "Check"; the file stays `pruefung.html`. File names are not shown to learners as words.
- **F1 – done.** (a) The drill now says "Auflösung" instead of "Einschätzung der erfahrenen Führungskraft". The
  intro says the cases are constructed and carries a D17 badge. D17 is on the sheet. (b) The C3 rationale no longer
  says "ausdrücklich".
- **F4 – skipped.** There are still 10 badge or flag tab stops before the stepper. They are the provenance mechanism
  of owner decision 6.2: each is a link to the trainer question. Making them non-focusable would break keyboard access
  to that link. A "skip to scene" link would be a new feature, not part of this review.
- **G2 – done.** Paste is allowed in both text fields and logged (`reason_pasted`, `open.pasted`) so the trainer can
  see it. The hint text says so.
- **G5 – done.** The check now uses the kit's page system (fonts, ink, neutral buttons), inlined like the other
  pages.
- **I2 – done.** The D4 moves have example lines in the job aid ("Stimmt, ich bin neu. Mir geht es um die Angebote.",
  "Notiere ich, reden wir gesondert. Zurück zu den Angeboten."), still badged D4.
- **I5 – done.** D10 badges sit at the phase-5 rule in the lesson and the job aid. D10 asks "Muss das Gegenüber die
  Vereinbarung selbst aussprechen?". Abbildung 3's caption has a D3 badge. D12 now covers "Besser" (the better move
  and "innerhalb weniger Tage"). The drill resolutions are D17.
- **I9 – done.** Every drill case has a fourth, neutral button, "noch nicht zu entscheiden". Cases f1 and f6 treat it
  as near ("nah dran: prüfen musst du ohnehin, die Hinweise sprechen aber schon für eine Ursache"). No keyed check
  option is the longest any more (characters: C1 B 119 vs 121/123/118; C2 D 116 vs 118/122/116; C3 A 113 vs
  120/112/116; C4 C 108 vs 106/108/116). See fix 4.
- **I13 – done.** The suggestions are visible text with a "Vorschlag übernehmen" button (JS only). It fills the field,
  and the text is copied and printed. The time line reads "ob es leichter wird, zeigt sich erst nach mehreren, nicht
  nach dem ersten [Annahme]". The review's example ("nach dem zweiten oder dritten Gespräch") was not used, because no
  source gives a number and inventing one is ruled out.
- **6.1 – done.** `contrast.md` (plan part E, sourced against the raw notes) and `README.md` are written.
- **6.2 – done.** The links work, the key and C5 rubric are in German on the sheet (Anhang A, generated from the
  check's `DATA` so the wording is the learner's; Anhang B is the rubric with floors and three example answers). The
  sheet says "Wir tragen Ihre Antwort ein"; the code path (`KEY_STATUS`) is now only in an HTML comment.
- **6.3 nit – done.** `MARKER_DRAFT` = "Schlüssel: Entwurf, von deiner Trainer:in noch nicht bestätigt".

### Prioritised fixes

1. **Done** (see G1, D2).
2. **Done** (see I9). `NAMES.open` existed. The drill intro now names the button: "Lässt sich ein Fall noch nicht
   entscheiden, wähl „noch nicht zu entscheiden“."
3. **Done** (see F1).
4. **Done, with one deviation.** The option lengths are equalised; `pruefung-schluessel.md` has the lint note "a
   five-word-overlap script catches neither recognition by meaning nor by length", with v1 and v2 lengths. C1 B no
   longer copies the job-aid wording, and C3 has a new surface and a new distractor that is not a lesson line.
   Deviation: the review's example surface (an agreement e-mailed back with only "ok") was **not** used. In the
   interview, withdrawal shows *in the conversation* (R1-S2/S3), so an e-mail would test something the expert did not
   describe. The new C3 is a different meeting (office, Herr Lindqvist, invoices), with long objections followed by
   „Wie Sie meinen.“ and „Krieg ich hin.“ The `plan.md` C3 row is left as the historical plan.
5. **Done.** (a) "vereinbart sind zwei" is gone from line 1 and the phase-2 example; line 7 sets the rule as new for
   everyone ("Ab jetzt gilt für alle im Team: … auch Ihre – aus dem Grund, den ich genannt habe. Weil das für Sie neu
   ist, bekommen Sie dafür eine Übergangszeit."). (b) Line 5 slips with the job aid's own cue and recovers with "Nein
   – Moment. Mir ist das wichtig." (c) Line 7 is the reviewer's wording. (d) The step-3 reveal says the question also
   draws out Jörg's view (V5); no extra line was added (length).
6. **Done** (see E5).
7. **Done** (see 6.2). The sheet keeps the order D1 first and folds the old D15 into the D2-D17 list. Print: 6 A4
   pages, questions on pages 1-2, appendices from page 3.
8. **Partly** (see D6). Scene 4 has four steps: the old step 1 was cut, because scene 5 shows the same moment. Captions
   are shorter, the ledger intro is shortened, and the misdiagnosis table is one paragraph with the D2 badge.
9. **Done** (see C8).
10. **Done.** "Was es kostet" reads "Je länger du wartest, desto mehr klingt es nach „plötzlich“." (still D12).
11. **Done** (see I5).
12. **Done, with one deviation** (see I13): no number in the time line.
13. **Done.**
14. **Done** (see G2, G5, 6.3).
15. **Done.** The validity line is "Beruht auf dem Interview mit einer erfahrenen Führungskraft, nicht auf Studien."
    The "Zwei Antworten" pointer is gone, and the D4 rows carry example lines.
16. **Done** (see 6.1).

Also fixed during the re-check: in the check, the message "Bitte wähl eine Antwort." stayed on screen after an
answer was chosen. A chosen radio button now clears it.

### Re-check (v2, 2026-12-04, Playwright/Chromium, deviceScaleFactor 1)

- **Browser.** Lesson, job aid, check, trainer sheet; desktop 1280x900 and phone 390x844; JS on and off. 0 console
  errors, 0 horizontal overflow, no network requests. Slices were viewed as contact sheets.
- **Keyboard (lesson).** The stepper keeps focus on "Weiter" and moves to the step heading when "Weiter" is disabled.
  In step 3, line 9 is hidden before the reveal and shown after it. Drill focus moves to the answer, and the messages
  are right ("gleich wie die Auflösung", "nah dran …" for f1, "die Auflösung sagt etwas anderes"). "Vorschlag
  übernehmen" fills and focuses the field, and copy works. The first 45 Tab stops include 10 badge or flag stops
  before the stepper (F4, unchanged).
- **No-JS (lesson).** All steps are visible, the 6 drill resolutions are open as `details`, choice and suggestion
  buttons are hidden, and the reveals are readable.
- **Print (page.pdf A4).** Job aid: 1 page. Trainer sheet: 6 pages (questions on 1-2). Lesson: 13 pages. Plan
  print-out: 1 page (desktop and phone).
- **Check walk-through (desktop and phone).** These all work:
  - The intro validates.
  - A reload mid-item keeps the item and the shuffled order.
  - Floor answers are never credited, and the platform rule shows: C1 C gives "sandwich", C4 B gives "person".
  - The keyed answer C2 D is credited.
  - The marker reads "Schlüssel: Entwurf, von deiner Trainer:in noch nicht bestätigt".
  - Short open answers are refused.
  - Pastes are logged.
  - The JSON gives score 1/4 with key status "all draft".
  - Copy and download work (`check-kit1_T-01_2026-12-04.json`).
  - A reload after the end shows the end screen.
  - Radio buttons work with Space.
  - No real learner has done a timed run, so the "about 10 minutes" is not measured.

### Still open after review 1

- D6: the lesson is ~3,100 prose words against a ~2,000 plan (owner decision needed, see above).
- F4: badge tab stops before the first control.
- All 17 trainer items (D1-D17), the four keys and the C5 rubric are unconfirmed, and a trainer has to answer them.
- H1-H4: not checkable before a pilot.
