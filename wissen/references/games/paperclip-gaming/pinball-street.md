# Pinball Street — Paperclip Gaming, 2025-09-22

> Stake-exklusiv, Stake Engine.
> **Kein Walzenspiel.** Der Titel ist hier, weil er zeigt, wie weit ein Studio das Format
> verlassen kann und trotzdem im Slot-Regal steht.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **keins** — ein Flipperbrett | `[BELEGT]` bonustiime, SlotCatalog |
| Auszahlungsmodell | **keine Gewinnlinien.** Auszahlung ueber Bumper-Treffer, bewertet nach Ball-Stufe | `[BELEGT]` bonustiime |
| RTP | 96,00 % | `[BELEGT]` bonustiime |
| Volatilitaet | mittel | `[BELEGT]` bonustiime |
| Max Win | 5.000× | `[BELEGT]` bonustiime |
| Hit Rate | **unbekannt** | — |
| Einsatzspanne | 0,10 – 1.000 | `[BELEGT]` bonustiime |
| Demo | `stake.com/casino/games/paperclip-pinball-street` — keine numerische game-ID | `[BELEGT]` |

Bonuskauf, `[BELEGT]` bonustiime:

| Kauf | Preis | Was er garantiert |
|---|---|---|
| Level 2 Ball | **×2** | Ball erreicht mindestens Stufe 2 |
| Level 6 Ball | **×100** | Prism-Ball, hoechste Stufe |

**×2 ist der guenstigste Kauf im gesamten hier erfassten Bestand.** Zum Vergleich: der
guenstigste Hacksaw-Kauf liegt bei ×3, Paperclips Hausstandard bei ×3, Borrowed Time bei ×2,50.
Ein Kauf zum doppelten Einsatz ist praktisch eine Einsatzerhoehung, keine Featurewette.

Und der Abstand ist bemerkenswert: **×2 auf ×100 sind zwei Groessenordnungen fuer vier Stufen.**
Rechnerisch verdoppelt sich der Preis nicht je Stufe, sondern er springt. Das legt nahe, dass
der Wertzuwachs zwischen Stufe 5 und 6 deutlich groesser ist als zwischen 1 und 2 — was die
Stufenbeschreibung bestaetigt (siehe unten, Stufe 6 zahlt bis 1.000×).

## Mechanik

**Der Kniff: es gibt keine Symbole. Der ganze Zustand des Spiels steckt in einer einzigen
Eigenschaft des Balls — seiner Stufe.**

Ablauf, `[BELEGT]` bonustiime:

1. Ein Ball wird auf ein Flipperbrett geschossen.
2. Er prallt zwischen **Huetchen und Bumpern** hin und her. Jeder Treffer zahlt.
3. **Die Hoehe der Auszahlung je Treffer haengt allein von der Ball-Stufe ab.**
4. Landet der Ball im **Lastwagen**, wird er hochgestuft.
5. Der Durchgang endet, wenn der Ball unten austritt.

**Sechs farbcodierte Ball-Stufen**, `[BELEGT]` bonustiime:

| Stufe | Farbe | Rolle |
|---|---|---|
| 1 | Rot | Einstieg |
| 2 | Orange | erste Aufwertung |
| 3 | Gelb | hoehere Bumper-Werte |
| 4 | Gruen | weitere Steigerung |
| 5 | Blau | letzte Stufe vor der Spitze |
| 6 | **Prism** | Spitzenstufe, **bis 1.000× je Ball** |

**Die Farbcodierung ist der eigentlich uebertragbare Teil.** Sechs Stufen, sechs Farben, in
Spektralreihenfolge von Rot ueber Gelb und Gruen nach Blau, mit einer Sonderstufe (Prism) an der
Spitze, die nicht mehr im Spektrum liegt, sondern es **enthaelt**.

Das loest ein Problem, das jeder Fortschrittsanzeige eigen ist: **wie zeigt man Rang ohne Text?**
Eine Spektralreihe ist kulturell vorbelegt (Rot unten, Blau oben), sie braucht keine Beschriftung,
und die Spitze setzt sich ab, indem sie die Regel bricht statt sie fortzusetzen. Fuer eigene
Titel — jede Muenzstufe, jede Bonusleiter, jede Multiplikatorstufe — ist das direkt kopierbar.

Zum Vergleich: das uebliche Muenzsystem (Bronze, Silber, Gold, bei Le Digger zusaetzlich Diamant)
loest dieselbe Aufgabe ueber **Materialien**. Auch dort ist die Spitzenstufe die, die aus der
Reihe faellt — Diamant ist kein Metall. **Zwei Wege, dieselbe Regel: die letzte Stufe gehoert
nicht mehr zur Reihe.**

**Warum das Spiel trotzdem einfach ist.** Es gibt keine Paytable, keine Symbole, keine Linien,
keine Cluster, keinen Multiplikator. Es gibt einen Ball, eine Stufe und eine Trefferzahl. Der
gesamte Zustandsraum ist eine Zahl von 1 bis 6. Das ist mit Abstand die geringste
Zustandskomplexitaet in diesem gesamten Dossiersatz — und dennoch ein vollwertiger
veroeffentlichter Titel mit 5.000× Decke.

Fuer den Kunden ist das die **Untergrenze**: so wenig Mechanik reicht, wenn die Praesentation
traegt.

## Bonusrunden

**Eine einzige.**

### Sewer Feature
- **Ausloeser** der Ball faellt in einen **Gully**. `[BELEGT]`
- **Ablauf** der Ball wird **aus der Brettmitte neu gestartet** und prallt weiter, bis er unten
  austritt. `[BELEGT]`
- **Unterschied** es ist keine Freispielrunde und keine eigene Szene. Es ist eine **zweite
  Chance im selben Durchgang** — der Ball haette das Brett verlassen, tut es aber nicht.

Das ist die schlankste Bonusstruktur im gesamten Satz: keine Stufen, keine Namen, keine
Freispielzahl, kein Kaufpreis. Der Titel kommt mit **einem** Zusatzereignis aus.

Bemerkenswert im Vergleich: Puppetmaster hat sechs Kaufwege, Cybersaurus sieben Kaufplaetze,
Pinball Street hat zwei Kaeufe und ein Feature. Beide erscheinen im selben Jahr beim selben
Studio.

## Paytable

**Es gibt keine.** Das ist keine Datenluecke, sondern eine Eigenschaft des Titels.

Belegt ist die Wertelogik:

| Element | Wert | Beleg |
|---|---|---|
| Auszahlung je Bumper-Treffer | abhaengig von der Ball-Stufe | `[BELEGT]` |
| Stufe 6 (Prism) | **bis 1.000× je Ball** | `[BELEGT]` |
| Max Win | 5.000× | `[BELEGT]` |
| Konkrete Trefferwerte je Stufe 1–5 | **unbekannt** | — |

Dass Stufe 6 bis 1.000× traegt, die Decke aber bei 5.000× liegt, heisst: der Max Win braucht
**mehrere** Prism-Baelle oder eine sehr lange Trefferserie. Der Level-6-Kauf fuer ×100 garantiert
also einen Ball, der bis zu einem Fuenftel der Decke tragen kann.

## Thema und Welt

**Strassen-Flipper.** Ein Flipperbrett, das wie ein Stueck Strasse aussieht.

Objekte: **Verkehrshuetchen** als Bumper, **Kanaldeckel**, ein **Lastwagen** (der die Aufwertung
gibt), ein **Gully** (der die Sewer-Runde ausloest). `[BELEGT]` Katalog und bonustiime.

Das Vokabular ist geschlossen und funktional: **jedes benannte Objekt hat eine mechanische
Rolle.** Der Lastwagen stuft auf, der Gully rettet, die Huetchen zahlen. Es gibt keine
Dekoration, die nichts tut.

Das ist die sauberste Objekt-Rollen-Zuordnung in diesem Dossiersatz und der Grund, warum das
Spiel ohne Erklaerung verstaendlich ist: **man sieht, was ein Ding tut, weil man weiss, was es
im echten Leben tut.** Ein Lastwagen laedt etwas auf. Ein Gully verschluckt.

Fuer eigene Titel ist das der stärkste Merksatz dieses Dossiers: **waehle Objekte, deren
Alltagsfunktion die Spielfunktion schon erklaert.**

## Visuell — soweit aus Bildern erkennbar

**Quelle: Reviewtext und Screenshots von bonustiime. Nicht aus dem laufenden Spiel.**

- **Medium** Arcade-Flipper mit Strassenmotiv. `[BELEGT]` bonustiime: „arcade pinball vibe with
  a street-style board".
- **Palette** `[BELEGT]` **helle Farben**. Dazu die sechs Ball-Farben Rot, Orange, Gelb, Gruen,
  Blau, Prism — das ist die einzige **vollstaendig belegte Farbreihe** in diesem gesamten
  Dossiersatz.
- **Anmutung** `[BELEGT]` Katalog: **„sauber und funktional statt aufwendig, Retro-Anmutung"**.
  bonustiime: **„uncluttered"**, Klarheit hat Vorrang vor Ausarbeitung.
- **Animation** `[BELEGT]` „clear animations" der Ball-Abpraller zwischen Huetchen und Bumpern.
  Bei einem Spiel ohne Symbole ist die Ballbewegung die **gesamte** Praesentation.
- **Ton** `[BELEGT]` „classic arcade cues", **„short, punchy hits"** — kurze, harte Treffer.
  Das ist eine der wenigen belegten Tonangaben im Korpus und passt zur Mechanik: viele kleine
  Ereignisse brauchen kurze Klaenge, sonst ueberlagern sie sich.
- **Rahmen** vermutlich das Flipperbrett selbst. `[UNSICHER]`
- **Feld hell oder dunkel** **unbekannt**.
- **Logo-Behandlung** **unbekannt**.
- **Linie, Schattierung, Textur, Licht** **unbekannt** in messbarer Form.

**Einordnung gegen `paperclip-motorways.md`.** „Sauber", „funktional", „uncluttered", „Klarheit
vor Ausarbeitung" — das ist wortgleich mit dem dort beschriebenen Reduktionsrezept. Pinball
Street und Motor Ways (01/2026) liegen dreieinhalb Monate auseinander und teilen ausserdem das
Motiv: beide spielen mit Fahrzeugen und Werkstatt/Strasse. Wahrscheinlich dieselbe Stilfamilie.
`[UNSICHER]`, live zu pruefen.

## QUELLEN

- bonustiime.com/slots/all-slots/pinball-street/ — RTP, Max Win, Einsatzspanne, beide
  Kaufpreise, **die vollstaendige Sechs-Stufen-Farbtabelle**, Stufe-6-Wert, Sewer Feature,
  Stil- und Tonbeschreibung
- `references/games/_catalog/paperclip.md` §44 — Katalogeintrag, Objektbeschreibung
- `references/art/_evidence/paperclip-motorways.md` — Reduktionsrezept als Vergleichsrahmen
- Demo: `stake.com/casino/games/paperclip-pinball-street`

## OFFEN — was nur im laufenden Spiel zu klaeren ist

1. **Die sechs Ball-Farben in Hex.** Rot, Orange, Gelb, Gruen, Blau, Prism. Es ist die einzige
   vollstaendig benannte Farbreihe im Korpus, und sie ist ein fertiges Stufenschema, das der
   Kunde direkt uebernehmen kann. Als Zahlen ist sie ungleich mehr wert denn als Wortliste.
   Besonders: **wie sieht „Prism" konkret aus** — Regenbogenverlauf, irisierend, weiss mit
   Farbsaum?
2. **Trefferwerte je Stufe.** Fuenf fehlende Zahlen. Der Level-2-Kauf kostet ×2 und macht Stufe 2
   sofort messbar; ×100 zeigt Stufe 6.
3. **Wie liest sich Fortschritt ohne Raster?** Es gibt keine Walzen, keine Zellen, keine
   Symbolreihe. Wo steht die aktuelle Ball-Stufe, wie wird eine Aufwertung im Moment der
   Lastwagen-Landung gezeigt?
4. **Die Ballphysik.** Bei einem Spiel, dessen ganze Praesentation aus einer Kugelbewegung
   besteht, ist die Bewegungsqualitaet das Produkt. Zu erfassen: Geschwindigkeit,
   Abpraller-Elastizitaet, ob es Spuren/Schweif gibt, wie lange ein Durchgang dauert. Das ist
   fuer die Feel-Arbeit der ergiebigste Titel im gesamten Satz, weil sich nichts hinter
   Symbolanimationen versteckt.
5. **Wie klingen die Treffer?** „Short, punchy hits" ist belegt, aber nicht gemessen. Bei vielen
   Treffern pro Sekunde ist die Frage, wie Ueberlagerung vermieden wird — Tonhoehenstaffelung,
   Abschneiden, Zufallsvariation?
6. **Das Sewer Feature.** Wie wird der Moment gezeigt, in dem der Ball nicht verloren ist? Das
   ist der einzige Rettungsmoment des Spiels und muss entsprechend deutlich sein.
7. **Wie ist das Brett aufgebaut?** Zonen, Huetchenverteilung, wo sitzt der Lastwagen, wo der
   Gully. Ein Flipperbrett ist ein Layout-Problem, kein Rasterproblem — und deshalb eine
   Gestaltungsaufgabe, die der Kunde bisher nicht hatte.
8. **Vergleich mit Pinball Peak (Paperclip, 06/2025).** Derselbe Bautyp, drei Monate frueher.
   Was wurde uebernommen, was neu gebaut? Das zeigt, wie guenstig ein Nicht-Walzen-Titel
   nachzulegen ist.
9. **Ob das Reduktionsrezept aus Motor Ways hier gilt.** Symbolbehandlung gibt es nicht, aber
   Bumper, Huetchen und Ball sind Objekte: Kontur oder Keyline, wie viele Tonwerte, Textur im
   Hintergrund?
