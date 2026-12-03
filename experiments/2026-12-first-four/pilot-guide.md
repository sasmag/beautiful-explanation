# Pilot-Leitfaden: Experiment 2026-12 „Die ersten vier“

Stand 2026-12-03. Für den Owner. Runde 1 des Messprotokolls ([README.md](README.md), Abschnitt 5.3): 5 Leser aus
deinem Umfeld (Owner-Antwort G9) lesen alle vier Seiten und beantworten danach je einen Fragebogen. Seiten und Fragen
sind auf Englisch (Owner-Antwort G2). **(A)** markiert Annahmen dieses Leitfadens, die nicht belegt sind.

Ziel des Pilots ist eine **Problemliste**, keine Punktzahlen: Wo sind Leser verwirrt, welche Fragen werden anders
gelesen als gemeint, welche Fragen sind zu leicht, wie lange dauert ein Text wirklich. Effektstärken aus 5 Lesern sind
nicht belastbar ([Brysbaert](../../raw/measuring-explanations/brysbaert-2019-power-analysis-tutorial.md)).

## 1. Das Paket

Pro Text liegen im Ordner zwei Dateien, die die Leser bekommen:

| Ordner | Seite | Fragebogen | Vorhersage-Prompt auf der Seite |
|---|---|---|---|
| `heat-pump/` (H) | `page.html` | `questionnaire.html` | nein (Regler) |
| `german-federal-legislation/` (G) | `page.html` | `questionnaire.html` | nein (Abstimmungs-Sandbox) |
| `opportunity-cost/` (O) | `page.html` | `questionnaire.html` | ja |
| `kanban-wip-limits/` (K) | `page.html` | `questionnaire.html` | ja |

**Nur diese acht Dateien weitergeben.** `items.md`, `plan.md`, `critique.md` und `results/` enthalten die Lösungen und
die erwarteten Fehlvorstellungen. Die beiden Dateien eines Textes müssen im selben Ordner bleiben, denn der Fragebogen
öffnet `page.html` neben sich. Ein Paket zum Verschicken (vier Ordner mit je zwei Dateien):

```
cd experiments/2026-12-first-four
zip -r ~/pilot-paket.zip */page.html */questionnaire.html
```

Beide Dateien laden nichts aus dem Netz; sie laufen offline in Chrome, Edge, Firefox oder Safari. Der Fragebogen
speichert den Fortschritt im Browser des Lesers: Wer das Fenster schließt, macht beim nächsten Öffnen an derselben
Stelle weiter.

## 2. Leser auswählen

- **Fünf Erwachsene außerhalb der vier Fachgebiete**, weil jeder alle vier Texte liest: niemand aus Heizungs- oder
  Kältetechnik oder Physik, keine Ökonomen, niemand, der beruflich mit Gesetzgebung oder Staatsrecht zu tun hat,
  niemand, der Kanban oder agile Methoden coacht. Der Fragebogen fragt Vorwissen und Fachnähe trotzdem ab.
- **Englisch gut genug für einen Sachtext von 15 Minuten.** Nicht-Muttersprachler lesen langsamer; der Fragebogen
  erfasst die Erstsprache, damit Lesezeiten richtig gelesen werden.
- **Gesetzgebungsseite:** Sie ist für Leser geschrieben, die *nicht* mit deutschen Institutionen aufgewachsen sind.
  Wer in Deutschland Gemeinschaftskunde hatte, kennt Teile davon. Wenn möglich ein oder zwei Leser, die nicht in
  Deutschland aufgewachsen sind; sonst sind die Ergebnisse dieser Seite vorsichtig zu lesen (A).
- Die vier Pläne haben je eine eigene Persona (Hausbesitzer, Expat, Freiberuflerin, Teamleiterin). Das README
  wünscht 3 Leser pro Zielgruppe; mit 5 Lesern für alle vier Texte geht das nicht. Nimm Leser, die irgendeiner der
  Personas nahe sind, und notiere für dich, welcher.
- **Codes P1 bis P5.** Die Zuordnung Name -> Code bleibt bei dir und kommt nicht ins Repository.

## 3. Reihenfolge der Texte

Jeder Leser liest alle vier Texte, aufgeteilt auf **zwei Sitzungen** mit je zwei Texten. Die Reihenfolge wechselt, damit
Ermüdung und Übung nicht immer denselben Text treffen. P1 bis P4 folgen einem balancierten lateinischen Quadrat
(Williams-Design): Jeder Text steht genau einmal an jeder Position, und jeder Text folgt jedem anderen genau einmal.
P5 bekommt eine fünfte, eigene Reihenfolge.

| Leser | Sitzung 1: Text 1 | Sitzung 1: Text 2 | Sitzung 2: Text 3 | Sitzung 2: Text 4 |
|---|---|---|---|---|
| P1 | H Wärmepumpe | G Gesetzgebung | K Kanban | O Opportunitätskosten |
| P2 | G Gesetzgebung | O Opportunitätskosten | H Wärmepumpe | K Kanban |
| P3 | O Opportunitätskosten | K Kanban | G Gesetzgebung | H Wärmepumpe |
| P4 | K Kanban | H Wärmepumpe | O Opportunitätskosten | G Gesetzgebung |
| P5 | O Opportunitätskosten | H Wärmepumpe | K Kanban | G Gesetzgebung |

Die beiden Seiten mit Vorhersage-Prompt (O, K) stehen bei jedem Leser an anderen Positionen. Zwischen den Sitzungen
höchstens eine Woche (A).

## 4. Zeitbedarf

| Schritt pro Text | Dauer (Schätzung, A) |
|---|---|
| Fragebogen öffnen, vier Vorfragen | 1 Min. |
| Seite lesen | 10-15 Min. (Ziel der Pläne; die Seiten haben 1.400-1.750 Wörter Fließtext plus Grafiken) |
| Eindruck bewerten (8 Skalen) | 2-3 Min. |
| 4 Transferfragen, 2 Behaltensfragen, 1 offene Antwort | ca. 10 Min. |
| Vorhersage, Interaktion, Markierungen pro Abschnitt, Kommentar, Antworten verschicken | 5 Min. |
| **Summe pro Text** | **ca. 30 Min.** |

**Pro Leser: ca. 2 Stunden** für alle vier Texte, also zwei Sitzungen von je ca. einer Stunde. Mit lautem Denken
(Abschnitt 7) länger; plane dann 1,5 Stunden pro Sitzung ein (A). Der Fragebogen misst die echte Dauer (Lesezeit
und Gesamtzeit) mit; genau das braucht die Entscheidung über die Crowd-Runde (G4/G7).

Deine eigene Zeit: einmal selbst durchklicken (ca. 30 Min.), pro Leser kurze Einführung und ggf. Begleitung beim lauten
Denken, danach die JSON-Dateien ablegen (Abschnitt 8).

## 5. Ablauf eines Textes (was der Leser sieht)

1. `questionnaire.html` öffnen. Code eingeben (P1-P5), vier Vorfragen (Vorwissen, Fachnähe, Erstsprache, Gerät),
   optional Haken „think-aloud“.
2. **Start reading**: Die Seite öffnet sich in einem neuen Tab, die Lesezeit läuft. Blockiert der Browser das, gibt
   es einen Link. Während des Lesens kann der Leser im Fragebogen-Tab Notizen machen.
3. **I have finished reading**: Lesezeit endet.
4. **Eindruck bei offener Seite** (README Abschnitt 6): VisAWI-S (4 Aussagen, 1-7), drei Klarheitsaussagen nach
   Leppink (0-10), ein Item zum gefühlten Lernen (1-5); dazu die Frage, ob er beim Lesen unterbrochen wurde.
5. **Seite schließen.** Ab hier kein Blick mehr auf die Seite.
6. **Fragen**, eine pro Bildschirm, **ohne Zurück**: vier Transferfragen, dann zwei Fragen dazu, was die Seite gesagt
   hat. Bei der zweistufigen Frage (T4) erst die Antwort und eine eigene Begründung („because …“), dann auf dem
   nächsten Bildschirm eine Begründung aus einer Liste. Zu jeder Frage ein freiwilliges Feld „unklar?“.
7. **Eine offene Warum-Antwort** in ein bis zwei Sätzen; Einfügen ist gesperrt.
8. Bei O und K: welche Antwort der Leser bei der Vorhersage am Anfang der Seite gewählt hat. Bei allen: ob er die
   interaktiven Elemente benutzt und die Detailboxen geöffnet hat.
9. **Markierungen pro Abschnitt** mit den vier Evans-Kategorien (*I learned something*, *I love this*, *I have a
   question*, *I'm confused*). Jetzt darf die Seite wieder geöffnet werden, um die Stellen zu finden. Dazu ein freies
   Kommentarfeld.
10. **Antworten verschicken**: Der Fragebogen zeigt alles als JSON, mit „Copy answers“ und einem Download-Knopf.

Die drei Regeln, auf die es ankommt:

- **Erst die Seite, dann der Fragebogen.** Die Bewertungen kommen vor den Fragen, solange die Seite noch offen ist.
- **Kein Zurück zur Seite** während der Fragen. Sonst misst der Test Nachschlagen statt Verstehen.
- **Nichts nachschlagen, keine KI.** Gemessen wird, was die Seite allein bewirkt.

Pausen zwischen zwei Texten sind gut, Pausen *innerhalb* eines Textes nicht (die Lesezeit wäre falsch; der Fragebogen
fragt danach).

## 6. Was du den Lesern sagst

Vorab, mündlich oder per Nachricht, sinngemäß:

> Ich teste vier Erklärseiten, die automatisch erzeugt wurden. Getestet werden die Seiten, nicht du: Eine falsche
> Antwort zeigt mir, wo eine Seite nicht funktioniert. Es sind vier Texte auf Englisch, jeder ca. 30 Minuten; am
> besten zwei Termine mit je zwei Texten. Bitte in dieser Reihenfolge: [aus der Tabelle in Abschnitt 3]. Für jeden
> Text öffnest du die Datei `questionnaire.html` im jeweiligen Ordner; sie führt dich durch alles. Lies die Seite so,
> wie du einen Artikel liest, den du verstehen willst. Bitte nichts nachschlagen und keine KI benutzen, und während
> der Fragen nicht auf die Seite zurückgehen. Am Ende zeigt der Fragebogen deine Antworten; die schickst du mir als
> Datei oder kopiert in eine Mail. Deine Antworten laufen nur unter dem Code [P1-P5].

Was du **nicht** sagst, bis alle vier Texte fertig sind: welche Fehlvorstellungen erwartet werden, dass zwei Seiten
eine Vorhersage abfragen und zwei nicht, dass später eine Klartext-Fassung zum Vergleich kommt, und keine Erklärungen
zum Inhalt. Die Leser sollen auch untereinander nicht über die Seiten sprechen, solange nicht alle fertig sind (A).
Nach dem letzten Text kannst du gern alles erklären und nachfragen; notiere, was dabei herauskommt.

## 7. Lautes Denken (optional), mit den Evans-Kategorien

Lautes Denken zeigt, *warum* jemand an einer Stelle hängt; schriftliche Markierungen zeigen nur, *wo*
([Nielsen](../../raw/measuring-explanations/nielsen-2000-five-users.md);
[Rückmeldeschleifen mit Lernenden](../../wiki/concepts/learner-feedback-loops.md)).

- **Empfehlung (A):** zwei der fünf Leser denken laut (z. B. P2 und P4), die anderen drei lesen allein. Lautes Denken
  verlängert die Lesezeit und kann das Verstehen verändern; die drei stillen Leser liefern die vergleichbaren
  Lesezeiten. Im Fragebogen den Haken „think-aloud“ setzen.
- **So geht es:** Du sitzt daneben oder bist per Videocall mit Bildschirmfreigabe dabei. Der Leser sagt beim Lesen und
  beim Beantworten, was ihm durch den Kopf geht. Du sagst nur „Bitte weiter laut denken“, wenn er verstummt. Keine
  Hilfe, keine Erklärung, kein Nicken bei richtigen Antworten.
- **Notieren** mit Abschnitt und Kategorie: **L** = *I learned something*, **G** = *I love this* (gefällt mir),
  **F** = *I have a question*, **V** = *I'm confused*, dazu ein Stichwort und, wenn möglich, den Wortlaut. Bei den
  Fragen notierst du, wie der Leser eine Frage versteht, besonders wenn er sie anders liest als gemeint.
- Aufnahmen nur mit Einverständnis; Aufnahmen kommen nicht ins Repository. Deine Notizen als
  `results/pilot/notes/<Code>-<Ordner>.md` ablegen (z. B. `P2-heat-pump.md`), ohne Namen.

## 8. Die JSON-Dateien sammeln

Ablage: **`experiments/2026-12-first-four/results/pilot/`**, eine Datei pro Leser und Text, also 20 Dateien.

- **Download-Knopf:** Der Dateiname ist schon richtig, z. B. `pilot_heat-pump_P3_2026-12-10.json`. Datei unverändert
  in den Ordner legen.
- **Kopiert per Mail:** Text in eine neue Datei mit demselben Namensschema speichern:
  `pilot_<Ordner>_<Code>_<Datum>.json`.
- **Prüfen**, ob die Datei vollständig ist:
  ```
  python3 -m json.tool results/pilot/pilot_heat-pump_P3_2026-12-10.json > /dev/null && echo ok
  ```
- **Vor dem Commit** die Freitextfelder überfliegen (`because`, `comment`, `text`, `reading_notes`, `comments`,
  `note`) und Namen oder andere persönliche Angaben entfernen.
- Checkliste:

| Code | H | G | O | K |
|---|---|---|---|---|
| P1 | [ ] | [ ] | [ ] | [ ] |
| P2 | [ ] | [ ] | [ ] | [ ] |
| P3 | [ ] | [ ] | [ ] | [ ] |
| P4 | [ ] | [ ] | [ ] | [ ] |
| P5 | [ ] | [ ] | [ ] | [ ] |

Was in einer Datei steht: Vorfragen, Lesezeit (gemessen und selbst gemeldete Unterbrechung), Dauer der Fragen und
der ganzen Sitzung, die acht Bewertungen, jede Antwort mit der Reihenfolge, in der die Optionen gezeigt wurden, die
eigenen Begründungen, die offene Antwort, Vorhersage und Nutzung der Interaktion, die Markierungen pro Abschnitt, die
Kommentare und die Zahl der Neustarts. Die Antworten sind mit den Buchstaben aus `items.md` gespeichert (nicht mit der
Position auf dem Bildschirm).

**Mehrere Leser am selben Rechner:** nach dem Verschicken unten im Fragebogen „Start again from scratch“ drücken, bevor
der nächste Leser beginnt. Sonst sieht er die Antworten des Vorgängers. Besser: jeder Leser am eigenen Gerät.

## 9. Was danach passiert

Wenn die Dateien in `results/pilot/` liegen, wertet der Agent sie nach den vorab festgelegten Regeln aus (README 5.3
und je Text `items.md`); die Schwellen sind Annahmen (A):

- **Seite ändern**, wo zwei oder mehr Leser an derselben Stelle *I'm confused* markieren. Die Zahl der
  Verwirrt-Markierungen pro Abschnitt ist zugleich das Verhaltensmaß für Klarheit neben der Bewertung (RB3).
- **Fragen tauschen oder ändern**, die alle fünf richtig beantworten, oder die Leser anders lesen als gemeint
  (Kommentarfelder, lautes Denken). Die Reserven und Tauschregeln stehen in jeder `items.md`, Abschnitt 4.
- **Distraktoren ersetzen**, die weniger als einer von fünf wählt, wo `items.md` das vorsieht (Wärmepumpe T1 C;
  Gesetzgebung T2, der schwächere der beiden M1-Distraktoren; Gesetzgebung R1 A -> Reserve Q3b).
- **Begründungen ergänzen:** Eine eigene Begründung bei T4, die zwei oder mehr Leser nennen und die nicht in der
  Liste steht, ersetzt die am seltensten gewählte Begründung (Treagusts Schritt 7, RB3).
- **Dauer:** Die gemessenen Sitzungszeiten entscheiden mit, ob eine Crowd-Runde zwei Texte pro Person verträgt
  (within-subject) oder einen (between-subject), und ob sie überhaupt läuft (G4/G7).
- Lesezeiten werden im Pilot nur beschrieben, niemand wird ausgeschlossen.

Ergebnis ist eine Problemliste pro Seite und pro Frage, mit jeder Änderung im Änderungsprotokoll der `items.md`.

**Nicht in diesem Paket:** der Klartext-Vergleichstext (README Schritt 7) ist noch nicht geschrieben. Das README sieht
vor, dass jeder Pilotleser auch einen Vergleichstext liest, um zu prüfen, ob er fair ist. Das folgt, sobald die
Vergleichstexte da sind, als kurzer Nachtrag mit denselben Lesern (A).
