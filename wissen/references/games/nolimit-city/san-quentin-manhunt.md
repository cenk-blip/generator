# San Quentin Manhunt — Nolimit City, 2026-04-21 (Demo 2026-04-14)

## Steckbrief

| | |
|---|---|
| Raster | **1-3-5-5-3-1** — Rautenform, 18 Positionen [BELEGT] |
| Auszahlungsmodell | Scatter Pays mit **Gitter-Multiplikatoren**; 7+ gleiche Symbole zahlen [BELEGT] |
| RTP | 96,15 % · 94,13 % · 92,07 % [BELEGT] |
| Volatilität | hoch, 10/10; Varianzindex 23,02 [BELEGT] |
| Max Win | **46.532×** [BELEGT] |
| Hit Rate | 20,92 % Gesamttreffer; Freispielfrequenz 1 zu 281 [BELEGT] |
| Einsatzspanne | 0,20 – 100 [BELEGT] |
| Bonuskauf | Bonus Booster 2,5× · 2× Bonus Booster 10× · Sewer Escape Spins 100× · Lucky Draw 300× · Manhunt Spins 500× · 2× Bonus + x64 Open Booster 150× · 2× Bonus + All x128 Booster 3.000× [BELEGT] |
| Demo | `nolimitcity.com/demo?game=SanQuentinManhunt` (tableId `SanQuentinManhunt`) |

## Mechanik

**Jede Feldposition trägt ihren eigenen Multiplikator.**

Das ist der Kern und der Kniff. Statt eines Multiplikators pro Symbol, pro Walze oder global
liegt auf **jeder der 18 Rasterpositionen** ein eigener Wert. Er **verdoppelt sich**, sobald die
Position an einem Gewinn beteiligt ist, von xSplit getroffen oder von Cell Search erfasst wird.
Deckel im Basisspiel: **×128**. [BELEGT]

Damit ist das Raster selbst zum Speicher geworden. Der Spielzustand steht nicht in einer Leiste
am Rand, sondern **im Feld**, Zelle für Zelle. Für die Bildarbeit heißt das: 18 Zellen, jede mit
einer Zahl darin, die sich unabhängig ändert — das ist ein Anzeigeproblem, kein Symbolproblem.

### Die Zusatzsymbole

| Symbol | Wirkung |
|---|---|
| **xSplit** | verdoppelt **alle** Multiplikatorwerte auf seiner Walze und verwandelt sich danach in ein Prisoner-Symbol [BELEGT] |
| **Cell Search** | greift, **wenn kein Gewinn zustande kommt**: sammelt die niedrigstzahlenden Symbole ein und verwandelt sie in Wilds mit Multiplikatorzuschlag [BELEGT] |
| **Enhancer Cells** | gesperrte Positionen in den Ecken; werden freigeschaltet und decken Prisoner-Symbole oder Features auf (Cake Buster, xWays, xSplit, Yard Dealer, Cell Search) [BELEGT] |
| **Guard Tower Bonus** | öffnet die Enhancer Cells [BELEGT] |

**Cell Search ist die interessanteste Idee des Titels:** ein Feature, das ausdrücklich am
**Fehlschlag** ansetzt. Wo kein Gewinn ist, greift der Mechanismus. Das dreht die übliche Logik
um (Gewinn löst Feature aus) und füllt die toten Spins mit Bewegung. Für einen Titel mit 20,92 %
Trefferquote — also vier Fehlschlägen auf einen Treffer — ist das die naheliegende Stelle, an
der man ansetzt.

Die **Rautenform 1-3-5-5-3-1** ist die zweite Besonderheit. Sie ist im gesamten erfassten Bestand
einmalig. Ein Raster, dessen äußere Walzen nur eine Position haben, erzeugt eine natürliche
Verjüngung nach außen und lenkt den Blick zur Mitte. Für ein Gefängnisthema aus der Vogelperspektive
ist das eine räumliche Anspielung, kein bloßes Layout.

## Bonusrunden

| Runde | Auslöser | Kaufpreis | Freispiele | Was sich ändert |
|---|---|---|---|---|
| **Sewer Escape Spins** | 3 Scatter | 100× | mindestens 6 | klebende Multiplikatoren ×2 – ×16 auf freigeschalteten Walzen; Deckel **×128** |
| **Manhunt Spins** | 4 Scatter | 500× | — | Deckel auf **×512** angehoben; die **Enhancer Cells in den Ecken** werden freigeschaltet |

Dazu vier Booster-Kaufstufen: [BELEGT]

| Kauf | Preis | Wirkung |
|---|---|---|
| Bonus Booster | 2,5× | garantiert mindestens 1 Scatter |
| 2× Bonus Booster | 10× | garantiert mindestens 2 Scatter |
| 2× Bonus + x64 Open Booster | 150× | Startmultiplikatoren auf ×64 |
| 2× Bonus + All x128 Booster | **3.000×** | **alle** Positionen starten auf ×128 |
| Lucky Draw | 300× | Zufallsziehung |

**Unterschied der Runden untereinander:** Nolimit staffelt hier über **zwei** Regler zugleich —
den Multiplikatordeckel (×128 → ×512) und die Feldgröße (die Ecken kommen dazu). Das ist ein
anderes Verfahren als bei Hacksaw (Persistenz und Garantie) und bei Paperclip (Startposition).

**Die 3.000×-Kaufstufe ist der eigentliche Befund.** Sie setzt alle 18 Positionen auf ×128 —
also den Basisspiel-Deckel — und verkauft damit nicht eine Runde, sondern einen **Endzustand**.
Das ist die teuerste Kaufposition im gesamten erfassten Bestand und zeigt, wie weit Nolimit die
Kaufmenüleiter nach oben öffnet: von 2,5× bis 3.000× sind das drei Zehnerpotenzen in einem Menü.

## Paytable

| Rang | Symbole | 7+ gleiche | 15+ gleiche |
|---|---|---|---|
| Hoch | fünf **Prisoner-Symbole** | — | bis 3× |
| Niedrig | Klopapier, Handschellen, Shanks (Messer), Gläser, Seife | 0,1× – 0,5× | 0,5× – 3× |

[BELEGT, bigwinboard] Die Rezension gibt nur Bänder her; die Zuordnung einzelner Symbole zu
Werten fehlt. [UNSICHER]

**Bemerkenswert:** Die Niedrigsymbole sind **keine Kartenwerte**, sondern Gefängnisgegenstände —
Klopapier, Seife, Handschellen, selbstgebaute Messer, Gläser. Wie bei Pray for Six und Deadspin
Bonanza. Nolimit thematisiert die Niedrigsymbole durchgehend; Kartenwerte kommen im Haus nur
vor, wenn sie zum Thema passen (Crazy Ex-Girlfriend, Blood & Shadow 2).

Die Auszahlungsbänder sind extrem flach — 0,1× bis 3× bei einem Max Win von 46.532×. Das ganze
Gewinnpotenzial steckt in den Gitter-Multiplikatoren, nicht in der Symboltabelle. Verhältnis
Spitzensymbol zu Max Win: **1 zu 15.500**.

## Thema und Welt

Gefängnis. Fortsetzung der San-Quentin-Reihe von Nolimit City. [BELEGT]

* **Ort** — eine Strafanstalt, gesehen **aus der Vogelperspektive**, ausdrücklich als
  „Drohnenblick" beschrieben. Das ist ein **Bruch mit den Vorgängern**, die auf Augenhöhe
  spielten. [BELEGT]
* **Figuren** — fünf Häftlinge als Hochsymbole.
* **Objekte** — Klopapier, Seife, Handschellen, Shanks, Gläser; Wachturm, Zellen, Kanalisation.
* **Bonusnamen** — *Sewer Escape Spins* (Flucht durch den Abwasserkanal), *Manhunt Spins*
  (Menschenjagd), *Guard Tower Bonus*, *Cell Search*, *Yard Dealer*, *Cake Buster*.
  Alle sechs Namen kommen aus dem Gefängnisvokabular. Die Namensmatrix ist hier nicht
  „Themenwort × Stufenwort" wie bei Paperclip, sondern **eine Erzählung**: Fluchtversuch,
  Zellendurchsuchung, Menschenjagd.

## Visuell — soweit aus Bildern erkennbar

**Achtung: aus Rezensionstext und Screenshots, nicht aus dem laufenden Spiel.**

* **Kamerawinkel** — **Draufsicht statt Augenhöhe.** [BELEGT] Das ist der zentrale visuelle
  Befund. Die Rezension begründet ihn ausdrücklich mechanisch: die Draufsicht passt zu
  Scatter-Pays und Gitter-Multiplikatoren, weil beide das **Feld als Fläche** behandeln, nicht
  als Bühne.

  **Für uns ist das eine Regel, die wir bisher nicht hatten:** Der Kamerawinkel folgt der
  Mechanik. Eine Mechanik, die auf Positionen im Raster rechnet, verlangt eine Perspektive, in
  der das Raster eine Karte ist. Eine Mechanik, die auf Symbolen rechnet, verlangt eine Bühne.
* **Rautenraster** — 1-3-5-5-3-1. Die Silhouette des Felds ist selbst ein Gestaltungselement.
* **Rahmen** — unbekannt.
* **Walzenfeld hell oder dunkel** — unbekannt.
* **Palette** — unbekannt.
* **Logo-Behandlung** — unbekannt.

Zum Nolimit-Hausstil liegen im Bestand gemessene Werte vor
(`_evidence/nolimit-a.md`, `_evidence/nolimit-b.md`), allerdings zu anderen Titeln. Nolimit
arbeitet dort durchgehend mit **Tuschemedien, harten Cel-Stufen und dunklen, satten
Symbolfeldern bei gleichem Tonwert** — der Farbton unterscheidet, die Helligkeit klammert.
Ob San Quentin Manhunt demselben Register folgt, ist ungeprüft. [UNSICHER]

## QUELLEN

* bigwinboard.com, Review San Quentin Manhunt (Nolimit City) — Paytable-Bänder, Symbolliste,
  vollständige Kaufmenü-Preisliste, RTP-Stufen, Max Win, Freispielfrequenz, Einsatzspanne,
  Funktionsweise von Gitter-Multiplikatoren, xSplit, Cell Search, Enhancer Cells,
  Beschreibung des Drohnenblicks
* `references/games/_catalog/nolimit.md` — Katalogeintrag, tableId, Varianzindex 23,02,
  Trefferquote 20,92 %
* `references/art/_evidence/nolimit-a.md`, `nolimit-b.md` — gemessene Nolimit-Hausstilwerte
  (andere Titel)
* Demo: `https://nolimitcity.com/demo?game=SanQuentinManhunt`

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Wie werden 18 Multiplikatorzahlen gleichzeitig lesbar gehalten?** Der wichtigste Punkt.
   Jede Position trägt eine eigene Zahl, die sich verdoppelt. Festhalten:
   * Wo sitzt die Zahl in der Zelle — mittig, Ecke, unter dem Symbol?
   * Wie groß gegenüber dem Symbol?
   * Was passiert, wenn ein Symbol darauf liegt — Zahl darüber, darunter, halbtransparent?
   * Wie wird das Verdoppeln gezeigt?
   Das ist ein Anzeigeproblem, das der Kunde in jedem Multiplikatorspiel hat, und hier in der
   härtesten Ausprägung.
2. **Die Draufsicht.** Screenshot des ganzen Bildschirms. Wie viel Gefängnis ist überhaupt zu
   sehen? Ist der Hintergrund eine Karte, ein Luftbild, ein Grundriss? Und: **funktioniert die
   Perspektive für die Symbole**, die ja aufrecht stehen müssen, um lesbar zu sein? Das ist der
   eigentliche Widerspruch einer Draufsicht.
3. **Das Rautenraster.** Wie werden die leeren Ecken behandelt — gibt es dort Fläche, ist es
   Hintergrund, sind es die Enhancer Cells? Und wie sieht eine **gesperrte** Enhancer Cell aus
   gegenüber einer freigeschalteten?
4. **Cell Search.** Ein Feature, das bei Nichtgewinn greift, muss anders inszeniert werden als
   eines, das bei Gewinn greift — sonst liest es sich als Trostpreis. Timing und Präsentation
   festhalten.
5. **Kaufmenü mit sieben Positionen von 2,5× bis 3.000×.** Das ist die breiteste Preisspanne im
   Bestand. Aufbau, Sortierung, Farbcodierung — gegen `_evidence/kaufmenue-konvention.md` und
   gegen Toon Bikers Siebener-Menü halten.
6. **Der 3.000×-Kauf.** Wenn das Demoguthaben es hergibt: einmal kaufen und festhalten, wie ein
   Feld aussieht, auf dem alle 18 Positionen ×128 tragen. Das ist der extremste Zustand, den
   der Bestand kennt.
7. **Nolimit-Hausstil prüfen.** Medium, Kontur und Palette gegen die gemessenen Werte aus
   `nolimit-b.md` halten (dort: Tuschecomic, vier-Stufen-Cel, Symbolfelder bei Y 30–60 und
   Sättigung 50–90 %).
8. **Vergleich mit den Vorgängern der Reihe.** San Quentin xWays (2021) und San Quentin 2 sind
   bekannte Titel. Der Perspektivwechsel von Augenhöhe zu Draufsicht ist dokumentierbar, wenn
   beide nebeneinander laufen.
