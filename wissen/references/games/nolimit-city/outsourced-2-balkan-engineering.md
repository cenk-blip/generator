# Outsourced 2: Balkan Engineering — Nolimit City, 2026-08-18

Demo/Playin-exklusiv seit 2026-08-04. [BELEGT, NLC-Datenbank]

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 4×5 (5-5-5-5) — erweitert vom 4×4 des Vorgängers | [BELEGT] bigwinboard, NLC-DB |
| Auszahlungsmodell | **625 Ways**, steigt durch Splits | [BELEGT] bigwinboard |
| RTP | 96,04 % · Betreiberstufen 94,06 / 92,05 | [BELEGT] beide Quellen |
| Volatilität | **10/10 „Extreme"** · Varianzindex 20.61 | [BELEGT] bigwinboard, NLC-DB |
| Max Win | **11.111×** · Wahrscheinlichkeit 1 zu ~1,16 Mio. Spins | [BELEGT] beide Quellen |
| Hit Rate | 24,59 % · Freispielfrequenz 1 zu 201 | [BELEGT] |
| Einsatzspanne | 0,20 – 200 | [BELEGT] bigwinboard |
| Bonuskauf | zehn Stufen, siehe unten | [BELEGT] bigwinboard |
| Mechaniken | xGOD®, Infectious xWays®, xNudge®, xTra™ | [BELEGT] NLC-DB |
| tableId | `Outsourced2` | [BELEGT] NLC-DB |
| Demo | `https://nolimitcity.com/demo?game=Outsourced2` | [BELEGT] |

Die **11.111×** sind Absicht, nicht Rechenergebnis. Nolimit City setzt bei mehreren Titeln
Ziffernwiederholungen als Max Win (12.345× bei Punk Rocker 3). [BELEGT,
`_catalog/nolimit.md`] Das ist eine kostenlose Marketingentscheidung: die Zahl bleibt hängen.

## Mechanik

**Print Spins** — Positionsmultiplikatoren, die pro Durchlauf um genau **+1** steigen.

Ablauf:
1. Gewinnsymbole zahlen aus. [BELEGT]
2. Sie **verschwinden** und lösen dabei **Print Spins** aus. [BELEGT]
3. Die freigewordenen Positionen tragen einen **Multiplikator**, der **pro Print Spin um +1
   steigt**. [BELEGT]

Der Kniff gegenüber allen anderen Kaskadenspielen dieser Gruppe: **der Multiplikator ist an die
Position gebunden, nicht an das Symbol und nicht an die Runde.** Wo einmal gewonnen wurde, wird
es beim nächsten Mal mehr wert. Die Kaskade baut damit eine **Karte** auf dem Feld auf, und der
Spieler kann sehen, welche Bereiche „heiß" sind.

Vergleich mit Duck Hunters (ebenfalls NLC, siehe eigenes Dossier): dort verdoppeln sich
Positionsmultiplikatoren (×2 → ×4 → ×8192). Hier wird **addiert** (+1). Nolimit City hat also
dasselbe Bauteil in zwei Wachstumskurven im Portfolio — exponentiell und linear. Das lineare
Wachstum ist die zahmere Variante und passt zu einem Spiel, dessen Kaskadenketten lang sind.

### Die weiteren Bausteine

- **Infectious xWays®** — deckt **2 bis 4** Instanzen eines Symbols auf, die sich auf andere
  Positionen übertragen („infizieren"). [BELEGT]
- **xNudge Balkan Wild** — schiebt sich **0 bis 999 Schritte**, der Multiplikator steigt mit
  jedem Schritt. [BELEGT] Die Zahl 999 ist bemerkenswert: bei einem 5-Reihen-Feld sind das
  keine echten Rasterschritte, sondern eine Zählschleife.
- **Elevator** — vergibt **1, 2 oder 7 Extraspins**. [BELEGT] Die Reihe 1/2/7 ist unregelmäßig
  und damit vermutlich ein Witz (7 als Ausreißer).

## Bonusrunden

Zwei Runden. Für Nolimit City ungewöhnlich wenig — die Hausnorm sind drei (3/4/5 Scatter).

### Tilt Spins — 3 Scatter, **4 Spins**, Kauf 80×
[BELEGT] Vier Freispiele ist die kürzeste Bonusrunde in der ganzen Gruppe.

### Tiltier Spins — 4 Scatter, **7 Spins**, Kauf 390×
[BELEGT]

Beide behalten die Symbolmultiplikatoren aus dem Basisspiel. [BELEGT,
`_catalog/nolimit.md`]

**Vier und sieben Spins bei 11.111× Max Win** ist eine harte Auslegung: die Runde muss in
wenigen Spins alles liefern. Das ist die Nolimit-Handschrift und der Grund für die
10/10-Volatilitätsnote. Für den Kunden ist es ein direkt verwertbarer Hebel: **kurze
Bonusrunden erzeugen extreme Varianz ohne jede Änderung an der Mechanik.**

**Kaufmenü und Booster, vollständig** [BELEGT]:

| Name | Preis | Art |
|---|---|---|
| Bonus Booster | 1,35× | Booster |
| Balkan Bonus Booster | 13,5× | Booster |
| Print Spins ×3 | 15× | Einzelspins |
| Tilt Spins | 80× | Bonus 1 |
| Printier Spins ×6 | 200× | Einzelspins |
| Lucky Draw | 235× | Zufallskauf |
| Tiltier Spins | 390× | Bonus 2 |
| Printiest Spins ×8 | 750× | Einzelspins |
| Filthiest Spins | 999× | — |
| God Mode | **1.111×** | alles maximal |

**Zehn Kaufpunkte** — die längste Preisleiter der ganzen Gruppe. Zum Vergleich: Paperclip
fährt zwei bis sieben, Hacksaw vier bis sieben.

Drei Beobachtungen, die sich direkt übernehmen lassen:
1. **Booster sind billig und stehen vor der Leiter** (1,35× und 13,5×). Der Faktor zwischen
   beiden ist genau 10.
2. **Print Spins ×3 / ×6 / ×8 für 15× / 200× / 750×.** Die Spinzahl steigt linear, der Preis
   steigt weit überproportional. Das ist die Preiskurve für gestapelte Einzelspins.
3. **God Mode kostet 1.111×** — dieselbe Ziffernfolge wie der Max Win (11.111×). Preis und
   Höchstgewinn sind aufeinander gereimt. Reine Kosmetik, aber wirksam.

## Paytable

| Klasse | Symbole | Wert bei 4 gleichen | Beleg |
|---|---|---|---|
| Niedrig | Kartenwerte 10–A | **0,05×** | [BELEGT] |
| Hoch | Dosen, Gamecontroller, Hände, Helme, ein Figurensymbol | 0,15× – 0,5× | [BELEGT] |
| Wild | — | wie das Figurensymbol | [BELEGT] |

**0,05× für vier gleiche Kartenwerte** ist der niedrigste Paytable-Wert der ganzen
30er-Gruppe. Selbst das beste Premium zahlt nur 0,5×.

Das ist die konsequenteste Ausprägung des Musters, das schon bei Supreme Zeus auffiel:
**wo Multiplikatoren den Ertrag tragen, muss die Grundpaytable auf nahezu null.**
Bei Outsourced 2 laufen Positionsmultiplikatoren, Split-Multiplikatoren und
xNudge-Multiplikatoren übereinander — die Basiswerte müssen entsprechend winzig sein, sonst
sprengt das Produkt jede Grenze.

**Regel für den eigenen Bau:**

> **Die Höhe der Grundpaytable ist umgekehrt proportional zur Zahl der übereinanderliegenden
> Multiplikatorebenen.** Ein Spiel ohne Multiplikatoren zahlt 7×–15× für fünf gleiche (Eternal
> Duel), ein Spiel mit drei Multiplikatorebenen 0,05×–0,5×.

Bemerkenswert ist außerdem, dass die Auszahlung schon bei **4** gleichen greift, nicht bei 5 —
das Feld hat nur 4 Walzen.

## Thema und Welt

**Balkan-Bauarbeiter, satirisch überzeichnet.** [BELEGT] Nachfolger von Outsourced (2021) und
Outsourced: Payday.

**Ort:** Außenbereich. Im Basisspiel ein **vollgestellter Schuppen**; wenn die Freispiele
auslösen, **hebt sich der Schuppen in die Luft** und legt die **schludrige Bauarbeit**
darunter frei. [BELEGT]

**Das ist der bemerkenswerteste Zustandswechsel der ganzen 30er-Gruppe.** Der Hintergrund
verschwindet nicht und wird nicht getauscht — **er wird angehoben und gibt den Blick frei auf
das, was vorher verdeckt war.** Nach `zustand-hacksaw-live.md` ist der Hintergrund pro Runde
frei; Nolimit City löst das hier nicht durch Austausch, sondern durch eine **Kamerabewegung
innerhalb derselben Szene**. Für den Kunden ist das ein sehr billiger Weg zu einem starken
Zustandssprung: **eine Szene, zwei Ebenen, ein Hub.**

**Figuren:** eine Gruppe südosteuropäischer Handwerker und ihr **„couzin"** (absichtliche
Fehlschreibung von „cousin"). [BELEGT]

**Objekte:** Dosen, Gamecontroller, Hände, Helme. Die Objektliste erzählt die Satire mit —
Bierdosen und Spielekonsole gegen Bauhelm.

**Register:** die Quelle nennt es „coated in the eccentric humour and exaggerated style
associated with Nolimit City" mit „wacky tunes". [BELEGT] Also bewusst grob, laut, überzeichnet.

Die Rundennamen *Tilt Spins* / *Tiltier Spins* / *Filthiest Spins* spielen mit
Steigerungsformen, die es im Englischen nicht gibt („tiltier", „printiest"). Das ist dasselbe
Verfahren wie „couzin": **absichtlich falsches Englisch als Humorträger.** Für ein Studio, das
Titel schnell benennen muss, ist die Steigerungsform ein fertiges Namensmuster —
*X Spins / Xier Spins / Xiest Spins* deckt eine dreistufige Leiter in einem Griff ab.

## Visuell — soweit aus Bildern erkennbar

**Quellenlage: nur Textbeschreibung der Reviewseite. Keine eigenen Screenshots ausgewertet.**
Alles hier ist [UNSICHER].

- **Register: „exaggerated style".** Überzeichnet, karikaturistisch. Nolimit City arbeitet
  durchgehend mit Karikatur statt mit Cartoon-Niedlichkeit — eine dritte Registerlage neben
  Paperclips „light, gamey" und Hacksaws „cute and friendly".
- **Ort: draußen, vollgestellter Schuppen.** Also viel Kleinkram im Bild. Das ist der direkte
  Gegenentwurf zu Paperclips „uncluttered" — **Nolimit City stellt Dinge hin, Paperclip räumt
  sie weg.** Beide Studios sind erfolgreich; die Zurückhaltung ist also kein Qualitätsmerkmal
  an sich, sondern eine Stilentscheidung.
- **Palette:** unbekannt. Bau/Schuppen legt Braun, Grau, Ocker plus Warnfarben (Helmgelb) nahe.
- **Rahmen:** unbekannt.
- **Walzenfeld:** unbekannt.
- **Logo:** unbekannt.

## QUELLEN

- bigwinboard.com/outsourced-2-nolimit-city-slot-review/ (2026-08-03) — Raster 4×5, 625 Ways,
  RTP-Stufen, Volatilität 10/10, Hit Rate 24,59 %, Freispielfrequenz 1 zu 201, Einsatzspanne
  0,20–200, Max Win 11.111× mit Wahrscheinlichkeit, komplette Paytable, Print-Spins-Mechanik,
  Infectious xWays mit Größe 2–4, xNudge Balkan Wild mit 0–999 Schritten, Elevator mit
  1/2/7 Extraspins, beide Bonusrunden mit Spinzahlen, **alle zehn Kaufpreise**, Beschreibung
  des Schuppens und des Anhebens in den Freispielen
- Offizielle NLC-Datenbank (`nolimitcity.com/games`, `__NEXT_DATA__`) — Datum, tableId,
  Varianzindex 20.61, xMechanics
- `references/games/_catalog/nolimit.md` §1 — Katalogeinordnung
- `references/art/_evidence/zustand-hacksaw-live.md` — Zustandsregel
- Demo: `https://nolimitcity.com/demo?game=Outsourced2`

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Das Anheben des Schuppens.** Der wichtigste Punkt. Filmen: Wie schnell? Hebt sich das
   ganze Gebäude oder nur das Dach? Was wird sichtbar? Bleibt der Schuppen oben stehen,
   während die Freispiele laufen, oder ist es nur ein Übergang? **Wenn es eine reine
   Kamerabewegung über einem einzigen Bild ist, ist das ein Rezept, das der Kunde sofort
   übernehmen kann.**
2. **Positionsmultiplikatoren auf dem Feld:** wo steht die Zahl, wie sieht eine „gedruckte"
   Position aus? Bleibt eine Markierung liegen?
3. **xNudge Balkan Wild mit bis zu 999 Schritten** — wie wird das gezeigt? Läuft ein Zähler
   hoch? Wie lange dauert das maximal?
4. **Infectious xWays**: wie sieht die Infektion aus?
5. **Kaufmenü abfotografieren.** Zehn Kacheln — wie sind sie angeordnet, gruppiert, farbcodiert?
   **Das ist das längste Kaufmenü der Gruppe und der beste verfügbare Referenzfall für die
   Frage, wie man zehn Optionen lesbar anordnet.** Vgl. `_evidence/kaufmenue-konvention.md`.
6. **Vier Freispiele in Tilt Spins** — wie fühlt sich eine so kurze Runde an? Gibt es einen
   Zähler, der die Kürze betont, oder eher kaschiert?
7. **Der Elevator** — was ist das für ein Objekt, und warum 1/2/7?
8. **Palette messen** (Hex-Werte aus Screenshot).
9. **Vergleich mit Outsourced (2021)** über `nolimitcity.com/demo?game=Outsourced`: was wurde
   vom Vorgänger übernommen? Bei einer Fortsetzung nach fünf Jahren ist der Abstand groß genug,
   um zu sehen, was das Studio inzwischen anders macht.
10. **Rahmen und Walzenfeld** — Nolimit City arbeitet oft ohne durchgehenden Rahmen; prüfen.
