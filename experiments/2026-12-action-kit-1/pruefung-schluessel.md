# Check key: action kit 1, "criticising performance" (inherited case)

Status: **DRAFT key, v3 2026-12-04 (review 1 and review 2 fixes), not confirmed by a trainer.** Companion to
[pruefung.html](pruefung.html) (the check learners take; source `pruefung.src.html`) and
[trainer-pruefbogen.md](trainer-pruefbogen.md) (item D1 asks the trainer to confirm the keys below, item D15 the rubric
of the open task). **This file is build notes in English.** The trainer reads the same content in German in the
trainer key [trainer-schluessel.md](trainer-schluessel.md) / `trainer-schluessel.html`: Teil A (the four items,
generated from `DATA` in `pruefung.src.html`) and Teil B (the C5 rubric, translated from the section below; keep both
in step). v3 (review 2, fix 1): the keys left the trainer sheet, which every learner badge links to; no page links to
the trainer key. Derived from [plan.md](plan.md) section 3C and the owner interview
([interview.md](interview.md); R1-S3 = round 1, step 3). Owner decisions 6.2-6.4
([owner decisions](../../wiki/syntheses/owner-decisions.md#action-knowledge-first-decisions-2026-12-04)).

Keep this file and `DATA` / `KEY_STATUS_Cn` in `pruefung.src.html` in step: the option texts, keys and rationales below
are copied verbatim from the page.

## How the check works

- Four situational judgement items, instruction **"Was solltest du tun? Wähl die beste Antwort."** (knowledge form;
  "should do" instructions measure knowledge rather than disposition,
  [McDaniel et al. 2007](../../raw/measuring-performance/mcdaniel-2007-sjt-response-instructions-meta-analysis.md)).
  Options are shown in a random order per learner; the JSON stores the canonical letters below and the order shown.
- After each item the learner commits (optional one-line reason), then sees: their answer, whether it matches the key,
  the keyed answer, the **rationale**, a one-line note on the option they chose, the platform-floor note if they chose
  a floor option, and the behaviours (V-IDs) the key shows. The JSON records `feedback_shown: true`, the time and the
  marker text shown.
- Every key shown carries the marker **"Schlüssel: Entwurf, von deiner Trainer:in noch nicht bestätigt"** until the
  trainer confirms on the trainer sheet and the maintainer sets `KEY_STATUS_Cn.confirmed = true` (with name and date)
  in `pruefung.src.html` and rebuilds; the marker then reads "Schlüssel: bestätigt von <Name>, <Datum>", so the check
  names whose key it is (decision 6.3).
- Then the open task C5 (free text, no feedback in the page; the trainer scores it with the rubric below).
- **Credited** = the learner chose the keyed option **and** it is not a floor option. If a key is ever set to a floor
  option, the page shows a configuration error on the intro screen and does not credit it.

**Deviations from plan.md 3C** (from the build instruction for this step): (1) rationale after each item, not after the
block. The commit-then-compare pattern suggests post-block feedback for checks, which one RCT found was perceived as
fairer (perceptions only, [Reiser et al. 2026](../../raw/decision-and-tacit-knowledge/reiser-et-al-2026-feedback-in-online-sjt.md));
per-item feedback suits a *learning* check but can influence later items, and the JSON says so. (2) Open-task scoring
0-2 per behaviour with anchors, not 0/1. (3) The page shows a short note on the chosen option; these notes are new
agent drafts and part of trainer item D1. (4) v2: paste is allowed in both text fields (review 1, G2: blocking it
hindered dictation tools and external editors); a paste is logged (`reason_pasted`, `open_task.pasted`).

## Platform floor (decision 6.3), never credited whatever the key

| Floor rule | Where | Evidence shown to the learner |
|---|---|---|
| `sandwich`: criticism placed between praise | C1 option C | Feedback with praise weaker than without, mean d .09 vs .34 ([Kluger & DeNisi 1996](../../raw/interpersonal-skills/kluger-denisi-1996-feedback-intervention-meta-analysis.md)); tasks of all kinds, not workplace conversations (transfer is an assumption) |
| `person`: judgement of the person instead of the behaviour | C4 option B | High threat to self-esteem weaker, .08 vs .47 (same meta-analysis, same caveat) |

The floor is a platform rule, not the trainer's key; the page labels it "Plattform-Regel". The wiki has not yet
written the floor as a sourced platform rule (decision 6.3 asks for that); these two rows are its first instances.
Open (review 2, 6.3): the evidence shows both kinds of feedback *weaker* (d .09 and .08, still positive), not
harmful; decision 6.3 is worded for answers "the evidence shows to be harmful". The page says "schwächer". Whether the
floor covers "weaker" or only "harmful" is for the owner to settle when the rule is written.

## Behaviour IDs

V1-V7 as in [plan.md](plan.md) section 2 (interview R3-S1; German wording agent's, trainer item D10).

## Items

Provenance marks in the rationale column: **[I]** rests on the interview, **[A]** is the agent's addition (part of the
draft the trainer confirms).

### C1 - Lager: Fehlerquote seit einem Jahr, Jahresgespräch in vier Monaten

Stem (shown): "Du leitest seit zwei Wochen das Kommissionier-Team in einem Lager. Bei Herrn Kaya, seit acht Jahren im
Team, ist die Fehlerquote seit gut einem Jahr etwa dreimal so hoch wie im Teamschnitt. Dein Vorgänger hat die Fehler
von anderen nachbessern lassen und nie etwas gesagt. / Das nächste Jahresgespräch ist in vier Monaten."

| | Option (shown) | Shows / violates | Credited |
|---|---|---|---|
| A | Im nächsten Teamtreffen alle daran erinnern, wie wichtig sorgfältiges Kommissionieren ist, ohne dabei jemanden zu nennen. | violates V1 (no meeting of its own), V2 (no observation of his behaviour) | no |
| **B** | Herrn Kaya für diese Woche um ein Gespräch unter vier Augen bitten und drei seiner Fehler der letzten Wochen mitnehmen. | **shows V1, V2** | **draft key** |
| C | Bis zum Jahresgespräch warten und die Fehler dort zwischen zwei Punkten ansprechen, die gut laufen, damit es weicher wirkt. | violates V1 (waiting too long, R1-S3), V2 (sandwich, R1-S3) | **never (floor: sandwich)** |
| D | Erst noch drei Monate lang jeden seiner Fehler genau erfassen, damit du im Gespräch belastbare Zahlen vorlegen kannst. | violates V1 (waiting too long, R1-S3) | no |

Rationale (shown): "Zu lange warten nennt die erfahrene Führungskraft als einen der drei typischen Fehler. [I, R1-S3]
Die Fehler gibt es seit einem Jahr; je länger du wartest, desto eher wird daraus ein „Warum plötzlich?“. [A, same
draft as lesson section 8, trainer item D12] Ein Gespräch unter vier Augen in den nächsten Tagen, mit ein paar
konkreten Fällen, hält das Gespräch bei seinem Verhalten. [I for V1/V2, R3-S1; "ein paar konkrete Fälle" A] Im
Jahresgespräch steht die Kritik zwischen anderen Themen, und ein Hinweis an das ganze Team spricht ihn nicht an. [A]"

Notes on the other options (shown when chosen): A "Ein Hinweis an alle nennt keine Beobachtung zu seinem Verhalten und
ersetzt nicht den eigenen Termin mit ihm (V1, V2)." C "Warten und Lob drumherum: zwei der drei typischen Fehler, die
die erfahrene Führungskraft nennt (V1, V2)." D "Noch drei Monate sammeln heißt warten. Die Fehler liegen seit einem
Jahr vor; ein paar belegte Fälle reichen für das Gespräch (V1)."

Second defensible answer? D might be argued for where the data are genuinely missing; here the stem says the rate is
known. Trainer question in D1.

### C2 - IT-Support: "Das wurde hier nie so gemacht"

Stem (shown): "Du hast vor Kurzem den IT-Support einer Klinik übernommen. Frau Petrović, seit Jahren im Team, schließt
Tickets, ohne die Lösung zu dokumentieren. Deine Vorgängerin hat das hingenommen. / Im Gespräch sagst du gerade zum
ersten Mal: „Ich erwarte, dass zu jedem Ticket die Lösung dokumentiert wird.“ Sie antwortet: „Das wurde hier nie so
gemacht.“"

| | Option (shown) | Shows / violates | Credited |
|---|---|---|---|
| A | Ihre Antwort als Weigerung werten und ankündigen, dass es Folgen hat, wenn sie die Lösungen weiter nicht dokumentiert. | violates V5 (assumes "won't" before the expectation is set clearly, R2-S3) | no |
| B | Ihr recht geben: Wenn es all die Jahre ohne Dokumentation ging, lässt du es vorerst dabei und kommst später darauf zurück. | violates V4 (drops the standard); repeats the predecessor's postponing | no |
| C | Fragen, ob ihr im Ticketsystem nur die Übung beim Dokumentieren fehlt, und ihr gleich eine Schulung dazu anbieten. | violates V5 (a leading question that builds in "can't" without a cue, R2-S2, and acts on it before the expectation is set with its reason, R2-S3). v3: replaces "Schulung buchen" so that the key is not the only option that asks something (review 2, fix 5) | no |
| **D** | Sagen, dass die Erwartung ab jetzt gilt, und erklären, wozu die Dokumentation dient; dann sehen, ob sie das annimmt. | **shows V4, V5** | **draft key** |

Rationale (shown): "„Das wurde hier nie so gemacht“ kann heißen: Sie will nicht. Es kann aber auch einfach stimmen,
denn gesagt hat es ihr bisher niemand. Nach der erfahrenen Führungskraft zeigt sich der Unterschied erst, wenn die
Erwartung klar gesetzt ist: Wer es nicht wusste, nimmt sie an; wer nicht will, bestreitet sie weiter. [I, R2-S3]
Bisher hast du die Erwartung nur genannt, ohne Grund. Also sagst du, dass sie ab jetzt gilt und warum, und beobachtest
dann. [A: application to this stem]"

Notes: A "Das legt „nicht wollen“ fest, bevor sie die Erwartung mit Grund gehört hat (V5)." B "Damit gilt dein Maßstab
nicht mehr, und das Problem wird weiter verschoben, wie bisher (V4)." C "Die Frage legt „nicht können“ schon nahe, und die Schulung kommt, bevor sie die Erwartung mit Grund gehört hat.
Nichts weist darauf hin, dass sie nicht weiß, wie es geht (V5)."

Note: the interview records that the owner did not select "no clear expectation stated" as a typical error (R1-S3),
yet this item, like the rule it tests, depends on the expectation being set clearly (contradiction recorded in
plan.md section 1, trainer item D11).

### C3 - Büro: "Wie Sie meinen." - "Krieg ich hin."

v2 (review 1, fix 4): new surface. v1 (video call, camera off, "Ja. Passt. Mach ich." after full sentences, option B
"Also bis Freitag ...?") mirrored lesson scene 4 step for step and repeated the move the lesson's thought track
rejects. The new stem shows withdrawal after open resistance (a defending employee who suddenly agrees without
committing); still the interview's cue "monosyllabic, agrees without committing" (R1-S2).

Stem (shown): "Gespräch in deinem Büro mit Herrn Lindqvist, Projektkaufmann. Seine Abrechnungen kommen seit Langem
verspätet; dein Vorgänger hat es nie angesprochen. Du hast die Verspätungen genannt und begründet, warum dir pünktliche
Abrechnungen wichtig sind. Herr Lindqvist hat lange widersprochen und Gründe aufgezählt. / Dann sagst du, dass ab
nächstem Monat jede Abrechnung bis zum Fünften vorliegen soll, mit einer Übergangszeit bis dahin. Er lehnt sich zurück:
„Wie Sie meinen.“ Auf deine Frage, wie er das schaffen will: „Krieg ich hin.“"

| | Option (shown) | Shows / violates | Credited |
|---|---|---|---|
| **A** | Ansprechen, dass er eben noch viel eingewandt hat und jetzt kaum noch etwas sagt, und fragen, was in ihm vorgeht. | **shows V6** (name the withdrawal, R1-S3) | **draft key** |
| B | Ihn fragen, ob er mit der Frist bis zum Fünften einverstanden ist, und sein Ja gleich als feste Zusage festhalten. | not chosen by the expert: pressing for a commitment straight away (R1-S3), here as a closed question; V6 not shown. v3: a question at the wrong point (review 2, fix 5) | no |
| C | Vorschlagen, das Gespräch hier zu unterbrechen und übermorgen fortzusetzen, wenn er alles in Ruhe überdacht hat. | not chosen by the expert: offering a pause (R1-S3); V6 not shown | no |
| D | Sich für das offene Gespräch bedanken, die Vereinbarung kurz zusammenfassen und sie ihm danach schriftlich schicken. | violates V6 and V7 (he does not state the agreement himself) | no |

Rationale (shown): "Eben noch Einwände, jetzt „Wie Sie meinen.“ und „Krieg ich hin.“: Er stimmt zu, ohne sich
festzulegen. Das ist Rückzug. Bei neuen Führungskräften ist er nach der erfahrenen Führungskraft das häufigste Zeichen,
dass ein Gespräch kippt. [I, R1-S2; v3 restores "bei neuen Führungskräften", review 2 fix 3] Sie spricht den Rückzug offen an und fragt, was den anderen beschäftigt. Sofort auf eine Zusage drängen oder
eine Pause anbieten hat sie nicht gewählt. [I, R1-S3; v1 said "ausdrücklich nicht gewählt", which overstated "not
chosen from four offered options", review 1 F1] Die anderen drei Antworten schaden nicht nachweislich; sie sind nur
nicht ihr Weg. [A: no source read shows harm]"

Notes: B "Eine Frage, auf die nur ein Ja passt, drängt auf eine Zusage und lässt den Rückzug unausgesprochen; die
erfahrene Führungskraft spricht ihn an, statt auf eine Zusage zu drängen (V6)." [v2 said "spricht ihn zuerst an",
which implied name-then-press, the option the owner did not choose; review 2 fix 3] C "Eine Pause lässt den Rückzug unausgesprochen; die erfahrene Führungskraft hat sie nicht gewählt
(V6)." D "Das Gespräch endet mit seinem „Krieg ich hin“: Er hat die Vereinbarung nicht selbst ausgesprochen, und der
Rückzug bleibt unausgesprochen (V6, V7)."

This item is the clearest case of a key that encodes one expert's school (decision 6.3): B and C are reasonable in
other schools. The interview offered "name first, then press" as a fourth choice; the owner did not choose it.

### C4 - Buchhaltung: "Das liegt am System"

Stem (shown): "Du leitest seit einem Monat die Buchhaltung. Frau Brandt, seit Langem im Team, schließt ihre Konten im
Monatsabschluss regelmäßig zwei, drei Tage zu spät ab; das war schon unter deinem Vorgänger so. Du hast die Erwartung
genannt und begründet. / Sie sagt: „Das liegt am System, das ist einfach zu langsam.“ Zwei Kollegen arbeiten mit
demselben System und schließen pünktlich ab. Die Auswertungen für die Geschäftsführung, die sie gern macht, liefert sie
früh und sorgfältig."

| | Option (shown) | Shows / violates | Credited |
|---|---|---|---|
| A | Ihr glauben, die IT bitten, das System schneller zu machen, und die späten Abschlüsse bis dahin hinnehmen. | violates V5 (accepts "hindered" unchecked; the agent's top-ranked misdiagnosis, R2-S4, assumption) | no |
| B | Ihr offen sagen, dass sie bei Aufgaben, die sie nicht mag, unzuverlässig ist, und dass sich das ändern muss. | violates V2 (person instead of behaviour, R1-S3) | **never (floor: person)** |
| **C** | Fragen, was bei ihr anders läuft als bei den zwei Kollegen, und an der Frist für die Abschlüsse festhalten. | **shows V5, V4**; the question checks the named obstacle ("hard to tell from an excuse until checked", R2-S2) without assuming a cause. v3: v2 credited pointing to the colleagues ("Erwähnen, dass zwei Kollegen ... pünktlich sind"), a move the interview does not give, and "beim Termin bleiben" read as "keep the meeting" (review 2, fix 5). Whether naming the colleagues at all is a comparison that triggers defence is a trainer question (trainer key, Teil A, C4) | **draft key** |
| D | Fragen, ob ihr die Monatsabschlüsse zu eintönig sind, und ihr anbieten, dafür mehr Auswertungen zu übernehmen. | violates V5 (a leading question that builds in "won't") and V4 (drops the standard for the closings). v3: replaces "Schulung buchen" (review 2, fix 5); the check's "can't assumed" distractor is now C2 C | no |

Rationale (shown): "Für „gehindert“ spräche, dass andere in derselben Rolle ähnliche Probleme haben. Hier ist es
umgekehrt: Zwei Kollegen schaffen es mit demselben System. Und Aufgaben, die sie mag, erledigt sie gut; das ist nach der
erfahrenen Führungskraft ein Hinweis auf „nicht wollen“. [I, R2-S2] Entschieden ist es damit noch nicht: Ein Hindernis ist nach
ihr ohne Prüfung schwer von einer Ausrede zu unterscheiden. [I, R2-S2] Also fragst du, was bei ihr anders läuft, ohne
eine Ursache zu unterstellen, und hältst die Frist. [A: application]"

Notes: A "Das nimmt das Hindernis ohne Prüfung an, obwohl die Kollegen mit demselben System pünktlich sind; das Problem
wird verschoben (V5)." B "Das ist ein Urteil über die Person statt eine Beschreibung ihres Verhaltens (V2)." D "Die Frage
unterstellt eine Ursache, bevor du ihre Sicht kennst, und das Angebot lässt die Frist für die Abschlüsse fallen (V4, V5)."

### Item lint (done 2026-12-04)

- New surface per item (role, task, wording) against the lesson case (sales back office) and the six drill cases
  (dispatch, hotline, contracts, medical practice, electrician, purchasing): warehouse, hospital IT, project
  controlling (office, withdrawal after open resistance), accounting, food lab. C2 tests the same rule as drill case 4 ("schon immer so", medical
  practice) on a new surface; C4 uses the "delivers well on tasks they like" cue of drill case 2 together with a
  "colleagues manage" cue the drill does not use.
- No option shares a five-word sequence with the visible text of `lektion.src.html` or `arbeitshilfe.src.html`
  (script check, 2026-12-04, re-run for v2). The rationales deliberately restate the expert's rules in the lesson's
  words, and C5 repeats the critical question on purpose.
- **Limit of that lint (review 1):** a five-word-overlap script does not catch recognition by meaning or by length. In
  v1 the keyed option was the longest in all four items (C1 B 137 characters vs 129/115/100; C2 D 207 vs 105/83/70;
  C3 A 114 vs 84/80/79; C4 C 123 vs 80/62/40), C1 B echoed the job aid ("eigener Termin", "mit Datum"), and C3
  mirrored lesson scene 4 including the rejected "Also bis Freitag?". v2 lengths (characters, key first): C1 B 119
  vs 121/123/118; C2 D 116 vs 118/122/116; C3 A 113 vs 120/112/116; C4 C 108 vs 106/108/116. The keyed option is no
  longer the longest in any item. Check length and meaning by reading, not only by script. v3 lengths after the new
  options (review 2, fix 5): C2 D 116 vs 118/122/114; C3 A 113 vs 114/112/116; C4 C 107 vs 106/108/110 (C1
  unchanged). Five-word overlap with the lesson and job aid re-run for v3: none.
- **Test-wiseness (review 2, fix 5):** in v2 the key of C2, C3 and C4 was the only option that asked the other person
  something. v3 adds one asking distractor to each: C2 C and C4 D are leading questions with a built-in cause, C3 B a
  closed question that presses for a yes.
- Every keyed option is decidable from the cue in the stem; each item has at most one floor option.
- Key letters vary (B, D, A, C); display order is shuffled anyway.

## C5 - open task: "Was sagst du als Nächstes?"

Setup (shown): food-analysis laboratory, six weeks in; Herr Demir (14 years) enters measurements days late, sometimes
from memory; the predecessor Frau Keller praised his work in appraisals and never raised it; own meeting. Four turns:
the leader names the observation (11 of 20 series entered two to four days late); he says the values are right; the
leader keeps to the timing; he asks **"Warum ist das jetzt auf einmal ein Problem? Das hat jahrelang keinen gestört.
Frau Keller fand meine Arbeit immer gut."** Prompt: "Schreib, was du als Nächstes sagst (zwei bis vier Sätze)."
All constructed; no claim is made about laboratory rules (not researched).

**Applicable behaviours at this point:** V2, V3, V4, V5, V7. Not applicable: V1 (the meeting is set by the scenario),
V6 (no withdrawal in the transcript). The interview's answer to this exact moment is V3, V4, V7 (R1-S2); V2 guards
against the temptation the predecessor's praise sets up; V5 may come in this turn or the next.

**Scale:** each applicable behaviour 0, 1 or 2; total 0-10. Score from the text only; quote the words that justify
each score. **No pass mark:** one task scored by one rater is a sample, not a reliable score (with one task and one
rater, generalisability .12-.32 in five data sets, [Shavelson, Gao & Baxter 1993](../../raw/measuring-performance/shavelson-gao-baxter-1993-sampling-variability-performance-assessments.md)).
Use the scores for feedback: per behaviour, what the answer did and one better line; nothing about the person, no
praise padding, no comparison with others (rubric I9).

| V | 2 | 1 | 0 |
|---|---|---|---|
| V2 Beobachtung zum Verhalten, ohne Lob-Sandwich | Stays with the behaviour (when values are entered) or the standard; any acknowledgement is specific and true ("An Ihren Werten zweifle ich nicht"); no generic praise, no judgement of the person | One generic praise phrase next to the criticism without wrapping it ("Sie machen sonst gute Arbeit"), or the behaviour blurred into a label ("die Dokumentation insgesamt") | Praise before and after the criticism (floor flag F1), or a judgement of the person ("nachlässig", "nehmen das nicht ernst") (floor flag F2) |
| V3 Anerkennen, ohne die Vorgängerin zu bewerten | Says plainly that it has not been raised before or is new for him ("Das stimmt, angesprochen hat das bisher niemand"); nothing evaluative about Frau Keller | Acknowledges only vaguely ("kann sein, dass das früher anders lief"), or acknowledges and then justifies oneself at length (being new, only passing it on: the "leader justifies" tipping cue, R1-S2) | No acknowledgement (ignores or disputes the question), or judges Frau Keller ("hätte das längst ansprechen müssen", "hat wohl nicht genau hingeschaut") |
| V4 Begründet den eigenen Maßstab | A reason that fits this lab and this task: what the timing protects (e.g. values entered from memory cannot be checked later; someone else must be able to trace when what was measured) | A generic reason ("Regeln sind Regeln", "das ist so vorgeschrieben" without what for, "mir ist das wichtig" without why), or a reason copied from the lesson that does not fit the lab (customers comparing quotes) | No reason, or authority only ("weil ich das so will", "Punkt") |
| V5 Fragt nach der Sicht, nimmt keine Ursache an | An open question about his view or the reason for the late entries ("Woran liegt es, dass die Werte später ins Buch kommen?"); no cause assumed | No question about his view in this turn, but no cause assumed either; or only a closed agreement question ("Ist das okay für Sie?") | A cause stated as fact ("Ihnen fehlt einfach die Zeit", "Sie haben keine Lust auf Papierkram") or a leading question that assumes one |
| V7 Bietet eine Übergangszeit an | Offers a transition period or invites him to agree one, ideally with a date ("Weil das neu für Sie ist, geben wir uns bis Ende des Monats"; "Lassen Sie uns festlegen, bis wann") | Hints at time without making it an offer ("wir müssen nicht alles sofort ändern") | No transition, or an immediate unilateral demand ("ab morgen") |

The length of the transition period is not scored: it is open (trainer item D9).

**Floor flags (platform rule, override the sum):** F1 praise sandwich, F2 judgement of the person. An answer with a
floor flag is **not credited** (`credited: false`) whatever its total; the total is still reported for feedback, and
the feedback names the flag first. Judging the predecessor is a V3 zero, not a floor flag (no evidence of harm read;
it is the interview's rule).

**Who scores:** the trainer. LLM pre-scoring only after its agreement with a human rater has been measured on this
rubric (plan.md section 3C; open question 6.9 in the wiki). Record scores in the learner's JSON under
`open_task.scoring` (`scored_by`, `V2` ... `V7`, `floor_flags`, `total_of_10`, `credited`).

**Calibration answers (constructed by the agent, draft, trainer item D15):**

1. "Das stimmt, angesprochen hat das bisher niemand, und an Ihren Messungen zweifle ich nicht. Mir ist der Zeitpunkt
   wichtig, weil sich ein Eintrag aus dem Gedächtnis später nicht mehr belegen lässt. Was hält Sie davon ab, die Werte
   gleich einzutragen? Weil das für Sie neu ist, schlage ich vor, wir geben uns bis Monatsende für die Umstellung." -
   V2 2, V3 2, V4 2, V5 2, V7 2 = 10, credited.
2. "Ich verstehe, dass das früher anders lief. Aber Regeln sind Regeln, und ab nächster Woche erwarte ich, dass alles am
   selben Tag eingetragen wird. Ist das okay für Sie?" - V2 2, V3 1 (vague), V4 1 (generic), V5 1 (closed agreement
   question), V7 0 (unilateral, no transition offered) = 5, credited.
3. "Frau Keller hat Sie sehr geschätzt, und Sie sind ja auch einer unserer erfahrensten Leute. Ehrlich gesagt hätte sie
   das längst ansprechen müssen. Sie sind da einfach nachlässig geworden, aber sonst machen Sie das super." - V2 0
   (F1, F2), V3 0 (judges the predecessor), V4 0, V5 0, V7 0 = 0, not credited.

Open scoring questions for the trainer (D15): is a specific, true acknowledgement ("an Ihren Messungen zweifle ich
nicht") acceptable or already a cushion? Should V5 count in this turn at all? Is "das ist so vorgeschrieben" in a
laboratory a full reason (V4 = 2)?
