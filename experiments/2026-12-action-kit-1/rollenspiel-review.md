# Review of part F (role play), v2 -> v3

Reviewed 2026-12-04 by an agent that did not write part F and did not see the kit's two earlier reviews' work on it
(part F was written in parallel and was outside [review 1](review-1.md) and [review 2](review-2.md)). Objects:
[rollenspiel-prompt.md](rollenspiel-prompt.md) (v2), [rollenspiel.html](rollenspiel.html), `build/build.py`,
`build/check.js`, `build/paste.js`, [rollenspiel-testlauf.md](rollenspiel-testlauf.md). Measured against
[interview.md](interview.md), the lesson's model conversation (`lektion.src.html`, section 3), the job aid's V1-V7,
and owner decisions 6.2-6.4 ([owner decisions](../../wiki/syntheses/owner-decisions.md#action-knowledge-first-decisions-2026-12-04)).
No real chat model was run (no model access from this task); "would a model follow it" is a reading judgement.
The v2 sources are kept as `versions/v2/rollenspiel-prompt.md` and `versions/v2/rollenspiel.template.html`.

Severity: **high** = misleads the learner or breaks a kit rule; **medium** = likely to make a model misbehave or
confuse the learner; **low** = polish.

## Findings and fixes

| # | Sev. | Finding | Fix (v3) |
|---|---|---|---|
| 1 | high | **Facts contradicted the lesson.** Role play: "in den letzten sechs Wochen 12 von 17", "dreimal Fehler korrigiert", "Rabattstaffeln"; lesson: "in den letzten vier Wochen neun von vierzehn", "bei fünf ... korrigiert", tool trouble "vor allem bei Sonderpreisen", Frau Yilmaz can show it. The page promises "gleicher Fall wie in der Lektion". | Section 3 and the "nicht können" background and cue now use the lesson's numbers and terms; Frau Yilmaz added as the person who can help; Herr Brenner "nebenbei nachgebessert" as in the lesson; the reason sentence is the lesson's ("Wer nach zwei Tagen nichts von uns hat, entscheidet oft ohne uns"). |
| 2 | high | **"Vereinbart ist: ... zwei Arbeitstage"** contradicted both the lesson (the standard is new: "Das war hier aber nie so" / "Dann sage ich es jetzt klar") and the prompt's own core mechanism ("Das war doch nie so" is true and resolves only after the expectation is set clearly, interview R2-S3). A model told the standard was agreed may play the ambiguous sentence as a lie, i.e. leak "nicht wollen". (Root: plan.md section 3 says "instead of the agreed two".) | "Mein Maßstab, für alle im Team: ... Ausdrücklich verlangt hat das bisher niemand, auch Herr Brenner nicht; Jörg hört es in diesem Gespräch zum ersten Mal klar." |
| 3 | high | **Decision 6.2 not met on the page.** The draft badge "Entwurf – Trainer:in prüft (D2, D3, D4, D10)" was plain text, linked nowhere, and did not name D16, the trainer item that exists for part F. The private cause under "gehindert" touches D7, shown in the lesson as "Fehlt noch", with no mark here. | Badge is a link to `trainer-pruefbogen.html#D16`; claims F1, F2, F5 link D10, D16, D7, D2. D16 on the trainer sheet now names prompt sections 4, 5 and 7 and asks about the feedback too. The prompt tells the feedback to give no advice on private causes ("Dazu hat das Kit noch keine Empfehlung"). |
| 4 | high | **Build not reproducible.** `build/build.py` read `build/page.src.template.html`, which did not exist in the kit; it was left in the writing agent's session scratch directory. | Template copied to `build/rollenspiel.template.html`; build.py reads it, asserts no `{{...}}` placeholder is left and builds through a temporary file. Rebuilt; output checked. |
| 5 | medium | **Quote rule contradicted section B.** "Zitiere nur, was ich wörtlich geschrieben habe" (only the learner) vs. B "Zitat aus Jörgs Beiträgen". A literal model either refuses to quote Jörg or breaks the rule. | "Zitiere wörtlich aus dem Gespräch (meine Beiträge oder Jörgs) ... Findest du keinen passenden Beleg, schreib 'kein Beleg' statt eines Zitats." The last clause also stops invented quotes when nothing fits. |
| 6 | medium | **Acceptance and withdrawal looked the same.** Acceptance example "Okay. So klar ..." vs. withdrawal "Ja." "Okay."; and what Jörg does when, still withdrawn, he is offered an agreement was undefined (the reaction list said he agrees). A model could end the withdrawal by agreeing, so V6/V7 would blur. | Acceptance is "in einem ganzen Satz", may be followed by a withdrawal; Jörg gives no hint before the clear statement which reaction comes; while withdrawn he answers agreement proposals only with "Mach ich." and does not state what by when. |
| 7 | medium | **Floor (decision 6.3) not explicit in the feedback.** Nothing stopped "V2 beobachtet" for a praise-framed or person-judging observation. | V2 note: with praise before/after or a judgement of Jörg's person, V2 is at most "teilweise". |
| 8 | medium | **Round 2 on the page loses the case number.** The page draws a new number on every load and the round-2 text says "mit derselben Fallnummer". | Page tells the learner to note the number. |
| 9 | medium | **Cause leakage by reading.** Anyone who reads section 4 decodes the case number at a glance. Inherent to a copy-paste prompt (a chat model has no hidden memory). | Not removable; now said openly on the page and in the md ("Du musst den Prompt nicht lesen; wer Abschnitt 4 liest, kann die Ursache ... ablesen"). |
| 10 | low | V6 cannot be shown on "leicht" when an open question already resolves the withdrawal; the feedback would mark V6 "nicht beobachtet" for good behaviour. | V6 note: if the withdrawal resolved without naming, say so. |
| 11 | low | Case-number rule "bei 0 die vorletzte" undefined for "...00". | "die letzte Ziffer, die nicht 0 ist (von rechts gelesen)". The page never draws a final 0 anyway. |
| 12 | low | Wording drift from the lesson: Jörg's question "jetzt plötzlich" (lesson "jetzt auf einmal"), naming sentence without "gerade", "30 Minuten" (lesson "eine halbe Stunde"); "Fallnummer leer lassen: Du wählst selbst" addressed the model as "du" inside the learner's value list. | Aligned to the lesson; "Die KI wählt selbst". The settings label "Frage 'Warum ist das plötzlich ein Problem?'" stays (the page script matches on it; the lesson's own headings use "plötzlich" too). |
| 13 | low | Learner unnamed but the lesson's leader is Miriam Hofer: a model might call the learner "Frau Hofer". | "Du sprichst mich mit 'Sie' an, ohne Namen, solange ich mich nicht mit Namen vorstelle." |
| 14 | low | Page: no way back to the lesson or job aid; F5 called the owner "der Expertin"; maintainer note "Rule 6.4" read like owner decision 6.4; note said the trainer sheet had no item for part F. | Links to lesson and job aid; "der erfahrenen Führungskraft" (the kit's term); "Section 6, rule 4"; notes rewritten for v3 (D16). |

## Integration

- Lesson hand-over already links `rollenspiel.html` (unchanged).
- Job aid: block 1 "Vorher" now has a "→ Rollenspiel" link; the legend now reads "Teil des Kits, der es zeigt". Still
  one A4 page (PDF check: 1 page).
- [kontrast.md](kontrast.md) and [contrast.md](contrast.md): role play linked and described as the kit's only rehearsal
  of the conversation itself, with AI feedback whose validity is open (6.9, 6.17); contrast.md no longer says the kit
  has no rehearsal.
- [trainer-pruefbogen.md](trainer-pruefbogen.md) D16 widened (sections 4, 5, 7; links the page); sheet rebuilt.
- [plan.md](plan.md): note at the top mapping planned to real file names; "F. Role play (post-plan addition)" added at
  the end of section 3. The plan text itself is unchanged, including "the agreed two" (finding 2's root).
- [README.md](README.md): file list (F row, reviews row, D16), build order and the Playwright checks.
- [rollenspiel-testlauf.md](rollenspiel-testlauf.md): note that it shows the old numbers and was not re-run.

## Checks run after the fixes

- `python3 -I build/build.py`, then `python3 -I build/build_pages.py`: 73 local links in 6 pages, 0 dead.
- `node build/check.js` (1280 px, 390 px, no clipboard API, no JS): settings write into the prompt head only, section 5
  intact, case-number row hides for a chosen cause, copy works (clipboard equals textarea; fallback selects all),
  0 px horizontal overflow, no console errors or network requests; no-JS view shows the full prompt.
  `node build/paste.js`: fallback copy pastes the identical text.
- The lesson was not changed (no rebuild needed beyond the unchanged regeneration by build_pages.py).
- Whole prompt re-read once after the fixes: no remaining contradiction with the lesson found; V1-V7 match the job
  aid word for word (the bracketed notes after V1, V2, V6 are instructions to the model, outside the wording).

## Checked and found sound (no change)

- Interview fidelity: situation type, critical question, the four tipping cues, withdrawal as the most frequent and
  planted in every run, naming withdrawal (the interview's sentence), the counter-attack example, the three causes
  and every cue, "das war nie so" resolved only after a clear expectation, the three errors as Jörg's reactions
  (sandwich, person judgements; waiting too long is set by the scenario and judged only as V1).
- Decision 6.4: no persuasion in the prompt or page; the feedback forbids appeals to values, identity, fear and social
  proof. Decision 6.3: no grades, totals or overall verdicts; per-behaviour "beobachtet / teilweise / nicht
  beobachtet" with quotes is kept as an observation status, not a grade (a judgement call; the owner may disagree).
- Privacy: notice first on page and md; the model is told never to ask for real names or data; works-council remark
  marked as an assumption.
- German: "du" to the learner in page, md and feedback; "Sie" between characters; spoken register for Jörg.

## Left open, and why

- **Not run with a real model.** Whether a typical chat assistant keeps the hidden cause, plants exactly one cue per
  turn, holds the withdrawal over many turns, and quotes verbatim in the feedback is untested. The prompt is about
  2,240 words; large current assistants should hold it, small or free models may drop rules late in the conversation
  (assumption). Next step: five runs per cause on two assistants, logging cause leaks, invented quotes and grades.
- **Cause leakage by reading the prompt** (finding 9) stays by design.
- **"Zufällig" without a case number** is not random (models favour some options) and not reproducible; the page
  always fills a number, the md leaves it to the learner. Kept.
- **The lesson's own case is one of the three draws.** With "nicht können" the role play replays the lesson's story;
  a learner who read the lesson recognises it at once. Accepted: the other two draws are new, and practising the
  model case is also practice.
- **For the trainer (D16, D7):** whether Jörg's reactions are realistic; whether the feedback structure (V1-V7 status,
  hidden cause, one thing for round 2) is how the trainer would give feedback; whether the "gehindert" case should
  contain a private cause at all while D7 is unanswered.
- **For the owner:** plan.md's "agreed two" days was kept as historical text; the lesson and role play now both treat
  the standard as new. Whether per-behaviour status labels count as "grading" under decision 6.3.
- The simulated test run was not repeated for v3.

## v4 changes (after two-agent test 1)

Source: [rollenspiel-test-2agent-1.md](rollenspiel-test-2agent-1.md) (simulated: one agent as Jörg on the v3 prompt,
one as the learner, one evaluating; case 3815, nicht wollen, mittel, gemischt). v3 kept as
`versions/v3/rollenspiel-prompt.md` and `versions/v3/rollenspiel.template.html`. V1-V7 wording unchanged; all
additions are bracketed feedback notes or rules around them.

| Defect | Change in v4 |
|---|---|
| 5a Settings contradicted each other ("mittel": one counter-attack or side topic; "gemischt": all three, withdrawal most frequent) | Difficulty now sets how often and how stubbornly Jörg evades and how hard a withdrawal is to release (leicht: one withdrawal, little evasion; mittel: one or two, released only by naming, moderate evasion; schwer: two or more, at least one counter-attack); "Ausweichen" sets only the mix ("gemischt": all three, none more frequent than withdrawal). Section-1 value hints and the page's form hint say the same. |
| 5b Pretexts looked like side topics | "Vorgeschobene Umstände und Hindernisse aus Abschnitt 4 sind Hinweise, keine Nebenthemen"; side topics are other processes or colleagues; "der Außendienst verspricht zu viel" removed from schwer. |
| 5c Reluctant agreement looked like withdrawal | For every cause: agreement, even reluctant, is a full sentence naming the content; one or two words are always withdrawal. Example sentence for "nicht wollen"; Jörg still says what he does by when only when asked. |
| 5d Section C could never yield V6 | "...war das Kippzeichen ein Rückzug, den ich nicht angesprochen habe, nimm V6." |
| 5e "geprüft oder hingenommen" invited a generous reading; V5 rated "beobachtet" although the agreement rested on the pretext | B asks per pretext: example asked for? said so / back to the expectation when it did not hold? does the agreement or the standard hang on it? V5 note: if the agreement or the standard hangs on an unverified circumstance, V5 is at most "teilweise" (the interview's first-ranked misdiagnosis). |
| 5f V7 partly specified; a question counted as "bis wann" | V7 note: each part separately (by Jörg / only proposed by me / missing); a question is not a deadline; say whether the "what" concerns the standard itself. |
| 5g V2 over-strict on omitted facts | V2 note: facts from section 3 left unmentioned are no gap. |
| 5h German errors ("Du hast darauf eingegangen") | Feedback rule: "Schreib korrektes Deutsch in kurzen Sätzen." Grammar errors to be logged in real-model runs. |
| Round 2 | "wieder mindestens einen Rückzug" (mittel/schwer can have more than one); section E says so when round 2 has no comparable place. |

Length: Runde-1 prompt 2,238 -> 2,360 words, Runde 2 90 -> 98 (+130 in total), partly offset by trimming section 2
(grades are covered in section 7) and the "das war nie so" and withdrawal paragraphs. Page byline and form hint
updated; the colleague card (sections 3-5, 7A) needed no change. Checks: `python3 -I build/build.py`; page textareas
equal the md blocks; `node build/check.js` (desktop, mobile, no clipboard API, no JS: settings write the head only,
section-5 lines intact, copy works, 0 px overflow, no console errors or requests); `node build/paste.js` (fallback
paste identical). Not re-run as a simulation; the test's coverage gap (naming the withdrawal and its persistence on
"mittel") is still open: the next run should continue 3-4 turns after the first withdrawal.

## v5 changes (after two-agent test 2)

Source: [rollenspiel-test-2agent-2.md](rollenspiel-test-2agent-2.md) (simulated, v4 prompt; run A case 3815 "nicht
wollen", mittel, gemischt; run B case 4826 "gehindert", schwer, gemischt; defects N1-N6 in each run's evaluation). v4
kept as `versions/v4/rollenspiel-prompt.md` and `versions/v4/rollenspiel.template.html`. V1-V7 wording unchanged
(checked against the job aid); all changes are rules around them or bracketed feedback notes.

| Defect | Change in v5 |
|---|---|
| A-N1 Jörg disputed the two days when they came only as a question | Section 5 defines "die klare Ansage": the two working days stated as the leader's expectation, a statement, not a question. Before it Jörg may question the topic in general ("nie verlangt", Stammkunden) but does not dispute the two-day figure; a mere question gets an evasive answer (neither dispute nor agreement). The "nicht wollen" cue now reads "bestreitet nach der klaren Ansage die zwei Tage". |
| A-N2, B-N4 "gemischt" without side topics; side-topic example "Kollegen, die auch nicht liefern" collided with the "gehindert" cue | "gemischt": all three kinds, none more frequent than withdrawal, and by Jörg's fifth turn at least one side topic and one defence ("by mid-conversation" made countable). Side topics are defined as unrelated to any cause, examples "Urlaubsplanung" and "der Außendienst sagt Kunden Termine zu, ohne zu fragen"; the colliding example removed. |
| B-N4 "zwei Rückzüge" ambiguous | Several withdrawals are separate episodes with an open exchange between them; playing it down when it is named belongs to the same episode. |
| B-N5 cue cap exceeded; A-N6 repeated pretext | Two to four cues in total, the opening-up turn included (it alone may hold several); a repeated cue counts once. |
| A-N3, B-N2 V7 labels in the first person; confirmation had no slot; "Was vs Maßstab" muddled | Labels "von Jörg ausgesprochen / von Jörg in einem ganzen Satz bestätigt (zählt als seins) / nur von dir vorgeschlagen / fehlt"; for "Was": meets the standard? ja / nein / unsicher with one reason sentence. Section 7 opening: du-form also in labels ("dein Beitrag", not "mein Beitrag"). |
| B-N1 V5 floor hit correct handling of a real obstacle; Jörg's own limit missed | "Ungeprüft": neither asked for an example nor committed to check; asked and committed counts as geprüft; committing to fix the circumstance is not a check. Limits Jörg sets himself ("bei X hakt es nicht") count as such circumstances. B's "gehindert" question refers to V5's definition. |
| A-N4 learner relativising not caught | B (every cause): "Habe ich den Maßstab gesenkt oder etwas zurückgenommen, um Zustimmung zu bekommen? (Zitat oder 'nein')". C: the learner relativising or taking something back counts as a tipping point. |
| B-N3 C gave two sentences; C could not reach a never-stated standard | C asks for "genau einen Satz". **Default (agent, owner/trainer decision open, D11):** if the clear statement never came, C picks V4, because without it neither "das war nie so" nor the cause can be resolved; the place is Jörg's "nie verlangt" and the learner's next turn. V4's note asks whether the clear statement came, with a quote (no extra cap). |
| A-N5 indirect criticism of the predecessor | **Default (agent, owner/trainer decision open, D16):** indirect criticism ("das hätte man früher ansprechen können") makes V3 at most "teilweise"; the feedback names Jörg's reaction. |
| A-N6 V6 timing | V6 says whether the withdrawal was named in the next turn or later; later is at most "teilweise". For C, a late-named withdrawal counts as named, so the V6 branch applies only to a withdrawal never named. Reason: naming late is still the behaviour, but the turns in between are where pressure deepened the withdrawal (run A). |
| B-N2, B-N6 quote out of context; "kein Beleg" as a verdict | Quoting rule: a shortened quote must refer to the same thing as in the conversation; "kein Beleg" only in place of a missing quote, never as a verdict. |
| A: background line copied near-verbatim twice | Section 4 header: "gib ihn im Gespräch in eigenen Worten wieder, nie wörtlich"; the quoted phrase "Kunden, die wirklich wollen, warten" rewritten as reported content. |

Tightened to pay for it: section 2's grades sentence (section 7 covers it), the repeated "Brenner nachgebessert" line
in the "nicht können" background, "Wir sagen 'Sie' zueinander" and "'Sie' zur Teamleitung" (section 3 says it once),
the pressure example in the withdrawal paragraph, the difficulty sentence in "Ausweichen" (section 1 says it), the
"Hinweise deutlicher" sentence folded into the reactions list, shorter schwer closing line and B/C wording.

Length: Runde-1 prompt 2,360 -> 2,557 words (+197); Runde 2 unchanged (98). Trainer sheet: D11 now names the role
play's 7C default and asks whether it should override the tipping-point rule; D16 names the V3 default and asks whether
indirect criticism is already a judgement. Page byline v5, lists both two-agent tests. Checks: `python3 -I
build/build.py`, `python3 -I build/build_pages.py` (0 dead links); page textareas equal the md blocks; `node
build/check.js` (desktop, mobile, no clipboard API: section-5 lines intact, copy works, 0 px overflow, no console
errors); `node build/paste.js` (fallback paste identical). Re-read once for contradictions and German. Not re-run as a
simulation: the next run should state the standard as a question first (does Jörg stay evasive?), check that side
topics appear by turn five, and include a late-named withdrawal.
