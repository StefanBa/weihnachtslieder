# Weihnachtslieder – Regeln zum Ergänzen neuer Lieder

## Aktueller verbindlicher Stand (25.12.2026)

- Gags sind zum Teilen vorübergehend deaktiviert: `snowSurprisesEnabled=false` in dist/index.html blockiert Zufallsgags und Langdruck-Gags. Alle zehn bleiben vollständig erhalten; mit `true` wieder aktivieren. Sanfter Schneefall weiterhin verfügbar.
- Keine Navigationsleiste. Drei runde, schwebende Knöpfe rechts unten (von oben: Liedauswahl, Brille für Schriftgrösse, Schneeflocke). Ein Akkordschalter links im Kopf der Liedauswahl, Titel zentriert, Schliessen-X rechts. Wenn Akkorde aktiv, erscheint oberhalb der drei schwebenden Knöpfe ein Instrumentenschalter (Icon des aktiven Instruments, Klick wechselt zwischen Klavier und Gitarre; zuletzt gewähltes Instrument merken, standardmässig Klavier mit weissem Hintergrund, Gitarre blau); nur im Gitarrenmodus erscheint der Capo als kleine Markierung neben jedem Liedtitel (bei Bedarf umgebrochen), blau bei Capo > 0, sonst dezent «Ohne Capo»; Die Brille schaltet die Leseschrift zwischen 1.125rem und 1.6875rem um, standardmässig klein. Beide Einstellungen lokal merken, Druck unverändert.
- Eine einzige feste Gesangslage für Klavier und Gitarre. Keine Tief-/Mittel-/Hoch-Auswahl. Alle Lieder nach Praxistest am 25.12.2026 einen Ganzton tiefer, O du fröhliche und Ihr Kinderlein kommet eine grosse Terz tiefer; längere hohe Passagen wiegen schwerer als gelegentliche tiefe Noten. Höchster Ton möglichst Bb4–C5, auch tiefere Spitzen sind sinnvoll.
- Bevorzugte offene Gitarrentonarten: C, D, G; E/A nur bei Bedarf. Neue klingende Tonarten: O du fröhliche, Ihr Kinderlein kommet, Joy to the World Bb (G-Griffe, Capo 3); Leise rieselt der Schnee, Stille Nacht F (D-Griffe, Capo 3); Herbei, o ihr Gläubigen E (D-Griffe, Capo 2); Tochter Zion und übrige C. Maximal vier Kreuze, drei b. Klavier und Gitarre klingen in exakt gleicher Tonart.
- Akkorde direkt im Lieddatensatz in der festen klingenden Tonart speichern; key bezeichnet die klingende Tonart, shapes die Griff-Tonart, capo die Bundnummer (0 = ohne). guitarChord/chordMode transponieren ausschliesslich Darstellung der Griffakkorde inklusive Slash-Bass. Kein separates Preset-Array mehr.
- Druck: genau ein schwarzweissoptimiertes A5-Liederheft auf einseitigem A4 quer (2 auf 1, fortlaufende Seiten), mit klingenden Klavierakkorden (keine Capo-Hinweise), unabhängig von Anzeigeeinstellungen. Titelblatt enthält einen schwarzweissen QR-Code (36 mm inkl. Ruhezone) zur öffentlichen Website. Nach jeder musikalischen Änderung generate-booklet.py ausführen.
- O Holy Night entfernt. Der Heiland ist geboren ergänzt (traditionelle Fassung, Textgrundlage Wilhelm Pailler, Weihnachtlieder und Krippenspiele aus Oberösterreich und Tirol, 1881, S. 58; modernisierte Schreibweise; eigenständige, kirchenmusikalisch orientierte Begleitung in C-Dur (ursprünglich D-Dur) mit Basswechseln; auf die traditionelle Melodie bezogen, nicht der exakte vierstimmige RG-416-Satz. Die ersten drei Phrasen schliessen auf der Dominante, erst der letzte Refrain auf der Tonika. Alle Strophen verwenden dasselbe Akkordmuster; Akzentstellen an die Silben angepasst. Bei verfügbarer historischer bzw. nutzerbereitgestellter Notenausgabe nochmals prüfen).

Die nachfolgenden historischen Regeln dokumentieren die frühere Entwicklung. Die aktuellen Vorgaben oben haben Vorrang, insbesondere bei Stimmlagen und Capo.

Stand: 24.12.2026. Dies ist die dauerhafte Arbeitsanweisung für das Liederheft.
Website: https://weihnachtslieder-zum-mitsingen.independentlapel5.chatgpt.site
Die HTML-Datei liegt in `dist/index.html`. Die vorhandenen Einstellungen sind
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

In `dist/index.html` den neuen Eintrag in `songs` und in jeder der drei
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

Druckansicht: Nicht klebender runder Druckbutton (nur Druckersymbol) ganz unten, mit Akkorden,
unabhängig von Anzeigeeinstellungen. Das PDF (historischer Dateiname
dist/Weihnachtslieder-A5-Broschuere.pdf) druckt zwei fortlaufende A5-Hochseiten
pro A4-Querblatt: einseitig, mittig schneiden, stapeln und oben links heften.
PDF-Voreinstellungen: Simplex und keine Skalierung (Drucker/Viewer kann sie ignorieren).
Bei Änderungen an Titeln, Liedreihenfolge, Akkorden oder Liedtexten
scripts/generate-booklet.py ausführen, das PDF und HTML-Druckfallback generiert.
Minimales Titelblatt nur mit Titel, grossem singendem Elch, QR-Code und kleinem Online-Hinweis, Inhaltsverzeichnis, monochrome feine Ornamente,
Strophen nicht teilen. Nur bei ungerader Seitenzahl eine Leerseite am Schluss;
keine dekorative Rückseite. Webansicht unverändert. Bei der Reihenfolge darauf achten, dass «Der Heiland ist geboren» (Nr. 6) und möglichst auch andere zweiseitige Lieder auf einem A4-Blatt stehen.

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
- Die Kristalle als gemeinsames, vorgerendertes PNG-Sprite (Generator: scripts/generate-snow-sprites.py) verwenden. Keine pro Flocke animierten SVG-Unterelemente oder Live-Blur-/Schattenfilter.
- Mobile/Touch-Geräte: 54 normale Flocken, höchstens 86 im Sturm; Sturmphysik bis ca. 60 Updates/s während der kurzen Sturmphase; Buchstabengeometrie nur im sichtbaren Bereich und vor DOM-Änderungen messen. Vier Tiefenebenen, hinten vorberechnete Unschärfe.
- Hintergrundtab oder gesperrtes Display: Animationen, Zufallstimer und Effekte vollständig aufräumen; beim Zurückkehren den vorher gewählten Schneefall neu starten. Langdruck und alle zehn Gags bleiben erhalten.
- Bei neuen Gags laufende Animationen zeitlich begrenzen und bei Ausschalten/Hintergrund zuverlässig beenden; keine dauerhafte Zusatzlast.
- Snow toggle: separate the on/off preference from suspended rendering. Tap via pointerup with native click fallback and duplicate-click suppression; hold threshold 550 ms, movement tolerance 22 px. Reset gestures on visibility/page lifecycle changes. The first tap after wake must work without a matching pointerdown. No snow gag may depend on the removed navbar; icicles hang from the actual visible titlebar bottom. The titlebar is sticky, shrinks to 48 px when scrolling and expands at the top; reserve a constant header footprint to avoid scroll jumps.

### Aktuelles Drucklayout und GitHub (26.12.2026)
- Klingende Tonart aus `song.key` immer im Liedtitel der Webansicht und in sämtlichen Druckfassungen anzeigen; bei Gitarrenakkorden zusätzlich Capo. Akkordanzeige und Gitarrengriffe ändern die klingende Tonart nicht.
- Drei unabhängige PDF-Druckfassungen: Gesang ohne Akkorde, Klavier mit klingenden Akkorden, Gitarre mit transponierten Griffen und Capo. Alle 2 A5-Hochseiten auf 1 A4-Querblatt, einseitig, gleiche Liedreihenfolge. Titelblatt trägt die Versionsbezeichnung und den passenden singenden / klavierspielenden / gitarrespielenden Elch. Alle QR-Codes zeigen auf https://stefanba.github.io/weihnachtslieder/ .
- `python scripts/generate-booklet.py` regeneriert alle drei PDFs und den Klavier-HTML-Druckfallback. Der historische PDF-Dateiname bleibt für Klavier bestehen, um ältere Links nicht zu brechen. Nach Änderungen auch die GitHub-Pages-Dateien im Repository StefanBa/weihnachtslieder aktualisieren, inklusive PDFs und Bilddateien.
- Der Heiland ist geboren: nach Nutzerkorrektur (26.12.2026) in jeder dritten Strophenzeile Schluss auf C statt G (z. B. auf «ren» von «verloren»); übrige Harmonie unverändert.
- Der Heiland ist geboren: im ersten Refrain (Zeile 5 und 6 aller Strophen) Dm statt G7 auf «i» in «Christen» und «in» vor «dem Stall»; C/E auf «-ten» und «dem» bleibt.
- Der Heiland ist geboren: alle G7 in den letzten beiden Zeilen jeder Strophe ersatzlos entfernt (F auf «Christen» bleibt, F auf «lein» in der Schlusszeile ebenfalls entfernt; C auf «all» und «Stall» bleiben).
- Der Heiland ist geboren: C im zweiten Refrain auf «euch» statt auf «Freut»; in der letzten Zeile G auf «dem» vor C auf «Stall».
- 26.12.2026: Tochter Zion um einen Ganzton angehoben (C-Dur, C-Griffe, Capo 0, Spitze C5); akkordgenaue Transposition inklusive Basswechseln. Der Heiland ist geboren: auch erste Zeile jeder Strophe schliesst auf C statt G.
- Macht hoch die Tür: Nutzervereinfachung (26.12.2026) in allen Strophen: erste Zeile C–G, zweite F–C–G7–C, dritte G auf «ler» von «aller» (musikalisch entsprechender Wechsel in weiteren Strophen) gestrichen.
- Herbei, o ihr Gläubigen: am 26.12.2026 wieder um einen Ganzton erhöht, E-Dur, D-Griffe mit Capo 2, höchster Ton B4; ursprüngliche Akkordwechsel und Bassnoten beibehalten.
- 26.12.2026: Gitarrenmodus öfter mit Capo für helleren Klang, unabhängig von klingender Tonart. Heiland, Es ist ein Ros und O Tannenbaum (C-Dur) nun G-Griffe/Capo 5; Kommet ihr Hirten (C-Dur) G-Griffe/Capo 5 (auf Nutzerwunsch statt A-Griffe/Capo 3). Tochter Zion und Macht hoch die Tür bleiben in C ohne Capo, wegen der komplexeren Harmonien. Klavierakkorde und Gesangslage unverändert.


### Abgleich mit fotografiertem Kirchengesangbuch (26.12.2026)
- Quelle: vom Nutzer bereitgestellte Fotos, Gesangbuch-Nr. 2, 4, 13, 14, 16, 17, 21. Handharmonien und schriftlicher Satz verglichen, reduzierte Begleitung beibehalten; keine vollständige diplomatische Transkription. Klingende Tonarten, Capo und Texte unverändert.
- Nr. 2 / Macht hoch die Tür: vor allem zweite Hälfte des fotografierten F-Dur-Satzes gelesen und auf C-Dur reduziert. Zeile 6: C/F/C/F/C/F/G7/C statt fremder Gm-/A7-/A-Dur-Ausweichungen. Zeile 7: C/F/C/Dm/C/G; Schlusszeile C/F/C/G/C (G bereits auf «reich», kein erneuter Akkord auf «von»). Musikalisch analoge Silben in allen Strophen. Nutzervereinfachung der ersten drei Zeilen beibehalten.
- Nr. 13 / Der Heiland ist geboren: Handschrift D-Dur auf C transponiert. G auf «dich» und «al-» statt Dm; C auf «Christen» bzw. «E-» statt C/E in den ersten vier Zeilen. Im ersten Refrain C schon auf «euch», im zweiten G auf «her» statt Dm; die vom Nutzer festgelegten Dm-/C/E-Wechsel auf «Christen» und «in dem» im ersten Refrain beibehalten. Liedtext dieses Fotos hat andere Strophenvarianten; keine Textänderung.
- Nr. 17 / Kommet, ihr Hirten: Schlussruf nach den handschriftlichen Akkorden auf G–C–G–C in klingendem C-Dur vereinheitlicht (vorher C–G–C). Erster Teil unverändert.
- Nr. 4 / Tochter Zion, Nr. 14 / Es ist ein Ros, Nr. 16 / Herbei, o ihr Gläubigen, Nr. 21 / Stille Nacht: keine klar nötige Änderung in der beabsichtigten vereinfachten Begleitung festgestellt. Beim Ros bestätigt das Auflösungszeichen den bereits auf «-lein» platzierten D-Akkord vor G. Die dichteren Chorsätze nicht mechanisch als zusätzliche Gitarrenakkorde übernehmen.

- Schneefall (26.12.2026): sechs Tiefenebenen (near/front/back/far/deep/horizon). Neue hinterste Ebenen kleiner, blasser, stärker vorgerendert verschwommen, langsamer; vier Hintergrundebenen in einem gemeinsamen fixierten Container. Partikelbudget bleibt gleich: 54 mobil bzw. 90 Desktop normal, 86 mobil bzw. 141 Desktop im Sturm. Alle Hintergründe ohne individuellen Spin, ein gemeinsamer PNG-Atlas mit sechs Reihen; kein Laufzeit-Blur. Sturmraten sinken pro Tiefe, der Lifecycle schaltet alle sechs Ebenen zuverlässig ab. Gag-Freigabe unverändert.

- 27.12.2026: Alle zehn Schneegags wieder aktiv; Zufall nur bei Schneefall, Langdruck (550 ms) schaltet bei Bedarf Schnee an und durchläuft die zehn Gags in fester Reihenfolge. Wichtel ersetzt durch Geissbock, der bis zu zehn sichtbare Buchstaben einer Liedzeile nacheinander frisst (auch ohne Akkorde); nach dem Abgang blenden sie wieder ein. Cleanup bei Schneestopp, neuem Gag, Scrollen/Resize, Layoutwechsel und Hintergrundtab stellt den Originaltext vollständig wieder her. Keine zusätzlichen Flocken.


### Gesangbuchtonarten (violetter Klaviermodus)
- Langer Druck (600 ms, Umschaltung bereits während des Haltens) auf dem Klavierbutton schaltet zwischen Heft- und Gesangbuchtonarten. Kurzdruck wechselt zum normalen Gitarrenmodus und beendet den Sondermodus. Gitarre hat keinen Sondermodus; beim Ausblenden der Akkorde wird er ebenfalls beendet.
- Nur die sieben fotografierten Lieder sind betroffen (Heiland D, Hirten G, Tochter Zion Es, Macht hoch die Tür F, Herbei A, Ros F, Stille Nacht C); violetter Tonarttext und violette Liedauswahlmarkierung. Die übrigen Lieder behalten ihre klingende Tonart.
- Ausschliesslich Transposition bestehender Akkordwurzeln und Slash-Bässe, unveränderte Akkordtypen, Silbenpositionen, Strophen, Datenbasis, Gitarrengriffe und Druck-PDFs. Keine vierstimmige Analyse oder neuen Harmonien.

### Wiederherstellung des ersten violetten Detailmodus (27.12.2026)
- Ersetzt den reinen Gesangbuchtonartmodus: Nur Herbei, o ihr Gläubigen (E-Dur) und Der Heiland ist geboren (C-Dur) zeigen das unveränderte erste Detail-Overlay aus Git-Version 0ad2cb7. Keine Transposition, keine Änderung der normalen Begleitung oder PDFs.
- Geänderte, hinzugefügte und verschobene Akkorde werden durch Vergleich der Akkordbezeichnungen an identischen Textpositionen violett markiert. Unveränderte Akkorde behalten ihre normale Farbe. Die beiden Lieder sind auch im Auswahlmenü violett.
- 600 ms Langdruck auf dem Klavierbutton toggelt den Modus, Kurzdruck wechselt zu normaler Gitarre. Kein Detailmodus für Gitarre. Vorläufige handschriftlich gestützte Harmonieanalyse, nicht vollständiger vierstimmiger Satz.

- Herbei, o ihr Gläubigen: normaler Modus, zweite Zeile: B erst auf «ret» von «triumphieret» (entsprechend «ren» und «re» in den Folgestrophen); violettes Overlay unverändert.

- Herbei, o ihr Gläubigen: normaler Modus, vierte Zeile: B statt A auf «Kind» (entsprechend «Gott» in Strophe 2 und 3); Detailmodus unverändert.

- Herbei, o ihr Gläubigen: normaler Modus, vorletzte Zeile: A/C# statt C#m auf «ten», alle Strophen.

- Herbei, o ihr Gläubigen: normaler Modus, Schlusszeile E/B auf «Kö», B7 auf «nig», E auf «Herrn», alle Strophen.

### Erweiterung des ersten violetten Klaviermodus
- Zusätzlich vier Lieder (Tochter Zion, Macht hoch die Tür, Es ist ein Ros entsprungen, Stille Nacht); sechs markierte Lieder insgesamt. Normale Daten und Druckfassungen bleiben unverändert.
- Tochter Zion: ausgewählte Akkorde und Basswechsel aus der früheren Detailanalyse (Foto Nr. 4, Es nach C; Git 8942f01). Mehrere schnelle Durchgangsakkorde ausgelassen, komplexe Dominantklänge teilweise als funktionale Septakkorde reduziert. Unter anderem C/E–Bdim/D, G7/F–G7/B, verminderte Zwischendominante zur Mollparallele, Am7/G und G/D; keine vollständige Rekonstruktion.
- Macht hoch die Tür: Foto Nr. 2 (F nach C), besonders erster Satz mit F, C, G/B, Am und C/E sowie dritte Zeile mit D7/C und G/B; Strophen an analoge Silben angepasst.
- Es ist ein Ros entsprungen: Foto Nr. 14 (F nach C), Fis im Bass-/Tenorsatz auf «-ter» ergibt im Original einen D-Dur-Akkord, in C also A. Schlussfolge mit Mollakkord, Bassumkehrungen und Vorhalt vor der Dominante. Alle restlichen Harmonien zunächst wie im Heft.
- Stille Nacht: Foto Nr. 21 (C nach F); Dominantseptakkord an den beiden Schlussphrasen, insbesondere mit Eintritt der Septime auf der hohen Melodienote. Liedtextvarianten des Fotos nicht übernommen.
- Vorläufige spielbare harmonische Lesart, keine vollständig digitalisierte vierstimmige Partitur. Unklare und flüchtige Durchgangstöne nicht mit eigenen Akkordsymbolen belegt; beim Klaviertest weiter korrigieren.

- Tochter Zion: C/E auf «on» bzw. «na» in der normalen Fassung, auch bei der Wiederholung; Detailfassung enthält dies bereits.

- Tochter Zion: normaler Modus zweite Zeile C/E auf «laut», C auf «Je»; analog «net»/«dei» und «set»/«Kö» in weiteren Strophen, G auf «nem»/«nig» entsprechend «ru».

- Tochter Zion: G7 statt G auf «ru» von Jerusalem, analog «nem» und «nig», in normaler Fassung und Wiederholungen.

- Tochter Zion: dritte Zeile normal G7 statt G auf «Kö» bzw. «nun» und «steht», Am unverändert.

- Tochter Zion: Normalfassung dritte Zeile E7/B statt Dm auf «kommt» (analog «ew»/«Frie»), E statt E7 am Zeilenende.

- Macht hoch die Tür: erste Zeile des Detail-Overlays nach Nutzerprüfung für alle fünf Strophen in die normale Fassung übernommen.


### Generische Gitarrenvereinfachung (27.12.2026)
- Eine gemeinsame klingende Akkordbasis für Klavier und Gitarre beibehalten. Keine separat gepflegten Gitarrenstrophen.
- `guitarChord()`: zuerst den Akkord einschliesslich Bass um den Capo transponieren, danach `simplifyGuitarChord()`. Bekannte bequeme Umkehrungen bleiben (z.B. G/B, C/E, D/F#, E7/B und G7/B). Andere Akkordton-Bässe werden bei bekannten Akkordtypen zum Grundakkord vereinfacht (z.B. D7/C → D7, D7/F# → D7). Fremdbässe, Pedaltöne, unbekannte Akkordtypen und die harmonische Qualität (Moll, Septime usw.) bleiben erhalten.
- Griff-Liste ist instrumentweit, nicht liedbezogen. Keine automatische Änderung der klingenden Tonart, des Capos, der Textanker oder der Klavierharmonien. Die gleiche JS-Funktion wird für die Website und die Gitarren-PDF verwendet; violetter Klaviermodus bleibt unabhängig.
- Vereinfachung ist eine konservative Griffheuristik, keine automatische Neu-Harmonisierung.

- Macht hoch die Tür: dritte Zeile aus dem violetten Detail-Overlay für alle fünf Strophen übernommen. Gitarrengriffe automatisch vereinfacht.

- Es ist ein Ros entsprungen: letzte Zeile bei «wohl zu der» (bzw. «rettet von») die ersten drei Akkorde des violetten Modus übernommen (Dm–C/E–Dm/F); restlicher Zeilenschluss unverändert.

- Es ist ein Ros entsprungen: Am7/G über «halben» bzw. «Sünd und» halten, kein separater G-Akkord, danach C. Alle Strophen, Normalfassung.

- Stille Nacht: C7-Wechsel aus dem violetten Modus in Zeile 5 und 6 aller drei Strophen übernommen, klingend F-Dur.

- O du fröhliche: klingend C-Dur statt B-Dur (Ganzton höher), G-Griffe mit Capo 5. Violetter Vergleichssatz nach digitalisiertem gemeinfreiem Choralbuch «Vierstimmige Melodien für das Gesangbuch ... in Evangelischen Mennoniten-Gemeinden», Stuttgart 1910, Nr. 151 (517), S. 143, https://archive.org/details/vierstimmigemelo00unse/page/143/mode/1up. Scan in D-Dur, einen Ganzton abwärts nach C. Lesbare Akkordwechsel inklusive Mollausweichungen und Bassumkehrungen aus den vier Stimmen reduziert; Pfeile zeigen schnelle Binnenwechsel derselben Silbe. Geschätzte flüchtige Durchgänge nicht einzeln bezeichnet, keine vollständige diplomatische Transkription. Hefttexte und normale Harmonien bis auf Transposition unverändert.

- O du fröhliche: zweite Zeile aus dem historischen violetten Vergleichssatz in die normale Fassung übernommen, alle drei Strophen. Erste Zeile bleibt unverändert.

- O du fröhliche: violetter Vergleichssatz ersetzt durch Gesangbuch der Evangelischen Gemeinschaft, Cleveland 1912, Nr. 132, S. 94–95 (https://hymnary.org/hymn/GEGG1912/page/94 und https://hymnary.org/hymn/GEGG1912/page/95). Es-Dur nach C-Dur transponiert. Vierstimmige Harmonien als Akkordsymbole reduziert; Tonikapedal und Dominantpedal berücksichtigt, keine vollständige Notentranskription. Bei «verloren» C/G und G7 statt E-Dur; bestehender Hefttext bleibt, die Vorlage hat in der Schlussphrase ein zusätzliches «dich», dessen Harmonie auf dem vorhandenen Melisma zusammengefasst wird. Normale Fassung, Capo 5 und Druckausgaben unverändert.

- Gitarrenvereinfachung (aktualisiert): Nach der Capo-Transposition bleiben nur echte Terzbässe (Dur- oder Mollterz, z.B. C/E, G/B, D/F#, Am/C) erhalten. Alle anderen Slash-Bässe einschliesslich Quinten, Septimen und Pedaltönen werden entfernt. Akkordqualität bleibt unverändert. Gilt generisch für Website und Gitarren-PDF, nicht für Klavier oder Gesang. Ersetzt die frühere Griff-Whitelist.

- O du fröhliche: zweite Zeile in der Normalfassung am violetten Satz 1912 ausgerichtet, G ohne D-Bass sowohl auf «gen» als auch «Weih». Alle drei Strophen, violette Quellenfassung bleibt unverändert.

- O du fröhliche: bestätigte Schlusszeile für alle drei Strophen, erster «Freue»-Melismus Am–G–F–C/E (Bass A–G–F–E, angeregt durch absteigende Tenorlinie im historischen Satz der Jugendharfe 1894, Nr. 58, S. 44, https://hymnary.org/hymn/JLCV1894/page/44). Danach F, C/E, Dm, C/G, G7, C. Pfeile innerhalb einer Silbe bezeichnen die zwei Wechsel; Gitarrenfunktion transponiert und vereinfacht jeden Teil separat. Violetter Quellensatz bleibt unverändert.

- O du fröhliche: zweites «Freue» Am auf «freu», F auf «e», C/E auf «dich» beibehalten, F statt Dm auf «o». Alle drei Strophen, Normalfassung.

- Gitarrenreduktion (28.12.2026): generische Funktion guitarEvents(line,song), verwendet nach Capo-Transposition für Website und Gitarren-PDF. Bei schnellen Melismen (Pfeil-Akkorden) nur jeweils erster Akkord einer Silbe; aufeinanderfolgende identische Griffe nicht erneut anzeigen. In dichten Zeilen (mind. 5 Ereignisse) kurze Durchgangsumkehrungen, A–B–A-Verbindungen innerhalb von Wörtern oder mit Terzbass und bei mind. 6 Ereignissen kurze Binnenumkehrungen weglassen. Keine Entfernung der ersten/letzten harmonischen Anker oder der Sept-/verminderten/übermässigen/Vorhalt-Akkorde in A–B–A-Verbindungen; Melisma-Anker bleiben. Kein Eingriff in Liedtexte, Klavierstrophen oder Tonart. Da keine Notendauern in den Lieddaten stehen, sind Silbenlängen eine Heuristik; keine garantierte vollständige musikalische Reduktion.

- Gitarrenreduktion korrigiert: Terzbässe zwischen unterschiedlichen Harmonien bleiben erhalten. Entfernt wird eine Umkehrung nur bei gleicher benachbarter Grundharmonie oder kurzer A–B–A-Verbindung. Kein pauschales Entfernen kurzer Binnenumkehrungen mehr; insbesondere klingendes G/B auf «den» bei O du fröhliche (Gitarrengriff D/F# mit Capo 5) bleibt erhalten.
- A–B–A-Rückkehr verlangt identische Griffangaben (einschliesslich Terzbass), nicht nur gleiche Grundharmonie; Durdominante zur folgenden Harmonie nicht als Durchgang entfernen. Damit bleibt auch D auf «brin» (A-Griff) erhalten.

- Macht hoch die Tür: dritte Zeile in der Normalfassung aller fünf Strophen nur D7/C entfernen; alle übrigen Akkorde und violetten Quellensatz beibehalten.

- Gitarrenreduktion: symmetrische Bassgänge mit fünf Akkordereignissen (A–B–C–B–A, gleiche Akkorde auf Hin-/Rückweg, zwei gleichgerichtete Halb- oder Ganztonschritte) erkennen. Erster Terzbass und Wendepunkt bleiben, kurzer wiederholter Terzbass auf Rückweg darf entfallen; Zielharmonie bleibt. Keine Entfernung von Sept-/verminderten/übermässigen/Vorhalt-Akkorden. Beispiel Macht hoch die Tür: C–G/B–Am–G/B–C → C–G/B–Am–C; danach D–G. Keine liedbezogene Sonderregel.

- Akkordlayout: sichtbare Akkordlabels haben rechts mindestens 0.28em Platz bei Bedarf; keine Zusatzbreite für ausgeblendete/entfallene Akkorde. Druckgenerator reserviert mindestens 2.5pt nach dem Akkordtext. Lyrics-Anker und Umbruch zwischen Wörtern bleiben erhalten.

- Akkordabstand korrigiert: Klasse für echte Akkordlabels bereits beim Erstellen der Blöcke setzen (nicht erst beim Instrumentwechsel); 0.4em Mindestplatz nach dem Akkord und 0.12em zwischen unmittelbar benachbarten beschrifteten Blöcken innerhalb eines Wortes. Nur bei sichtbaren Akkorden.
- Alle Gitarrenlieder mit Capo: Tochter Zion und Macht hoch die Tür von C-Griffen ohne Capo zu G-Griffen mit Capo 5; klingend weiterhin C-Dur. Alle übrigen Capos unverändert. Klavierakkorde unverändert.

- Macht hoch die Tür: G/B auf «Kö» statt «nig» (dritte Zeile), analog «Kö», «al», «Zweig», «zieh» in weiteren Strophen. Die zweite G/B-Position bleibt unverändert. Normale Fassung, violetter Satz unverändert.

- Macht hoch die Tür: am Ende der beiden letzten Zeilen in allen fünf Strophen G4→G und C4→C (4 = sus4). Vorhalt und Auflösung innerhalb der letzten Silbe. Gitarrenfunktion bewahrt finalen Quartvorhalt mit Auflösung auf denselben Durakkord (leicht spielbare Griffe), sonstige Melisma-Reduktion unverändert. Violetter Modus unverändert.

## Abschluss 28.12.2026

- Normale Fassung enthält die abgestimmten Harmonien; violettes Overlay und dessen Bedienung entfernt. Archivierter Vergleich in HISTORICAL_HARMONIES.json.
- Pfeile zwischen Akkorden einer Silbe nur noch intern; Website und Druck zeigen Abstand. Macht hoch die Tür: Schlussvorhalte G4/G und C4/C in allen Strophen.
- Akkorde im offenen Liedwahlmenü sofort umschalten; CSS-Layout sofort aktualisieren, Akkordlabels nur bei wirklichem Instrumentwechsel ändern, Leseposition kompensieren.

- 28.12.2026: Kommas zwischen aufeinanderfolgenden Akkorden durch Abstand ersetzt; bei O du fröhliche erstes «Freue» das abschliessende e in der Klavierfassung unter C/E ausgerichtet. Harmonien unverändert.

- Stille Nacht: Gitarre C-Dur-Griffe mit Capo 5 statt D-Dur-Griffen mit Capo 3. Klingende Tonart F-Dur unverändert.

- 28.12.2026: Mindestabstand nur auf direkt benachbarte Akkordbeschriftungen angewandt, zusätzlicher Silbenblock-Rand entfernt. Keine Änderung an Akkordankern oder Liedtexten. Druck entsprechend angepasst.

- 28.12.2026: Sonderformatierung für erstes «Freue» in O du fröhliche entfernt. Am auf «Fre», G auf «u», F auf «e», C/E folgt noch auf derselben Silbe. Einheitliche Abstände für Akkordfolgen auf derselben Silbe in Website und Druck; Harmonien unverändert. Überschreibt die frühere C/E-Ausrichtung.

- 28.12.2026: Hilfe «Über das Liederheft» bei den Druckversionen. Erklärt Bedienelemente, musikalische Grundsätze und Druck. Icons werden direkt aus den Original-Bedienelementen geklont. Keine Änderung der Lieddaten oder Druck-PDFs.

- 01.01.2027: Es ist ein Ros entsprungen, Schlusskadenz aller drei Strophen nach Foto Nr. 14 aus dem historischen Vergleich wieder übernommen: C/G auf hal bzw. Sünd, Gsus4–G auf ben bzw. und, C auf Nacht bzw. Tod. Vorangehende Harmonien unverändert. Gitarrenfunktion behält Quartvorhalt und Auflösung auch vor dem letzten Akkord; Quintbass wie üblich vereinfacht.

- 01.01.2027: Schneesturm-Buchstaben auf eigener temporärer Compositing-Ebene, nach Flugende aus dem DOM entfernt; Flugkurve und Rückkehr unverändert. Weihnachtskugel-Fall ohne 30-Hz-Mobilbegrenzung, zeitbasierte Bewegung unverändert; Scherbenbudget und gewöhnlicher Schneefall unverändert.

- 01.01.2027: Auch Scherben auf Bildschirmfrequenz interpoliert (bisherige nominale Physikschritte 30 Hz mobil/60 Hz Desktop, gleiche Gravitation, Rückprall, Reibung und Ausblendzeit). Fallender Eiszapfen bewegt eine eigene Compositing-Ebene mit statisch gezeichneter Eisform; Keyframes und Dauer unverändert.

- 01.01.2027: Fallender Eiszapfen fällt ab dem Ablösen aus der Ruhe senkrecht mit konstanter Erdbeschleunigung (9,81 m/s² bei angenommener Szenenskala 100 CSS-px/m); Dauer aus sichtbarer Fallstrecke berechnet. Quadratische CSS-Transform-Kurve auf Compositing-Ebene, ohne Abbremsen, Verblassen oder Wegdriften. Wachstum und übrige Eiszapfen bleiben unverändert.
