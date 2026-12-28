# Weihnachtslieder – verbindliche musikalische und technische Regeln

Stand: 28.12.2026. Diese Datei ist die aktuelle Arbeitsanweisung. Bei neuen
Liedern und Korrekturen hat sie Vorrang vor früheren Notizen. Die ursprünglichen
Entscheide und Quellen stehen in [SONGBOOK_HISTORY.md](SONGBOOK_HISTORY.md);
der ehemalige violette Vergleichssatz liegt in [HISTORICAL_HARMONIES.json](HISTORICAL_HARMONIES.json)
(nicht Teil der Website, keine vollständige vierstimmige Transkription).

## 1. Gesangslage und Tonart

- Eine einzige klingende Tonart pro Lied für alle Sängerinnen, Sänger und Instrumente.
  Keine globalen Tief-/Mittel-/Hoch-Stufen mehr. Bestehende, gesanglich erprobte
  Tonarten nicht ohne Nutzerwunsch verändern.
- Die gesamte Melodie aus einer zulässigen, möglichst historischen Notenausgabe
  untersuchen, einschliesslich Wiederholungen und Refrain. Tonhöhe und Tondauer
  erfassen, tiefste/höchste Töne und dauergewichteten Median/Mittelwert sowie
  10/25/75/90%-Quantile vergleichen. Pausen nicht mitzählen.
- Häufige oder lang gehaltene hohe Töne sind wesentlich ungünstiger als
  vereinzelte tiefe Töne. Richtwert für Spitzentöne B♭4–C5, D5 höchstens vereinzelt;
  bei breiter Melodie auch tiefer. Keine starre Grenzregel: reales Gruppensingen
  und Nutzerfeedback haben Vorrang.
- Als Startheuristik mehrere Transpositionen vergleichen: Nähe des
  dauergewichteten Medians zu F♯4–G4, Dauer oberhalb des Komfortbereichs besonders
  gewichten; tiefere Ausnahmen eher akzeptieren. Auch tiefe Schlussnoten und
  Atem/Phrasen berücksichtigen. Keine automatische Änderung bestehender Lieder.
- Klavierfreundliche Tonarten mit höchstens vier Kreuzen und drei b; Es-Dur
  lieber vermeiden, sofern eine gleich gut singbare Alternative besteht.

## 2. Gemeinsame Akkordbasis und Gitarrengriffe

- In `index.html` definiert `songs` die klingenden Akkorde und Textanker.
  `key` = klingende Dur-Tonart, `shapes` = Gitarrengriff-Tonart, `capo` = Bund.
  In der Gitarrenfassung dieselbe klingende Tonart, keine zweite unabhängige
  Harmoniefassung. Capo = klingender Grundton minus Griffgrundton (mod 12).
- Offene C-, D- und G-Dur-Griffe bevorzugen; E und A nachrangig. Auf Wunsch
  überall Capo verwenden, sofern sinnvoll spielbar (aktuell Bünde 2–5).
- `guitarChord` transponiert alle klingenden Akkordwurzeln und Slash-Bässe um
  minus Capo; `simplifyGuitarChord` erhält nur echte Terzbässe (z.B. C/E,
  G/B, D/F#, Am/C). Andere Bässe werden weggelassen; Akkordqualität bleibt.
- `guitarEvents` reduziert generisch kurze Durchgangsakkorde in dichten Zeilen,
  ohne neue Harmonien zu erfinden. Erste und letzte Harmonie, tragende
  Terzbässe zwischen verschiedenen Harmonien sowie wichtige Dominanten und
  Auflösungen beibehalten. Bei A–B–A nur identische Aussengriffe, bei
  A–B–C–B–A nur den wiederholten kurzen Terzbass des Rückwegs entfernen.
  Schnelle Binnenmelismen: erster Akkord der Silbe; Ausnahme abschliessender
  Quartvorhalt mit anschliessender Durauflösung (beide anzeigen).
  Silbenlänge ist nur eine Näherung für Dauer – Resultat musikalisch kontrollieren.
- Derselbe JS-Algorithmus gilt für Website und Gitarren-PDF. Nicht
  individuell nach Lied Gitarrentabellen pflegen.

## 3. Akkorde, Silben und historische Sätze

- Historische vierstimmige Noten als Grundlage verwenden, wenn vorhanden
  und für die Nutzung zulässig. Nicht jeden Durchgangston zu einem neuen
  Akkord machen. Markante Bassbewegungen, Dominanten, Mollwechsel und
  Vorhalte beibehalten; einfache, schöne und musikalisch tragfähige Begleitung.
- Akkord direkt vor dem Textzeichen der tatsächlichen Wechselsilbe schreiben:
  `[C]Text [G]wei[C]ter`. Bei rein horizontalen Korrekturen keine
  Harmonien, Textzeichen oder Akkordreihenfolge verändern. Entsprechende
  Silben in allen Strophen identisch harmonisieren. Refrain-Wiederholungen
  ebenfalls prüfen. Nicht unnötig Septakkorde hinzufügen.
- Zwei schnelle Harmonien auf derselben Silbe intern mit `→` trennen,
  z.B. `[G4→G]Gott`. Die Silbe beginnt unter dem ersten Akkord; weitere Akkorde stehen mit demselben Mindestabstand rechts davon. Anzeige und Druck ohne Pfeil, Komma oder liedbezogene Sonderformatierung.
  4 bedeutet sus4, ohne Terz; Auflösung erst im nachfolgenden Durakkord.
- Sichtbare Akkordnamen mit Mindestabstand, kein zusätzlicher Mindestabstand zwischen Textsilben; nur tatsächlich benötigter Platz für benachbarte Akkordnamen. Text möglichst nur zwischen
  Wörtern umbrechen. Ausgeblendete Akkorde dürfen keinen Platz beanspruchen.
  Nutzerkorrekturen der normalen Fassung haben Vorrang gegenüber dem
  historischen Archiv. Keine violette Version mehr in der Oberfläche.
- Quellen und begründete Änderungen im Verlauf dokumentieren. Nur
  nutzerbereitgestellte oder eindeutig zulässig nutzbare musikalische
  Vorlagen und Texte verwenden; keine geschützten fremden Arrangements
  nachbauen.

## 4. Aktuell abgestimmte Tonarten und Reihenfolge

| Nr. | Lied | Klingend | Gitarrengriffe | Capo |
|---:|---|---|---|---:|
| 1 | O du fröhliche | C | G | 5 |
| 2 | Leise rieselt der Schnee | F | D | 3 |
| 3 | O Tannenbaum | C | G | 5 |
| 4 | Ihr Kinderlein kommet | B♭ | G | 3 |
| 5 | Joy to the World | B♭ | G | 3 |
| 6 | Der Heiland ist geboren | C | G | 5 |
| 7 | Kommet, ihr Hirten | C | G | 5 |
| 8 | Tochter Zion | C | G | 5 |
| 9 | Macht hoch die Tür | C | G | 5 |
| 10 | Herbei, o ihr Gläubigen | E | D | 2 |
| 11 | Es ist ein Ros entsprungen | C | G | 5 |
| 12 | Stille Nacht | F | C | 5 |

Die bewusst gewählte Liedreihenfolge ist in `preferredSongOrder` hinterlegt.
Liedliste, Website und Druck verwenden dieselbe Reihenfolge und Nummerierung.

## 5. Website und Druck

- Standard: Akkorde aus, Klavier als bevorzugtes Instrument, kleine Schrift.
  Akkordschalter im Liedwahlmenü wirkt sofort; Hintergrund bleibt gegen
  Benutzerscrollen gesperrt, sichtbarer Textanker wird möglichst gehalten.
  Instrumentenschalter nur bei sichtbaren Akkorden, kurzes/gewöhnliches
  Loslassen wechselt Klavier/Gitarre. Gitarre blau; Capo am Liedtitel.
- Drei feste schwebende Knöpfe: Liedauswahl, Brille, Neige surprise.
  Schnee-Zufallsgags nur bei aktivem Schnee, Langdruck auf Flocke nur bei
  sichtbaren Akkorden. Keine Änderungen am Schneefall ohne Nutzerwunsch.
- Drei schwarzweissoptimierte Druck-PDFs (Gesang, Klavier, Gitarre), A4 quer
  zwei fortlaufende A5-Hochformatseiten pro Blatt, einseitig zu heften.
  Titelseite mit Elch passend zur Version, QR-Code zu
  https://stefanba.github.io/weihnachtslieder/ und Erklärung der drei Symbole.
  Druck unabhängig von Browser-Einstellungen; Klavier mit klingenden Akkorden,
  Gitarre mit Griffen und Capo, Gesang ohne Akkorde.
- Nach musikalischen Änderungen `python generate-booklet.py`
  ausführen; synchronisiert alle PDFs und die HTML-Druckfassung.
  Lieddaten, Textanker, Capo-Transposition, Strophen, Ansicht ohne/mit
  Akkorden, Leseposition, Menü, sowie Seitenumbrüche prüfen.
- Öffentliche Website und GitHub-Version sollen denselben finalen Stand
  enthalten. GitHub: https://github.com/StefanBa/weihnachtslieder.
