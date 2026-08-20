# Brute Force — Nolimit City, 2024-10-08

Demo-Freigabe 2024-10-07, Live-Datum 2024-10-08. [BELEGT] NLC-Spieldatenbank
**Der Vorgänger von Brute Force: Alien Onslaught** (2025-07-08) und damit der ältere Teil des
einzigen direkten Serienpaars in dieser Dossier-Gruppe.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **5x5** (5-5-5-5-5) | [BELEGT] NLC-DB + bigwinboard |
| Auszahlungsmodell | **nur 21 Ways** — trotz 5x5-Feld. **Die niedrigste Ways-Zahl im gesamten erfassten Nolimit-Katalog** | [BELEGT] bigwinboard |
| RTP | 96,08 % / 94,10 % / 92,06 % / 87,02 % | [BELEGT] bigwinboard |
| Volatilität | **10/10**; Varianzindex **28.00** laut NLC-DB | [BELEGT] beide |
| Max Win | **40.000x** | [BELEGT] NLC-DB + bigwinboard |
| Max-Win-Chance | **1 zu ~41 Mio Spins** | [BELEGT] bigwinboard |
| Hit Rate | 20,60 % (NLC-DB); Freispielfrequenz **1 zu 291** (bigwinboard) | [BELEGT] |
| Einsatzspanne | 0,20 – 100 | [BELEGT] bigwinboard |
| Mechaniken | xBet®, xNudge® | [BELEGT] NLC-DB |
| Demo | `https://nolimitcity.com/demo?game=BruteForce` — tableId **`BruteForce`** | [BELEGT] |

**Bonuskauf- und Booster-Preise** [BELEGT] bigwinboard:

| Kaufpunkt | Preis | Was er kauft |
|---|---|---|
| xBet | 4,7x | Scatter auf Walze 2 garantiert |
| xNudge xBet, 1 Wild | 60x | ein garantiertes xNudge Wild |
| xNudge xBet, 2 Wilds | 333x | zwei |
| xNudge xBet, 4 Wilds | **4.000x** | vier |
| Brute Spins | 100x | Bonusrunde 1 |
| Super Brute Spins | **800x** | Bonusrunde 2 |
| 50/50 Buy | 450x | Zufallskauf |

## Mechanik

Ways-Slot auf 5x5 — und hier liegt die interessanteste Zahl des ganzen Titels.

**Nur 21 Ways auf einem 5x5-Feld.** Ein volles 5x5 hätte 5^5 = **3.125** Ways (so wie
Strength of Hercules, Hacksaw). Brute Force hat **21**. [BELEGT] bigwinboard

Der Grund: Die xNudge Wilds sind **1x4-Stapel**. Ein Stapel, der vier von fünf Reihen einer
Walze belegt, macht die Wegzahl praktisch bedeutungslos — deshalb wird sie gleich klein gehalten.
bigwinboard formuliert die Konsequenz direkt: **die Gewinne müssen über die
xNudge-Multiplikatoren kommen, nicht über Kombinationsdichte.**

**Drei xNudge Wilds als 1x4-Stapel — der Kniff, und die Vorlage für die Fortsetzung.**
[BELEGT] bigwinboard

| Wild | Zuwachs pro Nudge | Obergrenze |
|---|---|---|
| **Joshua** | +1 | **x8** |
| **Jason** | +2 | **x21** |
| **Hyper** | +5 | **x51** |

Alle Multiplikatoren laufen in einen **globalen xNudge-Meter**, der auf die Gewinnsymbole
angewandt wird. [BELEGT] bigwinboard

**Der Vergleich mit der Fortsetzung ist der eigentliche Wert dieses Dossiers:**

| | Brute Force (2024) | Alien Onslaught (2025) |
|---|---|---|
| Raster | 5x5 | 6x5 |
| Modell | **21 Ways** | **30 Linien** |
| Wildtypen | **3** | **4** |
| Deckel | x8 / x21 / x51 | x7 / x15 / x40 (+ Sammler) |
| Bonusrunden | **2** (Scatter*zahl*) | **5** (Scatter*farbe*) |
| Paytable | 2x / 5x–20x | 2,5x / 3x–24x |
| Max Win | 40.000x | **80.000x** |
| Max-Win-Chance | 1 zu 41 Mio | — |
| Varianzindex | 28.00 | **31.61** |

**Die Fortsetzung verdoppelt den Max Win und senkt gleichzeitig alle Einzeldeckel.** Der Zuwachs
kommt nicht aus höheren Zahlen, sondern aus **Xylox**, dem vierten Wild, das die Multiplikatoren
der anderen drei einsammelt.

**Für den Kunden ist das die klarste Fortsetzungslektion im ganzen Bestand:** Ein Nachfolger
braucht keine größeren Zahlen. Er braucht **ein Element, das die vorhandenen Elemente verbindet**.
Xylox ist eine einzige zusätzliche Figur mit einer einzigen zusätzlichen Regel — und verdoppelt
das Potenzial.

Der zweite Befund: Der Nachfolger wechselt vom **Ways-Modell auf Linien** (21 Ways → 30 Linien)
und hebt die Paytable dabei nur leicht an. Das Modell ist bei Nolimit offenbar keine Konstante
der Serie, sondern eine freie Variable.

## Bonusrunden

**Zwei Runden**, beide mit **10 Freispielen**. [BELEGT] bigwinboard

| # | Name | Auslöser | Kaufpreis | Freispiele | Was sich ändert |
|---|---|---|---|---|---|
| 1 | **Brute Spins** | 3 Scatter | 100x | **10** | Funktioniert **wie das Basisspiel** — keine zusätzliche Regel. |
| 2 | **Super Brute Spins** | 4 Scatter | **800x** | **10** | **xNudge Wilds können klebend werden.** |

Unterscheidung in einem Satz: **Ein einziges Wort — klebend.** Stufe 1 ist das Basisspiel ohne
Einsatz, Stufe 2 legt Persistenz dazu.

**Preissprung 100x → 800x, Faktor 8.** Das ist der steilste Sprung zwischen zwei Bonusstufen in
der ganzen Dossier-Gruppe (zum Vergleich: Punk Rocker 3 200x → 800x = Faktor 4;
Dead, Dead Or Deader 99x → 499x = Faktor 5; Motor Ways 100x → 300x = Faktor 3). Für einen
Unterschied, der aus einem einzigen Attribut besteht.

Der Katalog führt Trigger- und Spinzahlen als [UNSICHER]; bigwinboard nennt sie ausdrücklich mit
3 / 4 Scatter und je 10 Spins. Damit ist die Lücke geschlossen. **[BELEGT]**

## Paytable

**Belegt** [BELEGT] bigwinboard:

| Ebene | Symbole | Wert bei 5 OAK |
|---|---|---|
| Niedrig | Kartenwerte 10 – A | **2x** |
| Hoch | **fünf Charakter-Premiums** | **5x – 20x** |

Namen und Einzelwerte der fünf Charaktere: **unbekannt** (drei davon sind vermutlich Joshua,
Jason und Hyper — [VERMUTET], nicht belegt).

Wildwert: **unbekannt**.

**Einordnung:** 5x bis 20x bei nur 21 Ways ist eine relativ hohe Paytable — höher als
Punk Rocker 3 (2,5x bei 729 Ways) und deutlich höher als Dead, Dead Or Deader (1,2x bei
243 Ways). Die Reihenfolge folgt exakt der Wegzahl: **21 Ways → 20x, 243 Ways → 1,2x,
729 Ways → 2,5x.** (Punk Rocker 3 fällt leicht aus der Reihe, weil dort zusätzlich zehn
gestapelte Wild-Multiplikatoren bis x1.000 im Spiel sind.)

## Thema und Welt

**Retro-Arcade-Beat-'em-up.** Muskulöse Kämpfer mit **Stirnbändern**, **Waffen** und
**Kampfsport-Motiven** [BELEGT] bigwinboard.

Figuren: **Joshua**, **Jason** und **Hyper** als die drei xNudge Wilds. In der Fortsetzung
werden daraus Joshua, Jason, **Jade** und **Xylox** — Hyper wird also ersetzt, nicht behalten.

Die Bonusnamen sind minimal: *Brute Spins* und *Super Brute Spins*. Kein Wortspiel, kein
Erzählbogen — anders als bei Punk Rocker 3 (*Blitzkrieg* / *Die Wende* / *Mauerfall*) oder
Dead, Dead Or Deader (*The Hanging* / *The Deadlock* / *The Dropout*). Nolimit investiert hier
nicht in die Benennung.

Objekte: Stirnbänder, Waffen, Kartenwerte als Lowpays, fünf Charaktersymbole.

## Visuell — soweit aus Bildern erkennbar

**Achtung: keine eigene Bildauswertung.** Kein Frame gezogen, keine Farbe gemessen.

Belegt [BELEGT] bigwinboard — und diese Beschreibung ist ungewöhnlich brauchbar, weil sie ein
**technisches Verfahren** benennt statt einer Stimmung:

- **Medium ausdrücklich benannt:** *"an 8-bit style"*.
- **Ausführung:** *"chunky graphics"*, *"chunky characters"*, ausdrücklich
  **"blocky, pixelated"**.
- **Referenzrahmen:** versetzt den Spieler in die Ära der **Videospielhalle**.
- **Figurentyp:** muskulöse Kämpfer mit Stirnbändern, Waffen, Kampfsport.

**Warum "8-Bit" die wertvollste Stilangabe dieser ganzen Dossier-Gruppe ist:**

Anders als "clean", "polished", "premium", "vibrant" oder "cinematic" ist Pixelgrafik eine
**messbare** Eigenschaft. Ein echtes Pixelraster hat:

- eine **konstante Kantenstufenbreite** — jede Treppe an einer schrägen Kante ist gleich breit
- eine **begrenzte Palette** — 8-Bit im engeren Sinn heißt 256 Farben, in der Praxis oft weniger
  pro Sprite
- **keine Antialiasing-Zwischenwerte** an den Kanten
- **keine Verläufe**, nur Dithering

Alle vier Punkte lassen sich mit den vorhandenen Werkzeugen prüfen: `probe.py scan` über eine
schräge Kante zeigt die Stufenbreite, `sig.py` zählt die eindeutigen Farbwerte, eine Scanline
über eine Kante zeigt, ob es Zwischenwerte gibt.

**Und es ist gleichzeitig ein Grenzfall für alle Kohäsionsregeln aus `kohaesion.md`:** Die
Hue-Rotationsregel (§5, +17° bis +40° beim Aufhellen) setzt einen Verlauf voraus. Der
Randglanz (§6) setzt Zwischenwerte voraus. Der Glanzanteil (§7b) setzt Speculars voraus. **In
echter Pixelgrafik existiert keine dieser Größen.** Wenn Brute Force wirklich pixelt, ist es der
einzige Titel im ganzen Bestand, an dem die Regeln nicht anwendbar sind — und genau deshalb der
interessanteste Prüffall.

Nicht belegt: Palette in Zahlen, Rahmen, Helligkeit des Walzenfelds, Lichtmodell,
Logo-Behandlung.

**Vorhersage, prüfbar** [aus `nolimit-a.md` §4.2]: Kartenfüllung `#EA2048`, Saum `#8F173A`,
Bedienkontur `#FFFFFF` bei Y 235,0, Y-Standardabweichung in der Fläche 0,0000.
**Besonders interessant hier:** Ein glattes, vektorgerendertes UI-Panel über einer
Pixelgrafik-Welt ist der schärfste denkbare Fremdkörper — schärfer als das Negativbeispiel in
`kohaesion.md` §12. Wenn Nolimit das UI trotzdem unverändert einsetzt, ist die Trennung
zwischen Welt-Assets und Bedien-Assets so radikal wie irgend möglich, und der Beleg dafür wäre
mit einem einzigen Screenshot zu führen.

## QUELLEN

- `https://www.bigwinboard.com/brute-force-nolimit-city-slot-review/` — Raster 5x5, **21 Ways**,
  alle vier RTP-Stufen, Volatilität 10/10, Max Win 40.000x, Max-Win-Chance 1 zu 41 Mio,
  Freispielfrequenz 1 zu 291, Einsatzspanne, alle drei xNudge-Wilds mit Zuwachs und Deckel,
  globaler xNudge-Meter, **beide Bonusrunden mit Trigger 3/4 Scatter und je 10 Spins**
  (schließt die Lücke im Katalog), alle sieben Kauf- und Boosterpreise, Paytable
  (Lowpays 2x, Highpays 5x–20x), alle wörtlichen Visual-Zitate
- `https://www.bigwinboard.com/brute-force-alien-onslaught-nolimit-city-slot-review/` — die
  Vergleichswerte der Fortsetzung
- `references/games/_catalog/nolimit.md`, Eintrag 40 — NLC-Spieldatenbank: releaseDate,
  demoReleaseDate, rowsReels, Varianzindex 28.00, Hit 20,60 %, xMechanics, tableId, und die
  Einordnung "niedrigste Ways-Zahl im ganzen Katalog"
- `references/art/_evidence/nolimit-a.md` §4.2 — UI-Trägerwerte
- `references/art/_evidence/kohaesion.md` §5, §6, §7b, §12 — die Regeln, gegen die dieser Titel
  als Grenzfall zu prüfen ist
- Demo: `https://nolimitcity.com/demo?game=BruteForce`

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Ist es echte Pixelgrafik?** Die wichtigste Frage, und sie ist mit einem Frame zu beantworten.
   Konkret:
   - Scanline über eine **schräge Kante**: Sind die Stufen alle gleich breit? Wie breit in
     Bildpixeln bei 2114 px Renderbreite? Daraus ergibt sich die **logische Pixelgröße**.
   - Gibt es **Antialiasing-Zwischenwerte** an den Kanten, oder springt der Wert hart?
   - Anzahl **eindeutiger Farbwerte** pro Symbol (`sig.py`). Echte 8-Bit-Sprites liegen bei
     4 bis 16 Farben.
   - **Dithering** vorhanden? Ein regelmäßiges Schachbrettmuster in Übergangszonen wäre der
     Beleg.
   **Wenn die Antwort ja lautet, gehört dieser Titel als eigener Abschnitt in `kohaesion.md`,
   weil dort keine einzige der bisherigen Messgrößen anwendbar ist.**
2. **UI über Pixelgrafik.** Die konkrete Vorhersage `#EA2048` / `#8F173A` / `#FFFFFF` Y 235,0
   prüfen. Ein glattes Vektorpanel über Pixelkunst wäre der schärfste Beleg für die
   Trennung Welt-Assets / Bedien-Assets im ganzen Bestand. **Ein Screenshot mit offenem
   Kaufmenü genügt.**
3. **Der direkte Serienvergleich Brute Force → Alien Onslaught.** Beide Demos parallel öffnen
   (tableIds `BruteForce` und `BruteForceAlienOnslaught`). Zu klären:
   - Wurden die Figuren **neu gezeichnet** oder nur ergänzt?
   - Ist Alien Onslaught noch pixelig oder auf eine höhere Auflösung gewechselt?
   - Was ist am Hintergrund passiert (Alien Onslaught hat einen **2D-Scroller**)?
   - Wie sieht Hyper aus, und wie sieht Jade aus, die ihn ersetzt?
   **Das ist die konkreteste Fortsetzungs-Kostenrechnung, die der Bestand hergibt.**
4. **21 Ways sichtbar machen.** Wie zeigt ein Spiel dem Spieler, dass es nur 21 Gewinnwege gibt,
   wenn das Feld 5x5 ist? Gibt es eine Wegkarte im Info-Screen? Werden Gewinnwege beim Treffer
   hervorgehoben?
5. **Drei Figuren, eine Regel.** Joshua (+1/x8), Jason (+2/x21), Hyper (+5/x51). Wie werden die
   drei unterschieden — Farbe, Silhouette, aufgedruckte Zahl? Dieselbe Frage wie bei
   Alien Onslaught, hier mit drei statt vier Typen.
6. **Der globale xNudge-Meter.** Position, Form, Zählweise, Animation beim Einzahlen.
7. **Die 4.000x-Kaufoption** (vier garantierte xNudge Wilds). Der teuerste Einzelkauf dieser
   Gruppe nach Punk Rocker 3. Wie sieht ein Feld mit vier 1x4-Wildstapeln auf 5x5 aus? Das sind
   16 von 25 Positionen — der Maximalzustand.
8. **Vollständige Paytable** mit den Namen und Einzelwerten der fünf Charaktersymbole.
9. **Warum kostet Super Brute Spins das Achtfache**, wenn der Unterschied nur "Wilds können
   klebend werden" ist? Beide für 100x und 800x kaufen und die tatsächliche Klebe-Häufigkeit
   protokollieren — vermutlich ist "können" hier ein hoher Prozentsatz, nicht ein seltener Fall.
