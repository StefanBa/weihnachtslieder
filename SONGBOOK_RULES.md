# Weihnachtslieder – Regeln zum Ergänzen neuer Lieder

Stand: 24.12.2026. Dies ist die dauerhafte Arbeitsanweisung für das Liederheft.
Website: https://weihnachtslieder-zum-mitsingen.independentlapel5.chatgpt.site
Die HTML-Datei liegt in `index.html`. Die vorhandenen Einstellungen sind
bewusst vom Nutzer eingestellte Referenzen, keine automatisch zu ersetzenden Werte.

## 1. Melodie und Gesangslage

Eine ganze Strophe bzw. den vollständigen Melodieablauf in einer verlässlichen
Notenausgabe prüfen. Wiederholungen/Refrains entsprechend ihrem tatsächlichen
Auftreten berücksichtigen; Pausen nicht als Töne behandeln. Pro Note Tonhöhe
(MIDI, C4=60), Dauer in einheitlichen Notenwerten, ggf. Bindungen erfassen.
Nicht bloss die Tonart, den höchsten Ton oder die Anzahl der Notenköpfe betrachten.
Berechnen:
- Tiefster/höchster Ton (auch kurze Extremtöne bleiben relevant).
- Dauergewichteter Mittelwert und Median sowie 10/25/75/90%-Quantile:
  Quantil = erste Tonhöhe, bei der die kumulierte klingende Dauer den
  entsprechenden Anteil der Gesamtdauer erreicht.
- Anteil der klingenden Zeit in tiefen und hohen Registern; lange Endtöne,
  wiederkehrende Phrasen und gehäufte Extremtöne besonders beachten.
- Mit bestehenden Liedern und Nutzerfeedback vergleichen. Die reale Singbarkeit
  hängt auch von Tempo, Phrasen, Atem, Text, Stimmen und individueller Lage ab.

## 2. Drei globale Stufen, pro Lied sinnvoll transponiert

Tief < Mittel < Hoch (aufsteigend, mindestens 2 Halbtöne Abstand; nach Möglichkeit 2–3).
Es geht um die tatsächlich klingende Gesangslage, nicht bloss die Griff-Tonart.
Für neue Lieder als **vorläufige Orientierung** (keine universal gültigen Grenzen):

| Modus | Dauergewichteter Median als Startziel | Angestrebte ungefähre Spitzennote |
|---|---|---|
| Tief | F4–G4 | B♭4–C5 |
| Mittel | F♯4–A4 | bevorzugt C5, D5 nur vereinzelt |
| Hoch | A4–C5 | D5–F5 |

Grosse Ambitus-Lieder können auch unterhalb dieser Medianbereiche liegen.
D5 war der ursprüngliche Richtwert; Hoch wurde am 24.12.2026 auf Nutzerwunsch
weiter angehoben. Kurze höhere Töne sind eher akzeptabel als häufige oder lang
gehaltene hohe Töne. Umgekehrt können lange, tiefe Schlussnoten einen nach oben
versetzten Tonartenentscheid rechtfertigen. Keine starre D5-Grenze für Hoch.

### Reproduzierbarer Auswahlvorschlag (Startheuristik, noch nicht nach Gesang kalibriert)

1. Alle Transpositionen der vollständigen Melodie durch die erlaubten Tonarten
   berechnen, in einer zur Gruppe passenden Oktave.
2. Je Stufe die Nähe des dauergewichteten Medians und Mittelwerts zum Zielbereich
   beurteilen. Als numerische Ausgangswerte MIDI 65/67/70 (F4/G4/B♭4) verwenden.
   Eine mögliche Rangfolge: Kosten = 1×|Median − Ziel| + 0.5×|Mittelwert −
   Ziel| + 2×dauergewichteter durchschnittlicher Abstand der Töne ausserhalb
   des Komfortfensters + 0.5×Abstand der Extremtöne ausserhalb desselben Fensters.
   Komfortfenster (MIDI): Tief 58–72, Mittel 60–74, Hoch 62–77.
   Diese Fenster sind weich; keine Stimme soll gezwungen werden, eine bestimmte
   Oktave zu singen. Auswahl anhand der Noten und Nutzerfeedback prüfen.
3. Aus den Kandidaten drei strikt steigende Lagen wählen; tiefe und hohe Töne
   nicht einzig anhand ihrer Dauer wegoptimieren. Mindestens 2 Halbtöne Abstand, bevorzugt 2–3;
   grössere Abstände sind möglich, wenn Klavier-/Capo-Vorgaben es erfordern.
4. Bei fast gleich gut singbaren Kandidaten einfachere Griffe, niedrigeres Capo
   und weniger Vorzeichen bevorzugen. Bei Konflikten entscheidet gute Singbarkeit
   innerhalb der festen Vorgaben; musikalischen Entscheid transparent machen.
5. Vorhandene manuelle Einstellungen haben Vorrang vor dem Vorschlagsverfahren.

## 3. Feste Gitarren-/Klaviervorgaben

- Klingende Dur-Tonarten: C, G, D, A, E, F, B♭, E♭ (max. 4 Kreuze, max. 3 ♭).
  Bei Moll-Tonarten Vorzeichen nach entsprechender Tonart separat prüfen;
  die aktuelle Website verwendet Dur-Grundtonarten.
- Primäre Gitarrengriffe: C-Dur, D-Dur, G-Dur, ungefähr gleich bevorzugt.
  E-Dur nur nachrangig. Capo möglichst niedrig (0–4 als Richtwert).
  Capo = Differenz in Halbtönen zwischen den Griffen und klingender Tonart.
- Piano zeigt **reale klingende Akkorde**, Gitarre zeigt **Griffe** plus Capo.
  Beispiel: Es-Dur klingend = D-Dur-Griffe mit Capo 1. Beide Instrumente können
  bei identischem globalem Modus exakt zusammen spielen.
- Auch Akkorde ausserhalb der Grundtonart transponieren (inkl. Slash-Bass,
  Moll-, Septimakkorde etc.) und musikalisch korrekt benennen.
- Vorzeichenbeschränkung betrifft die Tonart, nicht einzelne notwendige
  chromatische Zwischendominanten.

## 4. Akkorde musikalisch sinnvoll setzen

Liedtext in Strophen, Akkorde an exakter Textsilbe/Wechselstelle.
**Horizontale Akkordposition ist besonders wichtig:** Akkordsymbol direkt über
der Silbe bzw. dem Wort, auf dessen Einsatz der Wechsel fällt. Bei einer
Positionskorrektur die Akkorde und ihre Reihenfolge sowie den Liedtext
unverändert lassen; nur den jeweiligen Einfügepunkt verschieben. Explizit
zwischen Harmoniewechsel und Positionskorrektur unterscheiden. Anhand der
Melodie und Phrasen kontrollieren, auch bei langen Silben und Umbrüchen.
Harmonisch tragfähige, nicht unnötig komplizierte Begleitung wählen. Genügend
Akkordwechsel für eine lebendige Begleitung; nicht bloss einen Akkord pro Zeile.
Möglichst offene Griffe. Dominantseptakkorde nicht automatisch hinzufügen;
D7 wurde bei Stille Nacht und Leise rieselt der Schnee auf Nutzerwunsch zu D.
Manuelle Korrekturen bestehender Lieder beibehalten. Prüfe auch Wiederholungen
und gleichartige Phrasen. Nur Text/Melodie/Arrangement verwenden, deren Nutzung
für das öffentliche Liederheft zulässig ist.

## 5. Referenz: explizit abgestimmte klingende Tonarten (Version 20)

| Lied | Tief | Mittel | Hoch |
|---|---|---|---|
| O du fröhliche | C | D | F |
| Stille Nacht | F | G | C |
| Leise rieselt der Schnee | F | G | B♭ |
| Herbei, o ihr Gläubigen | E♭ | F | A |
| Joy to the World | B♭ | C | E |
| O Holy Night | G | B♭ | C |

O Holy Night: traditionelle gemeinfreie Melodie, englischer Text von Dwight; eigene Begleitung, zwei Strophen. Referenz-Melodie C4–E5 in C, dauergewichteter Median ungefähr A4. Breiter Ambitus, deshalb G/B♭/C trotz allgemeiner hoher Ziele. Die Einspielung von Lauren Daigle war stilistischer Bezug, keine Transkription.

## 6. Technische Integration und Qualitätssicherung

In `index.html` den neuen Eintrag in `songs` und in jeder der drei
`presets`-Listen an derselben Position ergänzen. Datenform eines Presets:
`[Gitarrengriff-Tonart, Capo-Bund, klingender Grundton, Spitzennote]`.
`songs.shapes` bezeichnet die ursprüngliche Griff-Tonart der notierten
Akkorde; `shiftChord` transponiert von dieser Tonart auf den Modus.
Verifizierte Vorzeichen, Tonart und Capo in allen Stufen kontrollieren.
Für jeden Akkord prüfen: MIDI-Tonklasse Gitarrengriff + Capo = Piano-Akkord.
Akkordpositionen, Liedauswahl, Piano/Gitarre-Wechsel, Akkorde aus und beide
Schriftgrössen auf dem Handy prüfen. Keine zusätzliche Fussleiste einführen.
Bestehende Navigation, Layout und öffentliche URL erhalten. Nach Veröffentlichung
die neuen Tonarten mitteilen und musikalische Annahmen/Unsicherheiten nennen.

Standardwerte für neue Sitzungen: Mittel, Gitarren-/Capo-Modus, Akkorde aus,
kleine Schrift. Manuell geänderte Einstellungen danach lokal merken.
Liedauswahl als gut sichtbarer grüner Button mit eigener nummerierter Übersicht; aktuelles Lied dezent hervorheben.

## Weitere Referenzlieder (24.12.2026)

| Lied | Tief | Mittel | Hoch | Referenzmelodie, grobe Dauer-Median-/Ambitusanalyse |
|---|---|---|---|---|
| Tochter Zion | B♭ | C | F | Es-Dur: As4, D4–Es5 |
| Kommet, ihr Hirten | C | D | G | F-Dur: A4, C4–D5 |
| Es ist ein Ros entsprungen | C | D | G | F-Dur: A4, C4–D5 |
| O Tannenbaum | C | D | G | F-Dur: A4, C4–D5 |
| Ihr Kinderlein kommet | C | D | E | C-Dur: F4, C4–C5 |

Die Notenwerte wurden anhand der herkömmlichen Melodie grob gewichtet;
die Tonarten sind Startwerte für den gemeinsamen Gesang. Begleitakkorde
sind vereinfachte traditionelle Harmonien, keine Wiedergabe moderner Aufnahmen.

Druckansicht: Nicht klebender einzelner Druckbutton ganz unten für Gesang.
Nur Liedtext, keine Akkorde/Capos, unabhängig von Einstellungen. Das PDF
Weihnachtslieder-A5-Broschuere.pdf ist bereits für ein A5-Heft auf
A4 quer ausgeschossen: zwei A5-Seiten pro A4-Druckseite, Papier doppelseitig
an der kurzen Kante wenden und mittig falten. PDF-Voreinstellungen für
Duplex an kurzer Kante und keine Skalierung setzen (Drucker/Viewer kann sie
ignorieren). Bei jeder Änderung an Titeln, Liedreihenfolge oder Liedtexten
generate-booklet.py ausführen, das PDF und den HTML-Druckfallback
aus denselben Song-Daten generiert. Seitenzahlen ab Titelblatt, Titelblatt,
Inhaltsverzeichnis, Rückseite, monochrome feine Ornamente; Strophen nicht
teilen und Gesamtseitenzahl auf ein Vielfaches von vier auffüllen.
Akkorde und Stimmlagen für die Webansicht bleiben unverändert.

### Manuelle Harmoniekontrolle: Es ist ein Ros entsprungen
- Vergleichsquelle: Michael Praetorius, historischer Satz, Ausgabe Ivor Atkins (Novello, 1900), Sibley Music Library, https://hdl.handle.net/1802/19757 (gemeinfrei).
- Einfache Dreiklänge statt vollständigem vierstimmigem Satz/Umkehrungen: Wechsel auf Silben, Strophen musikalisch beibehalten. In G-Griffform insbesondere G–C–G–D–Em in der Anfangsphrase und die Zwischendominante A vor der D-Kadenz bei «Blümlein bracht». Gegriffene und klingende Tonarten bleiben wie bisher.

- Anzeige, Liedauswahl und Druckreihenfolge folgen der dramaturgischen Singreihenfolge in preferredSongOrder (bekannte Lieder zuerst, Stille Nacht zuletzt) und sind durchgehend ab 1 nummeriert. Die internen ursprünglichen Song-Indizes für Presets und Chord-Rendering bleiben von der Anzeige-Sortierung unabhängig.

### Manuelle Singlagen-Korrektur (24.12.2026)
- Mittel nach Nutzerfeedback gezielt um zwei Halbtöne gesenkt bei Joy to the World, Stille Nacht, Tochter Zion, Kommet ihr Hirten, Es ist ein Ros entsprungen und O Tannenbaum. Die oft hohen D5-Töne sollen im Mittelmodus nicht die Regel sein. D5 nur bei wenigen, seltenen Spitzen bzw. wenn ein weiteres Absenken den tiefen Bereich zu unbequem machen würde. Tief bei diesen Liedern entsprechend nach unten angepasst, damit alle drei Stufen unterschiedlich bleiben; Hoch unverändert. Dies ist eine Nutzerkalibrierung, keine erneute vollständige Notenwertanalyse.

### Einheitliche Strophen-Harmonik

Bei strophischen Liedern gilt grundsätzlich das Akkordschema der ersten Strophe für jede weitere Strophe: gleiche harmonische Abfolge, gleiche musikalische Wechselzeitpunkte. Akkordmarker jeweils an den Anfang der tatsächlich gesungenen Silbe setzen (auch mitten im Wort), nicht mechanisch nach Zeichenposition oder Wortanzahl kopieren. Auftakte, unterschiedlich verteilte Silben und Melismen berücksichtigen. Bei jeder Änderung alle Strophen vergleichen; bewusst abweichende Harmonisierungen sind seltene Ausnahmen und müssen musikalisch begründet sein. Explizite Korrekturen des Benutzers haben Vorrang.

### Korrekturen: Tochter Zion und Es ist ein Ros entsprungen
- Tochter Zion: Harmonik anhand des gemeinfreien Chorsatzes „Des Herren Einzug“, Chorbuch des Sängerhain, Bd. 2, Ausgabe B, Essen: G. D. Baedeker [1899], Nr. 219 (S. 325–326), abgeglichen (IMSLP #156650, https://imslp.org/wiki/Judas_Maccabaeus,_HWV_63_(Handel,_George_Frideric)). Für Gitarrenbegleitung reduziert; Harmoniewechsel auf Phrasensilben. Keine aufeinanderfolgenden oder freistehenden Akkordmarker verwenden, da sie die Zeilenformatierung stören. Bei Melismen vereinfacht auf die nächste sinnvoll platzierbare Silbe wechseln. Die Nutzerkorrekturen (kein erstes F in Zeile 2, Am auf „nig“ in C-Dur) bleiben erhalten.
- Es ist ein Ros entsprungen: Es-Dur im Mittel auf Nutzerwunsch durch D-Dur ersetzt (D-Griffe ohne Capo); Tief C-Dur, Hoch weiterhin G-Dur. Es-Dur bei ähnlich gut singbaren Alternativen nachrangig behandeln.

- Tochter Zion: nach Nutzerfeedback G statt G7, Dm auf „kommt“, kein zusätzliches Am auf „kommt“ oder „zu“ (in C-Dur). Keine leeren Akkordsegmente.

### Neues Lied: Macht hoch die Tür
- Traditioneller Text (Georg Weissel, 1623 / 1642; gemeinfreie historische Ausgabe 1706: https://de.wikisource.org/wiki/Macht_hoch_die_T%C3%BCr), fünf Strophen in heutiger Schreibweise.
- Harmonische Grundlage: „MACHT HOCH DIE THÜR“, Common Service Book of the Lutheran Church (1917), Nr. 7, S. 8, nach Freylinghausens Gesangbuch (Halle 1704), gemeinfrei: https://hymnary.org/hymn/LHTC1918/page/333 . Vierstimmigen Satz auf die wesentlichen Harmonie-/Basswechsel reduziert; Melismen vereinfacht.
- Tief C (C-Griffe, Capo 0, A4), Mittel D (D-Griffe, Capo 0, H4), Hoch F (D-Griffe, Capo 3, D5). Startwerte anhand der historischen Melodie und bisheriger Nutzerpräferenzen; weitere Kalibrierung beim Singen möglich.

### Abstand der Stimmlagen
- Für jedes Lied müssen die klingenden Tonarten eindeutig verschieden sein und die tatsächlichen Gesangslagen mindestens zwei Halbtöne auseinanderliegen. Gitarrengriffe dürfen identisch sein, falls sich der Capo entsprechend ändert. Piano und Gitarrengriffe plus Capo müssen stets übereinstimmen.
- 24.12.2026: O Holy Night tief G statt A; Kommet ihr Hirten und O Tannenbaum tief C, mittel D statt D/Es. Hoch überall unverändert. Die neuen Tonarten sind eine Nutzerkalibrierung anhand der vorhandenen Ambitusdaten.

### Schneefall-Performance (25.12.2026)
- Die Kristalle als gemeinsames, vorgerendertes PNG-Sprite (Generator: generate-snow-sprites.py) verwenden. Keine pro Flocke animierten SVG-Unterelemente oder Live-Blur-/Schattenfilter.
- Mobile/Touch-Geräte: 54 normale Flocken, höchstens 86 im Sturm; Sturmphysik max. ca. 30 Updates/s. Vier Tiefenebenen, hinten vorberechnete Unschärfe.
- Hintergrundtab oder gesperrtes Display: Animationen, Zufallstimer und Effekte vollständig aufräumen; beim Zurückkehren den vorher gewählten Schneefall neu starten. Langdruck und alle zehn Gags bleiben erhalten.
- Bei neuen Gags laufende Animationen zeitlich begrenzen und bei Ausschalten/Hintergrund zuverlässig beenden; keine dauerhafte Zusatzlast.
- Snow toggle: separate the on/off preference from suspended rendering. Use native click for toggling; pointer events only for long press. Reset hold timers and state on visibility/page lifecycle changes; the first tap after wake must work without a matching pointerdown.
