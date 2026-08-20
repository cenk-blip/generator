# Punk Rocker 3 — Nolimit City, 2026-04-07

Demo-Freigabe 2026-03-30, Live-Datum 2026-04-07. [BELEGT] NLC-Spieldatenbank

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **6x3** (3-3-3-3-3-3), dazu **zwei zusätzliche UI-Ebenen außerhalb des Felds**: die **Wild Queue** unter den Walzen und der **Enhancer Train** darüber | [BELEGT] NLC-DB + bigwinboard |
| Auszahlungsmodell | **729 Ways** (6 OAK) | [BELEGT] bigwinboard |
| RTP | 96,04 % / 94,08 % / 92,05 % | [BELEGT] bigwinboard |
| Volatilität | **10/10** laut bigwinboard-Note; Varianzindex **21.01** laut NLC-DB | [BELEGT] beide |
| Max Win | **19.089x** | [BELEGT] NLC-DB + bigwinboard |
| Max-Win-Chance | 1 zu ~5,6 Mio Spins | [BELEGT] bigwinboard |
| Hit Rate | 21,41 % (NLC-DB); Freispielfrequenz **1 zu 233** (bigwinboard) | [BELEGT] |
| Einsatzspanne | 0,20 – 100 | [BELEGT] bigwinboard |
| Mechaniken | xWays®, xTra™ | [BELEGT] NLC-DB |
| Demo | `https://nolimitcity.com/demo?game=PunkRocker3` — tableId **`PunkRocker3`** | [BELEGT] |

**Die Zahl 19.089 ist kein Zufall.** Der Max Win kodiert **1989**, das Jahr des Mauerfalls
[BELEGT] bigwinboard. Dieselbe Zahl taucht im Kaufmenü wieder auf: der teuerste Einzelspin
kostet **1.989x**. Zwei Stellen im Zahlenwerk tragen das Thema.

**Bonuskauf- und Booster-Preise** [BELEGT] bigwinboard:

| Kaufpunkt | Preis | Was er kauft |
|---|---|---|
| Bonus Booster | 3x | Scatter auf Walze 2 garantiert |
| **Punk Spins x100** | 20x | Einzelspin, Wild mit mindestens **x100** |
| **Punkier Spins x1.000** | 230x | Einzelspin, Wild mit mindestens **x1.000** |
| **Punkiest Spins x10.000** | **1.989x** | Einzelspin, Wild mit mindestens **x10.000** |
| 6 Blitzkrieg Spins | 70x | Bonusrunde 1 |
| 8 Die Wende Spins | 200x | Bonusrunde 2 |
| 10 Mauerfall Spins | 800x | Bonusrunde 3 |
| Lucky Draw | 285x | Zufallskauf |
| xTra™ Extraspin | Preis dynamisch | nach Rundenende kaufbar, wenn der Preis ≤ letzter Gewinn |

In den drei Punk-Spins-Käufen können **bis zu 3 Wilds** landen. [BELEGT] bigwinboard

## Mechanik

Ways-Slot auf 6x3 mit 729 Wegen. Das Ungewöhnliche steht **außerhalb** des Walzenfelds.

**Die Wild Queue — der Kniff.** [BELEGT] bigwinboard + NLC-DB

Unter dem Feld liegt eine Warteschlange. Wilds, die im Basisspiel gelandet sind, werden dort
**gesammelt statt sofort verbraucht** — bis zu **zehn** Stück, jedes mit einem eigenen
Multiplikator von **x1 bis x1.000**. Per Lawine werden sie **einzeln** ins Feld eingespeist.

**Der Enhancer Train — die zweite Ebene.** Über dem Feld läuft ein Zug. Pro Lawine rückt er
**eine Position nach links**. Was in seinen Waggons steht, wirkt über die Wilds. Die
Enhancer-Typen [BELEGT] NLC-DB:

| Enhancer | Wirkung |
|---|---|
| Wild Adder | fügt Wilds hinzu |
| Multiplier | x2 bis x10 |
| Wild Cloner | vervielfacht ein Wild |
| +1 Spin | ein Freispiel mehr |
| **xQuake** | nur in Runde 2 und 3 verfügbar |
| **Mega Multiplier** | x50 bis x1.000, nur in Runde 3 |

Dazu zwei benannte Sonderereignisse [BELEGT] NLC-DB:
- **Crew Call** — legt drei Wilds auf einmal in die Queue.
- **Fraternal Kiss** — **alle Wilds verschmelzen zu einem einzigen Wild, dessen Multiplikator
  die Summe aller Einzelwerte ist.**

**Warum das besonders ist:** Nolimit baut hier ein Spiel mit **drei horizontalen Bändern**:
Zug oben, Walzen in der Mitte, Warteschlange unten. Das Walzenfeld ist nur noch ein Drittel der
Fläche. Der Spieler liest gleichzeitig, **was kommt** (Zug), **was gerade passiert** (Walzen) und
**was bereitliegt** (Queue).

Für den Kunden ist das der aufwendigste, aber auch lehrreichste Aufbau der Gruppe: Ein
6x3-Raster ist ein sehr kleines Spielfeld — Nolimit nutzt den freigewordenen Platz für zwei
zusätzliche Informationsebenen statt für ein größeres Feld. **Fläche wird gegen Information
getauscht.**

**Fraternal Kiss** ist dabei die klügste Einzelidee: Zehn Wilds mit je einem Multiplikator sind
schwer zu überblicken. Ein Ereignis, das alle zu **einer Zahl** verschmilzt, löst genau dieses
Lesbarkeitsproblem — und ist gleichzeitig der dramatische Höhepunkt.

## Bonusrunden

**Drei Runden**, unterschieden über die Scatterzahl. [BELEGT] bigwinboard

| # | Name | Auslöser | Kaufpreis | Freispiele | Was sich ändert |
|---|---|---|---|---|---|
| 1 | **Blitzkrieg Spins** | 3 Scatter | 70x | **6** | Basiswilds werden in der Wild Queue gespeichert; **ein Wild pro Spin** wird eingespeist. |
| 2 | **Die Wende Spins** | 4 Scatter | 200x | **8** | Wie oben, **plus xQuake-Enhancer** kann erscheinen. |
| 3 | **Mauerfall Spins** | 5 Scatter | 800x | **10** | Wie Runde 2, **plus Mega Multiplier Enhancer** (x50 – x1.000). |

Unterscheidung in einem Satz: Jede Stufe **schaltet einen zusätzlichen Enhancer-Typ frei** und
gibt zwei Spins mehr. Das ist die sauberste Stufenlogik in dieser ganzen Gruppe — sie ist
additiv, nicht parametrisch: **Stufe 2 kann alles, was Stufe 1 kann, plus eines. Stufe 3
ebenso.**

**Die drei Namen erzählen die deutsche Geschichte in drei Wörtern:** *Blitzkrieg* (1939),
*Die Wende* (1989, die Zeit vor dem Mauerfall), *Mauerfall* (9. November 1989). Der
Preissprung 70x → 200x → 800x ist steiler als bei jedem Paperclip- oder Hacksaw-Titel dieser
Gruppe (Faktor 2,9 und 4,0).

Preisgestaltung der Einzelspins: **20x / 230x / 1.989x** für garantierte Wilds mit x100 / x1.000 /
x10.000. Das ist Faktor 11,5 und Faktor 8,6 zwischen den Stufen — also **teurer als der
Multiplikator wächst**, was den Hausvorteil trägt.

## Paytable

**Belegt** [BELEGT] bigwinboard:

| Ebene | Symbole | Wert bei 6 OAK |
|---|---|---|
| Niedrig | **Stiefel, Schlagring, Molotowcocktails, Gitarren-Effektpedale, Anarchie-Zeichen** | **0,5x – 0,9x** |
| Hoch | fünf **Charaktersymbole** | **1,1x – 2,5x** |
| Wild | Wild | **2,5x** bei 6 |

**Die Paytable ist die flachste dieser ganzen Gruppe.** Das höchste reguläre Symbol zahlt 2,5x —
weniger, als ein einziger Einsatz zurückbringt. Alles Geld liegt in den Wild-Multiplikatoren
(x1 bis x1.000 pro Wild, mehrere gleichzeitig, plus Enhancer bis x1.000).

Für den Kunden der wichtigste Mathe-Befund der Gruppe: **Bei einem Titel mit
Multiplikator-Stapelung ist die Paytable ein Nebenschauplatz.** Sie muss nur lesbar sein, nicht
lukrativ.

Die niedrigen Symbole sind ausdrücklich **Gegenstände aus der Welt** (Stiefel, Schlagring,
Molotow, Effektpedal, Anarchiezeichen), keine Kartenwerte. Das ist bei Nolimit die Regel und bei
Hacksaw die Ausnahme.

## Thema und Welt

**Berliner Punkszene und der Mauerfall.** [BELEGT] bigwinboard

Der dritte Teil der Reihe wechselt den Schauplatz: bigwinboard beschreibt es als
*"a move from the roaming chaos of London and New York to a more industrial momentum for the
Berlin setting"* [BELEGT] — von London (Teil 1) und New York (Teil 2) nach Berlin, und von
umherziehendem Chaos zu industrieller Wucht.

Die drei Bonusnamen sind deutsche Geschichtsbegriffe, der Max Win kodiert 1989, der teuerste
Kauf kostet 1.989x. **Das Thema sitzt in der Mathematik, nicht nur im Bild.**

Objekte: Stiefel, Schlagring, Molotowcocktail, Gitarren-Effektpedal, Anarchiezeichen. Fünf
Charaktersymbole (Namen in der Quelle nicht genannt). Ein Zug als UI-Element.

## Visuell — soweit aus Bildern erkennbar

### Aus dem Review — Punk Rocker 3

**Achtung: für Teil 3 wurde kein Frame gezogen.** Belegt [BELEGT] bigwinboard:

- *"achingly Berlin cool, with its simplistic, expressive doodle art to the left and
  neo-expressionist street art to the right"* — **zwei verschiedene Bildregister
  nebeneinander**: links vereinfachte, ausdrucksstarke Kritzelzeichnung, rechts
  neoexpressionistische Straßenkunst.
- Gesamtcharakter: *"scrappiness"* ergibt einen *"appealing artistic look"* — Zusammengestücktes
  als bewusster Effekt.
- Ton: *"rocking soundtrack and celebration of the fall of the Wall"*.

**Der Befund "links ein Register, rechts ein anderes" ist ungewöhnlich und wichtig.** In den
meisten Titeln ist der Hintergrund eine einheitliche Szene. Hier sind es zwei Hälften mit
verschiedenen Zeichenverfahren — was zur Berliner Mauer als Motiv passt (zwei Seiten) und
gleichzeitig die Collagelogik der Reihe fortschreibt.

### Aus der Messung — Punk Rocker (Teil 1)

**Teil 1 der Reihe ist vollständig vermessen** in
`references/art/_evidence/nolimit-a.md` §3. Diese Werte gelten **nicht automatisch für Teil 3**,
sind aber die Vergleichsbasis:

| Größe | Messwert Teil 1 | Beleg |
|---|---|---|
| Medium | **Fanzine-Collage aus zwei Drucktechniken**: Siebdruck für die Porträts, gestanzter Vinyl-Aufkleber für die Sachsymbole | [BEOBACHTET] |
| Untergrund der Lowpays | **eingescanntes Zeitungspapier mit lesbarem Satz** | [GEMESSEN] |
| Kontur | **keine dunkle Outline.** Stattdessen eine **weiße Stanzkante, 3 px, Y ≈ 229** | [GEMESSEN] |
| Schattierung Porträts | **posterisiert auf drei Tonstufen**: 67,8 % aller Pixel in 8 von 22 Luma-Bändern, mit **leeren Tälern** dazwischen. Verhältnis Spitze zu Nachbartal **11,5** | [GEMESSEN] |
| Zwischenstufe | **Punktraster**, Abstand **12,5 px** bei 2114 px Breite (0,59 %), rund **13 Punkte pro Symbol** | [GEMESSEN] |
| Farbfeld | **±5 Y Rakelstreifung** über 32 px — Siebdruckspur, kein Vektorfüllwert | [GEMESSEN] |
| Licht Porträts | **gar keins.** Keine Richtung, kein Schlagschatten, kein Volumen — ein Siebdruck hat kein Licht | [GEMESSEN] |
| Licht Aufkleber | eine Quelle oben links, hart. Glanzkante `#ECFDFF` (Y 229), Schattenfläche `#425468` (Y 85,5) | [GEMESSEN] |
| Rahmen | **58 px gesprühtes Schwarz**, ausgefranst, Y-Standardabweichung **28,47** (zum Vergleich Mental: 0,18 — Faktor 158) | [GEMESSEN] |
| Hintergrund/Walzen | Hintergrund braun-ocker und entsättigt (S-Median 0,234), Walzen polychrom und gesättigt (0,588) | [GEMESSEN] |
| Logo | **drei aufeinandergeklebte physische Objekte**: Mod-Roundel als vergilbter Aufkleber mit weißer Stanzkante, "No" mit der Sprühdose darüber (mit herunterlaufenden Tropfen), "PUNK ROCKER" auf einem **angeschraubten Emailleschild** | [BEOBACHTET] |
| Textur | **vier getrennte Schichten**, jede an ein Material gebunden: Punktraster, Zeitungssatz, Rakelspur, Spraydose. **Kein globales Filmkorn** | [GEMESSEN] |

**Die für den Kunden wichtigste Einzelregel aus dieser Messung:**
*Drei Bildebenen mit drei völlig unabhängigen Lichtmodellen sind zulässig, solange jede Ebene
als eigenes physisches Material gelesen wird* (Druck, Aufkleber, Wand). Das widerspricht der
Ein-Licht-Regel aus `kohaesion.md` §7 — und funktioniert trotzdem, weil die Ebenen als
**übereinandergelegte Objekte** und nicht als eine Szene gelesen werden.

### Das UI-Trägersystem — gemessen und titelübergreifend identisch

[GEMESSEN, `nolimit-a.md` §4.2] Über Mental, San Quentin und Punk Rocker hinweg:

| Element | Mental | San Quentin | Punk Rocker |
|---|---|---|---|
| Karten-/Panel-Füllung | `#EA2048` | `#EA2048` | `#EB2149` |
| dunkler Saum | `#8F173A` | `#8D183A` | `#8F173A` |
| Kontur der Bedienknöpfe | `#FFFFFF` (Y 235,0) | `#FFFFFF` | `#FFFFFF` |
| Y-Standardabweichung in der Fläche | 0,0000 | 0,0000 | 0,0000 |

Mental und San Quentin rendern das Element **an derselben Bildkoordinate, bis in das
Antialiasing der abgerundeten Ecke hinein identisch**. Das ist keine Ähnlichkeit im Design,
sondern **dieselbe gerenderte Komponente**, unverändert in beide Spiele eingesetzt. [GEMESSEN]

Das ist bei Nolimit dasselbe Prinzip wie bei Hacksaw (`hacksaw-live.md`): **Welt-Assets sind
thematisiert, Bedien-Assets sind neutral und über alle Titel identisch.**

## QUELLEN

- `https://www.bigwinboard.com/punk-rocker-3-nolimit-city-slot-review/` — Raster 6x3, 729 Ways,
  alle drei RTP-Stufen, Volatilität 10/10, Max Win 19.089x, Max-Win-Chance 1 zu 5,6 Mio,
  Freispielfrequenz 1 zu 233, Einsatzspanne, alle drei Bonusrunden mit Trigger und
  Freispielzahlen 6/8/10, alle Kauf- und Boosterpreise, **vollständige Paytable** (Lowpays
  0,5x–0,9x mit Objektnennung, Highpays 1,1x–2,5x, Wild 2,5x), 1989-Bezug, alle wörtlichen
  Visual-Zitate
- `references/games/_catalog/nolimit.md`, Eintrag 8 — NLC-Spieldatenbank: releaseDate,
  demoReleaseDate, rowsReels, Varianzindex 21.01, Hit 21,41 %, xMechanics, tableId; dazu die
  vollständige Enhancer-Liste, Crew Call und Fraternal Kiss
- **`references/art/_evidence/nolimit-a.md` §3 und §4.2** — die Vollmessung von Punk Rocker
  (Teil 1) und der Nachweis des identischen UI-Trägersystems über drei Titel
- Demo: `https://nolimitcity.com/demo?game=PunkRocker3`

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Der Serienvergleich Teil 1 → Teil 3 ist der eigentliche Auftrag dieses Dossiers.**
   Teil 1 ist vollständig vermessen. Teil 3 daneben öffnen und **dieselben Messungen** ansetzen:
   - Luma-Histogramm über ein Porträt (22 Bänder à 10 Y). Teil 1: **67,8 % in 8 Bändern,
     Spitze:Tal = 11,5**. Ist Teil 3 noch posterisiert?
   - Punktrasterabstand. Teil 1: **12,5 px** bei 2114 px Breite.
   - Kantenrezept. Teil 1: **weiße Stanzkante 3 px, Y ≈ 229**.
   - Rahmen-Varianz. Teil 1: **58 px Spray, Y_std 28,47**.
   - UI-Trägerfarbe. Teil 1: `#EB2149`, Saum `#8F173A`, Bedienkontur `#FFFFFF` Y 235,0.
   **Wenn Nolimit über drei Teile und mehrere Jahre denselben Druckstil beibehält, ist das die
   Antwort auf die Frage, wie man eine Serie visuell zusammenhält, ohne sie zu wiederholen.**
2. **"Doodle art links, neo-expressionist street art rechts."** Zwei Register in einem Bild.
   Frame ziehen und beide Hälften getrennt messen (Sättigung, Wertespanne, Kornanteil,
   Kantenrezept). Wenn die Hälften wirklich verschieden gebaut sind, ist das ein Bruch der
   Kohäsionsregeln aus `kohaesion.md` — und einer, der offenbar funktioniert.
3. **Die drei Bänder gleichzeitig lesen.** Zug oben, Walzen mittig, Queue unten. Zu klären:
   Wie viel Höhe bekommt jedes Band? Wie ist die Queue gestaltet (zehn Plätze nebeneinander?
   mit Multiplikatorzahlen?)? Wie wird der Zug animiert, wenn er eine Position weiterrückt?
   **Ein Screenshot der drei Bänder im Vollzustand ist das wertvollste Einzelbild dieses Titels.**
4. **Fraternal Kiss.** Alle Wilds verschmelzen zu einem mit der Summe der Multiplikatoren.
   Kernanimation. Aufzeichnen.
5. **Wie sieht ein Wild mit x1.000 aus?** Vierstellige Zahl auf einem Symbol in einem
   Siebdruck-Register.
6. **Die drei Einzelspin-Käufe (20x / 230x / 1.989x)** nacheinander kaufen. Wie unterscheidet
   sich ein garantiertes x100-Wild optisch von einem x10.000-Wild?
7. **Farbcode der drei Bonusrunden.** Blitzkrieg / Die Wende / Mauerfall für 70x / 200x / 800x
   kaufen. Bei Hacksaw hat jede Runde eine eigene Leitfarbe
   (`zustand-hacksaw-live.md`) — die Gegenprobe für Nolimit fehlt.
8. **Volatilität einordnen.** bigwinboard-Note 10/10 gegen Varianzindex 21.01 aus der NLC-DB.
   Zum Vergleich: San Quentin 2 hat Index 168.72. Die 10/10-Note ist also gedeckelt und sagt
   weniger als der Index.
9. **Namen der fünf Charaktersymbole.**
