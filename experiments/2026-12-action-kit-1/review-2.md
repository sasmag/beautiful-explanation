# Review 2: action kit 1, "Leistung kritisieren" (inherited case), v2

Independent second review, 2026-12-04, blind to [review-1.md](review-1.md) (not read). Reviewed: `lektion.html`,
`arbeitshilfe.html`, `pruefung.html` (walked through end to end, desktop and mobile), `pruefung-schluessel.md`,
`trainer-pruefbogen.html`, against [plan.md](plan.md), [interview.md](interview.md) (the expert source),
[quality rubric](../../wiki/processes/quality-rubric.md) groups A-I and owner decisions 6.1-6.4
([owner decisions](../../wiki/syntheses/owner-decisions.md#action-knowledge-first-decisions-2026-12-04)).
Model reviewer; no human reader. Group H is not checkable before a pilot.

## Method

- Headless Chromium (Playwright): every page at 1280x900 and 390x844, deviceScaleFactor 1, read as viewport slices;
  console errors and page errors collected; horizontal overflow measured per element; keyboard tab order on the
  lesson; lesson stepper, pair reveal, drill choices and reload state exercised; check walked through with a floor
  option (C1 C, C4 B), the key (C2 D) and a non-key (C3 B), plus the open task, last question and done screen; no-JS
  run of lesson and check; job aid and trainer sheet printed with `page.pdf` at A4 and rasterised; approximate WCAG
  contrast of every visible text node against its effective background.
- Content: visible text extracted (no-JS innerText with all `details` opened) and read line by line against the
  interview; word counts from that extraction (lesson cut at "Woher die Aussagen kommen").
- Source checks: the two Kluger & DeNisi numbers and the Moore et al. 2018 claim against their `raw/` notes.
- Scripts and screenshots: `/tmp/claude-0/-home-user/345a53a8-bfdd-5f60-8fb5-a7f1311f90b7/scratchpad/kit1/review2/`.

Browser results in short: no console or page errors on any page; no horizontal overflow at 1280 or 390; the job aid
prints on exactly one A4 page and is legible; the lesson works without JavaScript (all four thought-track steps and
all drill resolutions visible as `details`); the check needs JavaScript and shows only a notice without it; the
trainer sheet prints on 6 A4 pages (2 pages of questions, then appendices).

## Verdict table

P = pass, D = doubt, F = fail, n/a = not applicable, n/c = not checkable before a pilot. (G) = gate.

| ID | Verdict | Location and reason |
|---|---|---|
| A1 (G) | P | Point in one sentence: acknowledge, give your reason without judging the predecessor, offer a transition period; clarify the cause. |
| A2 | P | Reader named ("alle, die solche Gespräche selten führen", interview R1-S5). |
| A3 | P | Lesson, job aid, check, trainer sheet are separate artefacts. |
| A4 | n/c | Needs a human judge. |
| B1 | P | Opens with the question the learner will hear. |
| B2 | P | Each scene says why it is there (scene 1 why/how/you can). |
| B3 | P | Spine holds (question, phases, model, decisions, contrast, causes, drill, errors, hand-over). |
| B4 | P | Rules before model is the chosen rules-model-rehearse order; drill cases follow the cause card. |
| B5 | D | Scene 2 introduces five phases, seven behaviours, the withdrawal card, three further tipping cues and a gap box at once (337 words). |
| B6 | P | Gallery keeps belief first, marked ("Es fühlt sich an, als ..."), heading states the rule. |
| B7 | P | Focused. |
| B8 | n/a | No derivation. |
| B9 | D | Skim layer: with JS only step 1 of scene 4 shows its title, so the withdrawal and "das war nie so" points of scene 4 are lost to a skimmer (they survive in scenes 2 and 7). Scene 5 heading states a constructed consequence ("die andere lässt es kippen"), not the rule that differs (V3, V4, V7). |
| C1 | P | Phase map, two-track replay, pair, cause card, gallery cards. |
| C2 | P | Each figure carries one idea. |
| C3 | P | Forms fit (sequence, side by side, three columns). |
| C4 | P | Withdrawal row emphasised in the job aid; leader voice and thought track carry the accent. |
| C5 | P | V-IDs and labels sit at the lines they describe; pair labels appear at the marked phrases after reveal. |
| C6 (G) | P | No quantitative graphics; effect sizes stated with their scope. |
| C7 | P | Captions name what each figure shows and its status. |
| C8 | P | Colour binding holds across lesson, job aid and check: c1 blue = nicht können, c2 vermillion = nicht wollen, c3 green = gehindert (card tops, chips, drill buttons, cue highlights, job aid block 4), c4 reddish purple = leader voice and thought track, employee neutral grey; colour never the only cue (every chip is labelled). |
| C9 | D | Scene 5 heading presents the constructed outcome of the pair as fact; scene 6 heading "erkennt jede an eigenen Hinweisen" claims discrimination the interview's method does not support (fix 15). |
| D1 | P | No seductive details. |
| D2 | D | Learner-facing English: the check's done screen prints the raw JSON with English keys and English notes ("After each judgement item the learner saw ..."); the lesson ledger links "Interview-Protokoll" to the English `interview.md`. |
| D3 | n/a | No analogy. |
| D4 | P | Realistic cases from varied workplaces. |
| D5 | P | Personal voice, du-form consistent; trainer sheet Sie. |
| D6 | F | Lesson 3,234 visible words before the ledger against a budget of about 2,000 (plan section 1); "etwa 15 Minuten" is understated (about 18 minutes of reading at 180 words per minute plus 6 drill commits and 3 writing prompts). Largest repeats: scene 4 re-quotes dialogue lines 5-13 (about 150 words); the phase map spells out V1-V7 in full and the job aid repeats them; the D10 badge appears twice in figure 1. Per scene: 0: 100, 1: 136, 2: 337, 3: 454, 4: 610, 5: 259, 6: 146, 7: 488 + 123, 8: 313, 9: 268. |
| E1 | P | Every control serves a commit, a comparison or the learner's own plan. |
| E2 | n/a | No live model. |
| E3 | P | No motion. |
| E4 | P | Commit prompts in scenes 4, 5, 7, 9. |
| E5 | D | (a) Every learner-page draft badge links to the trainer sheet, whose Anhang A lists all four check keys with rationales and Anhang B the C5 rubric with a 10-point example answer: the check is one click from the lesson (fix 1). (b) Scene 4 step 3 asks what Miriam notices at line 8 after the learner has already read line 9 in scene 3 and the withdrawal card in scene 2 (inherent to a replay; acceptable). (c) Scene 5's prompt is pre-answered by scene 1 and by its own heading. |
| F1 (G) | D | Two paraphrases stronger than the source: the scope line and ledger L11 say training *with practice/feedback* changes behaviour only in small steps, but the Moore et al. 2018 note says the trials' training methods "were not visible in what was read"; the C3 rationale drops "bei neuen Führungskräften" from the expert's "most frequent" (R1-S2). The Kluger & DeNisi numbers (.09 vs .34; .08 vs .47) match the raw note. |
| F2 | P | Drafts, assumptions and constructed examples labelled where they occur. |
| F3 | P | Limits stated (tasks not workplace conversations; one task is a sample; reading is not the skill). |
| F4 | D | Ten badge/flag tab stops before the first control of the lesson (stepper button 1); figure 1 carries the D10 badge twice. |
| G1 (G) | D | No errors, no overflow, keyboard and reset work. Defects: trainer sheet at 390 px shows a stray ":" line above the status boxes in each D1 card (`td.write` has no `data-h`, the mobile rule `table.items td::before { content: attr(data-h) ": " }` prints the colon); the check is unusable without JavaScript (notice only). |
| G2 (G) | D | Keyboard operable; focus moves to the new h1 after each check screen. Contrast: the three "Entwurf – Trainer:in prüft (D5)" badges inside the tinted cause cards of the job aid measure 4.21, 4.34 and 4.42 : 1 (below 4.5 for small text). All other text passed the approximate check. |
| G3 | n/a | No data figures. |
| G4 | P | Shared page system, measure and ladder consistent. |
| G5 | P | One register, calm. |
| H1-H4 | n/c | No readers yet. |
| I1 (G) | P | V1-V7 copied from R3-S1 and used in phase map, thought-track labels, pair labels, job aid, check feedback and C5 rubric. |
| I2 | D | Most steps executable with an example sentence and a caution. Generic: job aid block 4 "Dann: erst prüfen ... ist das Hindernis echt, beseitigen" (what to check, with whom, and whether to stop the meeting is not said); "unterstützen" for can't is a heading, not a step. Both are D5 drafts. |
| I3 | P | Job aid is one route with imperatives; lesson carries the map. |
| I4 | P | Cue-to-move table, cause cues, the ambiguous cue with its resolving condition; validity line "Beruht auf dem Interview ..., nicht auf Studien". |
| I5 (G) | D | Gaps are flagged and sent to the trainer, with four exceptions: figure 4 and its "Folge:" line carry no badge (fix 4); the job aid's "in den nächsten Tagen", block 5 "jeweils mit Datum" and "Dein Gegenüber hat die Vereinbarung selbst gesagt" carry none (fix 16); the lesson's phase-4 caution encodes the agent's misdiagnosis ranking (fix 7); the C3 note B contradicts the interview (fix 3). |
| I6 | P | Whole conversation, coping slip and recovery, thought track with noticed / rejected options. Note: the critical moment itself (lines 2-3) has no thought-track step (plan had five decision points; fix 17). |
| I7 | P | Pair on one screen, same opening, compare prompt, V-labels after reveal; the weak answer is a real temptation (D12 explains why). |
| I8 | P | Three errors with early cue and better move; recovery modelled in the coping slip. |
| I9 | P | Drill and check commit before feedback; feedback neutral ("Der Schlüssel nennt eine andere Antwort"), no praise, no comparison. |
| I10 | P | Scene 1 pairs why, how and you can; no invented consequences or statistics. |
| I11 | n/a | No motor or tool skill. |
| I12 | P | Job aid blocks 1, 5 and 6 are short pause-point lists. |
| I13 (G) | P | Occasion, two if-then sentences, "laut sagen", who notices (D14), reminder in the calendar entry, realistic time line, behaviour-based follow-up (R1-S4). |
| I14 | P | Does not claim that reading produces the skill; the check says one task is a sample, not a credential. |
| 6.1 | P | Kit with lesson, job aid, check, trainer sheet, role play and contrast note. |
| 6.2 | D | Badges are visible, linked, and the sheet names its addressee. But the sheet gives no place to answer D2-D17 (D6-D9 and D13 are open questions), "Zurück an: die Person, die Ihnen das Kit geschickt hat" names no person, channel or date, and the status boxes are non-exclusive checkboxes. The trigger produces an artefact, but its return path is not defined (fix 10). |
| 6.3 | D | Keys drafted, marked on every rationale, rationale shown after each item, floor enforced in code and explained. Doubts: the keys are reachable by learners through the badge links (fix 1); the C4 key goes beyond the interview (fix 5). Note: the floor's evidence shows praise and self-threat make feedback *weaker* (.09, .08, still positive), not harmful; the page says "schwächer", which is honest, but the platform rule in 6.3 is worded for "harmful" answers; the wiki should say which it means. |
| 6.4 | P | No persuasion found. Every importance statement explains (sourced or marked) or enables (coping model, drill, if-then plan). No identity appeal, social pressure, fear, testimonial or outcome drama; the predecessor is not made a villain. |

**Counts (64 rows: 60 rubric items + 4 owner decisions): 40 pass, 13 doubt, 1 fail (D6), 5 not applicable,
5 not checkable.** No gate fails; gates F1, G1, G2 and I5 are doubts.

## Does the kit say what the expert said?

Faithful: the case type and the critical question (R1-S1, R1-S2); the three-part response (acknowledge, reason without
judging the predecessor, transition period) in scene 1, the model, the pair, the job aid and the C5 rubric; the four
tipping cues and withdrawal as most frequent *with new leaders* (lesson, job aid); naming the withdrawal rather than
pressing, pausing or naming-then-pressing (lesson step 3, C3 key); the three errors (gallery); can't / won't / hindered
and their cues (scenes 6-7, job aid block 4); the ambiguous "das war nie so" resolved after the expectation is set
(model step 2, drill case 4, C2); the goal (scene 9); V1-V7 unchanged in meaning. The contradiction between the
unselected error "keine klare Erwartung" and the rule for the ambiguous cue is shown to the learner and sent to the
trainer (D11). The agent's misdiagnosis ranking is shown unranked in scene 7 (D2).

Places where the kit says more than the expert, or less:
1. C3 note on option B: "die erfahrene Führungskraft spricht ihn **zuerst** an" implies name-then-press, the option the
   owner did **not** choose (R1-S3).
2. C3 rationale: withdrawal is "das häufigste Zeichen, dass ein Gespräch kippt", without "bei neuen Führungskräften".
3. Lesson phase 4 caution "Nicht ungeprüft ein Hindernis annehmen" singles out the agent's first-ranked
   misdiagnosis (R2-S4, assumption), unflagged, while scene 7 and D2 say the ranking is withheld; the job aid's phase 4
   says the neutral "Die Ursache nicht vorher festlegen".
4. Scene 5 "Folge: Auf die schwächere kommt ein Gegenangriff" and the heading "die andere lässt es kippen": the
   interview names "you have only been here three months" as a cue, not as the consequence of judging the
   predecessor. Constructed, but stated as a consequence and unbadged.
5. Scene 6 heading "erkennt jede an eigenen Hinweisen": the cue lists were offered by the agent and all accepted in
   multi-select, which the interview's own method note says does not discriminate. The cues also overlap: "performance
   dropped at a specific point in time" (hindered) fits Jörg (tool introduced two years ago, never trained, which is
   also an organisational obstacle) and drill case 3 (since he took on key accounts), both resolved as can't.
6. C4 key: "Erwähnen, dass zwei Kollegen mit dem System pünktlich sind" credits a comparison with colleagues as the
   best move; the interview gives no such move, and its hindered rule is "hard to tell from an excuse **until
   checked**", which no option offers.
7. Thought track step 3 gives the expert's reasons for rejecting a pause ("Dann hätte ich ein Ja ohne ihn"); the
   interview records the choice, not reasons, and that reason does not fit a pause. Covered only by the global D3
   badge.

## Prioritised fixes

### Must (before anyone takes the check)

1. **The check's keys are one click from the lesson.** Every "Entwurf – Trainer:in prüft (Dn)" badge in
   `lektion.src.html` and `arbeitshilfe.src.html` (31 links) goes to `trainer-pruefbogen.html#Dn`, whose
   Anhang A shows all four keys, rationales and option notes, and Anhang B the C5 rubric with a full-score example
   answer. Fix: build Anhang A and B into a separate trainer-only file (for example `trainer-schluessel.html`) that no
   learner page links to, and keep `trainer-pruefbogen.html` to the questions D1-D17 (D1 then names the items without
   their keys). Alternatively point learner badges to a short learner-facing list "Was deine Trainer:in noch prüft".
   (`build/build_pruefbogen.py` appendices; README "Parts" row D.)
2. **Overreach on the Moore et al. source.** Lesson scope line: "das Gespräch selbst lernst du erst durch Üben mit
   Rückmeldung, und auch das verändert Gesprächsverhalten nur in kleinen Schritten [Quelle]" and ledger L11 "Auch
   Trainings mit Übung ...". The raw note says the training methods were not visible in what was read. Fix: "In
   Studien verändern auch Kommunikationstrainings das Gesprächsverhalten nur in kleinen Schritten [Quelle]" and keep
   "erst durch Üben mit Rückmeldung" as a separate, marked claim (Annahme, or a source that shows it).
3. **C3 notes contradict the interview.** `pruefung.src.html` DATA C3: note B "die erfahrene Führungskraft spricht ihn
   zuerst an" -> "die erfahrene Führungskraft spricht ihn an, statt auf eine Zusage zu drängen"; rationale "das
   häufigste Zeichen, dass ein Gespräch kippt" -> "bei neuen Führungskräften das häufigste Zeichen ...". Mirror both in
   `pruefung-schluessel.md`; Anhang A regenerates.
4. **Unflagged agent content in the pair (scene 5).** Add the D3 badge to the figure 4 caption ("Jörgs nächster Satz
   ist konstruiert") and to the "Folge:" line of the reveal; replace the heading with the rule, as planned ("Derselbe
   Moment, zwei Antworten: Die erfahrene erkennt an und begründet") or with a neutral heading, so no constructed
   outcome stands in the skim layer as fact (B9, C9, I5).

### Should

5. **C4 key and option set.** The key credits pointing to colleagues and skips "erst prüfen"; "beim Termin bleiben"
   reads as "keep the meeting" in a kit where "Termin" always means the meeting. Reword the key, for example "Fragen,
   was bei ihr anders läuft als bei den zwei Kollegen, und an der Abschlussfrist festhalten"; add to D1.4 the question
   "Ist der Hinweis auf die Kollegen erlaubt oder schon ein Vergleich, der Abwehr auslöst?". Test-wiseness: in C2, C3
   and C4 the key is the only option that asks for the other person's view; add one distractor per item that also
   asks a question but at the wrong point or with a built-in cause (for example C4: "Fragen, ob ihr die ungeliebten
   Abschlüsse zu langweilig sind").
6. **Lesson length (D6 fail).** 3,234 words against about 2,000. Cuts that lose nothing: in scene 4 replace the
   re-quoted dialogue lines by line references with a one-line excerpt (about 120 words); in the phase map show the
   V-ID with a two-word label instead of the full behaviour text (the job aid has the full list; about 100 words); drop
   the second D10 badge in figure 1; move "Andere Kipp-Zeichen ..." out of the withdrawal card (the job aid carries the
   moves). If the length stays, change "etwa 15 Minuten" to "etwa 20-25 Minuten" in the scope line.
7. **Align the phase cautions with the interview and the job aid.** Lesson phase 4: "Nicht ungeprüft ein Hindernis
   annehmen" -> "Die Ursache nicht vorher festlegen" (as in job aid block 2). Lesson phase 3: "Nicht dich
   rechtfertigen" -> "Nicht dich rechtfertigen; nicht über die frühere Führungskraft urteilen" (as in the job aid; this
   is V3's caution and the pair's lesson).
8. **No English on learner screens.** Check done screen: show a German summary (chosen answers, key status, the open
   answer) and put the JSON behind "Technische Daten für deine Trainer:in" or only in the download; translate or drop
   the English `feedback.note` and `version` strings shown in the `<pre>`. Lesson ledger L1: drop the link to the
   English `interview.md` or point it to a German summary.

### Could

9. **Badge contrast in the job aid** (G2): the three D5 badges in the tinted cause cards measure 4.21-4.42 : 1. Give the
   badge `background: var(--ground-raised)` inside `.cause` cards, or use `--ink-head` for its text.
10. **Trainer sheet return path** (6.2): add answer lines (print) or text fields (screen) under D2-D17, make status
    exclusive (radio on screen, "bitte eins ankreuzen" on paper), and fill "Zurück an" with a name, a channel and a
    date ("bis ..."). Grammar: "Von: dem Autor des Kits (ein KI-Assistent)" -> "(einem KI-Assistenten)".
11. **Stray colon on the trainer sheet at 390 px**: add `data-h="Ihre Antwort"` to `td.write` in
    `build/build_pruefbogen.py` (line 178) or exclude `td.write` from the mobile `table.items td::before` rule (line 265).
12. **Thought track step 3 reasons**: split the rejected options and their reasons ("sofort eine Zusage verlangen: dann
    hätte ich ein Ja ohne ihn. Eine Pause: dann bleibt offen, was ihn beschäftigt.") and mark the reasons as Entwurf
    (D3); the interview records the choice only.
13. **German that reads like a script or a note**: dialogue line 7 "auch Ihre – aus dem Grund, den ich genannt habe"
    -> "auch für Ihre. Der Grund ist der, den ich eben genannt habe."; job aid "Notiere ich, reden wir gesondert." ->
    "Das notiere ich mir, darüber reden wir gesondert."; job aid "dann beobachten: angenommen: wusste es nicht; weiter
    bestritten: Hinweis auf nicht wollen" -> "dann beobachten. Nimmt er oder sie es an: wusste es nicht. Bestreitet er
    oder sie es weiter: Hinweis auf nicht wollen."
14. **Hand-over suggestion 1 is incomplete**: "... sage ich, dass es bisher nicht angesprochen wurde, und nenne meinen
    Grund" lacks the transition period of the expert's three-part response; add "und biete eine Übergangszeit an".
15. **Scene 6 heading and cue overlap**: "... und erkennt jede an eigenen Hinweisen" -> "Drei Ursachen – nicht
    können, nicht wollen, gehindert – und Hinweise auf jede"; in the caption say that "fiel zu einem bestimmten
    Zeitpunkt" (gehindert) and "Anforderungen geändert, früher ging es" (nicht können) can describe the same case, as
    with Jörg, and that the deciding cue is then embarrassment and questions about the how versus a checkable obstacle;
    add this to D13.
16. **Unbadged specifications in the job aid**: "Eigener Termin in den nächsten Tagen" (the interview says
    "promptly"), block 5 "jeweils mit Datum" and "Dein Gegenüber hat die Vereinbarung selbst gesagt" need the D10 / D9
    badge that block 2 carries for the same rule.
17. **The critical moment has no thought track**: scene 4 starts at line 5; lines 2-3 (the question the kit is about)
    have no "Ich bemerke / Ich könnte ..., aber / Also" step. Either add it as step 1 (and cut elsewhere, fix 6) or say
    in the scene intro that scene 5 shows that moment.
18. **Job aid table 3 title**: "Wenn das Gespräch kippt" also holds the critical question and "das war nie so", which
    the interview does not list as tipping cues; retitle "Schwierige Momente" or split the two rows out.
19. **Check without JavaScript**: render the four items and the open task statically inside `<noscript>` as a form to
    print and hand in, or say in the lesson's "Weiter im Kit" that the check needs JavaScript.
20. **Badge tab stops** (F4): ten badge links precede the first control of the lesson; consider one badge per figure
    caption instead of per element where a caption badge already covers the element.

## What works and should be kept

- The badge-plus-sheet mechanism makes every agent draft visible to the learner and addressed to a person; the
  "Fehlt noch" boxes show missing content instead of filling it (D6-D8).
- The coping slip in line 5 and its thought track model recovery without drama; the withdrawal step is, as the owner
  asked, the most detailed.
- The drill reveals the deciding cue in the case text after the commit, in the cause's colour, and keeps "noch nicht
  zu entscheiden" as a real answer.
- The check's honesty: draft marker on every rationale, "Die anderen drei Antworten schaden nicht nachweislich", the
  floor explained with its scope, no pass mark on C5, option lengths equalised.
- The job aid is a genuine one-page route and prints cleanly.
