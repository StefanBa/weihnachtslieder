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

### Experimenteller Klaviermodus (27.12.2026)
- Separates, optionales `detailedPianoVerses`-Overlay, nach Liedtitel adressiert. Die kanonischen `songs`-Daten, die klingende Tonart, die Stimmenlage, der Capo, die normale Klavier- und Gitarrenbegleitung sowie alle Druckfassungen bleiben unverändert.
- Nur bei sichtbaren Klavierakkorden: 600 ms halten und loslassen; Violett kennzeichnet Detailmodus und die betroffenen Lieder in der Liedauswahl. Kurzes Antippen kehrt zu normalen Klavierakkorden zurück, danach Gitarrenwechsel wie gewohnt. Ausschalten der Akkorde beendet den Modus; er wird nicht gespeichert. Tastaturalternative: Umschalt+Enter.
- Erste Ausbaustufe: Nr. 10 Herbei, o ihr Gläubigen (Foto Gesangbuch-Nr. 16, A → E), insbesondere die handschriftlich markierten Wechsel und Zwischendominanten; Nr. 6 Der Heiland ist geboren (Foto Nr. 13, D → C), insbesondere die Dreiklangswechsel unter Christen und in/dem im Refrain. Pfeile stehen für aufeinanderfolgende Harmonien innerhalb einer gesungenen Silbe. Abweichende Strophentexte werden an musikalisch entsprechenden Silben zugeordnet.
- Dies ist eine vorläufige, aus lesbaren Harmonien erweiterte Begleitung, keine vollständige Transkription aller vier Stimmen. Bei unklaren Stellen bleibt die normale Begleitung stehen. Weitere Lieder erst nach gesichertem Ablesen der vollständigen Noten aufnehmen; keine vermuteten Bassumkehrungen ergänzen. Jeder alternative Text muss nach Entfernen der Akkordmarker exakt mit dem regulären Text übereinstimmen.


### Revision des Detailmodus (27.12.2026)
- Nur Tochter Zion wird violett markiert; frühere vorläufige Detailvarianten bleiben über die Git-Historie rekonstruierbar, werden aber nicht angezeigt. Das Nutzerfoto Nr. 4 wurde vierstimmig abgelesen; siehe TOCHTER_ZION_ANALYSE.md mit allen Ereignissen, Stimmen und transponierten Akkordsymbolen.
- Detailmodus ist für Klavier **und Gitarre** verfügbar und bleibt beim kurzen Instrumentwechsel aktiv. Langdruck schaltet ihn nach 600 ms unmittelbar um (auch vor dem Loslassen); kein zusätzlicher Kurzklick beim Loslassen. Bei Bewegung vor Ablauf wird der Timer abgebrochen. Beim Ausblenden der Akkorde wird der Detailmodus beendet. Alle normalen Akkorde und PDFs bleiben unverändert.
- Mehrere Wechsel auf einer Silbe werden mit Pfeilen dargestellt, Zeilen dürfen zwischen Akkordereignissen umbrechen. Gitarrenmodus transponiert jedes Ereignis inklusive Bassnote einzeln; Tochter Zion bleibt klingend und gegriffen C-Dur, ohne Capo.
