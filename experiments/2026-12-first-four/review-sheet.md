# Review-Bogen: Experiment 2026-12 „Die ersten vier“

Stand 2026-12-03. Vier Pläne warten auf dein Review, bevor gerendert wird (Owner-Entscheidung 4). Ablauf und
Messprotokoll stehen in [README.md](README.md).

**So ausfüllen:** Ankreuzen mit `[x]`. **(Plan)** markiert, was der Plan derzeit vorsieht, **(Empfehlung)** den
Vorschlag des Agenten, wo er vom Plan abweicht oder der Plan offen ist. Unter „Notizen“ ist Platz für alles andere.
Eine Frage, die du offen lässt, gilt als „wie im Plan“.

---

## 0. Übergreifend (alle vier Texte)

**G1 Zielleser.** Jeder Plan hat eine eigene erfundene Persona (Hausbesitzer, Expat, Freiberuflerin, Teamleiterin).
- [ ] je Text eine eigene Persona **(Plan)**
- [ ] ein gemeinsamer Leser für alle vier (welcher? ____________________)

**G2 Sprache der Seiten und der Testleser.**
- [ ] Englisch, Crowd-Test mit englischsprachigen Lesern **(Plan)**
- [ ] Deutsch (ändert Leser, Fehlvorstellungen und Prolific-Pool; dessen Größe ist nicht geprüft)

**G3 Schrift.** Eine Datei ohne Netz heißt Systemschriften, außer IBM Plex wird eingebettet (geschätzt 100-200 KB).
- [ ] Systemschriften **(Empfehlung)**
- [ ] IBM Plex einbetten

**G4 Studiendesign Runde 2 (Crowd).**
- [ ] Within-subject: jede Person liest 2 Texte (einen als Seite, einen als Klartext), ca. 45-55 Min., 120 Leser +
  20 ohne Text **(Empfehlung, Pilot prüft die Dauer)**
- [ ] Between-subject: 1 Text pro Person, ca. 25 Min., 240 Leser + 20 ohne Text

**G5 Vergleichstext (Baseline).** Klartext desselben Modells, ohne Plan, Grafiken und Interaktion, gleiche Länge.
- [ ] im selben Seiten-Layout (gleiche Schrift, gleiche Zeilenlänge) **(Empfehlung)**
- [ ] ungestaltet

**G6 Zusatztest Vorhersage-Prompt** (Seite mit vs. ohne Vorhersage, oder interaktiv vs. statische Fallback-Version).
- [ ] nicht in diesem Experiment; nach dem Rechercheblock RB2 entscheiden **(Empfehlung)**
- [ ] ja, beschreibend mit 30 + 30 Lesern am Gesetzgebungs-Text
- [ ] ja, belastbar mit ca. 2 x 100 Lesern

**G7 Budget.** Pilot mit 5 Lesern (je ca. 2 Stunden für alle vier Texte) und Crowd-Runde mit ca. 175 Rekrutierten.
Prolific-Gebühren sind nicht geprüft.
- [ ] freigegeben
- [ ] nur Pilot, Crowd-Runde später entscheiden
- [ ] anderes: ____________________

**G8 Rechercheblock Lernerfolg** (deine Notiz zu Frage 1). Ist eingeplant, läuft parallel zum Rendern, RB1 muss vor dem
Einfrieren der Testfragen fertig sein (README Abschnitt 4).
- [ ] Umfang wie geplant: RB1 Fehlvorstellungen je Thema, RB2 Vorhersage-Prompts und Interaktion, RB3 Messlücken
- [ ] nur RB1
- [ ] anderes: ____________________

**G9 Pilotleser.** Wer sind die 5 Pilotleser?
- [ ] aus deinem Umfeld (näher an den Personas)
- [ ] über Prolific
- [ ] gemischt

**G10 Testfragen.** Die Verständnisfragen aller vier Pläne wurden nach dem Mess-Strang überarbeitet (je 4
Transferfragen mit 3 Optionen, davon eine zweistufig mit Begründung; 2 Behaltensfragen; 1 offene Warum-Frage;
Bewertung vor dem Test). Änderungsnotiz jeweils oben in Abschnitt 3 des Plans.
- [ ] passt
- [ ] ich schaue mir einzelne Fragen an (welche? ____________________)

**G11 Gleichförmigkeit.** Alle vier Pläne nutzen dieselben 14 Grundmuster (u. a. concrete-hook, predict-then-reveal,
wrong-model-made-to-fail, input-output-figure, accent-on-grey); sie unterscheiden sich nur in 4-8 Mustern.
- [ ] in Ordnung für das erste Experiment **(Plan)**
- [ ] bewusst variieren (Risiko: gleicher „KI-Look“ über alle Seiten)

Notizen:

&nbsp;

---

## 1. Wärmepumpe ([Plan](heat-pump/plan.md))

- **Kernaussage:** Eine Wärmepumpe macht aus Strom keine Wärme. Sie macht ihr Kältemittel kälter als die Außenluft
  und dann heißer als das Haus; so fließt Wärme, die sie nicht erzeugt, zweimal „bergab“ und kommt mit der Arbeit
  obendrauf im Haus an. Je größer der Temperatursprung, desto mehr Arbeit kostet jede Einheit Wärme.
- **Zielleser:** Jonas, 45 (erfunden), Hausbesitzer mit Haus aus den 1970ern und alter Gastherme; Schulphysik lange
  her; hat „300 % effizient“ und „funktioniert nicht bei Kälte“ gehört und traut beidem halb. 10-15 Min.
- **Gewählte Muster (22):** die 14 Grundmuster plus black-box-zoom, bounded-analogy (Wasserpumpe),
  find-the-representation, instances-before-the-rule, key-frame-panels, minimal-running-example,
  slider-becomes-axis, unit-pictogram-chart.
- **Szenen:** 12 (Vorhersage, Wärme fließt bergab, kalte Luft hat Wärme, Energiebilanz 1 J -> 28 J, Kreislauf
  öffnen, vier Stationen auf einer Temperaturleiter, Gesamtrunde, Temperatursprung kostet Arbeit, ideal vs. real).
- **Interaktion:** (1) Vorhersage „Wie viel Wärme pro kWh?“ mit vier Antworten, Auflösung auf einer COP-Skala.
  (2) Zwei Regler (außen, innen) mit Ideal-COP-Kurve und Bildchen „1 J Arbeit + bewegte Wärme“; Ziel: die
  Innentemperatur finden, bei der 1 J Arbeit nur noch 9 J bewegt (27 °C).

**Fragen**

1. Laufendes Beispiel:
   - [ ] Quellwerte behalten: -3 °C außen, Haus 7 -> 27 °C (nachvollziehbar, etwas ungewöhnlich) **(Plan)**
   - [ ] auf 20 °C innen umstellen, Idealwerte selbst berechnet (realistischer, alles „added“)
2. Länge:
   - [ ] 12 Szenen **(Plan)**
   - [ ] Szenen 6-9 zu einer Vier-Panel-Grafik zusammenlegen (10 Szenen)
3. Unbelegte Zusatzbehauptungen C23-C25, C27 (z. B. „Siedepunkt sinkt mit dem Druck“, „Temperaturdifferenz an den
   Wärmetauschern macht den realen Hub größer“):
   - [ ] markiert behalten **(Plan)**
   - [ ] im Rechercheblock belegen
   - [ ] streichen (Szene 12 verliert den Satz, warum real < ideal)
4. Wasserpumpen-Analogie mit benannter Bruchstelle (Szene 2, aufgelöst in Szene 10):
   - [ ] behalten **(Plan)**
   - [ ] streichen, nur Beispiele aus dem Alltag
5. Testfrage T3 (Kühlschrank läuft bei offener Tür in geschlossener Küche) ist ein bekanntes Physikrätsel und
   könnte ohne die Seite gelöst werden; sie prüft aber am saubersten „die Arbeit landet auch als Wärme im Raum“.
   - [ ] behalten, die Gruppe ohne Text entscheidet **(Plan)**
   - [ ] durch Reservefrage Q1 ersetzen (4 kWh Wärme bei 1 kWh Strom: woher kommen die 3 kWh?)

Notizen:

&nbsp;

---

## 2. Bundesgesetzgebung ([Plan](german-federal-legislation/plan.md))

- **Kernaussage:** Der Bundesrat kann ein Gesetz nie umschreiben. Jede Bundesrats-Entscheidung braucht aber 35 von
  allen 69 Stimmen, und ein Land mit uneiniger Koalition enthält sich. Deshalb scheitert ein Zustimmungsgesetz schon,
  wenn sich keine 35 Ja-Stimmen finden; gegen ein Einspruchsgesetz kann er nur mit 35 aktiven Gegenstimmen vorgehen,
  und selbst dann kann der Bundestag ihn überstimmen. Leitsatz: „Bei manchen Gesetzen heißt Schweigen im Bundesrat
  Nein, bei den übrigen Ja.“
- **Zielleser:** Englischsprachige Erwachsene, die Nachrichten über Deutschland verfolgen, aber nicht mit seinen
  Institutionen aufgewachsen sind (Studierende, Expats, neue Korrespondenten); denken in US-Kongress oder britischem
  Parlament. 10-15 Min., Desktop oder Handy.
- **Gewählte Muster (20):** die 14 Grundmuster plus swimlane-and-step-list, contrasting-cases,
  minimal-running-example, unit-pictogram-chart (69-Punkte-Diagramm), dazu plan-before-render und
  test-with-questions-not-ratings als Prozessmuster.
- **Szenen:** 9 (Rätsel „31 zu 0 und trotzdem gescheitert“, drei Wege hinein, nur Ja oder Nein, zwei Gesetzesarten,
  wie der Bundesrat zählt, gleiche Abstimmung anderes Gesetz, Vermittlungsausschuss, Zurückweisung durch den
  Bundestag, Gesamtweg).
- **Interaktion:** eine, in Szene 6: erst Vorhersage („Version B, gleiche Abstimmung: wird es Gesetz?“), dann
  Sandkasten mit 16 Ländern (dafür / uneinig / dagegen), zwei Urteile rechnen live mit; Ziele: kleinste Änderung,
  die Version A durchbringt, und ein erfolgreicher Einspruch gegen B.

**Fragen**

1. Die Quelle lässt ein Einspruchsgesetz Gesetz werden, wenn der Bundesrat nicht binnen 14 Tagen widerspricht; laut
   Art. 77 GG muss vorher der Vermittlungsausschuss angerufen werden.
   - [ ] Route nach Grundgesetz zeichnen, mit „added“-Markierung **(Empfehlung)**
   - [ ] vereinfachte Route der Quelle, Abweichung als Fußnote
2. Länder:
   - [ ] echte Namen und Stimmgewichte, erfundene Positionen, jede Grafik mit „erfundene Abstimmung“ markiert
     **(Empfehlung)**
   - [ ] anonyme Länder („Land A, 6 Stimmen“)
3. Farben: Die Akteursfarben (Okabe-Ito: Blau, Orange, Grün, Zinnober) ähneln deutschen Parteifarben; Parteien
   kommen nicht vor.
   - [ ] beibehalten **(Plan)**
   - [ ] neutrales Schema (zwei Farbtöne plus graue Formen)
4. Analogie für die zwei Gesetzesarten („Pflicht-Mitunterschrift“ vs. „Frist, die jeder verstreichen lassen kann“):
   - [ ] keine Analogie **(Plan)**
   - [ ] begrenzte Analogie ergänzen
5. Szene 5 trägt drei verknüpfte Fakten (Blockabstimmung, uneinige Koalition enthält sich, 35 von allen 69):
   - [ ] eine Szene **(Plan)**
   - [ ] aufteilen in „Länder stimmen als Block“ und „35 von allen 69“

Weitere offene Punkte aus dem Plan (nur bei Bedarf beantworten): Brauchen Definitionen wie „Der Bundestag ist das
direkt gewählte Parlament“ eine „added“-Markierung? Die übrigen Abweichungen Quelle/GG (D1, D3-D5) sind in Plan-
Abschnitt 1.7 notiert. Die Rohnotizen für die Zusatzquellen schreibt der Rechercheblock (G8).

Notizen:

&nbsp;

---

## 3. Opportunitätskosten ([Plan](opportunity-cost/plan.md))

- **Kernaussage:** Eine Entscheidung kostet das Beste, was man stattdessen hätte tun können. Darum kann ein
  Freiticket teuer sein, die unbezahlten Stunden einer Selbstständigen sind echte Kosten, die keine Buchhaltung
  erfasst, und bereits ausgegebenes, verlorenes Geld zählt bei keiner offenen Entscheidung. Trägerbild: eine
  Weggabelung; die Kosten eines Wegs sind der Nettowert des besten anderen Wegs, versunkene Kosten liegen vor der
  Gabelung.
- **Zielleser:** Mira, 31 (erfunden), freiberufliche UX-Designerin seit drei Jahren, ohne Ökonomie-Ausbildung;
  denkt bei Kosten an Geld, das vom Konto geht; will prüfen, ob ihr Studio eine Festanstellung schlägt. ca. 10 Min.
- **Gewählte Muster (23):** die 14 Grundmuster plus find-the-representation (Gabelung), contrasting-cases,
  instances-before-the-rule, concreteness-fade, worked-example-then-faded-twin, dazu vier Prozessmuster.
- **Szenen:** 8 (Freiticket, Entscheidung als Gabelung, bester verzichteter Weg, drei Arten falsch zu zählen,
  Kosten mit und ohne Beleg, Buchgewinn vs. ökonomischer Gewinn, versunkene Kosten, Zusammenfassung).
- **Interaktion:** (1) Vorhersage zur Clapton-Freiticket-Frage von Ferraro und Taylor ($0 / $10 / $40 / $50), danach
  die Antworten von 199 Ökonomen (die gemeinte Antwort $10 wurde am seltensten gewählt). (2) Wasserfall für Miras
  Studio mit zwei Reglern (Gehalt im besten anderen Job, Wert der Selbstständigkeit); Ziel: das Break-even-Gehalt
  ($48.000) finden.

**Fragen**

1. Zielleserin:
   - [ ] Mira, Studio vs. Festanstellung **(Plan)**
   - [ ] Erstsemester, das Konzert wird der Hauptfaden
2. Konvention:
   - [ ] Hauptlinie lehrt die Netto-Konvention ($10), der Streit („jede Antwort vertretbar, gleiche Entscheidung“)
     kommt in eine Detailbox **(Plan)**
   - [ ] Hauptlinie lehrt nur die Entscheidungsregel, die Zahl ist zweitrangig
3. Einstieg:
   - [ ] echte Daten zu den Antworten der Ökonomen (2005) **(Plan)**
   - [ ] persönliche Entscheidung als Einstieg, Ökonomen in die Details
4. Währung:
   - [ ] Dollar, wie Quelle und Ferraro-Taylor-Frage **(Plan)**
   - [ ] Euro für DACH-Leser (Zahlen sind ohnehin illustrativ; die Ökonomen-Frage bliebe in Dollar)
5. Eingabefelder für eigene Umsatz- und Kostenzahlen in Szene 6:
   - [ ] behalten (zählt als Teil der zweiten Interaktion) **(Plan)**
   - [ ] streichen, nur die zwei Regler

Weitere offene Punkte aus dem Plan: Wörterbuch-Definition (P3) neben P1 zeigen oder nur eine Definition (R7)? Die
Frage nach einem Vorher-Nachher-Test mit der Ferraro-Taylor-Frage ist beantwortet: kein Vortest mit denselben Fragen,
stattdessen eine Gruppe ohne Text (README 5.4).

Notizen:

&nbsp;

---

## 4. Kanban und WIP-Limits ([Plan](kanban-wip-limits/plan.md))

- **Kernaussage:** Der Durchsatz eines Teams ist durch seinen langsamsten Schritt gedeckelt; mehr anfangen heißt
  nicht mehr fertig machen, sondern nur mehr angefangene Arbeit. Weil die mittlere Durchlaufzeit gleich angefangene
  Arbeit geteilt durch Fertigstellungen pro Woche ist (Littles Gesetz), wird der Stapel direkt zu Wartezeit. Ein
  WIP-Limit begrenzt den Stapel, und sobald es jemanden stoppt, zeigt das Board, wo der Engpass ist. (Die Quelle
  stellt Kanban und Littles Gesetz nebeneinander, verbindet sie aber nicht; diese Verbindung ist der Befund.)
- **Zielleser:** Mara, 38 (erfunden), leitet ein Software- und IT-Betriebsteam mit sechs Leuten; nutzt ein
  Spalten-Board, rund zwei Dutzend Items in Arbeit; hält WIP-Limits für Leerlauf-Erzeuger; schätzt Liefertermine
  nach Gefühl. 10-15 Min., Desktop.
- **Gewählte Muster (25):** die 14 Grundmuster plus small-multiples-shared-scale, key-frame-panels,
  slider-becomes-axis, concreteness-fade, find-the-representation, instances-before-the-rule,
  minimal-running-example, dazu vier Prozessmuster.
- **Szenen:** 10 (zwei Boards: welches liefert früher?, was zählt als WIP, mehr starten vergrößert nur den Stapel,
  Littles Gesetz, gilt auch je Spalte, Limit sagt Stopp, das Signal wandert, zu hoch wartet / zu niedrig verhungert,
  was das Gesetz nicht verspricht, ein Board, das Stopp sagen kann).
- **Interaktion:** (1) Vorhersage: zwei Boards desselben Teams (8 vs. 24 in Arbeit, beide 4 fertig pro Woche);
  Auflösung ca. 2 vs. 6 Wochen. (2) Regler für das WIP-Limit (1-30) an einem Spielzeug-Team ohne Schwankung; Ziel:
  das kleinste Limit finden, das noch 4 pro Woche schafft (6).

**Fragen**

1. Zielleserin:
   - [ ] Software-Teamleiterin, passt zum Epic/Deployment-Beispiel der Quelle **(Plan)**
   - [ ] Nicht-Software-Team (z. B. Marketing, HR); Beispiel wird erfunden und ist nicht mehr zur Quelle rückverfolgbar
2. Spielzeugmodell in Szene 8:
   - [ ] deterministisch mit scharfem Knick, markiert **(Plan)**
   - [ ] kleine Zufallssimulation (erfundene Verteilungen, Neu-starten-Knopf)
   - [ ] keine Interaktion, Kurven statisch
3. Begriff:
   - [ ] durchgehend „Epics“ wie in der Quelle **(Plan)**
   - [ ] „Items“, mit einem Hinweis, dass die Quelle Epics meint
4. Die Quelle mischt zwei Kanban-Traditionen (Kanban Guide und Kanban Method):
   - [ ] nur in einer Detailbox am Ende **(Plan)**
   - [ ] in der Hauptlinie sagen
   - [ ] weglassen
5. Länge:
   - [ ] 10 Szenen **(Plan)**
   - [ ] auf 8 kürzen (Szene 5 in 4, Szene 7 in 6)

Weitere offene Punkte aus dem Plan: Detailbox in Szene 3 mit der Stock-Flow-Forschung (nur Abstracts gelesen)
behalten oder Forschung von der Leserseite fernhalten (R6)? Der überarbeitete Fragensatz deckt die
Fehlvorstellung M4 („halbes WIP = halbe Zeit für jedes Item“) nur noch als Reservefrage ab; einwechseln, falls T2 im
Pilot zu leicht ist.

Notizen:

&nbsp;

---

## Entscheidungen des Owners (2026-12-03)

Durchgegangen wurden nur die richtungsweisenden Fragen; alle übrigen gelten wie vorbelegt (Plan bzw. Empfehlung).

- **G2 Sprache:** Englisch.
- **G3 Schrift:** eine frei lizenzierte Text-Schrift einbetten.
- **G4/G7 Testumfang:** erst Pilot mit 5 Lesern, dazu simulierte Leser; Crowd-Runde wird nach dem Pilot entschieden.
- **G8 Rechercheblock:** RB1–RB3 wie geplant.
- **G9 Pilotleser:** aus dem Umfeld des Owners.
- **G11 Gleichförmigkeit:** bewusst variieren – zwei Seiten mit Vorhersage-Prompt (Opportunitätskosten, Kanban),
  zwei ohne, dafür im Stil der Vorbilder (scheiterndes Modell, Regler, Farbbindung: Wärmepumpe, Gesetzgebung).
- **Gesetzgebung F1:** Route nach Art. 77 GG, Abweichung vom Eingabetext als „added“ markiert.
- **Zusatzbehauptungen:** vor dem Rendern belegen; was sich nicht belegen lässt, bleibt sichtbar markiert oder fällt weg.
