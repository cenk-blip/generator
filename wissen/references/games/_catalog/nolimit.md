# Nolimit City — Katalog der 45 neuesten Titel

Stand: 2026-08-14. Sortiert nach Erscheinungsdatum absteigend.

## Quellenlage

Zwei Hauptquellen, beide direkt abgegriffen:

1. **Offizielle Spieldatenbank von Nolimit City** (`nolimitcity.com/games`, Next.js
   `__NEXT_DATA__`, 141 NLC-Titel mit Provider-Tag `nlc`). Liefert pro Spiel: `releaseDate`,
   `demoReleaseDate`, `rowsReels` (Raster), `rtp`, `volatility` (Varianzindex, keine 1-10-Note),
   `hitFrequency`, `maxPayout`, `maxWinProbability`, `xMechanics`, `tableId`.
   Diese Werte sind hier als **[BELEGT]** gefuehrt.
2. **bigwinboard.com Review-Seiten** (`bigwinboard.com/<slug>-nolimit-city-slot-review/`).
   Liefert Auszahlungsmodell (ways/lines/cluster/scatter pays), Namen und Anzahl der
   Bonusrunden, Volatilitaetsnote x/10, Bonus-Buy-Preise. Ebenfalls **[BELEGT]**, Quelle
   benannt.

Wo beide Quellen sich widersprechen, steht der Widerspruch im Eintrag.

## Demo-Launcher — der Trick fuer die Live-Analyse

Nolimit City hat dasselbe Muster wie der Hacksaw-Launcher. Die Game-ID ist das Feld `tableId`
aus der offiziellen Datenbank:

```
https://www.nolimitcity.com/affiliates/?game=<tableId>
   leitet weiter auf
https://nolimitcity.com/demo?game=<tableId>
```

Beispiel: `https://nolimitcity.com/demo?game=Tanked3`

Das ist die Demo-Instanz, die auch bigwinboard einbettet (`data-src` im Review-HTML).
Die `tableId` steht in jedem Eintrag unten unter "Demo". Damit lassen sich alle 141 NLC-Titel
ohne Casino-Konto oeffnen. Bonus-Buys sind in der Demo verfuegbar (`featureBuyIn: true`).

Zweiter Weg: jedes bigwinboard-Review hat einen "Play Demo"-Button, der auf dieselbe URL zeigt.

## Was bei Nolimit City strukturell konstant ist

Beobachtungen aus der Datenbank ueber alle 45 Titel, nicht aus Marketing-Text:

- **Baukastenprinzip mit Markenmechaniken.** Jedes Spiel kombiniert 1-6 registrierte
  x-Mechaniken aus einem festen Pool: `xWays®`, `Infectious xWays®`, `xNudge®`, `xSplit®`,
  `xBomb®`, `xGOD®`, `xBet®`, `xZone®`, `xHole™`, `xTra™`, `xLoot™`, `xGlitch™`, `xRip®`,
  `xMental™`, `xCrash™`. Die Mechanik wird thematisch umgemalt, nicht neu erfunden.
  Das ist genau das Muster, das der Kunde fuer schnelle Neuthemen braucht.
- **Drei Bonusrunden-Stufen als Standard.** Ab ca. 2025 liefern fast alle Titel drei
  Freispielrunden, ausgeloest durch 3 / 4 / 5 Scatter, mit eigenen Namen pro Stufe
  (Beispiel Tombstone Begins: Gunslinger / Outlaw / Widowmaker Spins). Jede Stufe ist eine
  eigene visuelle Welt — das deckt sich mit dem, was in `zustand-hacksaw-live.md` fuer
  Hacksaw festgehalten ist.
- **"xTra™"-Extraspin.** Neuere Titel bieten nach Rundenende den Kauf eines Zusatzspins, wenn
  der berechnete Preis kleiner/gleich dem letzten Gewinn ist. Eigene UI-Ebene.
- **Nolimit Booster + Nolimit Bonus.** Zwei getrennte Kaufebenen: Booster (guenstig, erhoeht
  Trigger-Wahrscheinlichkeit) und Bonus Buy (teuer, kauft die Runde direkt). Meist plus ein
  "Lucky Draw"-Zufallskauf.
- **Drei RTP-Varianten pro Spiel.** Der Betreiber waehlt; hier steht immer der hoechste Wert.
- **Raster ist selten rechteckig.** `rowsReels` zeigt oft asymmetrische Muster
  (`2-3-4-4-3-2`, `4-5-6-5-6-5-4`, `1-3-5-5-3-1`). Das ist ein NLC-Erkennungsmerkmal.

## Legende

- **Volatilitaet**: `bwb x/10` = Note von bigwinboard/Studio. `idx` = Varianzindex aus der
  offiziellen DB (kein Prozentwert, nur untereinander vergleichbar; Skala reicht bei den 45
  Titeln von ca. 8.7 bis 50, San Quentin 2 ist mit 168.72 ein Ausreisser).
- **Hit** = hitFrequency in Prozent aus der offiziellen DB.
- **Sub** = Sub-Marke: `NLC` (Hauptmarke), `Labs` (Nolimit Labs, kleinere Titel),
  `OTL` (Over The Limit, die Extrem-Reihe).

---

## 1. Outsourced 2 - Balkan Engineering

- **Erscheinungsdatum**: 2026-08-18 (Demo/Playin-Exklusiv seit 2026-08-04) [BELEGT, NLC-DB]
- **Raster**: 4x5 (5-5-5-5), 625 Ways als Ausgangswert [BELEGT, NLC-DB + bigwinboard]
- **Auszahlungsmodell**: ways (625, steigt durch Splits) [BELEGT, bigwinboard]
- **Kernmechanik**: Print Spins — gewinnende Symbole verschwinden, die freigewordenen
  Positionen tragen einen Positionsmultiplikator, der pro Print Spin um +1 steigt.
- **Bonusrunden**: 2 — *Tilt Spins* (3 Scatter, 4 Spins), *Tiltier Spins* (4 Scatter, 7 Spins).
  Beide behalten Symbolmultiplikatoren aus dem Basisspiel.
  Kaufoptionen: Print Spins x3 (15x), Printier Spins x6 (200x), Printiest Spins x8 (ca. 700x+),
  God Mode. Booster: Bonus Booster 1.35x, Balkan Bonus Booster 13.5x.
- **Max Win**: 11.111x [BELEGT, NLC-DB]; maxWinProbability 1 zu 1.162.385
- **RTP**: 96,04 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "Extreme"; idx 20.61; Hit 24,59 %
- **Mechaniken**: xGOD®, Infectious xWays®, xNudge®, xTra™
- **Sub**: Labs (Vorgaenger war Labs; bei Teil 2 in der DB nicht gesetzt) [UNSICHER]
- **Demo**: `https://nolimitcity.com/demo?game=Outsourced2` — tableId `Outsourced2`
- **Review**: bigwinboard.com/outsourced-2-nolimit-city-slot-review/ (2026-08-03)

## 2. Soaked By Seamen

- **Erscheinungsdatum**: 2026-06-23 (Demo 2026-06-16) [BELEGT, NLC-DB]
- **Raster**: 4 Walzen, 3-5-5-3 [BELEGT, NLC-DB]
- **Auszahlungsmodell**: ways (225) [BELEGT, bigwinboard]
- **Kernmechanik**: Win Respins mit Fire Frames — gewonnene Symbole werden entfernt, ihre
  Position bekommt +1 Multiplikator, pro Respin kommt ein zusaetzliches Fire Frame aufs Feld,
  das die Positionsmultiplikatoren weiter hochtreibt.
- **Bonusrunden**: 2 — *Rigged Spins* (3 Scatter, 5 Spins), *Super Rigged Spins*
  (4 Scatter, 8 Spins, mehr Fire Frames pro Spin). Plus1-Scatter gibt +1 Spin.
  Zusaetzlich: **Side Hustles** — optionale Nebenwetten auf konkrete Ausgaenge, zahlen
  zusaetzlich zum normalen Gewinn. Das ist bei NLC selten und visuell eine eigene UI-Leiste.
- **Max Win**: 30.000x [BELEGT, NLC-DB]
- **RTP**: 96,04 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 8/10; idx 16.19; Hit 20,17 %
- **Spezialsymbole**: xWays, Lucky Lighter, Banana (expandiert nach 1-3 Respins zu Banana-Wilds
  auf der ganzen Walze), Bomb / Coconut Bomb (+5 bis +100 Positionsmultiplikator) / Blowfish Bomb
- **Sub**: NLC
- **Demo**: `https://nolimitcity.com/demo?game=SoakedBySeamen` — tableId `SoakedBySeamen`
- **Review**: bigwinboard.com/soaked-by-seamen-nolimit-city-slot-review/ (2026-06-15)

## 3. AFK Airport Security

- **Erscheinungsdatum**: 2026-06-22 laut NLC-DB `releaseDate`; **2026-07-07** laut SlotCatalog
  und laut dem eigenen NLC-Seitentext. Wahrscheinlich: 06-22 = Playin-Exklusiv/Demo,
  07-07 = allgemeiner Release. [UNSICHER, Widerspruch benannt]
- **Raster**: 5x3 (3-3-3-3-3) plus Feature-Meter ueber dem Feld [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (243, meist links nach rechts, gelegentlich beidseitig; steigt
  durch Splits) [BELEGT, bigwinboard]
- **Kernmechanik**: 12 Zufalls-Features, die in jeder Spielphase auslosen koennen und in fester
  Reihenfolge abgearbeitet werden — kein Multiplikator-Aufbau, sondern ein Feature-Stapel.
- **Bonusrunden**: 3 — *Economy Spins* (3 Scatter), *Business Class Spins* (4 Scatter),
  *First Class Spins* (5 Scatter). Alle 7 Spins; die Runde startet mit 1 / 2 / 3 zufaellig
  aktiven Features, die fuer die ganze Runde aktiv bleiben. Jedes zusaetzlich ausgeloeste
  Feature gibt +1 Spin.
  Booster: 1.4x Scatter-Garantie, "3-Mile High Club" 12x (min. 3 Features),
  "12-Mile High Club" 4.500x (alle 12 Features).
  Buys: Economy 80x, Business 240x, First Class 500x, Lucky Draw 212x.
- **Die 12 Features** (nuetzlich als Vokabular): Quarantine, Full Body Scanner, Not My Bag,
  Arm Slides, Class Upgrade, Extra Seat Space, Full Row Booking, Lithium-ion Batteries,
  Turbulence, 'Random' Security Search, Air-mile Multiplier, Connecting Flights.
- **Max Win**: 19.693x [BELEGT, NLC-DB]
- **RTP**: 96,07 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 8/10 (high); idx 20.35; Hit 23,94 %
- **Mechaniken**: xZone®, xSplit®, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=AirportSecurity` — tableId `AirportSecurity`
- **Review**: bigwinboard.com/afk-airport-security-nolimit-city-slot-review/ (2026-06-29)

## 4. Tanked 3: First Blood 2

- **Erscheinungsdatum**: 2026-06-09 (Demo 2026-05-26) [BELEGT, NLC-DB]
- **Raster**: Start 4-5-6-5-6-5-4, in 3 Stufen expandierbar bis
  9-10-11-12-13-12-11-12-13-12-11-10-9 [BELEGT, beide Quellen]
- **Auszahlungsmodell**: collect / eater — keine Linien und keine Ways. Vier Figuren laufen
  ueber das Feld und sammeln Symbole ein (xLoot-System, Vorbild ELK "Pirots").
- **Kernmechanik**: Vier Figuren bewegen sich ueber das Gitter, sammeln gleichfarbige Edelsteine
  und Coins ein und toeten sich gegenseitig; jeder Kill hebt die Auszahlungsstufe des zugehoerigen
  Edelsteins um +1 (7 Stufen, 0,05x-0,15x bis 3x-10x). Explosionen vergroessern das Gitter.
- **Bonusrunden**: 3 — *Thresher Spins* (3 Scatter, 7 Spins, Edelsteinstufe und Gittergroesse
  aus dem Basisspiel bleiben), *Reaper Spins* (4 Scatter, 7 Spins, Coins bleiben sticky bis
  eingesammelt), *The Dead Pay Well* (5 Scatter, 7 Spins, eingesammelte Coins werden ausgezahlt
  UND von der Figur weiter mitgetragen). Alle drei mit 7 Spins — die Stufung laeuft ueber die
  Regelverschaerfung, nicht ueber die Spinzahl.
  Buys: Bonus Blitz 2x, Guaranteed Coinburst 50x, Maxed Out 200x (max. Gitter + hoechste
  Edelsteinstufe), Thresher 100x, Reaper 300x, The Dead Pay Well 800x, Lucky Dip 325x,
  God Mode 4.000x.
  Weitere Feature-Ebenen: Coins (1x bis 5.000x), Coinburst, 5 Tank Boosters
  (Rocket, Loot Rocket, Grenade, Hatchet, Airstrike), Bomb / Three Way Bomb, Pickpocket,
  Small/Big Boom, xGlitch, Kill Drop, Ante Bets, Feature Buys.
- **Max Win**: 25.584x [BELEGT, NLC-DB]; maxWinProbability 1 zu 21.000.000
- **RTP**: 95,99 % [BELEGT, beide Quellen]
- **Volatilitaet**: idx 11.84 (niedrig fuer NLC, weil der Coin-Collect die Ausschuettung glaettet);
  Hit 20,24 %; bigwinboard schreibt "highly volatile" ohne Note
- **Mechaniken**: xLoot™, xGOD®, xGlitch™, xTra™
- **Optik-Notiz**: Basisspiel Strandinvasion (Dschungel/Fels/See), Freispiele in Vulkan- und
  Goldkammer-Umgebungen — also pro Bonusrunde eine eigene Welt.
- **Demo**: `https://nolimitcity.com/demo?game=Tanked3` — tableId `Tanked3`
- **Review**: bigwinboard.com/tanked-3-first-blood-2-nolimit-city-slot-review/ (2026-05-25)

## 5. True Grit Redemption 2

- **Erscheinungsdatum**: 2026-05-26 (Demo 2026-05-19) [BELEGT, NLC-DB]
- **Raster**: 6x4 Gitter, davon 6 Positionen als Boxen gesperrt, Startform 2-3-4-4-3-2
  [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (576 zum Start, waechst beim Oeffnen der Boxen und bei Splits)
  [BELEGT, bigwinboard]
- **Kernmechanik**: Enhancer-Reel ueber dem Gitter wirft Spezialsymbole in Lawinen ein;
  ein globaler Multiplikator startet bei x1 und steigt nach jedem Gewinn — neu einfallende
  Symbole erben den aktuellen globalen Multiplikator.
- **Bonusrunden**: 3 — *Reckoning Spins* (3 Scatter, 7 Spins, globaler Multiplikator und
  geoeffnete Boxen bleiben), *Vengeance Spins* (4 Scatter, 10 Spins, zusaetzlich oeffnen sich
  die Boxen der zwei rechten Walzen, Infectious xWays im Enhancer-Reel moeglich),
  *Redemption Spins* (5 Scatter, 12 Spins, alle Boxen offen).
  Booster: 1.5x Scatter-Garantie; Gritty / Grittier / Grittiest Spins 7.5x / 30x / 1.869x
  (garantierter globaler Multiplikator x5 / x20 / x500).
  Buys: Reckoning 66x, Vengeance 239x, Redemption 669x, Lucky Draw 260x.
  Feature-Vokabular: Enhancer Reel, Symbol Multipliers, xBomb, xSplit, xWays, Toxic xWays,
  Infectious xWays, xWild, Redemption Girl / Reckoning Girl, the Hunter, Rat (x1-x5),
  Rat King (x15/x20/x25), Extra Spins, Boosters, Nolimit Bonus Buys.
- **Max Win**: 34.000x [BELEGT, NLC-DB]
- **RTP**: 96,07 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb "extreme"; idx 19.27; Hit 22,81 %
- **Mechaniken**: Infectious xWays®, xWays®, xTra™, xSplit®, xBomb®
- **Demo**: `https://nolimitcity.com/demo?game=TrueGrit2` — tableId `TrueGrit2`
- **Review**: bigwinboard.com/true-grit-2-nolimit-city-slot-review/ (2026-05-19)

## 6. Tombstone Begins

- **Erscheinungsdatum**: 2026-05-12 (Demo 2026-05-05) [BELEGT, NLC-DB]
- **Raster**: 4-5-5-5-4 (asymmetrisch, NLC-typisch) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **lines — nur 22 Gewinnlinien**, ausdruecklich keine Ways.
  Bemerkenswert, weil NLC sonst fast durchgehend Ways faehrt. [BELEGT, bigwinboard]
- **Kernmechanik**: Revolver-Symbole mit 3-6 Kugeln; pro Spin feuert jeder Revolver eine Kugel
  auf ein Zahlsymbol und loest dort Wild, xSplit, Upgrade, xNudge Wild oder xNudge Multiplier aus.
- **Bonusrunden**: 3 — *Gunslinger Spins* (3 Scatter, 6 Spins, xNudge-Multiplikator wird nicht
  zurueckgesetzt), *Outlaw Spins* (4 Scatter, 8 Spins, alle Revolver voll geladen),
  *Widowmaker Spins* (5 Scatter, 10 Spins, alle Revolver feuern zusaetzlich alles ab).
  Plus Unleash-Symbol (alle Revolver feuern sofort leer), Refill-Symbol (alle Revolver auf 6),
  Win Respins mit sticky Gewinnsymbolen, Extra Spins, Nolimit Boosters, Feature Buys.
- **Max Win**: 20.000x [BELEGT, NLC-DB]
- **RTP**: 96,02 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb "high"; idx 17.58; Hit 20,45 %
- **Mechaniken**: xTra™, xSplit®, xNudge®
- **Demo**: `https://nolimitcity.com/demo?game=TombstoneBegins` — tableId `TombstoneBegins`
- **Review**: bigwinboard.com/tombstone-begins-nolimit-city-slot-review/ (2026-05-05)

## 7. San Quentin Manhunt

- **Erscheinungsdatum**: 2026-04-21 (Demo 2026-04-14) [BELEGT, NLC-DB]
- **Raster**: 1-3-5-5-3-1 (Rautenform) [BELEGT, NLC-DB]
- **Auszahlungsmodell**: **scatter pays mit Gitter-Multiplikatoren** — ausdrueckliche Abkehr vom
  xWays-Ways-Modell der Vorgaenger [BELEGT, bigwinboard]
- **Kernmechanik**: Jede Feldposition hat einen eigenen Multiplikator, der sich verdoppelt,
  sobald die Position an einem Gewinn beteiligt ist, von xSplit getroffen oder von Cell Search
  erfasst wird (Basisspiel bis x128).
- **Bonusrunden**: 2 — *Sewer Escape Spins* (3 Scatter; Spinzahl per Bonus Setup Mode,
  min. 6; gesperrte Walzen bekommen sticky x2 bis x16; Positionsmultiplikatoren bleiben,
  Cap x128), *Manhunt Spins* (4 Scatter; wie oben, aber Cap x512, Eck-Enhancer-Cells
  oeffnen sich).
  Enhancer Cells oben und unten an jeder Walze schalten frei: Cake Buster, xWays, xSplit,
  Yard Dealer, Cell Search. Guard Tower Bonus: Scatter im Hauptspiel oeffnet die Enhancer Cells
  seiner Walze. Booster: 2.5x (1 Scatter), 10x (2 Scatter), 150x (2 Scatter + x64-Startmultiplikatoren).
- **Max Win**: 46.532x [BELEGT, NLC-DB]
- **RTP**: 96,15 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx 23.02; Hit 20,92 %
- **Mechaniken**: xWays®, xSplit®
- **Demo**: `https://nolimitcity.com/demo?game=SanQuentinManhunt` — tableId `SanQuentinManhunt`
- **Review**: bigwinboard.com/san-quentin-manhunt-nolimit-city-slot-review/ (2026-04-14)

## 8. Punk Rocker 3

- **Erscheinungsdatum**: 2026-04-07 (Demo 2026-03-30) [BELEGT, NLC-DB]
- **Raster**: 6x3 (3-3-3-3-3-3) plus **Wild Queue** unter den Walzen und **Enhancer Train**
  ueber den Walzen — zwei zusaetzliche UI-Ebenen ausserhalb des Walzenfelds [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (729) [BELEGT, bigwinboard]
- **Kernmechanik**: Wild Queue — Wilds mit Multiplikator x1 bis x1.000 werden in einer
  Warteschlange unter dem Feld gesammelt (max. 10) und per Lawine einzeln eingespeist;
  der Enhancer Train laeuft pro Lawine eine Position nach links und loest ueber Wilds aus.
- **Bonusrunden**: 3 — *Blitzkrieg Spins* (3 Scatter, 6 Spins), *Die Wende Spins*
  (4 Scatter, 8 Spins, xQuake verfuegbar), *Mauerfall Spins* (5 Scatter, 10 Spins,
  xQuake + Mega Multiplier x50 bis x1.000).
  Enhancer-Typen: Wild Adder, Multiplier (x2-x10), Wild Cloner, +1 Spin, xQuake, Mega Multiplier.
  Weitere Features: Crew Call (3 Wilds in die Queue), Fraternal Kiss (alle Wilds verschmelzen
  zu einem Wild mit Summenmultiplikator).
- **Max Win**: 19.089x [BELEGT, NLC-DB]
- **RTP**: 96,04 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx 21.01; Hit 21,41 %
- **Mechaniken**: xWays®, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=PunkRocker3` — tableId `PunkRocker3`
- **Review**: bigwinboard.com/punk-rocker-3-nolimit-city-slot-review/ (2026-03-30)

## 9. Catfish Hunters

- **Erscheinungsdatum**: 2026-03-17 (Demo 2026-03-09) [BELEGT, NLC-DB]
- **Raster**: 5x3 (3-3-3-3-3) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (243, links nach rechts) **plus scatter-pay-Ebene** fuer die
  Fisch-Symbole (Wert wird ausgezahlt, wenn ein Fisch in einem Electrical Frame landet)
  [BELEGT, bigwinboard]
- **Kernmechanik**: Electrical Frames — zu Spinbeginn erscheinen ein oder mehrere elektrische
  Rahmen auf Zufallspositionen; landet ein Fisch-Symbol darin, zahlt es seinen Wert aus
  (0,25x bis 100x) und danach verdoppeln sich alle uebrigen Fischwerte (globaler Fischmultiplikator
  bis x1.024).
- **Bonusrunden**: 3 — *Dark Water Spins* (3 Scatter, 8 Spins, 1 Upgrade),
  *Deep Water Spins* (4 Scatter, 10 Spins, 2 Upgrades),
  *Overcharged Spins* (5 Scatter, 12 Spins, alle 3 Upgrades).
  Upgrades: Upgraded Bonus (+2 statt +1 Spin), Upgraded xWays (xWays zeigen immer Fisch oder
  Imposter Wild), +1 Electrical Frame (sticky, Feldmitte).
  Imposter Wilds mit fuenf Auspraegungen: Stacy (Fischmultiplikator x2/x4/x8), Karen
  (Rahmen auf sich und Nachbarn), Granny (Rahmen auf alle Positionen), Cletus (Gewinnsymbole
  werden zu Fischen), Bubba (alle regulaeren Symbole werden zu Fischen).
  Booster: 3x Scatter-Garantie; 90x "Grand Catch".
- **Max Win**: 20.000x [BELEGT, NLC-DB]
- **RTP**: 96,03 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx 19.29; Hit **30,41 %** (hoechste
  Trefferquote der Top-10)
- **Mechaniken**: xWays®, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=CatfishHunters` — tableId `CatfishHunters`
- **Review**: bigwinboard.com/catfish-hunters-nolimit-city-slot-review/ (2026-03-09)

## 10. The Crypt 2

- **Erscheinungsdatum**: 2026-03-03 (Demo 2026-02-25) [BELEGT, NLC-DB]
- **Raster**: 6 Walzen zu je 7 Positionen (4-4-4-4-4-4 aktiv), obere drei Reihen gesperrt
  [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways — 4.096 als Standard, bis **531.441** bei voller Expansion
  [BELEGT, bigwinboard]
- **Kernmechanik**: Freischalten gesperrter Reihen durch Forsaken Fingers plus xWays, die die
  Walze auf bis zu 9 Positionen Hoehe aufziehen — das Feld waechst also in der Vertikalen.
- **Bonusrunden**: 1 — *Entombed Spins* (3+ Scatter; +2 Spins pro Scatter, +3 pro Red-Moon-Scatter;
  Stufensystem: pro Stufe braucht es 4 gesammelte Augen, jede Stufe verdoppelt die Augenzahl des
  Dead-Legend-Symbols und gibt +2 Spins).
  Weitere Features: xNudge Wild (nudged bis zur untersten Reihe, additive Multiplikatoren),
  Eye Collector (pro 5 Augen +1 Gesamtmultiplikator, wird danach Wild), Spider (erzeugt 4-12 Augen).
  Booster: Bonus Booster 2x, Forsaken Fingers 20x, xWays +7 Rows 30x, weitere xN-Booster.
- **Max Win**: 31.248x [BELEGT, NLC-DB]
- **RTP**: 96,10 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10; idx 21.68; Hit 20,26 %
- **Mechaniken**: xWays®, xNudge®
- **Demo**: `https://nolimitcity.com/demo?game=TheCrypt2` — tableId `TheCrypt2`
- **Review**: bigwinboard.com/the-crypt-2-nolimit-city-slot-review/ (2026-02-25)

## 11. Supersized

- **Erscheinungsdatum**: 2026-02-10 (Demo 2026-02-03) [BELEGT, NLC-DB]
- **Raster**: 5x5 Start, per Clone-Symbol auf **bis zu 10 Walzen** erweiterbar; das Gitter liegt
  auf einem Fast-Food-Tablett [BELEGT, beide Quellen]
- **Auszahlungsmodell**: unklar aus den Quellen — die Beschreibung nennt weder Ways noch Linien
  noch Cluster. Am wahrscheinlichsten ways mit variabler Walzenzahl. **[UNSICHER]**,
  in der Demo pruefen.
- **Kernmechanik**: Clone-Symbol kopiert die Walze, auf der es landet, und setzt die Kopie
  rechts daneben — die Feldbreite waechst waehrend der Runde.
- **Bonusrunden**: 3 — *Fat Spins* (3 Fatty-Symbole, 5 Spins, geklontes Feld faellt pro Spin
  auf 5 Walzen zurueck), *Fatter Spins* (4 Fatty, 7 Spins, geklonte Walzen bleiben einen Spin
  erhalten), *Fattest Spins* (5 Fatty, 9 Spins, geklontes Feld bleibt die ganze Runde).
  Ab 5 Fatty gibt jedes weitere +2 Spins.
  Weitere Symbole: Press (raeumt die Walze unter sich, wird unten zum Wild),
  Brown Nudge Delight (Wild, macht alles rechts in seiner Reihe zu Wild),
  Germinator (nur in Freispielen, entfernt das niedrigste Zahlsymbol dauerhaft, +1 Spin;
  sind alle 10 Zahlsymbole entfernt, wird der Max Win ausgezahlt),
  Big & Win (1/2/3/4/5/6+ Big-Symbole mit Win-Symbol = 15x/25x/50x/100x/500x/Max Win).
  Buys: Germinator Spin 6x, Germinator Deluxe 100x, Germinator Ultra 1.234x,
  Fat 60x, Fatter 200x, Fattest 600x, Lucky Draw 210x, Max-Win-Chance 2.000x.
- **Max Win**: 12.345x [BELEGT, NLC-DB] (die Zahl ist Absicht, wie 11.111 bei Outsourced 2)
- **RTP**: 96,07 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx **24.86**; Hit 19,66 %
- **Mechaniken**: xGOD®, xTra™
- **Vertical**: in der NLC-DB als `rng` gefuehrt, nicht als `slots` — Hinweis auf ein
  Sonderformat abseits des klassischen Walzenspiels
- **Demo**: `https://nolimitcity.com/demo?game=Supersized` — tableId `Supersized`
- **Review**: bigwinboard.com/supersized-nolimit-city-slot-review/ (2026-02-02)

## 12. Golden Shower

- **Erscheinungsdatum**: 2026-01-27 (Demo 2026-01-20) [BELEGT, NLC-DB]
- **Raster**: 6x5 [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **cluster pays** — einer der wenigen Cluster-Titel im NLC-Katalog
  [BELEGT, bigwinboard]
- **Kernmechanik**: Positionsmultiplikatoren — nach jeder Aufloesung bekommt jede geraeumte
  Position x2, bestehende Werte verdoppeln sich (bis x999). Symbole, die zum Gewinncluster
  passen aber nicht Teil davon sind, werden zu Wilds.
- **Bonusrunden**: 3 Stufen derselben Runde — *6 Gold Spins* (3 Scatter), *8 Gold Spins*
  (4 Scatter), *10 Gold Spins* (5 Scatter). Positionsmultiplikatoren bleiben ueber die ganze
  Runde erhalten; Scatter gibt +1 Spin. Stufe 2 verschaerft den Floater, Stufe 3 setzt den
  Drain-Multiplikator immer auf x999.
  Spezialsymbole: Steam (waehlt ein Symbol und wertet alle Instanzen auf), Floater (raeumt bei
  Nullrunde alles ausser einem Symbol), Drain (raeumt bei Nullrunde alles und wertet die
  Multiplikatoren auf).
  Booster: Bonus Hunt 2x; Buys Steamy 20x, Steamier 80x, Steamiest 1.969x.
- **Max Win**: 19.999x [BELEGT, NLC-DB]
- **RTP**: 96,04 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "extreme"; idx 23.82; Hit 21,13 %
- **Mechaniken**: xTra™
- **Vertical**: `rng` in der NLC-DB
- **Demo**: `https://nolimitcity.com/demo?game=GoldenShower` — tableId `GoldenShower`
- **Review**: bigwinboard.com/golden-shower-nolimit-city-slot-review/ (2026-01-19)

## 13. Duck Hunters: Happy Hour

- **Erscheinungsdatum**: 2026-01-13 (Demo 2026-01-12) [BELEGT, NLC-DB]
- **Raster**: 4-5-6-6-5-4 (Rautenform, 6 Walzen) [BELEGT, NLC-DB]
- **Auszahlungsmodell**: **scatter pays** — 8 oder mehr gleiche Symbole irgendwo im Feld
  [BELEGT, bigwinboard]
- **Kernmechanik**: Positionsmultiplikatoren — geraeumte Positionen bekommen x2, bei erneutem
  Gewinn verdoppelt sich der Wert, bis **x8.192**.
- **Bonusrunden**: 3 — *Duck Hunt Spins* (3 Scatter, 7 Spins, 1 Upgrade),
  *Hawk Eye Spins* (4 Scatter, 8 Spins, 2 Upgrades),
  *Big Game Spins* (5 Scatter, 10 Spins, alle 3 Upgrades).
  Upgrades: Upgraded Bomb (keine Mid-Pays mehr), Upgraded xWays (werden zu Infectious xWays),
  Extra +2 Shots statt +1.
  Booster: Bonus Booster 2x (5-fache Trigger-Chance).
- **Max Win**: 33.333x [BELEGT, NLC-DB]
- **RTP**: 96,07 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "high"; idx 19.35; Hit 16,66 % (niedrig)
- **Mechaniken**: xWays®, Infectious xWays®, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=DuckHuntersHappyHour` — tableId `DuckHuntersHappyHour`
- **Review**: bigwinboard.com/duck-hunters-happy-hour-nolimit-city-slot-review/ (2026-01-07)

## 14. Das xBoot 2wei!

- **Erscheinungsdatum**: 2025-12-16 (Demo 2025-12-15) [BELEGT, NLC-DB]
- **Raster**: 6 Walzen, Startform 2-3-4-4-3-2, expandierbar bis 2-4-**8**-5-4-2 (Walze 3 waechst
  auf 8 Positionen bei "Periscope Up!") [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (576 im Startzustand) [BELEGT, bigwinboard]
- **Kernmechanik**: Periscope Up! — Walze 3 faehrt aus, ein Periscope Wild landet, eine
  Torpedosequenz spielt (Ziel erscheint, Torpedo feuert); bei Treffer expandiert das Wild nach
  oben und nudged runter, jeder Nudge +1 Multiplikator, bei Fehlschuss bleibt es ein 1x1-Wild.
- **Bonusrunden**: 3 — *Silent Hunter Spins*, *Wolf Pack Spins*, *Battle of the Atlantic Spins*.
  Periscope Up! ist in Silent Hunter und Battle of the Atlantic dauerhaft aktiv, in Wolf Pack
  nur zufaellig. [BELEGT, bigwinboard — genaue Trigger-/Spinzahlen im abgegriffenen Textteil
  nicht enthalten, **[UNSICHER]**]
  Zweistufiger Sammelmechanismus: **Torpedo Builder** (voll besetztes 2-Symbol-Boot im "Ocular"
  ueber Walze 5-6 loest aus; 3 Spins, um 4 Torpedoteile zu sammeln; bei Erfolg feuert der Torpedo
  und deckt xWays dahinter auf) und **Golden Torpedo Builder** (goldenes Boot, hoehere Teile).
- **Max Win**: 59.999x [BELEGT, NLC-DB]
- **RTP**: 95,94 % [BELEGT, beide Quellen] — ungewoehnlich niedrig fuer NLC
- **Volatilitaet**: bwb "Extreme"; idx 25.53; Hit 21,75 %
- **Mechaniken**: xBomb®, xWays®, xNudge®, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=DasxBoot2` — tableId `DasxBoot2`
- **Review**: bigwinboard.com/das-xboot-zwei-nolimit-city-slot-review/ (2025-12-08)

## 15. Crazy Ex-Girlfriend

- **Erscheinungsdatum**: 2025-12-02 (Demo 2025-12-01) [BELEGT, NLC-DB]
- **Raster**: 2-4-4-4-4-2 (6 Walzen, aussen gestutzt) [BELEGT, NLC-DB]
- **Auszahlungsmodell**: ways (1.024, steigt durch xSplit) [BELEGT, bigwinboard]
- **Kernmechanik**: Rebound Spins — jeder Gewinn loest Respins auf den Nicht-Gewinnpositionen
  aus; Gewinnsymbole bleiben sticky, alle uebrigen Positionen bekommen pro Respin +1 auf ihren
  Multiplikator. Laeuft, bis kein Gewinn mehr kommt.
- **Bonusrunden**: 3 — *Carpe DIEm Spins* (3 Scatter, 5 Spins, Wilds sticky auf der obersten
  Position von Walze 2), *Super Carpe DIEm Spins* (4 Scatter, 7 Spins, Wilds sticky oben und
  unten auf Walze 2), *Mega Carpe DIEm Spins* (5 Scatter, 10 Spins, Wilds sticky auf allen
  Positionen von Walze 2). In allen drei Runden werden Positionsmultiplikatoren nie
  zurueckgesetzt; 2/3/4/5 Scatter geben +2/+3/+4/+5 Spins.
  Weiteres Symbol: **Plot Twist** — wertet alle sticky Symbole auf ein hoeheres Symbol auf.
  Booster: Bonus Booster 2x; Print Spins x20 fuer 9x, Printier x250 fuer 90x,
  Printiest x1.000 fuer 350x. Buys: Carpe DIEm 70x, Super 200x, Mega 400x, Lucky Draw 185x.
- **Max Win**: 9.999x [BELEGT, NLC-DB] — sehr niedrig fuer NLC
- **RTP**: 96,09 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10; idx 20.55; Hit 22,31 %
- **Mechaniken**: xSplit®, xGOD®
- **Vertical**: `rng` in der NLC-DB
- **Demo**: `https://nolimitcity.com/demo?game=CrazyExGirlfriend` — tableId `CrazyExGirlfriend`
- **Review**: bigwinboard.com/crazy-ex-girlfriend-nolimit-city-slot-review/ (2025-11-24)

## 16. Bizarre

- **Erscheinungsdatum**: 2025-11-18 (Demo 2025-11-11) [BELEGT, NLC-DB]
- **Raster**: 5x4 (4-4-4-4-4) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **lines — 20 Gewinnlinien**, von links [BELEGT, bigwinboard]
- **Kernmechanik**: xSplit auf der linken oder rechten Aussenwalze (einzeln oder voll gestapelt)
  spaltet alle Symbole seiner Reihe und wird danach selbst zum Wild.
- **Bonusrunden**: 2 plus eine dritte Kaufrunde —
  *Chimera Spins* (3 Scatter, 3 Spins; Scatter auf der Mittelwalze wird zum sticky Wild;
  vor Rundenstart drehen die drei mittleren Walzen und sammeln Wilds und Extra-Spin-Symbole),
  *Super Chimera Spins* (2 Scatter + 1 Super-Scatter, 3 Spins; alle Scatter werden zu sticky
  Wilds).
  **Coinage** (200x Kauf): eigene Runde, in der nur Coins mit 1x bis 1.000x und Spezialsymbole
  landen; Collector sammelt alle sichtbaren Coins ein, xSplit verdoppelt sie.
  Booster: xBoost 2x (Scatter auf Walze 2, ggf. Super-Scatter, 3-fache Trigger-Chance).
- **Max Win**: 20.000x [BELEGT, NLC-DB]
- **RTP**: 96,06 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "extremely volatile"; idx 24.26; Hit 24,59 %
- **Mechaniken**: xSplit®, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=Bizarre` — tableId `Bizarre`
- **Review**: bigwinboard.com/bizarre-nolimit-city-slot-review/ (2025-11-11)

## 17. Disorder

- **Erscheinungsdatum**: 2025-11-04 (Demo 2025-10-27) [BELEGT, NLC-DB]
- **Raster**: 4-3-4-3-4-3 (6 Walzen im Zickzack) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (1.728) [BELEGT, bigwinboard]
- **Kernmechanik**: Fire Frames — Rahmen erscheinen zufaellig; jedes Symbol, das in einem Rahmen
  landet, wird gespalten (Zahlsymbole bis 16-fach, Scatter werden zu Super-Scattern).
  Die Zahl der Fire Frames schaltet stufenweise Enhancer Cells unter Walze 2, 4 und 6 frei
  (4 Rahmen -> Zelle 2; 7 -> Zellen 2 und 4; 9 -> alle drei).
- **Bonusrunden**: 3 — *Obsessive Compulsive Spins* (3 Scatter inkl. max. 1 Super-Scatter,
  6+ Spins), *Antisocial Personality Spins* (Upgrade bei 2-3 Super-Scattern),
  *Severe Dissociative Identity Spins* (Upgrade bei 4 Super-Scattern).
  Spinzahl ueber Scattertyp: normaler Scatter +2 Spins, Super-Scatter +3 Spins.
  Enhancer-Cell-Symbole: Molotov, Delusion, Paranoia Multiplier (x1 bis x999),
  Nuclear Wild, xBomb, Family Symbol (eines von 5).
- **Max Win**: 23.500x [BELEGT, NLC-DB]
- **RTP**: 96,11 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 8/10; idx **27.20**; Hit 25,95 %
- **Mechaniken**: Infectious xWays®, xBomb®, xTra™
- **Thema-Notiz**: erzaehlerisch an *Mental* angebunden — Familienvater John kippt ins Wahnhafte.
  Die Bonusrundennamen sind Diagnosen. Beispiel dafuer, wie NLC Thema und Bonusnamen koppelt.
- **Demo**: `https://nolimitcity.com/demo?game=Disorder` — tableId `Disorder`
- **Review**: bigwinboard.com/disorder-nolimit-city-slot-review/ (2025-10-29)

## 18. Bangkok Hilton

- **Erscheinungsdatum**: 2025-10-28 (Demo 2025-10-21) [BELEGT, NLC-DB]
- **Raster**: 6 Walzen, 2-3-4-4-4-4, plus 4 gesperrte Enhancer Cells ueber den letzten
  4 Walzen [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways — **152 "connected ways"**, steigt durch xSplit
  [BELEGT, bigwinboard]
- **Kernmechanik**: Scatter landen nur auf Walze 3-6 und verwandeln sich im Basisspiel in Wilds;
  jeder gelandete Scatter oeffnet die Enhancer Cell seiner Walze, die einen von sechs Modifikatoren
  aufdeckt.
- **Bonusrunden**: 2 — *Isolation Spins* (3 Scatter, 7 Spins; Enhancer Cells der Trigger-Walzen
  offen, 1-3 sticky xWays), *Execution Spins* (4 Scatter, 10 Spins; alle Enhancer Cells offen,
  1-4 sticky xWays). Ein Scatter waehrend Isolation Spins upgradet auf Execution Spins und
  gibt +3 Spins. Erwaehnt wird zusaetzlich eine *Unbarred Spins*-Runde (vermutlich Kaufoption)
  — **[UNSICHER]**, in der Demo pruefen.
  Enhancer-Modifikatoren: xSplit Reel, xSplit Row, xWays, Doubled Inmate, Sticky Wild, Wild Reel.
  Booster: xBoost 1 fuer 2.5x, xBoost 2 fuer 20x.
- **Max Win**: 44.444x [BELEGT, NLC-DB]
- **RTP**: 96,10 % (vier RTP-Varianten, nicht drei) [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx **27.26**; Hit 26,70 %
- **Mechaniken**: xWays®, xSplit®
- **Demo**: `https://nolimitcity.com/demo?game=BangkokHilton` — tableId `BangkokHilton`
- **Review**: bigwinboard.com/bangkok-hilton-nolimit-city-slot-review/ (2025-10-21)

## 19. Breakout

- **Erscheinungsdatum**: 2025-10-14 (Demo 2025-10-07) [BELEGT, NLC-DB]
- **Raster**: 5x4 (4-4-4-4-4) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **lines — 20 Gewinnlinien** [BELEGT, bigwinboard]
- **Kernmechanik**: Syndicate Multiplier — jedes High-Pay-Symbol hat ein eigenes
  Multiplikatorsymbol (x2 bis x100); landet es, uebertraegt es seinen Wert auf alle Instanzen
  des zugehoerigen Symbols. Mehrere gleiche addieren sich.
- **Bonusrunden**: 2 — *Breakout Spins* (3 Scatter, 7 Spins; Syndicate-Multiplikatoren bleiben;
  zusaetzlicher Scatter +3 Spins; ein zweiter Scatter upgradet auf Clearout Spins),
  *Clearout Spins* (4 Scatter; startet mit 1 Leben pro High-Pay-Symbol; das Kill-Symbol
  entfernt High-Pay-Symbole dauerhaft und uebertraegt deren Multiplikator auf das hoechste
  noch aktive Symbol).
  Dazu **Chain Reaction Respins** im Basisspiel: ab 6 gleichen High-Pay-Symbolen Respin mit
  sticky Triggern.
  Booster: Bonus Chase 2x (4-fache Trigger-Chance), Syndicate Multiplier 20x,
  x100 Syndicate Multiplier 90x.
- **Max Win**: 20.000x [BELEGT, NLC-DB]
- **RTP**: 96,07 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx **13.49** (auffallend niedrig, milder
  als der Rest des Katalogs); Hit 23,38 %
- **Mechaniken**: keine registrierte x-Mechanik — seltener Fall bei NLC
- **Demo**: `https://nolimitcity.com/demo?game=Breakout` — tableId `Breakout`
- **Review**: bigwinboard.com/breakout-nolimit-city-slot-review/ (2025-10-05)

## 20. Dead Men Walking

- **Erscheinungsdatum**: 2025-09-09 (Demo 2025-09-09) [BELEGT, NLC-DB]
- **Raster**: 5x3 (3-3-3-3-3); Bonusrunden laufen auf einem separaten **5x5-Gitter**
  [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **lines — 17 Gewinnlinien** im Basisspiel; die Bonusrunden sind
  ein reines Coin-Collect-Spiel [BELEGT, bigwinboard]
- **Kernmechanik**: xNudge Wilds mit "Dead Man's March" — ein voll sichtbares xNudge Wild
  wandert auf Respins Schritt fuer Schritt nach links und erhoeht dabei pro Schritt seinen
  Multiplikator; erreicht es die linke Aussenwalze, uebergibt es seinen Multiplikator an das
  naechste xNudge Wild.
- **Bonusrunden**: 2 — *Dead Man's Gold Bonus Spins* (3/4/5 Scatter = 3/4/5 Spins),
  *Reaper's Gold* (3/4/5 goldene Scatter = 3/4/5 Spins; Feature-Coins loesen sofort beim
  Landen aus statt erst beim Einsammeln).
  Beide auf 5x5, nur Coins landen; 3+ Coins vertikal oder horizontal in Linie werden
  eingesammelt. Feature-Coins: Collector, Cloner, Multiplier, King's Grace (setzt den
  Spinzaehler zurueck).
  Basisspiel-Modifikatoren als Schriftrollen ueber drei Feuerstellen: xWays (orange),
  Infectious Wild (rot), xSplit (grau).
- **Max Win**: 25.313x [BELEGT, NLC-DB]
- **RTP**: 96,20 % (vier RTP-Modelle) [BELEGT, beide Quellen] — hoechster Wert im Katalog
- **Volatilitaet**: bwb 8/10; idx 20.06; Hit 24,17 %
- **Mechaniken**: xWays®, xNudge®, xSplit®, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=DeadMenWalking` — tableId `DeadMenWalking`
- **Review**: bigwinboard.com/dead-men-walking-nolimit-city-slot-review/ (2025-08-31)

## 21. Gator Hunters

- **Erscheinungsdatum**: 2025-08-19 (Demo 2025-08-11) [BELEGT, NLC-DB]
- **Raster**: 6x5 (5-5-5-5-5-5) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **scatter pays** — 8-9 gleiche zahlen 0,15x bis 2,5x, 14+ zahlen
  5x bis 60x [BELEGT, bigwinboard]
- **Kernmechanik**: Revolver mit Kugeln statt Positionsmultiplikatoren — ein Gesamtmultiplikator
  wird von Kugelwerten gefuettert. Kugelfarben: Lila x2-x8, Blau x10-x20, Orange x30-x75,
  Rot x100-x500, Weiss x1.000-x2.000. Bis zu 6 Revolver gleichzeitig.
- **Bonusrunden**: **4** — *Swamp Spins* (3 Scatter, 10 Spins, 1 Upgrade),
  *Frenzy Spins* (4 Scatter, 12 Spins, 2 Upgrades),
  *Gator Spins* (5 Scatter, 15 Spins, 3 Upgrades),
  *Apex Predator Spins* (6 Scatter, 18 Spins, 4 Upgrades, Super Revolvers werden zu
  Super Fire Revolvers).
  Upgrades: Extra Bullet x2, Extra Bullet x10, Super Eaters, Super Revolvers.
  Nachtriggern: 2/3/4/5/6 Scatter in der Runde geben +3/+5/+7/+10/+15 Spins.
  Eater-Symbol: raeumt bei Nullrunde zufaellige Symbole und wird danach Wild;
  Super Eater bekommt dabei x2/x3/x10.
  Booster: 2.5x Scatter-Garantie.
- **Max Win**: 25.000x [BELEGT, NLC-DB]
- **RTP**: 96,11 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx 20.04; Hit 17,23 % (niedrig)
- **Mechaniken**: xTra™
- **Demo**: `https://nolimitcity.com/demo?game=GatorHunters` — tableId `GatorHunters`
- **Review**: bigwinboard.com/gator-hunters-nolimit-city-slot-review/ (2025-08-12)

## 22. Seamen

- **Erscheinungsdatum**: 2025-08-05 (Demo 2025-07-29) [BELEGT, NLC-DB]
- **Raster**: 4 Walzen, 3-5-5-3 (identisch mit dem Nachfolger Soaked By Seamen) [BELEGT, NLC-DB]
- **Auszahlungsmodell**: ways — 270 im Grundzustand, steigt durch Positionsmultiplikatoren
  in Millionenhoehe [BELEGT, bigwinboard]
- **Kernmechanik**: Win Respins mit Fire Frames (die Vorlage, die Soaked By Seamen weiterfuehrt):
  gewonnene Positionen respinnen, +1 Multiplikator pro Respin, pro Respin kommt ein Fire Frame
  dazu, das +1 gibt, bei Gewinnsymbolen +2.
- **Bonusrunden**: 2 — *Rigged Spins* (3 Scatter, 5 Spins), *Super Rigged Spins*
  (4 Scatter, 7 Spins, mehr Fire Frames pro Spin).
  Bomben-Typen: Coconut (+5 bis +100 Positionsmultiplikator), Cross Bomb (raeumt Reihe und
  Spalte), Naval Mine (raeumt alle Low-Pays). Molotov Fire wird Wild und setzt Fire Frames
  auf die ganze Spalte.
  Booster: Bonus Booster 2.5x, Big Load Spins 9x (x3 auf allen Positionen),
  Bigger Load Spins 80x (x6), Coconut Spins 2.000x (Coconuts auf allen Positionen).
  Buys: Rigged 100x, Super Rigged 500x, Lucky Draw 220x.
- **Max Win**: 20.000x [BELEGT, NLC-DB]
- **RTP**: 96,04 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx 16.20; Hit 20,20 %
- **Mechaniken**: xWays®, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=Seamen` — tableId `Seamen`
- **Review**: bigwinboard.com/seamen-nolimit-city-slot-review/ (2025-07-29)
- **Vergleichswert**: Seamen und Soaked By Seamen haben dasselbe Raster, fast identischen
  Varianzindex (16.19 gegen 16.19) und dieselbe Kernmechanik. Das ist der beste Paarvergleich
  im Katalog fuer die Frage "was aendert ein Reskin, was bleibt".

## 23. Tsar Wars

- **Erscheinungsdatum**: 2025-07-22 (Demo 2025-07-21) [BELEGT, NLC-DB]
- **Raster**: 6x6 [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **cluster pays** — 5+ gleiche horizontal und/oder vertikal verbunden;
  5er zahlen 0,1x-0,6x, 15+ zahlen 2,5x-50x [BELEGT, bigwinboard]
- **Kernmechanik**: Avalanche mit ausserhalb des Gitters angezeigtem Multiplikator, der pro
  Lawine um +1 steigt, plus Big Symbols in 1x1, 2x2 und 3x3.
- **Bonusrunden**: 3 — *Destruction Spin* (Destruction-Meter mit 25 gesammelten Gewinnsymbolen
  voll; Wild Rush, Force Shift und xBomb Wild loesen garantiert je einmal aus),
  *Revolution Spins* (Meter waehrend eines Destruction Spins erneut voll; der Spieler waehlt
  Wild Rush, Force Shift oder xBomb Wilds mit 5, 6 oder 7 Freispielen; Start mit x15
  Multiplikator), *Tsar Side Spins* (6 Spins, ausgeloest durch das Tsar-Side-Bonus-Symbol
  waehrend eines Destruction Spins).
  Drei Figuren-Modifikatoren: Wild Rush, Force Shift, xBomb Wild.
  Trapped Wild: markiertes Symbol wird beim Gewinn zum Wild und bleibt fuer die naechste Lawine.
- **Max Win**: 19.775x [BELEGT, NLC-DB]
- **RTP**: 96,05 % (bigwinboard nennt eine Spanne 96,01-96,05 %, vier Konfigurationen)
  [BELEGT, beide Quellen]
- **Volatilitaet**: idx **13.43** (mild fuer NLC); Hit 21,20 %
- **Mechaniken**: xBomb®
- **Sub**: **Labs** — Nolimit Labs, die kleinere Linie
- **Demo**: `https://nolimitcity.com/demo?game=TsarWars` — tableId `TsarWars`
- **Review**: bigwinboard.com/tsar-wars-nolimit-city-slot-review/ (2025-07-13)

## 24. Brute Force: Alien Onslaught

- **Erscheinungsdatum**: 2025-07-08 (Demo 2025-07-07) [BELEGT, NLC-DB]
- **Raster**: 6x5 (5-5-5-5-5-5) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **lines — 30 Gewinnlinien**, von links [BELEGT, bigwinboard]
- **Kernmechanik**: vier verschiedene xNudge Wilds mit eigenen Multiplikator-Obergrenzen —
  Joshua (+1 pro Nudge, max x7), Jason (+2, max x15), Jade (+5, max x40),
  Xylox (+1, sammelt zusaetzlich die Multiplikatoren der drei anderen ein).
  Ein xNudge-Meter zeigt die Summe.
- **Bonusrunden**: **5**, unterschieden ueber Scatterfarbe —
  *REDemption Spins* (3 Scatter, davon min. 2 rote, 10 Spins),
  *Super REDemption Spins* (4 Scatter, min. 3 rote, 10 Spins),
  *BLU Genesis Spins* (3 Scatter, min. 2 blaue, 10 Spins),
  *Super BLU Genesis Spins* (4 Scatter, min. 3 blaue, 10 Spins),
  *Stellar Punishment Spins* (2 rote + 2 blaue Scatter, 10 Spins).
  Alle 10 Spins; die Runden unterscheiden sich darin, welche xNudge Wilds landen duerfen und
  welche sticky werden. Zwei Scatterfarben statt Scatterzahl als Verzweigung — der einzige
  Titel im Katalog mit dieser Loesung.
- **Max Win**: 80.000x [BELEGT, NLC-DB] — zweithoechster im Katalog nach Tombstone Slaughter
- **RTP**: 96,01 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "Extreme"; idx **31.61**; Hit 21,28 %
- **Mechaniken**: xNudge®
- **Demo**: `https://nolimitcity.com/demo?game=BruteForceAlienOnslaught` — tableId
  `BruteForceAlienOnslaught`
- **Review**: bigwinboard.com/brute-force-alien-onslaught-nolimit-city-slot-review/ (2025-07-01)

## 25. Flight Mode

- **Erscheinungsdatum**: 2025-06-17 (Demo 2025-06-16) [BELEGT, NLC-DB]
- **Raster**: 6x4 (4-4-4-4-4-4); die vierte Reihe ist gesperrt und enthaelt Max-Win-Symbole
  [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (729) [BELEGT, bigwinboard]
- **Kernmechanik**: "Next Multiplier" — entfernte Symbole und Multiplier-Increaser fuettern
  einen Multiplikator, der auf die *naechsten* einfallenden Symbole gelegt wird, statt auf
  Positionen zu haften.
- **Bonusrunden**: 1 — *Flee Spins* (3/4/5 Scatter = 6/9/12 Spins; der Fortschritt des
  Next-Multiplier bleibt ueber die Runde erhalten, freigeschaltete Max-Win-Symbole bleiben offen).
  Weitere Symbole: Bomb (raeumt Reihe und Walze, schaltet das Max-Win-Symbol seiner Walze frei),
  xHole (saugt alle Symbole ein und speit sie mit dem naechsten Multiplikatorwert auf
  Zufallspositionen aus), Multiplier Increaser (x2 bis x10 auf den naechsten Multiplikator),
  Golden Multiplier Increaser (verdoppelt ihn).
  Booster: Scatter 3.3x, xHole 6x, Print Spins x30 fuer 11x, Printier x268 fuer 90x,
  Printiest x911 fuer 270x. Buys: 6/9/12/zufaellige Freispiele fuer 90x/220x/500x/211x,
  God Mode 911x.
- **Max Win**: **5.051x** [BELEGT, NLC-DB] — mit Abstand der niedrigste Max Win im Katalog
- **RTP**: 96,07 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 8/10; idx **8.68** — der niedrigste Varianzindex aller 45 Titel
- **Mechaniken**: xGOD®, xHole™, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=FlightMode` — tableId `FlightMode`
- **Review**: bigwinboard.com/flight-mode-nolimit-city-slot-review/ (2025-06-09)

## 26. Fire in the Hole 3

- **Erscheinungsdatum**: 2025-06-03 (Demo 2025-06-02) [BELEGT, NLC-DB]
- **Raster**: 6 Walzen, Start mit 3 aktiven Reihen, jede Kollaps-Stufe oeffnet eine weitere
  bis maximal 6 [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways — bis **46.656** bei voller Oeffnung [BELEGT, bigwinboard]
- **Kernmechanik**: Eisbloecke ("Ice Buried") verdecken Features; xBomb Wilds sprengen sie frei,
  jede Explosion hebt den Gewinnmultiplikator fuer den naechsten Kollaps. Ein 2x2-Max-Symbol
  im Eis zahlt den Max Win, wenn es komplett freigelegt wird.
- **Bonusrunden**: 2 Ebenen — *Lucky Wagon Spins* (3/4/5 Scatter oeffnet 2/3/4 Reihen; 3 Spins,
  die bei jedem gelandeten Coin auf 3 zurueckgesetzt werden; 6 Scatter startet mit
  Persistent Dwarf und 4 offenen Reihen) und die eingeschobenen *Frozen Wagon Spins*
  (3 Spins, ausgeloest durch xHole in der Bonusrunde, oberste Enhancer-Reihe enthaelt nur Coins).
  Lucky-Wagon-Enhancer in der obersten Reihe: Coin Values, Multipliers, Dynamite,
  Persistent Dynamite, Persistent Dwarf, Evil Dwarf (Golden Spin), xHole, Collect Chests.
  Weitere Basisspiel-Features: Wild Mining (3-6 gleiche Symbole in Linie ohne Gewinn erzeugen
  1-4 Wilds), xHole (zieht Symbole ein und spuckt sie gesplittet aus), xSplit.
- **Max Win**: 70.000x [BELEGT, NLC-DB]
- **RTP**: 96,05 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "extremely volatile"; idx **30.93**; Hit 22,18 %
- **Mechaniken**: xGOD®, xHole™, xSplit®, xBomb®
- **Demo**: `https://nolimitcity.com/demo?game=FireInTheHole3` — tableId `FireInTheHole3`
- **Review**: bigwinboard.com/fire-in-the-hole-3-nolimit-city-slot-review/ (2025-05-26)

## 27. Kill Em All

- **Erscheinungsdatum**: 2025-05-20 (Demo 2025-05-19) [BELEGT, NLC-DB]
- **Raster**: **eine Reihe mit 3 Positionen** (DB: `1-1-1`), waechst nie darueber hinaus
  [BELEGT, beide Quellen] — das radikalste Layout im Katalog
- **Auszahlungsmodell**: kein Linien-, Ways- oder Clustermodell. Auszahlung ueber Truhen und
  Monster-Kills: jedes gelandete Symbol ausser dem X loest einen Respin aus, Waffensymbole
  treffen das Monster, getoetete Monster geben Truhen mit Auszahlung.
- **Kernmechanik**: Monsterschlange als Fortschrittsleiste — Monster 4, 8 und 12 sind Bosse
  und geben Truhenstufe 2, 3 und 4 plus ein Level-Up-Feature, das bis Rundenende bleibt
  (max. 3 gleichzeitig, in der Bonusrunde 4).
- **Bonusrunden**: 2 — *Dungeon Smackdown Spins* (3 Scatter, 5 Spins; Fortschritt aus dem
  Basisspiel wird uebernommen und bleibt persistent; jeder Waffentreffer gibt +1 Spin),
  *Dungeon Domination Spins* (2 Scatter + 1 Super-Scatter, 5 Spins; wie oben, aber bis zu
  4 Level-Up-Features gleichzeitig).
  Truhen-Features: Multiplier x2-x5, Respin/Freespin +2, Bonus / Super Bonus,
  Chest Upgrade, Double Chests, Shrink Potion, Silver Sword.
  Level-Up-Features: Sticky Multiplier x2-x5, Extra Chests, Weapon Upgrade, Chest Upgrade,
  Golden Sword, "Attack, Attack, Attack!!".
- **Max Win**: 11.916x [BELEGT, NLC-DB]
- **RTP**: 96,06 % (vier Varianten) [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 8/10; idx 23.23; Hit 16,74 %
- **Mechaniken**: xGOD®, xTra™
- **Sub**: **Labs**
- **Demo**: `https://nolimitcity.com/demo?game=KillEmAll` — tableId `KillEmAll`
- **Review**: bigwinboard.com/kill-em-all-nolimit-city-slot-review/ (2025-05-13)

## 28. Highway to Hell

- **Erscheinungsdatum**: 2025-04-22 (Demo 2025-04-21) [BELEGT, NLC-DB]
- **Raster**: 6x4 (4-4-4-4-4-4) plus Enhancer-Cell-Reihe [BELEGT, NLC-DB]
- **Auszahlungsmodell**: ways (1.296, steigt beim Freischalten der Enhancer Cells und bei Splits)
  [BELEGT, bigwinboard]
- **Kernmechanik**: **Avasplit-Effekt** — wenn Gewinnsymbole explodieren, werden zufaellig
  einige der verbleibenden Symbole ausgewaehlt und ihre Symbolgroesse um +1 erhoeht.
  Enhancer Cells oeffnen sich mit jedem Gewinn von links nach rechts.
- **Bonusrunden**: 1 — *Hell Spins* (3 Scatter oder Hellevator Boosters, 8 Freispiele).
  Hellevator Booster bleiben die ganze Runde auf den Walzen und tragen einen Multiplikator,
  der ueber die Runde weiterlaeuft. Ein Scattermeter: 3 gesammelte Scatter geben +2 Spins und
  einen zusaetzlichen Hellevator Booster.
  Demon-Symbol: raeumt zufaellig Symbole und wird danach zu einem Zahlsymbol mit einem
  Multiplikator in Hoehe der geraeumten Symbolzahl.
  Booster: xBet 2.4x, Bonus Hunt 15x. Buys: Freispiele 60x, mit 1/2/3 Hellevator Boosters
  100x/180x/350x, Lucky Draw 162x, God Mode 3.800x.
- **Max Win**: 20.066x [BELEGT, NLC-DB]
- **RTP**: 96,03 % (vier Varianten) [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "high"; idx 16.91; Hit **27,74 %** (hohe Trefferquote)
- **Mechaniken**: xBet®, xNudge®, xSplit®, xWays®, xTra™
- **Demo**: `https://nolimitcity.com/demo?game=HighwayToHell` — tableId `HighwayToHell`
- **Review**: bigwinboard.com/highway-to-hell-nolimit-city-slot-review/ (2025-04-14)

## 29. Blood Diamond

- **Erscheinungsdatum**: 2025-04-08 (Demo 2025-04-07) [BELEGT, NLC-DB]
- **Raster**: 5x4 (4-4-4-4-4) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways — **fixe 1.024**, kein Splitting, keine Walzenexpansion
  [BELEGT, bigwinboard]. Seltener Fall: NLC laesst die Ways hier konstant.
- **Kernmechanik**: Chained Reels — 2 oder mehr Walzen werden verkettet und landen identische
  Symbole nebeneinander; xNudge Desire wirft 1 bis 5 xNudge Wilds gleichzeitig ein.
- **Bonusrunden**: 3 — *Oppression Spins*, *Domination Spins*, *Enslavement Spins*
  [BELEGT, bigwinboard; Trigger-/Spinzahlen im abgegriffenen Teil nicht enthalten, **[UNSICHER]**]
- **Max Win**: 14.780x [BELEGT, NLC-DB]; Max-Win-Wahrscheinlichkeit 1 zu ~1,2 Mio Spins
- **RTP**: 96,14 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10; idx 26.33; Hit 20,98 %; Freispielfrequenz 1 zu 278
- **Mechaniken**: xBet®, xNudge®
- **Demo**: `https://nolimitcity.com/demo?game=BloodDiamond` — tableId `BloodDiamond`
- **Review**: bigwinboard.com/blood-diamond-nolimit-city-slot-review/ (2025-04-01)

## 30. Mental II

- **Erscheinungsdatum**: 2025-03-25 (Demo 2025-03-24) [BELEGT, NLC-DB]
- **Raster**: 3-2-3-2-3 (Zickzack, 5 Walzen) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways — nur 108 im Grundzustand, waechst massiv durch Splits
  [BELEGT, bigwinboard]
- **Kernmechanik**: Fire Frames (1 bis 13 Positionen, spalten Symbole in 2) und Fire Reels
  (1 bis 5 ganze Walzen, spalten in 3) — die Feldbreite bleibt, die Symbolzahl explodiert.
- **Bonusrunden**: 3 — *Surgery Spins*, *Bloodletting Spins*, *Experimental Spins*
  [BELEGT, bigwinboard]. Dazu Dead Patients (2+ Symbole decken ein Patientensymbol mit
  Multiplikator x5 bis **x9.999** auf), Enhancer Cells unter Walze 2, 3 und 4,
  xHole, xMental, Mental Transform, God Mode.
- **Max Win**: **99.999x** [BELEGT, NLC-DB]
- **RTP**: 96,06 % [BELEGT, beide Quellen]
- **Volatilitaet**: **12/10 "Insane"** (NLCs eigene Ueberskala); idx **41.54**;
  Hit **31,41 %** (hoechste Trefferquote im Katalog — viele kleine Treffer, extreme Ausschlaege);
  Freispielfrequenz 1 zu 269
- **Mechaniken**: xWays®, xSplit®, xGOD®, xNudge®, xMental™
- **Sub**: **OTL** (Over The Limit) — die Extremlinie
- **Demo**: `https://nolimitcity.com/demo?game=Mental2` — tableId `Mental2`
- **Review**: bigwinboard.com/mental-2-nolimit-city-slot-review/ (2025-03-16)

## 31. Home of the Brave

- **Erscheinungsdatum**: 2025-03-11 (Demo 2025-03-10) [BELEGT, NLC-DB]
- **Raster**: 5x4 (4-4-4-4-4), darueber ein **Foerderband**, links und rechts je eine
  **Hot Sauce Reel** — drei Zusatzflaechen um das Hauptfeld [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (1.024) [BELEGT, bigwinboard]
- **Kernmechanik**: Das Foerderband ueber den Walzen speist Symbole nach, sobald durch Gewinne
  oder xBomb-Explosionen Luecken entstehen — die Feature-Zufuhr ist raeumlich getrennt vom Feld.
- **Bonusrunden**: 2 — *Covfefe Spins*, *Dog Eating Spins*; dazu **The Cap Win Machine**
  als eigene Kaufebene [BELEGT, bigwinboard; Trigger-/Spinzahlen **[UNSICHER]**]
  Foerderband-Symbole: Wild Launch Button (startet die Hot Sauce Reels), Wild Doughnut,
  xNudge Wild Tower (nudged bis zur untersten Reihe, wird 4 Positionen hoch).
- **Max Win**: 61.446x [BELEGT, NLC-DB]; Max-Win-Wahrscheinlichkeit 1 zu ~13,8 Mio
- **RTP**: 96,00 % [BELEGT, beide Quellen]
- **Volatilitaet**: **12 "Insane"**; idx **28.79**; Hit 23,46 %; Freispielfrequenz 1 zu 246
- **Mechaniken**: xBet®, xBomb®, xGOD®, xNudge®, xSplit®
- **Demo**: `https://nolimitcity.com/demo?game=HomeOfTheBrave` — tableId `HomeOfTheBrave`
- **Review**: bigwinboard.com/home-of-the-brave-nolimit-city-slot-review/ (2025-03-03)

## 32. Dead, Dead Or Deader

- **Erscheinungsdatum**: 2025-02-25 (Demo 2025-02-18) [BELEGT, NLC-DB]
- **Raster**: 5x3 (3-3-3-3-3) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways — **fixe 243**, kein xSplit [BELEGT, bigwinboard]
- **Kernmechanik**: Wild-Multiplikatoren nach Walzenposition — das erste Wild auf der linken
  Walze hat x1, auf der naechsten x2 und so weiter bis x5. xNudge Wilds landen nur auf den
  drei mittleren Walzen.
- **Bonusrunden**: 2 — *Dead Spins*, *Deader Spins* [BELEGT, bigwinboard;
  Trigger-/Spinzahlen **[UNSICHER]**]
- **Max Win**: 19.349x [BELEGT, NLC-DB]; Max-Win-Wahrscheinlichkeit 1 zu ~802.000
  (die guenstigste Max-Win-Chance im ganzen Katalog)
- **RTP**: 96,09 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10; idx 23.78; Hit 26,88 %; Freispielfrequenz 1 zu 337
- **Mechaniken**: xBet®, xNudge®, xGOD®
- **Demo**: `https://nolimitcity.com/demo?game=DeadDeadOrDeader` — tableId `DeadDeadOrDeader`
- **Review**: bigwinboard.com/dead-dead-or-deader-nolimit-city-slot-review/ (2025-02-17)

## 33. Duck Hunters

- **Erscheinungsdatum**: 2025-02-11 (Demo 2025-02-07) [BELEGT, NLC-DB]
- **Raster**: 6x5 (5-5-5-5-5-5) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **scatter pays** — 8 oder mehr gleiche Symbole irgendwo im Feld
  [BELEGT, bigwinboard]. NLCs erster Scatter-Pays-Titel.
- **Kernmechanik**: Positionsmultiplikatoren — geraeumte Positionen bekommen x2, verdoppeln sich
  bei erneutem Gewinn, bis x8.192. (Der Nachfolger Happy Hour uebernimmt das eins zu eins.)
- **Bonusrunden**: 3 — *Duck Hunt Spins*, *Hawk Eye Spins*, *Big Game Spins*
  (3 / 4 / 5 Scatter, mit 1 / 2 / 3 Upgrades) [BELEGT, bigwinboard]
- **Max Win**: 30.000x [BELEGT, NLC-DB]; Max-Win-Wahrscheinlichkeit 1 zu 22 Mio
- **RTP**: 96,05 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx 18.03; Hit 17,07 %;
  Freispielfrequenz 1 zu 203
- **Mechaniken**: Infectious xWays®, xBet®, xWays®, xTra™
- **Sub**: **Labs**
- **Demo**: `https://nolimitcity.com/demo?game=DuckHunters` — tableId `DuckHunters`
- **Review**: bigwinboard.com/duck-hunters-nolimit-city-slot-review/ (2025-02-05)

## 34. Tombstone Slaughter: El Gordo's Revenge

- **Erscheinungsdatum**: 2025-01-28 (Demo 2025-01-20) [BELEGT, NLC-DB]
- **Raster**: 2-3-3-3-3-2 (6 Walzen) [BELEGT, NLC-DB]
- **Auszahlungsmodell**: ways (324 im Grundzustand, expandierbar) [BELEGT, bigwinboard]
- **Kernmechanik**: xNudge Wilds auf den vier mittleren Walzen plus **xRip** — der
  El-Gordo's-Revenge-Meter treibt die Runde in Richtung des extremsten Max Win im Katalog.
- **Bonusrunden**: 2 — *Slaughter Spins*, *Massacre Spins*, dazu die Quick-Draw-Features und
  der *El Gordo's Revenge Meter* als dritte Ebene [BELEGT, bigwinboard;
  Trigger-/Spinzahlen **[UNSICHER]**]
- **Max Win**: **500.000x** [BELEGT, NLC-DB] — der hoechste Max Win im gesamten NLC-Katalog;
  Max-Win-Wahrscheinlichkeit 1 zu 189 Mio
- **RTP**: 96,00 % (bigwinboard: 96,01 %) [BELEGT, beide Quellen]
- **Volatilitaet**: **12/10**; idx **49.95** (hoechster regulaerer Wert im Katalog);
  Hit **9,39 %** — nur jeder elfte Spin trifft ueberhaupt; Freispielfrequenz 1 zu 258
- **Mechaniken**: xSplit®, xNudge®, xRip®, xBet®
- **Sub**: **OTL** (Over The Limit)
- **Einsatzspanne**: ab 0,10 (statt der ueblichen 0,20) [BELEGT, bigwinboard]
- **Demo**: `https://nolimitcity.com/demo?game=TombstoneSlaughter` — tableId `TombstoneSlaughter`
- **Review**: bigwinboard.com/tombstone-slaughter-el-gordos-revenge-nolimit-city-slot-review/
  (2025-01-20)

## 35. xWays Hoarder 2

- **Erscheinungsdatum**: 2025-01-14 (Demo 2025-01-10) [BELEGT, NLC-DB]
- **Raster**: 6x3 (3-3-3-3-3-3) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (729, steigt stark durch Splits) [BELEGT, bigwinboard]
- **Kernmechanik**: xWays landen auf Walze 2 bis 5 und ihre Groesse haengt davon ab, wie viele
  von ihnen verbunden sind — ein einzelnes xWays wird 2-4 gross, zwei auf derselben Walze
  werden 3-8 gross. Die Mechanik belohnt Haeufung, nicht Einzeltreffer.
- **Bonusrunden**: 3 — *Raid Spins*, *Plunder Spins*, *Binge Spins*; dazu **Loot Respins**
  im Basisspiel [BELEGT, bigwinboard; Trigger-/Spinzahlen **[UNSICHER]**]
- **Max Win**: 25.920x [BELEGT, NLC-DB]; Max-Win-Wahrscheinlichkeit 1 zu ~928.246
- **RTP**: 96,14 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "Extreme"; idx **37.16**; Hit 21,50 %; Freispielfrequenz 1 zu 305
- **Mechaniken**: xBet®, xWays®, xSplit®
- **Demo**: `https://nolimitcity.com/demo?game=XwaysHoarder2` — tableId `XwaysHoarder2`
- **Review**: bigwinboard.com/xways-hoarder-2-nolimit-city-slot-review/ (2025-01-09)

## 36. Outsourced: Payday

- **Erscheinungsdatum**: 2024-12-17 (Demo 2024-12-03) [BELEGT, NLC-DB]
- **Raster**: 5 Einzelpositionen (DB: `1-1-1-1-1`) — ein **Foerderband mit 5 Symbolen pro Spin**
  am unteren Rand, darueber ein Greifarm [BELEGT, beide Quellen]
- **Auszahlungsmodell**: kein Walzenmodell. Der Greifer zieht zufaellig ein Symbol vom Band;
  haelt er es fest, wird der zugehoerige Preis ausgezahlt.
- **Kernmechanik**: Greifautomat als Slot — die gesamte Spannung liegt darin, ob der Greifer
  das Symbol haelt oder fallen laesst.
- **Bonusrunden**: 1 plus Kaufmodus — *Claw Spins* (Greifer holt das Bonussymbol, ohne es fallen
  zu lassen: 3 Spins, jedes weitere Bonussymbol +3 Spins), *Safe Claw Mode* als Kaufoption.
- **Max Win**: 10.000x [BELEGT, NLC-DB]
- **RTP**: 96,00 % [BELEGT, beide Quellen]
- **Volatilitaet**: **bwb 6/10 "medium"** — der mildeste Titel im Katalog nach bigwinboard-Note;
  idx 11.08; Hit 15,08 %; **Freispielfrequenz 1 zu 94** (mit Abstand die haeufigste Bonusrunde
  im Katalog)
- **Mechaniken**: xGOD®, xBet®
- **Sub**: **Labs**
- **Demo**: `https://nolimitcity.com/demo?game=Payday` — tableId `Payday`
- **Review**: bigwinboard.com/outsourced-payday-nolimit-city-slot-review/ (2024-12-02)

## 37. Tanked

- **Erscheinungsdatum**: 2024-12-03 (Demo 2024-11-26) [BELEGT, NLC-DB]
- **Raster**: 6 Walzen mit 4-6-6-6-6-4 im Ausgangszustand, expandierbar (DB: "6x6 up to 9x9")
  [BELEGT, beide Quellen]
- **Auszahlungsmodell**: **weder ways noch lines noch cluster noch scatter** — Auszahlung
  ausschliesslich ueber das xLoot-Einsammeln durch die laufenden Figuren [BELEGT, bigwinboard]
- **Kernmechanik**: Figuren laufen ueber das Gitter und sammeln gleichfarbige Symbole ein;
  Kill Counts, Tank Boosters und Bomben raeumen und vergroessern das Feld.
- **Bonusrunden**: 3 — *Carnage Spins*, *Carnage Royale Spins*, *Mayhem Spins*
  [BELEGT, bigwinboard; Trigger-/Spinzahlen **[UNSICHER]**]
- **Max Win**: 25.000x [BELEGT, NLC-DB]
- **RTP**: 96,04 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10; idx 15.41; Hit 20,17 %; Freispielfrequenz 1 zu 249
- **Mechaniken**: xBet®, xSplit®, xGOD®, xNudge®, xBomb®, xLoot™
- **Sub**: **Labs**
- **Demo**: `https://nolimitcity.com/demo?game=Tanked` — tableId `Tanked`
- **Review**: bigwinboard.com/tanked-nolimit-city-slot-review/ (2024-11-26)

## 38. Munchies

- **Erscheinungsdatum**: 2024-11-19 (Demo 2024-11-11) [BELEGT, NLC-DB]
- **Raster**: variabel — die DB nennt "1 Reel | 2 Reels | 4 Reels" [BELEGT, NLC-DB]
- **Auszahlungsmodell**: Multiplikator- oder Leerfelder statt Symbolkombinationen;
  dazu **Linked Wins** [BELEGT, bigwinboard]
- **Kernmechanik**: Reduziertes Format — pro Spin wird entweder ein Multiplikator oder ein
  Leerfeld getroffen; die Komplexitaet kommt aus den Bonusrunden.
- **Bonusrunden**: 2 — *It's Alive!* (Bonussymbol im Hauptspiel, 10 Freispiele im
  Basisspielformat), *Devour Spins* (Super-Bonussymbol waehrend It's Alive!, +5 Freispiele
  je Bonussymbol).
- **Max Win**: 40.000x [BELEGT, NLC-DB]; Max-Win-Wahrscheinlichkeit 1 zu ~131.026
- **RTP**: 96,00 % [BELEGT, beide Quellen]
- **Volatilitaet**: bigwinboard "highly volatile"; idx 18.37; Hit **9,95 %** (zweitniedrigste
  Trefferquote im Katalog); Freispielfrequenz 1 zu 199
- **Mechaniken**: xBet®, xGOD®
- **Sub**: **Labs**
- **Demo**: `https://nolimitcity.com/demo?game=Munchies` — tableId `Munchies`
- **Review**: bigwinboard.com/munchies-nolimit-city-slot-review/ (2024-11-10)

## 39. Blood & Shadow 2

- **Erscheinungsdatum**: 2024-10-22 (Demo 2024-10-14) [BELEGT, NLC-DB]
- **Raster**: 5 Walzen mit 4 Reihen im Ausgangszustand, expandierbar auf volle 5x5
  (DB nennt den Endzustand 5-5-5-5-5) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways — 1.024 im Grundzustand, **3.125** bei voller Expansion
  [BELEGT, bigwinboard]
- **Kernmechanik**: **Ritual Bar** mit 5 Stufen — Scatter und Gewinne mit Mid- oder High-Pay
  fuellen eine Leiste (20 / 30 / 40 / 60 / 80 Punkte pro Stufe); jede Stufe schaltet ein
  gesperrtes Wild in der untersten Reihe von links frei. Ueberschuessige Punkte werden
  mitgenommen.
- **Bonusrunden**: 2 — *Terror Spins*, *Candle Spins* [BELEGT, bigwinboard;
  Trigger-/Spinzahlen **[UNSICHER]**]
- **Max Win**: 16.161x [BELEGT, NLC-DB]
- **RTP**: 96,09 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "extreme"; idx 19.13; Hit 27,14 %
- **Mechaniken**: xBet®, xSplit®
- **Demo**: `https://nolimitcity.com/demo?game=BloodAndShadow2` — tableId `BloodAndShadow2`
- **Review**: bigwinboard.com/blood-shadow-2-nolimit-city-slot-review/ (2024-10-13)

## 40. Brute Force

- **Erscheinungsdatum**: 2024-10-08 (Demo 2024-10-07) [BELEGT, NLC-DB]
- **Raster**: 5x5 (5-5-5-5-5) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways — **nur 21**, trotz 5x5-Feld [BELEGT, bigwinboard].
  Die niedrigste Ways-Zahl im ganzen Katalog; die Gewinne muessen ueber die xNudge-Multiplikatoren
  kommen, nicht ueber Kombinationsdichte.
- **Kernmechanik**: drei Typen von xNudge Wilds als 1x4-Stapel mit je eigener
  Multiplikator-Obergrenze (die Vorlage, die Alien Onslaught auf vier Typen ausbaut).
- **Bonusrunden**: 2 — *Brute Spins*, *Super Brute Spins* [BELEGT, bigwinboard;
  Trigger-/Spinzahlen **[UNSICHER]**]
- **Max Win**: 40.000x [BELEGT, NLC-DB]
- **RTP**: 96,08 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10; idx **28.00**; Hit 20,60 %; Freispielfrequenz 1 zu 291
- **Mechaniken**: xBet®, xNudge®
- **Demo**: `https://nolimitcity.com/demo?game=BruteForce` — tableId `BruteForce`
- **Review**: bigwinboard.com/brute-force-nolimit-city-slot-review/ (2024-09-25)

## 41. San Quentin 2: Death Row

- **Erscheinungsdatum**: 2024-09-24 (Demo 2024-09-17) [BELEGT, NLC-DB]
- **Raster**: 5x4 (4-4-4-4-4), ueber Enhancer Reels oben und unten auf 6 Reihen erweiterbar
  [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (1.024, expandierbar) [BELEGT, bigwinboard]
- **Kernmechanik**: Enhancer Cells in zwei gesperrten Reihen ober- und unterhalb des Felds;
  **Razor Splits** verdoppeln alle Symbole einer Walze, und wenn oben und unten derselben Walze
  je ein Razor Split liegt, wird zweimal gesplittet.
- **Bonusrunden**: 1 — *Green Mile Spins* [BELEGT, bigwinboard]
- **Max Win**: **200.000x** [BELEGT, NLC-DB] — zweithoechster im Katalog
- **RTP**: 96,13 % [BELEGT, beide Quellen]
- **Volatilitaet**: **12/10**; idx **168.72** — der Ausreisser der ganzen Datenbank, rund
  dreimal so hoch wie der naechstextreme Titel; Hit 26,90 %
- **Mechaniken**: xSplit®, xWays®, xBet®
- **Sub**: **OTL** (Over The Limit)
- **Demo**: `https://nolimitcity.com/demo?game=SanQuentin2` — tableId `SanQuentin2`
- **Review**: bigwinboard.com/san-quentin-2-death-row-nolimit-city-slot-review/ (2024-09-17)

## 42. Skate or Die

- **Erscheinungsdatum**: 2024-09-10 (Demo 2024-09-05) [BELEGT, NLC-DB]
- **Raster**: 5x3 (3-3-3-3-3) plus **Extra Sauce Row** ueber den Walzen mit 5 Positionen
  [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (243) [BELEGT, bigwinboard]
- **Kernmechanik**: Die Extra Sauce Row zeigt pro Spin je Walze keinen Multiplikator oder
  x2 / x3 / x4 / x10; landet darunter ein xZone- oder xNudge-Wild, wird der Wert angewandt.
  Ein Multiplikatorstreifen ausserhalb des Felds, der pro Spin neu gewuerfelt wird.
- **Bonusrunden**: 3 — *Boneyard Spins*, *Face Plant Spins*, *Dead Meat Spins*; dazu ein
  separates **Crasher Game** (senkt laut bigwinboard den optimalen RTP, wenn man mitspielt)
  [BELEGT, bigwinboard; Trigger-/Spinzahlen **[UNSICHER]**]
- **Max Win**: 30.000x [BELEGT, NLC-DB]
- **RTP**: 96,03 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "extreme"; idx 21.70; Hit **27,75 %**; Freispielfrequenz 1 zu 262
- **Mechaniken**: xBet®, xNudge®, xZone®, xCrash™
- **Demo**: `https://nolimitcity.com/demo?game=SkateOrDie` — tableId `SkateOrDie`
- **Review**: bigwinboard.com/skate-or-die-nolimit-city-slot-review/ (2024-09-02)

## 43. Stockholm Syndrome

- **Erscheinungsdatum**: 2024-08-20 (Demo 2024-08-08) [BELEGT, NLC-DB]
- **Raster**: 3-4-3-4-3 (Zickzack, 5 Walzen) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (432) [BELEGT, bigwinboard]
- **Kernmechanik**: **Con Man Wild** — landet er voll gestapelt auf Walze 3, wird die unterste
  Position dieser Walze freigeschaltet und ein zufaelliges Figurensymbol (nie das hoechste)
  komplett in Wilds verwandelt.
- **Bonusrunden**: 2 — *Hostage Spins*, *Syndrome Spins*; dazu drei benannte Basisspiel-Features
  *POLIS*, *SOS* und *PISS* sowie Respins [BELEGT, bigwinboard;
  Trigger-/Spinzahlen **[UNSICHER]**]
- **Max Win**: 28.873x [BELEGT, NLC-DB]
- **RTP**: 96,08 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "extreme"; idx **28.71**; Hit 17,37 %; Freispielfrequenz 1 zu 281
- **Mechaniken**: Infectious xWays®, xBet®, xBomb®, xNudge®, Reel xSplit™
- **Demo**: `https://nolimitcity.com/demo?game=StockholmSyndrome` — tableId `StockholmSyndrome`
- **Review**: bigwinboard.com/stockholm-syndrome-nolimit-city-slot-review/ (2024-08-07)

## 44. Outsourced

- **Erscheinungsdatum**: 2024-08-06 (Demo 2024-08-05) [BELEGT, NLC-DB]
- **Raster**: 4x4 (4-4-4-4) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (256 im Grundzustand, steigt durch xWays) [BELEGT, bigwinboard]
- **Kernmechanik**: Print Spins — Gewinnsymbole verschwinden, ihre Positionen tragen einen
  Multiplikator, der pro Print Spin um +1 steigt. (Die Vorlage, die Outsourced 2 auf 4x5
  ausbaut.)
- **Bonusrunden**: 2 — *Sweatshop Spins*, *Sweatiershop Spins*; dazu ein **Slash Game**
  und God Mode als eigene Ebenen [BELEGT, bigwinboard; Trigger-/Spinzahlen **[UNSICHER]**]
- **Max Win**: **5.000x** [BELEGT, NLC-DB] — nach Flight Mode der zweitniedrigste im Katalog
- **RTP**: 96,08 % (vier Varianten) [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "extreme"; idx 21.77; Hit 22,38 %;
  **Freispielfrequenz 1 zu 355** — die seltenste Bonusrunde im Katalog
- **Mechaniken**: xGOD®, xWays®, xNudge®, xBet®, xTra™
- **Sub**: **Labs**
- **Demo**: `https://nolimitcity.com/demo?game=Outsourced` — tableId `Outsourced`
- **Review**: bigwinboard.com/outsourced-nolimit-city-slot-review/ (2024-07-29)

## 45. Apocalypse Super xNudge®

- **Erscheinungsdatum**: 2024-07-23 (Demo 2024-07-15) [BELEGT, NLC-DB]
- **Raster**: 6x4 (4-4-4-4-4-4) [BELEGT, beide Quellen]
- **Auszahlungsmodell**: ways (4.096) [BELEGT, bigwinboard]
- **Kernmechanik**: **Super xNudge Wild** — landet nur auf Walze 3 und 4 und aktiviert sich nur,
  wenn beide auf derselben Reihe liegen; dann fallen beide zur untersten Position (+1 Multiplikator
  je Schritt) und expandieren ueber die ganze Walze. Obergrenze x8.
- **Bonusrunden**: 3 — *Carnage Spins* (3 Scatter), *Doomsday Spins* (4 Scatter),
  *Cataclysm Spins*. Carnage und Doomsday sind zweigeteilt in eine **Hoarding**-Phase
  (3 Spins, die sich bei jedem neuen Wertsymbol auf 3 zuruecksetzen) und eine
  **Feasting**-Phase. [BELEGT, bigwinboard]
- **Max Win**: 20.000x [BELEGT, NLC-DB]
- **RTP**: 96,03 % [BELEGT, beide Quellen]
- **Volatilitaet**: bwb 10/10 "Extreme"; idx 24.28; Hit 25,12 %
- **Mechaniken**: xBet®, xNudge®
- **Demo**: `https://nolimitcity.com/demo?game=Apocalypse` — tableId `Apocalypse`
- **Review**: bigwinboard.com/apocalypse-nolimit-city-slot-review/

---

## Roadmap — bereits angekuendigt, noch nicht spielbar

Aus derselben offiziellen Datenbank, Feld `releaseDate` mit `isReleaseDateConfirmed: true`.
Diese vier stehen ueber Position 1 im Kalender, haben aber zum Stand 2026-08-14 noch keine
Demo und in der DB noch keine Mathematik hinterlegt.

| Titel | Release | Demo/Playin | tableId | bekannte Daten |
|---|---|---|---|---|
| Duck Hunters 2 | 2026-09-10 | 2026-09-03 | `DuckHunters2` | 6x5 (6-6-6-6-6), RTP 96,00 %, Max Win 40.000x, idx 17.36, Hit 17,68 %, Max-Win-Chance 1 zu 88 Mio, Mechaniken Infectious xWays®, xWays®, xTra™ |
| Ding Dong Death | 2026-09-22 | 2026-09-15 | `DingDongDeath` | keine Mathematik hinterlegt |
| Gator Hunters 2 | 2026-10-06 | 2026-09-29 | `GatorHunters2` | keine Mathematik hinterlegt |
| Six Feet Under | 2026-10-20 | 2026-10-13 | `SixFeetUnder` | keine Mathematik hinterlegt |

Sobald die Demo-Termine erreicht sind, funktionieren die Launcher-URLs nach demselben Muster:
`https://nolimitcity.com/demo?game=DuckHunters2` usw.

---

## Titel aus der Kundenliste, die NICHT zu Nolimit City gehoeren

Zur Klarstellung, damit sie in diesem Katalog nicht gesucht werden:

- **Slayers Inc**, **RIP City**, **Le Bandit**, **Le Fisherman** und die uebrigen "Le"-Spiele,
  **Chaos Crew**, **Wanted Dead or a Wild**, **Harvest Wilds**, **Cash Quest** — alle Hacksaw
  Gaming, nicht Nolimit City.
- Verwechslungsgefahr besteht bei **Deadwood R.I.P** (Nolimit City, 2024-06-04, Max Win
  100.000x, tableId `DeadwoodRip`) gegenueber Hacksaws **RIP City** — zwei verschiedene Spiele
  verschiedener Studios.
- **Tombstone R.I.P** (Nolimit City, 2022) ist ebenfalls ein anderer Titel als Hacksaws RIP City.

---

## Auswertung ueber die 45 Titel

### Auszahlungsmodelle, gezaehlt

| Modell | Anzahl | Beispiele |
|---|---|---|
| ways | 27 | Outsourced 2 (625), The Crypt 2 (4.096-531.441), Brute Force (nur 21) |
| lines | 5 | Tombstone Begins (22), Bizarre (20), Breakout (20), Dead Men Walking (17), Brute Force: Alien Onslaught (30) |
| scatter pays | 4 | Duck Hunters, Duck Hunters Happy Hour, Gator Hunters, San Quentin Manhunt |
| cluster pays | 2 | Golden Shower, Tsar Wars |
| collect / eater | 2 | Tanked, Tanked 3 |
| Sonderformate | 5 | Kill Em All (3 Positionen), Outsourced Payday (Greifer), Munchies, Supersized, Catfish Hunters (ways + Fisch-Scatter-Ebene) |

Die Ways-Dominanz ist eindeutig, aber NLC probiert in jedem Quartal mindestens ein
Nicht-Ways-Modell aus. Wer nachbaut, sollte Ways als Standard und ein Sonderformat pro
Quartal einplanen.

### Spannweiten

- **Max Win**: 5.000x (Outsourced) bis 500.000x (Tombstone Slaughter). Der Median liegt bei
  rund 20.000x — Zahlen wie 19.999, 20.066, 11.111, 12.345 und 44.444 sind bewusst gesetzt.
- **RTP**: 95,94 % (Das xBoot 2wei!) bis 96,20 % (Dead Men Walking). Die Spanne ist winzig;
  RTP ist bei NLC kein Differenzierungsmerkmal.
- **Trefferquote**: 9,39 % (Tombstone Slaughter) bis 31,41 % (Mental II).
- **Freispielfrequenz**: 1 zu 94 (Outsourced Payday) bis 1 zu 355 (Outsourced).
  Der Grossteil liegt zwischen 1 zu 200 und 1 zu 300.
- **Varianzindex**: 8.68 (Flight Mode) bis 49.95 (Tombstone Slaughter),
  Ausreisser 168.72 (San Quentin 2).

### Anzahl der Bonusrunden

- **1 Runde**: The Crypt 2, Flight Mode, Highway to Hell, San Quentin 2, Outsourced Payday
  — 5 Titel
- **2 Runden**: 18 Titel
- **3 Runden**: 20 Titel — der klare Standard
- **4 Runden**: Gator Hunters
- **5 Runden**: Brute Force: Alien Onslaught

Bei drei Runden ist das Muster fast immer 3 / 4 / 5 Scatter mit steigender Spinzahl und
verschaerften Regeln. Die Namen sind eine thematische Steigerungsreihe
(Fat / Fatter / Fattest, Dark Water / Deep Water / Overcharged,
Gunslinger / Outlaw / Widowmaker, Blitzkrieg / Die Wende / Mauerfall).
**Das ist der konkret uebertragbare Baustein**: pro neuem Thema drei Namen finden, die
eine Steigerung erzaehlen, und dazu drei visuell getrennte Welten.

### Sub-Marken im Zeitraum

- **Nolimit City** (Hauptmarke): 33 der 45 Titel
- **Nolimit Labs**: Tsar Wars, Kill Em All, Duck Hunters, Outsourced Payday, Tanked, Munchies,
  Outsourced — 7 Titel, meist mit reduziertem Format und niedrigerem Max Win
- **Over The Limit**: Mental II, Tombstone Slaughter, San Quentin 2 — 3 Titel, alle mit
  Volatilitaetsnote 12/10 und Max Win ab 99.999x
- Bei Outsourced 2 und AFK Airport Security ist das Feld `gameSubBrand` in der DB nicht gesetzt
  [UNSICHER]

Die Dreiteilung ist fuer den Kunden direkt uebertragbar: eine Hauptlinie, eine kleine Linie mit
weniger Assets und niedrigerem Ceiling, eine Extremlinie fuer die Sammler.

---

## Offene Punkte fuer die visuelle Live-Analyse

Diese Fragen lassen sich nur in der Demo klaeren, nicht aus Textquellen:

1. **Trennung Welt-Assets / Bedien-Assets** — bei Hacksaw belegt (siehe `hacksaw-live.md`).
   Bei NLC pruefen: sind Spin-Button, Einsatzleiste und Menue ueber alle Titel identisch,
   oder thematisiert NLC auch die Bedienelemente? Guter Testfall: Seamen gegen Soaked By Seamen
   (gleiches Raster, gleiche Mechanik, unterschiedliches Jahr).
2. **Zustandsvergleich Basis gegen Bonus** — bei drei Bonusrunden pro Spiel hat NLC drei
   Varianten pro Titel. Bester Kandidat: Tombstone Begins (Gunslinger / Outlaw / Widowmaker)
   oder Punk Rocker 3 (Blitzkrieg / Die Wende / Mauerfall), weil dort die Namen bereits eine
   Farbdramaturgie nahelegen.
3. **Zusatzflaechen ausserhalb des Walzenfelds** — Punk Rocker 3 (Wild Queue unten,
   Enhancer Train oben), Home of the Brave (Foerderband oben, zwei Hot Sauce Reels seitlich),
   Skate or Die (Extra Sauce Row), True Grit Redemption 2 (Enhancer Reel), Bangkok Hilton und
   San Quentin Manhunt (Enhancer Cells). Diese Rahmenflaechen sind ein NLC-Markenzeichen und
   die eigentliche Layout-Aufgabe beim Nachbau.
4. **Bonus-Buy-Menue** — NLC trennt Booster und Bonus Buy in zwei getrennte Ansichten.
   Preisleitern zum Vergleich: Outsourced 2 (15x / 200x / ~700x),
   Catfish Hunters (3x Booster, 90x Grand Catch), Supersized (6x / 100x / 1.234x / 2.000x).
5. **Uebergangsbilder zwischen Basisspiel und Bonusrunde** — bei Hacksaw belegt, dass jede
   Bonusrunde eine eigene Farbe vom Emblem ueber das Uebergangsbild bis in den Spielhintergrund
   zieht. Fuer NLC noch offen.
