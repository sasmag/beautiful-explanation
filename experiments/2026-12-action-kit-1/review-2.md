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

## Fixes applied

2026-12-04, kit version 3. v2 sources are kept in [versions/v2/](versions/v2/). Order: the fail, then the doubts, then
the prioritised fixes 1-20. Status per item: **done**, **partly** (with the reason) or **skipped** (with the reason).
Build: `python3 -I build/build_pages.py` (`64 local links in 6 pages, 0 dead`).

### Fail

- **D6 – partly.** The cuts of fix 6 were made: scene 4 quotes one-line excerpts with line numbers instead of re-quoting
  lines 5-13; the phase map shows each V-ID with a short label (full text in the `abbr` title and in the job aid); the
  second D10 badge in figure 1 is gone; "Andere Kipp-Zeichen …" left the withdrawal card and is one sentence below the
  figure, pointing to job aid block 3. Same measure as this review (no-JS text, details open, cut at the ledger):
  3,234 -> 3,222 words. The cuts (about 90 words) were used up by additions this review asked for: badges and a
  constructed-outcome note in scene 5 (fix 4), split reasons in step 3 (fix 12), the cue-overlap caption in scene 6
  (fix 15). Reaching the plan's ~2,000 words plus drill still means removing drill cases or gallery cards, which both
  reviews list as worth keeping; that stays an owner decision. Per the fix's fallback the scope line now says "etwa
  20–25 Minuten mit den Übungen" (18 minutes of reading at 180 words per minute plus commits; not measured with
  readers). This is above the task's 12-15 minutes.

### Doubts

- **B5 – partly.** Scene 2 lost the "Andere Kipp-Zeichen" paragraph and the long V texts (337 -> 305 words). It still
  introduces five phases, the withdrawal card and the D6 gap box together; splitting the scene would add length (D6).
- **B9 – partly.** Scene 5 heading now states the rule (fix 4). The scene-4 skim loss with JS (only step 1's title
  visible) is **skipped**: the review notes both points survive in scenes 2 and 7, and a summary list of the four step
  titles would add words against D6.
- **C9 – done** (fixes 4 and 15).
- **D2 – done** (fix 8).
- **E5 – partly.** (a) done (fix 1). (b) accepted by the review as inherent. (c) **skipped**: the scene-5 prompt is still
  pre-answered by scene 1 and now also by the rule heading. The skim rule (pipeline lessons: titles true without
  qualifier, the point in the heading) and the commit-before-reveal prompt pull in opposite directions; the heading
  rule won because fix 4 asks for it and the prompt also asks about Jörg's next sentence, which the heading does not give.
- **F1 – done** (fixes 2 and 3).
- **F4 – partly.** Badge and flag tab stops before the first stepper button: 10 -> 9 (Annahme, Quelle, Entwurf,
  Interview, Interview, D6, D10, konstruiert, D3; plus one ordinary link to the job aid). The rest are the 6.2
  provenance links (see review 1, F4).
- **G1 – done.** The stray colon is gone (the D1 cards no longer have a `td.write`; 0 `::before` colons measured in the
  item blocks at 390 px). The check still needs JavaScript; the lesson now says so where it links to the check (fix 19).
- **G2 – done** (fix 9). The contrast script reports no text below 4.5:1 on any of the five pages.
- **I2 – partly.** The generic job-aid steps were not filled in by the agent (that would be new, unsourced content);
  D5 now asks the trainer what exactly to check for "gehindert", with whom, whether to stop the meeting, and what
  "unterstützen" means concretely (decision 6.2: the gap goes to the trainer).
- **I5 – done** (fixes 3, 4, 7, 16).
- **6.2 – done** (fix 10), with the limit stated there.
- **6.3 – done** (fixes 1 and 5). The "weaker, not harmful" note is recorded in `pruefung-schluessel.md` (platform floor)
  as open for the owner; the wiki was not edited here.

### Prioritised fixes

1. **Done.** The check keys, rationales and option notes (Teil A, still generated from `DATA`), the C5 rubric (Teil B)
   and the drill resolutions (Teil C) moved to a new trainer-only file, `trainer-schluessel.md` ->
   `trainer-schluessel.html`. `trainer-pruefbogen.html` keeps D1-D17; D1 names the four situations without keys or
   options, D15 and D17 point to the key file. No page links to the key file, and no learner-reachable page or JSON
   names its file name (the sheet says "eine eigene Datei, den Trainer-Schlüssel"; the check's JSON says
   "Trainer-Schlüssel, Teil B"). Per-item trainer questions (C1, C3, C4) are in Teil A, not on the sheet.
   `build/build_pruefbogen.py` builds both files; README parts table updated.
2. **Done.** Scope line: "das Gespräch selbst lernst du erst durch Üben mit Rückmeldung [Annahme]. In Studien
   verändern auch Kommunikationstrainings das Gesprächsverhalten nur in kleinen Schritten [Quelle]." L11 reworded the
   same way and says the trials' training methods were not visible in what was read; new ledger row L16 (Annahme).
3. **Done.** C3 note B: "… spricht ihn an, statt auf eine Zusage zu drängen"; C3 rationale: "Bei neuen
   Führungskräften ist er … das häufigste Zeichen". Mirrored in `pruefung-schluessel.md`; Teil A regenerates.
4. **Done.** Heading "Derselbe Moment, zwei Antworten: Die erfahrene erkennt an, begründet und bietet eine
   Übergangszeit an"; figure-4 caption "Konstruiertes Beispiel, auch Jörgs Reaktion" with a D3 badge; the "Folge:" line
   is now "Im Beispiel: …" with a D3 badge. D3 on the sheet names Jörg's next sentence.
5. **Done, with one deviation.** C4 key: "Fragen, was bei ihr anders läuft als bei den zwei Kollegen, und an der Frist
   für die Abschlüsse festhalten." (no "beim Termin"); rationale now uses the interview's "hard to tell from an excuse
   until checked". The colleague question is in Teil A at C4 (not D1.4 on the sheet, see fix 1). Test-wiseness: one
   asking distractor per item: C2 C "Fragen, ob ihr … nur die Übung beim Dokumentieren fehlt, und ihr gleich eine
   Schulung dazu anbieten" (built-in can't), C3 B "Ihn fragen, ob er mit der Frist bis zum Fünften einverstanden ist,
   und sein Ja gleich als feste Zusage festhalten" (closed question that presses; replaces the old pressing option),
   C4 D "Fragen, ob ihr die Monatsabschlüsse zu eintönig sind, und ihr anbieten, dafür mehr Auswertungen zu
   übernehmen" (the review's built-in-cause example). Deviation: C2 C and C4 D replace the two "Schulung buchen"
   options, so the "can't assumed" distractor now lives only in C2 C. Lengths (key first): C2 D 116 vs 118/122/114;
   C3 A 113 vs 114/112/116; C4 C 107 vs 106/108/110; the key is not the longest anywhere. Five-word overlap with lesson
   and job aid: none. Storage key bumped to `kit1-pruefung-v3`.
6. **Partly** (see D6).
7. **Done.** Lesson phase 3: "dich rechtfertigen; nicht über die frühere Führungskraft urteilen"; phase 4: "die Ursache
   vorher festlegen" (as in the job aid).
8. **Done.** The check's done screen shows a German summary (each situation with the chosen answer and "Antwort aus
   dem Schlüssel" / "andere Antwort als der Schlüssel" / "fällt unter die Plattform-Regel, nicht angerechnet", the open
   answer, the comment). The JSON sits in a closed `details` "Technische Daten für deine Trainer:in (Inhalt der
   Datei)"; its free-text strings (version, feedback note, key status, score note, rubric pointer) are German. The JSON
   field names stay English (machine-readable; behind the details). Lesson L1 no longer links to `interview.md`.
9. **Done.** `.cause .entwurf` gets the raised ground and head ink; no text below 4.5:1 in the contrast run.
10. **Partly.** Every item D1.1-D17 has an exclusive status (radio buttons; "genau eins ankreuzen" in the intro and
    on screen) and an answer field; on screen the answers persist in the browser and can be copied or downloaded as a
    text file; without JavaScript the page says "drucken, ausfüllen und zurückgeben"; printed it is 3 A4 pages with
    answer boxes. Grammar fixed ("einem KI-Assistenten"). **Not done:** a real name, channel and date in "Zurück an":
    none is known to the agent and inventing one is ruled out. The sheet prints labelled blank lines (Name, E-Mail
    oder Kanal, Datum), and `RETURN` in `build/build_pruefbogen.py` (named in the README) fills them for whoever sends
    the kit.
11. **Done** (see G1).
12. **Done.** Step 3 now gives each rejected option its own reason ("… Dann hätte ich ein Ja ohne ihn. Oder eine Pause
    anbieten: Dann bleibt offen, was ihn beschäftigt.") with a badge "Begründungen: Entwurf (D3)"; D3 asks why the
    trainer rejects pressing and pausing.
13. **Done, with one wording change.** Line 7: "… raus, auch Ihre. Der Grund ist der, den ich eben genannt habe."
    ("auch für Ihre" would not fit "Angebote gehen … raus"). Job aid: "Das notiere ich mir, darüber reden wir
    gesondert."; the "Das war nie so" row reads "… dann beobachten. Wird sie angenommen: wusste es nicht. Wird sie
    weiter bestritten: Hinweis auf nicht wollen." (shorter than the review's "Nimmt er oder sie es an …", needed to keep
    one A4 page).
14. **Done.** Suggestion 1 ends "… nenne meinen Grund und biete eine Übergangszeit an."
15. **Done.** Heading "… und nennt Hinweise auf jede". The figure-5 caption says the cues can fit the same case (Jörg:
    the tool came at one point in time, and it used to work) and that embarrassment and questions about the how versus
    a checkable obstacle then decide; that rule is the agent's, under the D13 badge, and D13 asks it.
16. **Done.** Job aid block 1 "in den nächsten Tagen" carries D12 (D12 now lists AH 1 and asks how soon; V1 says only
    "zeitnah"); block 5 carries D10 ("selbst gesagt") and D9 ("jeweils mit Datum"). To keep one page, "nur dafür" was
    dropped from block 1 ("Eigener Termin" says it).
17. **Done (second option).** The scene-4 intro says the critical question (lines 2-3) is shown in scene 5. No fifth
    thought-track step was added (length, D6).
18. **Done.** Job aid block 3 is titled "Schwierige Momente".
19. **Done (second option).** The lesson's "Weiter im Kit" says the check needs JavaScript. A static `noscript` form
    was not built: learners would answer without seeing the rationale after each item (decision 6.3) and the items would
    exist twice.
20. **Partly** (see F4).

### Re-check (v3, 2026-12-04, Playwright/Chromium, deviceScaleFactor 1)

Scripts and screenshots: `/tmp/claude-0/-home-user/345a53a8-bfdd-5f60-8fb5-a7f1311f90b7/scratchpad/kit1/fix2/`.

- **Browser.** Lesson, job aid, check, trainer sheet, trainer key at 1280x900 and 390x844, read as viewport slices
  and contact sheets: 0 console or page errors, 0 elements past the right edge, scroll width equals viewport width.
- **Keyboard.** Lesson: "Weiter" keeps focus through steps 2-3 and hands it to the step-4 heading; in step 3 line 9 is
  hidden until the reveal opens with Enter, then shows with the D3 reasons badge; drill buttons work with Space and
  Enter and focus moves to the answer ("nah dran …" for f1); "Vorschlag übernehmen" fills suggestion 1 with the
  transition period and focuses the field. Check: focus moves to the new h1 after each screen; radios work with Space.
  Trainer sheet: one status per item (choosing a second unchecks the first), answers survive a reload, download
  (`trainer-pruefbogen-kit1_2026-12-04.txt`) and copy work on desktop and phone.
- **No-JS.** Lesson: all four steps visible, 8 `details`, no JS-only buttons. Job aid, trainer sheet and trainer key
  readable; the sheet shows the print hint instead of the copy buttons. Check: notice only (as before; the lesson now
  says so).
- **Contrast.** No visible text node below 4.5:1 on any page (approximate WCAG ratio against the effective ground).
- **Print (page.pdf A4).** Job aid: 1 page (first attempt after the fixes ran to 2 pages by one footer line; fixed by
  printing at 9 pt instead of 9.1 pt and the two text cuts in fixes 13 and 16), rasterised and read, legible.
  Trainer sheet: 3 pages (D1 cards, then D2-D17 in two columns with answer boxes). Trainer key: 5 pages. Lesson: 13.
- **Check walk-through (desktop and phone).** Intro validation; C1 C (floor) shows the sandwich platform rule and is
  not credited; reload mid-item keeps item 2 and its shuffled order; C2 D (key) credited; C3 B (new option) shows the
  new note "… statt auf eine Zusage zu drängen"; C4 B (floor) shows the person rule, the new key text and rationale;
  open task accepted; done screen shows the German summary, the JSON is hidden until opened, score 1/4, key status
  "alle Entwurf"; reload after the end shows the end screen.
- **Word count.** Lesson 3,222 visible words before the ledger (per scene: 105, 136, 305, 455, 568, 270, 183, 611,
  313, 276).

### Still open after review 2

- D6: the lesson is ~3,200 words against ~2,000 plus drill, "etwa 20–25 Minuten" against the 12-15 the task set
  (owner decision: cut drill cases or gallery cards, or accept the length).
- 6.2: "Zurück an" needs a real name, channel and date from whoever sends the kit (`RETURN` in the builder).
- 6.3: whether the platform floor covers "weaker" (what the evidence shows) or only "harmful" (the decision's wording).
- E5 (c) and the scene-4 skim loss: left as they are, reasons above.
- All trainer items D1-D17, the four keys (now with three new distractors and a new C4 key) and the C5 rubric are
  unconfirmed. H1-H4 not checkable before a pilot.
