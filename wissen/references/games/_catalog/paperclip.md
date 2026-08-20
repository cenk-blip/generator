# Paperclip Gaming — Katalog aller 57 Titel

Stake-exklusiver Anbieter, gegruendet 2025, alle Titel laufen auf der Stake Engine.
Sortiert nach Erscheinungsdatum **absteigend** (neuester zuerst).
Stand der Recherche: 14.08.2026.

---

## 0. Wie diese Datei zu lesen ist

### Quellen

| Kuerzel | Quelle | Was sie liefert |
|---|---|---|
| `[SC]` | slotcatalog.com/en/soft/paperclip-gaming und die 57 Einzelseiten unter `/en/slots/<slug>` | Erscheinungsdatum, Layout, Betways/Linien, RTP, Max Win, Feature-Tags, Theme-Tags |
| `[BT]` | bonustiime.com/slots/all-slots/`<slug>`/ | Namen der Bonusrunden, Trigger-Bedingungen, Kaufmenue-Preise, Volatilitaet, Kernmechanik |
| `[PC]` | paperclip-gaming.com/games | Eigene Anbieterseite, RTP-Angaben, Ein-Satz-Beschreibungen |
| `[STK]` | stake.com/casino/group/paperclip-gaming | Demo-Links |

`[SC]` hat als einzige Quelle **alle 57** Titel mit Datum. `[BT]` deckt 56 von 57 ab
(Valoreel-Seite ist 410 Gone). Die Bonusrunden-Namen stammen fast alle aus `[BT]`.

### Tags

- `[BELEGT]` — steht so in mindestens einer der genannten Quellen
- `[UNSICHER]` — Quellen widersprechen sich, oder die Angabe ist abgeleitet statt gelesen
- `unbekannt` — nicht gefunden, **nicht** geraten

### Drei Vorbehalte, die fuer den ganzen Katalog gelten

1. **„Betways" bei SlotCatalog sind Gewinnlinien, keine Ways.** SlotCatalog fuehrt Zahlen
   wie 14, 15, 16, 19, 21 im Feld „Betways". Der Fliesstext auf der Solar-Eclipse-Seite
   sagt aber ausdruecklich „15 fixed paylines", und externe Quellen nennen fuer Lazy Viking
   „19 paylines". Ich fuehre die Zahlen deshalb als **feste Gewinnlinien**. `[BELEGT]` fuer
   Solar Eclipse und Lazy Viking, `[UNSICHER]` fuer die uebrigen Zahlen.
2. **Erscheinungsdaten weichen zwischen `[SC]` und `[BT]` um bis zu drei Tage ab**, bei
   Borrowed Time und Forged in Fire um mehrere Wochen. Ich fuehre das `[SC]`-Datum, weil es
   fuer alle 57 Titel vorliegt und in sich konsistent ist. Abweichungen sind im Dossier notiert.
3. **Es gibt keinen oeffentlichen Launcher mit numerischer game-ID wie bei Hacksaw.**
   Paperclip laeuft ueber die Stake Engine (`rgs.stakeengine.com`), die Session-Tokens statt
   frei setzbarer gameids verwendet. Demos sind nur ueber Stake erreichbar, ueber das Muster
   `stake.com/casino/games/paperclip-<slug>` bzw. `stake.us/casino/games/paperclip-<slug>`.
   Neun dieser Adressen sind einzeln belegt, der Rest ist aus dem Muster abgeleitet.

---

## 1. Was das Portfolio strukturell zeigt

Das ist der Teil, der fuer den Bau eigener Spiele zaehlt. Paperclip ist kein Studio, das
57 verschiedene Spiele gemacht hat — es ist ein Studio mit **einem Baukasten** und hoher Taktung.

### 1.1 Die Kadenz

57 Titel zwischen 26.05.2025 und 10.08.2026, also **rund 15 Monate fuer 57 Spiele**.
Das sind im Schnitt **7,9 Tage pro Titel**. Ab Oktober 2025 liegt der Abstand fast durchgehend
bei 6 bis 8 Tagen. Dreimal erschienen zwei Titel am selben Tag: 26.05.2025 Deadspin Bonanza
und Scroll Keeper, 05.08.2025 Forged in Fire und Borrowed Time, 14.04.2026 Tavern Drop und
Link Quest. `[BELEGT, SC]`

Das ist die eigentliche Botschaft fuer den Kunden: Diese Taktung ist nur moeglich, weil
Mechanik, Kaufmenue und Bedienlogik konstant bleiben und **nur das Thema getauscht wird**.

### 1.2 Die Drei-Stufen-Bonusleiter ist Hausstandard

Ab etwa Januar 2026 hat praktisch jeder Slot dieselbe Struktur:

```
3 Bonussymbole  ->  Grundbonus        (Kauf: 100x)
4 Bonussymbole  ->  Super-Stufe       (Kauf: 300x)
5 Bonussymbole  ->  Epic-Stufe        (Kauf: 500x)
```

Die drei Stufen unterscheiden sich fast nie in der Anzahl der Freispiele — es sind meist
**10 Freispiele in allen drei Stufen**. Sie unterscheiden sich im **Startzustand**: Stufe 2
startet mit einem gefuellten Zaehler oder einem garantierten Spezialsymbol, Stufe 3 mit einem
hoeheren Multiplikatorboden oder zwei garantierten Spezialsymbolen.
`[BELEGT, BT]` an Loan Shark, Lazy Thief, Cybersaurus, Toon Biker, Soul Rush, Crazy Chef,
Lazy Knight, Puppetmaster, CTRL ALT DELETE, MIKO, Afternoon Nap, King of Gods, Lazy Viking.

Merksatz: **Paperclip staffelt nicht die Laenge der Bonusrunde, sondern ihre Startposition.**

### 1.3 Das Kaufmenue hat eine feste Preisliste

Ueber alle Titel hinweg wiederholen sich dieselben Preispunkte. `[BELEGT, BT]`

| Preis | Rolle | Vorkommen |
|---|---|---|
| **x3** | „Extra Chance" — Seitenwette, Trigger-Chance mal 5 | in fast jedem Titel, wortgleich |
| **x6** | „Super Chance" — Seitenwette, zielt nur auf Stufe 2/3 | ab ca. Sept. 2025 in fast jedem Titel |
| **x50** | guenstiger Sonderspin | Puppetmaster, Manor Gray, Crown Conquest, Xmas Link, Solar Eclipse |
| **x100** | Grundbonus direkt kaufen | fast durchgehend |
| **x250** | Einzelner aufgeladener Spin | Loan Shark, Minedrop 2, Hex Bloom, Toon Biker, Soul Rush, CTRL ALT DELETE, Dragonspire Frostfall |
| **x300** | Super-Stufe direkt kaufen | fast durchgehend |
| **x500** | Epic-Stufe oder „Mystery" | Loan Shark, Lazy Knight, Hex Bloom, Eggs Marks the Spot, The Frontier, Dragon Super |
| **x1000** | staerkster Einzelspin | Loan Shark, Minedrop 2, Hex Bloom, Toon Biker, Soul Rush, King of Gods, Dragonspire Frostfall |

Zusaetzlich taucht ab Anfang 2026 ein **„Mystery"-Kauf fuer x500** auf, der mit
50 % / 40 % / 10 % zwischen „nichts", Super und Epic auswuerfelt. Die Prozentzahlen sind
**bei Loan Shark, Lazy Thief und Cybersaurus identisch**. `[BELEGT, BT]` Das ist derselbe
Mathe-Baustein, dreimal wiederverwendet.

Die Bedienung des Kaufmenues laeuft ueber einen **blauen Bueroklammer-Knopf** — das
Anbieterzeichen sitzt also im Bedien-Layer, nicht im Welt-Layer. `[BELEGT, BT bei Candy Party]`
Das deckt sich mit dem Hacksaw-Befund in `references/art/_evidence/hacksaw-live.md`, dass
Bedien-Assets ueber alle Spiele identisch bleiben.

### 1.4 Zwei Produktfamilien, sauber getrennt

**Familie A — Cluster auf grossem Raster.** 7×7, 6×5 oder 5×5, Cluster Pays, Kaskaden,
globaler Multiplikator der ueber die Runde waechst.
Titel: Loan Shark, Knight Watch, Hex Bloom, Soul Rush, Dragonspire Frostfall, Puppetmaster,
CTRL ALT DELETE, Crazy Chef, Potions, Candy Dream, Knight Fall, Dragonspire, Witchy Wilds,
Candy Rush, Knight Shift, Candy Party. **16 Titel.**

**Familie B — feste Gewinnlinien auf kleinem Raster.** 5×5, 6×5, 5×4 oder 6×4, 10 bis 21
feste Linien, Wilds mit Multiplikatoren, meist ein Reel-Meter oder ein wanderndes Wild.
Titel: Lazy Thief, Cybersaurus, King of Gods, Toon Biker, Eggs Marks the Spot, MIKO,
Lazy Knight, The Frontier, Tavern Drop, Dungeon Run, Lazy Pirate, Summer Day, Red Robin,
Toon Pilot, Forged in Plasma, Lazy Viking, Ritual, Afternoon Nap, Xmas Link, Solar Eclipse,
Eggventure, Konbini, Valoreel, Manor Gray, Round Robin, Forged in Fire, Crown Conquest,
Scroll Keeper. **28 Titel.**

**Rest — Sonderformate.** Motor Ways (Ways auf 4×4 mit Positions-Multiplikatoren),
Link Quest (6×6 Verbindungsraster), Farm and Merge (6×6 Merge-Puzzle), Pigeon Mail und
Deadspin Bonanza und Borrowed Time (Scatter-Pays), Minedrop und Minedrop 2 (Block-Zerstoerung),
Off the Rails (Hold-and-Win), Pinball Peak und Pinball Street (Pinball/Plinko),
Maze Quest (Labyrinth-Lauf), Penguins Can Fly (Crash). **13 Titel.**

Die Sonderformate haeufen sich **im ersten halben Jahr** (Juni bis Dezember 2025). Ab 2026
dominieren Familie A und B. Das Studio hat offenbar breit experimentiert und sich dann auf
zwei Rahmen festgelegt.

### 1.5 Erkennbare Serien und Reskins

Paperclip baut Serien, oft mit sichtbar demselben Mathe-Modell:

| Serie | Titel | Was gleich bleibt |
|---|---|---|
| **Lazy** | Lazy Viking (01/26), Lazy Pirate (03/26), Lazy Knight (05/26), Lazy Thief (08/26) | 6×5, 19 Linien, Zaehler-Freispiele, dritte Stufe heisst immer „Lazy Bonus" |
| **Knight** | Knight Shift (10/25), Knight Fall (02/26), Knight Watch (07/26) | 7×7 Cluster, klebende Ritter-Wilds mit wachsendem Multiplikator |
| **Toon** | Toon Pilot (02/26), Toon Biker (06/26) | 5×5, 15 Linien, Reel-Multiplikatoren die von Wilds aufgeladen werden |
| **Candy** | Candy Party (07/25), Candy Rush (10/25), Candy Dream (03/26) | 7×7 Cluster, Tumble, klebende Multiplikator-Wilds |
| **Forged** | Forged in Fire (08/25), Forged in Plasma (02/26) | 6×5, 21 Linien, „Forge Bonus" plus „Anvil Bonus", Level-Aufstieg ueber Scatter |
| **Robin** | Round Robin (08/25), Red Robin (02/26) | 5×5, 19 Linien, ein wanderndes klebendes Wild das durch H-Symbol-Gewinne aufgeladen wird |
| **Dragonspire** | Dragonspire (12/25), Dragonspire Frostfall (06/26) | 5×5 Cluster, Drachen-Wilds mit Zufallsmultiplikator |
| **Egg** | Eggventure (11/25), Eggs Marks the Spot (06/26) | Karten-/Knotenlauf als Bonusstruktur, Huehner-Thema |
| **Pinball** | Pinball Peak (06/25), Pinball Street (09/25) | Kein Walzenfeld, Kugel-Board, Ball-Level statt Symbolen |
| **Minedrop** | Minedrop (09/25), Minedrop 2 (07/26) | Bloecke zerschlagen statt Linien, Voxel-Optik |

Das ist die Antwort auf die Frage des Kunden, wie man Zeit pro Spiel drueckt: **Paperclip
baut ein Mathe-Modell und bespielt es zwei- bis viermal mit neuem Thema.**

### 1.6 Die Max-Win-Kurve steigt sichtbar

| Zeitraum | typischer Max Win |
|---|---|
| 05/2025 – 09/2025 | 5.000x |
| 10/2025 – 04/2026 | 10.000x |
| 05/2026 – 06/2026 | 20.000x |
| 07/2026 – 08/2026 | 25.000x, Minedrop 2 mit 50.000x |

`[BELEGT, SC + BT]` Der RTP bleibt dabei fast unveraendert bei 96 % (Ausreisser: Witchy Wilds
mit 97 %, Candy Party mit 95,96 %, Minedrop 2 mit 96,7 % laut `[SC]`). Die Volatilitaet
verschiebt sich von „Medium" in der Fruehphase zu „High" ab 2026. `[BELEGT, BT]`

### 1.7 Die Einsatzspanne ist ueber alle 57 Titel identisch

**0,10 bis 1.000 Euro** laut `[BT]`, **0,1 bis 100** laut `[SC]`. Der Widerspruch bleibt
offen — vermutlich meint `[SC]` den Basiseinsatz und `[BT]` inklusive Seitenwetten.
Wichtig ist: Es gibt **keine Variation zwischen den Titeln**. `[BELEGT]`

### 1.8 Was der Kunde genannt hat, gehoert NICHT zu Paperclip

Zur Klarstellung, damit im Hauptkatalog nichts doppelt laeuft:

- **Slayers Inc, RIP City, Le Bandit, Le Fisherman und die uebrigen „Le"-Spiele,
  Chaos Crew, Wanted Dead or a Wild, Cash Quest, Harvest Wilds** sind alle **Hacksaw Gaming**,
  nicht Paperclip. `[BELEGT]`
- Paperclip verweist in eigenen Beschreibungen mehrfach auf Hacksaw-Titel als Vorbild
  (Eggventure -> „Dead Man's Hand aus Wanted Dead or a Wild"; Summer Day -> „Aiko and the
  Wind Spirit"). `[BELEGT, BT]` Das ist als Hinweis nuetzlich: **Paperclip orientiert sich
  offen an Hacksaw.**
- Ebenso genannte Vorbilder ausserhalb Hacksaw: Money Train 1/2 (Off the Rails),
  Sugar Rush (Candy Rush), Fruit Party (Candy Party), Tome of Madness (Dragonspire),
  Fat Rabbit (Red Robin), Minecraft (Minedrop). `[BELEGT, BT]`

---

## 2. Uebersichtstabelle — 57 Titel, Datum absteigend

Max Win und RTP wie in den Quellen. Vola aus `[BT]`. „Linien" = SlotCatalog-Feld „Betways",
siehe Vorbehalt 1 oben.

| # | Titel | Datum | Raster | Auszahlung | Max Win | RTP | Vola | Bonusrunden |
|---|---|---|---|---|---|---|---|---|
| 1 | Loan Shark | 2026-08-10 | 7×7 | Cluster Pays | 25.000x | 96 % | hoch | 3 + 2 Spezial |
| 2 | Lazy Thief | 2026-08-03 | 6×5 | 19 Linien | 25.000x | 96 % | hoch | 3 + 2 Spezial |
| 3 | Minedrop 2 | 2026-07-28 | 5×3 ueber Blockfeld | Blockzerstoerung | 50.000x | 96,7 % | mittel | 3 + 3 Spezial |
| 4 | Cybersaurus | 2026-07-22 | 5×4 | 19 Linien | 25.000x | 96 % | hoch | 3 + Overdrive |
| 5 | Knight Watch | 2026-07-14 | 7×7 | Cluster Pays | 25.000x | 96 % | hoch | 1 + 2 Spezial |
| 6 | King of Gods | 2026-07-06 | 6×4 | 14 Linien | 25.000x | 96 % | hoch | 3 + 2 Spezial |
| 7 | Hex Bloom | 2026-06-30 | 5×5 | Cluster Pays | 20.000x | 96 % | hoch | 1 vierstufig + 2 Spezial |
| 8 | Toon Biker | 2026-06-25 | 5×5 | 15 Linien | 20.000x | 96 % | mittel | 3 + 2 Spezial |
| 9 | Soul Rush | 2026-06-22 | 7×7 | Cluster Pays | 20.000x | 96 % | hoch | 3 + 2 Spezial |
| 10 | Eggs Marks the Spot | 2026-06-11 | 5×5 | 15 Linien | 10.000x | 96 % | mittel | 3 + Mystery + 2 Spezial |
| 11 | Dragonspire Frostfall | 2026-06-01 | 5×5 | Cluster Pays | 20.000x | 96 % | hoch | 2 + 2 Spezial |
| 12 | Puppetmaster | 2026-05-25 | 6×5 | Cluster Pays 8+ | 20.000x | 96 % | hoch | 3 + Mystery + 2 Spezial |
| 13 | MIKO | 2026-05-18 | 5×5 | 15 Linien | 10.000x | 96 % | hoch | 3 + 1 Spezial |
| 14 | CTRL ALT DELETE | 2026-05-11 | 6×5 | Cluster Pays | 20.000x | 96 % | hoch | 3 + Mystery + 1 Spezial |
| 15 | Lazy Knight | 2026-05-04 | 6×5 | 19 Linien | 20.000x | 96 % | hoch | 3 + 1 Spezial |
| 16 | Crazy Chef | 2026-04-28 | 7×7 | Cluster Pays | 20.000x | 96 % | hoch | 3 + 1 Spezial |
| 17 | The Frontier | 2026-04-20 | 6×5 | 19 Linien | 10.000x | 96 % | mittel | 2 |
| 18 | Tavern Drop | 2026-04-14 | 5×5 | 15 Linien | 10.000x | 96 % | mittel | 2 |
| 19 | Link Quest | 2026-04-14 | 6×6 | Nachbarschaftsketten | 10.000x | 96 % | hoch | 2 + 1 Spezial |
| 20 | Dungeon Run | 2026-04-06 | 5×5 | 15 Linien | 10.000x | 96 % | hoch | 2 |
| 21 | Potions | 2026-03-30 | 7×7 | Cluster Pays | 10.000x | 96,01 % | hoch | 1 (Brew Bonus) |
| 22 | Lazy Pirate | 2026-03-23 | 6×5 | 19 Linien | 10.000x | 96,01 % | hoch | 2 |
| 23 | Summer Day | 2026-03-16 | 5×5 | 19 Linien | 10.000x | 96,01 % | hoch | 2 |
| 24 | Candy Dream | 2026-03-11 | 7×7 | Cluster Pays | 5.000x | 96,01 % | hoch | 2 |
| 25 | Off the Rails | 2026-03-02 | 5×5 | Hold-and-Win | 10.000x | 96 % | hoch | 2 |
| 26 | Red Robin | 2026-02-23 | 5×5 | 19 Linien | 10.000x | 96 % | hoch | 3 + 2 Spezial |
| 27 | Knight Fall | 2026-02-17 | 7×7 | Cluster Pays | 10.000x | 96 % | hoch | 1 |
| 28 | Toon Pilot | 2026-02-11 | 5×5 | 15 Linien | 10.000x | 96 % | hoch | 2 |
| 29 | Forged in Plasma | 2026-02-02 | 6×5 | 21 Linien | 10.000x | 96,01 % | mittel | 2 |
| 30 | Lazy Viking | 2026-01-27 | 6×5 | 19 Linien | 10.000x | 96,01 % | hoch | 3 |
| 31 | Ritual | 2026-01-19 | 5×4 | 16 Linien | 10.000x | 96 % | hoch | 2 |
| 32 | Afternoon Nap | 2026-01-12 | 5×5 | 19 Linien | 10.000x | 96,01 % | hoch | 3 |
| 33 | Motor Ways | 2026-01-06 | 4×4 | Ways | 10.000x | 96 % | mittel | 2 |
| 34 | Dragonspire | 2025-12-29 | 5×5 | Cluster Pays | 10.000x | 96 % | mittel | 1 |
| 35 | Xmas Link | 2025-12-15 | 5×5 | 15 Linien | 10.000x | 96 % | hoch | 2 + 1 Spezial |
| 36 | Solar Eclipse | 2025-12-09 | 5×5 | 15 feste Linien | 10.000x | 96 % | hoch | 2 + 1 Spezial |
| 37 | Eggventure | 2025-11-24 | 5×5 | 15 Linien | 10.000x | 96 % | hoch | 3 |
| 38 | Konbini | 2025-11-14 | 5×4 | 14 Linien | 20.000x | 96 % | mittel | 3 |
| 39 | Valoreel | 2025-11-03 | 6×5 | 19 Linien | 10.000x | 96 % | hoch | unbekannt |
| 40 | Witchy Wilds | 2025-10-27 | 7×7 | Cluster Pays 5+ | 10.000x | 97 % | hoch | 1 |
| 41 | Candy Rush | 2025-10-16 | 7×7 | Cluster Pays 5+ | 5.000x | 96 % | mittel | 2 |
| 42 | Knight Shift | 2025-10-06 | 7×7 | Cluster Pays 5+ | 10.000x | 96 % | mittel | 1 |
| 43 | Farm and Merge | 2025-09-29 | 6×6 | Merge, keine Linien | 5.000x | 96 % | hoch | 1 |
| 44 | Pinball Street | 2025-09-22 | Pinball-Board | kein Raster | 5.000x | 96 % | mittel | 1 (Sewer) |
| 45 | Pigeon Mail | 2025-09-15 | 6×5 | Scatter-Pays 8+ | 5.000x | 96 % | hoch | 2 |
| 46 | Minedrop | 2025-09-08 | 5×3 ueber 5×6 Blockfeld | Blockzerstoerung | 5.000x | 96 % | mittel | 2 |
| 47 | Manor Gray | 2025-09-03 | 5×5 | 19 Linien | 5.000x | 96 % | hoch | 2 |
| 48 | Maze Quest | 2025-08-28 | Labyrinth | kein Raster | 5.000x | 96 % | mittel | Modi statt Bonus |
| 49 | Round Robin | 2025-08-22 | 5×5 | 19 Linien | 5.000x | 96 % | mittel | 1 |
| 50 | Penguins Can Fly | 2025-08-12 | Flugbahn | Crash | 10.000x | 96 % | hoch | keine, 2 Kauf-Upgrades |
| 51 | Forged in Fire | 2025-08-05 | 6×5 | 21 Linien | 5.000x | 96 % | mittel | 2 |
| 52 | Borrowed Time | 2025-08-05 | 3-4-4-4-4-3 | Scatter-Pays 3+ | 5.000x | 96,02 % | mittel | 1 + 1 Spezial |
| 53 | Crown Conquest | 2025-07-22 | 5×4 | 10 Linien | 5.000x | 96,02 % | hoch | 2 + 1 Spezial |
| 54 | Candy Party | 2025-07-10 | 7×7 | Cluster Pays | 5.000x | 95,96 % | mittel | 2 |
| 55 | Pinball Peak | 2025-06-26 | Pinball-Board | kein Raster | 103x | 96 % | mittel | 1 (Respin) |
| 56 | Deadspin Bonanza | 2025-05-26 | 6×5 | Scatter-Pays 8+ | 5.000x | 96,02 % | mittel | 1 |
| 57 | Scroll Keeper | 2025-05-26 | 5×4 | Linien, Anzahl unbekannt | 5.000x | 96,03 % | mittel | 1 |

---

## 3. Einzeldossiers

Demo-Adresse durchgehend nach dem Muster `https://stake.com/casino/games/paperclip-<slug>`
(bzw. `stake.us` fuer die Social-Variante). Einzeln belegte Adressen sind mit `[BELEGT]`
markiert, die uebrigen sind aus dem Muster abgeleitet `[UNSICHER]`.

---

### 1. Loan Shark — 2026-08-10

- **Raster / Auszahlung:** 7×7, Cluster Pays (waagerecht und senkrecht verbunden), Kaskaden `[BELEGT, SC+BT]`
- **Kernmechanik:** Klebende Hai-Wilds mit Multiplikator 2x/3x/4x/5x/10x, die sich
  gegenseitig multiplizieren; im Bonus sammelt der „Boss Don Shark" nach jedem Respin
  „Compound Interest" auf und multipliziert alle verbundenen Preis-Symbole. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen — **Bonus** (3 Bonussymbole, Brett leert sich, 3 Respins,
  jedes neue Symbol setzt auf 3 zurueck), **Super** (4 Symbole, ein Boss Don Shark ab Start),
  **Epic** (5 Symbole, zwei Boss Don Sharks, reichste Preiswerte). Dazu zwei Spezialmodi mit
  nur einem Spin: **Knock at the Door** und **Family Visit**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, Bonus x100, Knock at the Door x250,
  Super x300, Mystery x500 (50 % nichts / 40 % Super / 10 % Epic), Family Visit x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 25.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-loan-shark` `[UNSICHER]`
- **Optik-Notiz:** Unterwasser-Bueroszene, Teal-Tiefe, goldgerahmte Walzen, Cartoon-Hai im
  Anzug. Als Thema ein durchgezogenes Wortspiel — Figur, Geld und Meer stuetzen denselben Witz. `[BELEGT, BT]`

### 2. Lazy Thief — 2026-08-03

- **Raster / Auszahlung:** 6×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]` beim Linien-Begriff
- **Kernmechanik:** Ein Suchscheinwerfer („Frame") wandert jeden Spin ueber 1 bis 3 Walzen
  und deckt einen Wert auf. Jedes Wild innerhalb des Rahmens bekommt diesen Wert auf seinen
  Multiplikator addiert. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen — **Bank Bonus** (3 Symbole, 10 Freispiele, Wilds werden klebrig),
  **Vault Super** (4 Symbole, Zaehler startet auf 3, 3-Walzen-Rahmen),
  **Lazy Epic Bonus** (5 Symbole, Zaehler auf 6, 4-Walzen-Rahmen). Zwei Spezialspins:
  **Heist Spin** und **Heist Spin X**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, Mystery mit 50/40/10-Verteilung.
  Konkrete Preise fuer Heist Spin nicht angegeben. `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 25.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-lazy-thief` `[UNSICHER]`
- **Optik-Notiz:** Wild-West-Ueberfall, warme Farben, Cartoon-Dieb mit Maske, Bank-Stadt
  im Hintergrund. `[BELEGT, BT]`

### 3. Minedrop 2 — 2026-07-28

- **Raster / Auszahlung:** 5×3 Zufuehrung ueber ein Blockfeld; kein Linien- oder Clustermodell,
  bezahlt wird ueber zerschlagene Bloecke `[BELEGT, SC+BT]`
- **Kernmechanik:** Spitzhacken fallen in ihre Spalte und schlagen nach unten, je Treffer
  ein Schadenspunkt; TNT faellt danach und explodiert in einem 3×3-Feld mit zwei Schaden.
  Verschiedene Hackenstufen (Bronze bis Obsidian) haben unterschiedliche Durchschlagskraft. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen ueber „Ender Eye"-Symbole — **Block Bonus** (4 Freispiele,
  Blockschaden bleibt ueber Runden erhalten, jedes Ender Eye +1 Spin), **Super Block Bonus**
  (4 Eyes, Bronze-Hacken entfernt), **Epic Block Bonus** (5 Eyes, nur Gold/Diamant/Obsidian).
  Dazu **Diamond Spin**, **Obsidian Spin**, **Mystery Spin**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, Block Bonus x100, Diamond Spin x250,
  Super Block Bonus x300, Mystery Spin x500, Obsidian Spin x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 50.000x / 96,7 % `[SC]` bzw. 96 % `[BT]` / mittel — **hoechster
  Max Win im gesamten Portfolio** `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-minedrop-2` `[UNSICHER]`
- **Optik-Notiz:** Voxel-Optik nach Minecraft-Vorbild, heller Himmel, Erz- und Truhenbloecke. `[BELEGT, BT]`

### 4. Cybersaurus — 2026-07-22

- **Raster / Auszahlung:** 5×4, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** „Builder"-Symbole landen mit festem Multiplikatorwert, addieren ihn auf
  den Zaehler des zugehoerigen Dinosauriers und werden anschliessend zu Wilds. Spaetere
  Liniengewinne mit diesem Dino zahlen entsprechend hoeher. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen, alle mit 10 Freispielen — **Bonus** (3 Symbole),
  **Super Bonus** (4, Overdrive garantiert), **Epic Bonus** (5, volle 5 Overdrive-Spins).
  **Overdrive** ist eine Nachphase mit 3 bis 5 Spins, in der nur Dinos landen. `[BELEGT, BT]`
- **Kaufmenue:** Super Boost x3, Super Chance x6, Mutation Spin x100, Bonus x100,
  Super x300, Mystery x500, Mutation Overload x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 25.000x / 96 % / hoch (`[BT]` sagt „medium-high") `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-cybersaurus` `[UNSICHER]`
- **Optik-Notiz:** Cyberpunk-Labor mit bunten Dino-Figuren, metallische Walzen, Neon-Akzente.
  Hell und verspielt statt duester. `[BELEGT, BT]`

### 5. Knight Watch — 2026-07-14

- **Raster / Auszahlung:** 7×7, Cluster Pays, Kaskaden `[BELEGT, SC+BT]`
- **Kernmechanik:** Klebende Ritter-Wilds, deren Multiplikator im Freispiel bis **2.500x**
  wachsen kann. `[BELEGT, BT]`
- **Bonusrunden:** 1 Hauptrunde — **Knight Bonus** (ab 4 Bonussymbolen, Spinzahl richtet
  sich nach der Zahl der Symbole; Ritter-Wilds bleiben ueber die Runde klebend).
  Zwei Einzelspin-Spezialmodi: **Knight Vigil** (3 garantierte Wilds) und
  **Knight Crusade** (6 garantierte Wilds). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Knight Vigil x100, Knight Bonus x150, Knight Crusade x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 25.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-knight-watch` `[UNSICHER]`
- **Optik-Notiz:** Mittelalter-Fantasy mit Polarlicht-Himmel, verzierte Rahmen, Schilde,
  Schaedel, Burgen. `[BELEGT, BT]`

### 6. King of Gods — 2026-07-06

- **Raster / Auszahlung:** 6×4, 14 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Ein Wild, das bei Gewinnbeteiligung die ganze Walze fuellt und dabei
  einen Multiplikator zwischen 2x und 100x aufdeckt. Danach kann ein Blitz ein neues Wild
  auf einer Zufallswalze setzen — **Kettenreaktion, solange jedes neue Wild einen Gewinn bildet.** `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen, je 10 Freispiele — **King Bonus** (3 Symbole),
  **God Super** (4, Wild auf jedem Spin garantiert), **Epic God Bonus** (5, zusaetzlich
  jeder Expanded-Wild-Multiplikator mindestens 10x). Zwei Kaufspins: **God Spin**, **God Spin X**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, King Bonus x100, God Spin x300,
  God Super x300, Epic God Bonus x500, God Spin X x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 25.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-king-of-gods` `[UNSICHER]`
- **Optik-Notiz:** Griechische Mythologie, dunkler Tempel, Blitze, Goldakzente, verzierte
  Saeulen. `[BT]` nennt die Optik selbst „fairly familiar for modern slots".

### 7. Hex Bloom — 2026-06-30

- **Raster / Auszahlung:** 5×5, Cluster Pays ab 4 verbundenen Symbolen, Tumble `[BELEGT, BT]`
- **Kernmechanik:** Ein Zaehler fuellt sich mit jedem Gewinnsymbol im Basisspiel. Stand 35
  loest den Bonus mit 4 Freispielen aus, 40 mit 5, 45 mit 6. Im Bonus markiert ein Pentagramm
  Zellen; eine vollstaendig aufgeleuchtete Zelle beschwoert dort einen Block-Wild. `[BELEGT, BT]`
- **Bonusrunden:** 1 mehrstufige Hauptrunde — **Hex Bonus** ueber bis zu **vier Stufen**,
  jede mit eigenen Freispielen, eigenem Pentagramm und wachsendem globalen Multiplikator.
  Kaufvarianten: **Hex Super** (garantiert mindestens Stufe 2), **Hex Epic** (mindestens
  Stufe 3). Zwei Einzelspins: **Hex Spins**, **Hex Spin X**. `[BELEGT, BT]`
- **Kaufmenue:** Ante x3, Super Ante x6, Hex Bonus x100, HEX SPIN x250, Hex Super x300,
  Hex Epic x500, Hex Spin X x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 20.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-hex-bloom` `[UNSICHER]`
- **Optik-Notiz:** Neon-Fantasy, dunkles Violett mit Tuerkis-Akzenten, Anime-Figurenkunst,
  Sakura- und Hexenmotive. `[BELEGT, BT]`
- **Besonderheit:** Der einzige Titel im Portfolio mit **vierstufiger Eskalation innerhalb
  einer Bonusrunde** statt drei getrennten Einstiegsstufen.

### 8. Toon Biker — 2026-06-25

- **Raster / Auszahlung:** 5×5, 15 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** „Nitro"-Symbole addieren ihren Wert auf den Multiplikator ihrer Walze
  und schalten diese scharf; „Golden Nitro" tut das fuer alle fuenf Walzen gleichzeitig. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen, je 10 Freispiele — **Biker Bonus** (3 Symbole, Walzenmultiplikatoren
  starten bei 1x und bleiben ueber die Runde), **Biker Super** (4, vorgeladen 2x–10x),
  **Biker Epic** (5, mindestens 5x). Zwei Einzelspins: **Nitro Spin**, **Nitro Spin X**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, Biker Bonus x100, Nitro Spin x250,
  Biker Super x300, Mystery Bonus x500, Nitro Spin X x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 20.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-toon-biker` `[UNSICHER]`
- **Optik-Notiz:** Cartoon-Rennen vor futuristischer Stadtkulisse, kraeftige Farben,
  metallische Details. `[BELEGT, BT]`

### 9. Soul Rush — 2026-06-22

- **Raster / Auszahlung:** 7×7, Cluster Pays, Tumble `[BELEGT, SC+BT]`
- **Kernmechanik:** „Collector"-Symbole wirken als Wilds und sammeln Seelen aus jedem Cluster,
  den sie mit aufloesen — blauer Collector eine Seele je drei geraeumte Symbole, roter
  Collector mehr. Bei jedem Zerspringen eines Collectors steigt ein **globaler Multiplikator,
  der ueber den ganzen Bonus nicht zurueckgesetzt wird.** `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen, je 10 Freispiele — **Bonus** (3 Symbole), **Super Bonus**
  (4, Collector auf jedem Spin garantiert), **Epic Bonus** (5, verstaerkter Collector
  auf jedem Spin). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, SOUL BONUS x100, Soul Rush x250,
  SUPER SOUL BONUS x300, EPIC SOUL BONUS x500, Soul Rush X x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 20.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-soul-rush` `[UNSICHER]`
- **Optik-Notiz:** Dunkle Fantasy-Gruft, gotische Saeulen, Schaedel, gluehende Daemonensymbole.
  Stimmung eher gedaempft als grell. `[BELEGT, BT]`

### 10. Eggs Marks the Spot — 2026-06-11

- **Raster / Auszahlung:** 5×5, 15 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Der Bonus ist ein **Karten-Lauf ueber 8 Kontrollpunkte**. Das Huhn zieht
  von Station zu Station und sammelt dabei Freispiele, garantierte Wilds pro Spin und einen
  globalen Multiplikator ein, bevor die Freispiele ueberhaupt starten. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen — **Treasure Bonus** (3 Symbole), **Treasure Super** (4, hoehere
  Mindestwerte je Kontrollpunkt), **Epic Egg Bonus** (5, erreicht immer die Truhe; bei
  vollstaendigem Lauf werden alle Niedrigsymbole fuer den Rest entfernt). Dazu
  **Mystery Bonus** (45/45/10). Zwei Einzelspins: **Egg Spin**, **Egg Spin X**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, Egg Spin x100, Treasure Bonus x100,
  Treasure Super x300, Mystery Bonus x500, Egg Spin X x500 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-eggs-marks-the-spot` `[UNSICHER]`
- **Optik-Notiz:** Piraten-Abenteuer mit tropischen Farben, Goldrahmen, Cartoon-Huehnern. `[BELEGT, BT]`

### 11. Dragonspire Frostfall — 2026-06-01

- **Raster / Auszahlung:** 5×5, Cluster Pays, Tumble `[BELEGT, SC+BT]`
- **Kernmechanik:** Zwei Wild-Typen — **Dragon Wild** mit Zufallsmultiplikator 2x bis 10x,
  und **Frozen Wild**, das nicht explodiert und ueber die ganze Tumble-Kette klebt.
  Pro Spin sind zwei Brettpositionen scharf; ein Gewinncluster darauf loest nach dem Tumble
  einen von drei Effekten aus. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Dragon Bonus** (Zaehler auf 35, Freispiele mit 13 scharfen
  Brettpositionen und den Powerups Wild/Clear/Freeze) und **Dragon Super** (Kaufversion,
  garantiert den Dragon's Call). Zwei Seitenwetten-Spezialspins: **Dragon's Call**
  (2×2-Drachenwild faellt zeilenweise durchs Brett und schluckt Frozen-Wild-Multiplikatoren)
  und **Dragon's Call X** (Multiplikator ab 25x bis 100x). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Dragon Bonus x100, Dragon's Call x250, Dragon Super x500,
  Dragon's Call X x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 20.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-dragonspire-frostfall` `[UNSICHER]`
- **Optik-Notiz:** Eis-Drachenhoehle, kristallines Blau, verzierte Rahmen, mittelalterliche
  Schatzsymbole. `[BELEGT, BT]`

### 12. Puppetmaster — 2026-05-25

- **Raster / Auszahlung:** 6×5, Cluster Pays ab **8** verbundenen Symbolen, Tumble `[BELEGT, BT]`
- **Kernmechanik:** Ein „Trigger Symbol" wird erst relevant, wenn der Spin bereits einen
  Gewinncluster enthaelt. Nach Ende der Tumble-Kette startet es eine
  **Multiplikator-Aufdeckungssequenz.** `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen, je 10 Freispiele — **Puppetmaster Bonus** (erhoehte
  Trigger-Symbol-Chance, 3 Bonussymbole im Feature geben +5 Spins),
  **Super Puppetmaster** (mindestens sechs Multiplikator-Aufdeckungen pro Spin),
  **Epic Puppetmaster** (Trigger-Symbol plus Aufdeckung auf jedem Spin garantiert).
  Dazu **Mystery Bonus**. Zwei Einzelspins: **Puppet Show**, **Master Puppet Show**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, Puppet Show x50, Puppetmaster Bonus x100,
  Super Puppetmaster x300, Mystery Bonus x300, Master Puppet Show x500 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 20.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-puppetmaster` `[UNSICHER]`
- **Optik-Notiz:** Dunkler Zirkus, verzierte Buehnenkulisse, violett-blauer Himmel,
  Cartoon-Zirkusdirektor. `[BELEGT, BT]`

### 13. MIKO — 2026-05-18

- **Raster / Auszahlung:** 5×5, 15 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Ein **wanderndes klebendes 2×2-Wild**, dessen Multiplikator jedes Mal
  hochgestuft wird, wenn es an einem Liniengewinn beteiligt ist — bis **1.000x**. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen, je 10 Freispiele — **Mechborn Bonus** (3 Symbole, Wild startet
  bei 2x), **Mechborn Super** (4, Start bei 5x), **Epic Miko Bonus** (5, Start bei 10x).
  Ein Einzelspin: **Miko Spin** (garantiertes 2×2-Wild mit 10x/25x/50x/100x/250x). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6; Preise fuer Miko Spin und die drei Stufen
  nicht angegeben. `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-miko` `[UNSICHER]`
- **Optik-Notiz:** Sci-Fi-Labor, blaue Akzente, polierte Metallpaneele, niedliche Mecha-Figur. `[BELEGT, BT]`

### 14. CTRL ALT DELETE — 2026-05-11

- **Raster / Auszahlung:** 6×5, Cluster Pays, Kaskaden `[BELEGT, SC+BT]`
- **Kernmechanik:** „Backers" — pro Spin werden Zufallspositionen als inaktive Backer markiert.
  Ein Gewinncluster darauf aktiviert sie auf Stufe 0, jede weitere Kaskade auf derselben
  Position stuft sie hoch. Aktivierte Backer werfen danach **Preis-, Multiplikator- oder
  Collector-Symbole** aus; der Collector zieht alle Preiswerte des Bretts in sich zusammen
  und loest einen Respin aus. `[BELEGT, BT]` — das ist die Cash-Collect-Mechanik in Cluster-Form.
- **Bonusrunden:** 3 Stufen, je 10 Freispiele — **CTRL Bonus** (3 Symbole, Backer auf jedem Spin),
  **ALT Super** (4, aktivierte Backer und ihre Stufen bleiben ueber das ganze Feature),
  **Epic Delete Bonus** (5, Backer auf **jeder** Brettposition). Dazu **Mystery Bonus**.
  Ein Einzelspin: **Hack Spin**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, CTRL Bonus x100, Hack Spin x250,
  ALT Super x300, Mystery Bonus x300 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 20.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-ctrl-alt-delete` `[UNSICHER]`
- **Optik-Notiz:** Retro-futuristisches Hacking-Thema, Neongruen/Blau/Violett auf dunklem
  Terminal-Hintergrund, Monitor-Grafik. `[BELEGT, BT]`

### 15. Lazy Knight — 2026-05-04

- **Raster / Auszahlung:** 6×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Ein **bewegliches Trigger-Feld** wandert ueber das Raster. Landet ein
  Trigger-Symbol darin, wird es zum **Trigger Wild**, das sich ueber das ganze Feld ausdehnt
  und einen Zufallsmultiplikator von 2x bis 100x traegt. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen — **Knight Bonus** (3 Symbole; je 3 gesammelte Bonussymbole
  +3 Freispiele und groesseres Trigger-Feld), **Knight Super** (4, Zaehler auf 3,
  2×2-Trigger-Feld), **Lazy Bonus** (5, Zaehler auf 6, 3×5-Trigger-Feld).
  Ein Einzelspin: **Knight Spin**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Knight Bonus x100, Knight Super x300, Lazy Bonus x500 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 20.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-lazy-knight` `[UNSICHER]`
- **Optik-Notiz:** Cartoon-Mittelalter, dunkle Walzen, Palette Blau/Gold/Violett. `[BELEGT, BT]`

### 16. Crazy Chef — 2026-04-28

- **Raster / Auszahlung:** 7×7, Cluster Pays, Kaskaden `[BELEGT, SC+BT]`
- **Kernmechanik:** Ein **globaler Multiplikator, der ueber die ganze Tumble-Kette mitlaeuft**,
  plus vier Spezialsymbole, die Symbole hochstufen, neue erzeugen, Felder raeumen oder
  Positionen multiplizieren. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen, je 10 Freispiele — **Chef Bonus** (3 Symbole, erhoehte
  Spezialsymbol-Chance, 3 weitere Bonussymbole geben Extraspins), **Crazy Bonus**
  (4, ein Spezialsymbol pro Spin garantiert), **Epic Crazy Bonus** (5, zwei garantiert).
  Ein Einzelspin: **Crazy Spin** (alle vier Spezialsymbole garantiert). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, Chef Bonus x100, Crazy Bonus x300,
  Epic Crazy Bonus (Preis nicht angegeben) `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 20.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-crazy-chef` `[UNSICHER]`
- **Optik-Notiz:** Warme Cartoon-Kueche, Meeresfruechte und Gemuese als Symbole. `[BT]` nennt
  ausdruecklich Potions und Candy Dream als denselben Mechanik-Rhythmus.

### 17. The Frontier — 2026-04-20

- **Raster / Auszahlung:** 6×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Ein **Vorab-Aufdeckungsbildschirm mit 12 Kacheln** laeuft, bevor der
  Bonus startet, und legt zusaetzliche Wilds, Multiplikatoren oder Extra-Freispiele fest. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Cowboy Bonus** (3 Symbole, 10 Freispiele, der Cowboy schiesst
  je Spin Wilds aufs Feld; 3 Bonussymbole im Feature geben +5 Spins) und **The Frontier**
  (4 Symbole, hoehere Vorab-Werte, TNT-Fass auf jedem Spin garantiert). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, Cowboy Bonus x100, The Frontier x500 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-the-frontier` `[UNSICHER]`
- **Optik-Notiz:** Staubige Westernlandschaft, TNT-Faesser. `[BELEGT, BT]`

### 18. Tavern Drop — 2026-04-14

- **Raster / Auszahlung:** 5×5, 15 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** **Fuenf Truhen am unteren Bildrand**, jede einer Walze zugeordnet.
  Fuellt sich eine Walze mit Symbolen, oeffnet sich die Truhe und gibt ihren Multiplikator frei. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Tavern Bonus** (3 Bonussymbole, Freispiele mit Truhen-Multiplikatoren)
  und **Drop Bonus** (4 Symbole oder garantiert ueber Super Chance, 10 Freispiele mit
  zusaetzlichen Garantien). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6 (garantiert bei Ausloesung den Drop Bonus);
  Direktkaufpreise nicht angegeben. `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-tavern-drop` `[UNSICHER]`
- **Optik-Notiz:** Gemuetliche Fantasy-Schenke, warmes Licht, Holztexturen. `[BELEGT, BT]`

### 19. Link Quest — 2026-04-14

- **Raster / Auszahlung:** 6×6, Gewinne ueber **benachbarte Symbolverbindungen**, nicht ueber
  Linien oder Cluster im ueblichen Sinn `[BELEGT, SC+BT]`
- **Kernmechanik:** **Zeilen-Multiplikatoren** statt Walzen-Multiplikatoren, kombiniert mit
  klebenden Wilds, die ueber das ganze Feature bleiben. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Quest Bonus** (3 Symbole, Freispiele mit erhoehter Expanding-Wild-Chance,
  Wilds klebrig, Zeilen-Multiplikatoren aktiv) und **Link Bonus** (4 Symbole, jede Zeile
  startet mit einem Zufallswert). Ein Einzelspin: **Wild Spin** (5 bis 20 garantierte Wilds). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Super Chance x6, Wild Spin x100, Quest Bonus x100,
  Link Bonus x300 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x `[SC]` — `[BT]`-Spezifikationsfeld nennt 1.000x, das ist
  ein **Konflikt**, `[UNSICHER]` / 96 % / hoch
- **Demo:** `stake.com/casino/games/paperclip-link-quest` `[UNSICHER]`
- **Optik-Notiz:** Nuechternes, puzzleartiges Raster. `[BT]` nennt Vending Machine und
  Toon Pilot als Verwandte.

### 20. Dungeon Run — 2026-04-06

- **Raster / Auszahlung:** 5×5, 15 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** **Erfahrungspunkte statt Multiplikator.** Schwert-Symbole geben je +5 EXP;
  jede erreichte Stufe entfernt niedrig zahlende Symbole aus dem Satz und gibt Extra-Freispiele. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Adventure Bonus** (3 Symbole, Start auf Stufe 1, fuenf Stufen
  insgesamt) und **Dungeon Bonus** (4 Symbole, Start auf Stufe 2). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Adventure Bonus x100, Dungeon Bonus x300 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-dungeon-run` `[UNSICHER]`
- **Datumshinweis:** `[BT]` gibt 06.03.2026 an, `[SC]` 06.04.2026. `[UNSICHER]`
- **Optik-Notiz:** Dungeon-Crawl-Rahmen, Kampfraster-Anmutung. `[BELEGT, BT]`

### 21. Potions — 2026-03-30

- **Raster / Auszahlung:** 7×7, Cluster Pays, Tumble `[BELEGT, SC]`
- **Kernmechanik:** Multiplikator-Wilds mit Zufallswert 2x bis 100x, die im Feature zu
  klebenden Wilds werden. Die **goldene Phiole** ist ein Wild, das bei Gewinnbeteiligung
  klebrig wird; die **rote Phiole** klont ein vorhandenes Wild. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Brew Bonus** (Freispiele bei 4 oder 5 Bonussymbolen; klebende Wilds
  bewegen sich zufaellig, Retrigger moeglich). `[BELEGT, BT]`
- **Kaufmenue:** Bonus Spin x100 (10 Freispiele), Extra Chance x50 `[BELEGT, BT]` — der
  x50-Preis fuer Extra Chance ist **ungewoehnlich hoch** gegenueber dem Hausstandard x3, `[UNSICHER]`
- **Max Win / RTP / Vola:** 10.000x / 96,01 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-potions` `[BELEGT]`
- **Optik-Notiz:** Alchemie-Thema, gluehende Elixiere. `[BELEGT, BT]`

### 22. Lazy Pirate — 2026-03-23

- **Raster / Auszahlung:** 6×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Ein **Kanonen-Symbol feuert nach oben** und erzeugt darueber Wilds,
  deren Multiplikator sich aus dem Kanonenwert ableitet. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Pirate Bonus** (3 Symbole, Freispiele mit erhoehter Kanonenchance,
  Retrigger moeglich) und **Lazy Bonus** (4 Symbole, von Kanonen aktivierte Walzen garantieren
  danach auf jedem Spin ein Kanonensymbol). Zusaetzlich eine **Gamble-Funktion** —
  eine der wenigen im Portfolio. `[BELEGT, BT]`
- **Kaufmenue:** Pirate Bonus x125, Lazy Bonus x300 `[BELEGT, BT]` — x125 statt x100 ist
  eine Abweichung vom Hausstandard
- **Max Win / RTP / Vola:** 10.000x / 96,01 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-lazy-pirate` `[BELEGT]`
- **Optik-Notiz:** Sonnige Inselwelt, Cartoon-Stil, direkter Reskin von Lazy Viking. `[BELEGT, BT]`

### 23. Summer Day — 2026-03-16

- **Raster / Auszahlung:** 5×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** **Builder-Symbole**, maximal eines pro Walze, erhoehen den Zaehler ueber
  dieser Walze um 1. Der Zaehler bestimmt den Multiplikator waehrend der Freispiele. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Twilight Bonus** (3 Scatter) und **Summer Bonus** (4 Scatter),
  beide mit aktiven Walzenzaehlern und Retrigger. Zusaetzlich **Gamble-Funktion**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, weitere Preise nicht angegeben `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96,01 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-summer-day` `[UNSICHER]`
- **Optik-Notiz:** Pastellige Ghibli-nahe Landschaft, Tiere und Essensmotive. `[BT]` nennt
  Afternoon Nap und Hacksaws Aiko and the Wind Spirit als Verwandte. **Fuer den Kunden
  interessant, weil hier eine weiche, entsaettigte Palette gefahren wird.**

### 24. Candy Dream — 2026-03-11

- **Raster / Auszahlung:** 7×7, Cluster Pays, Tumble `[BELEGT, SC+BT]`
- **Kernmechanik:** Klebende Multiplikator-Wilds, die sich zu Beginn jedes Spins **um eine
  Position zufaellig weiterbewegen.** `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Dream Bonus** (4 Bonussymbole, 10 Freispiele, wandernde klebende
  Multiplikator-Wilds) und **Candy Bonus** (5 Symbole, 10 Freispiele, drei klebende
  Regenbogen-Wilds mit Zufallsmultiplikator zum Start). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Dream Bonus x100, Candy Bonus (Preis nicht angegeben)
  `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 5.000x / 96,01 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-candy-dream` `[UNSICHER]`
- **Optik-Notiz:** Pastellwelt mit Regenboegen, Cupcakes, Lollis. Direkte Fortsetzung der
  Linie Candy Party und Candy Rush. `[BELEGT, BT]`

### 25. Off the Rails — 2026-03-02

- **Raster / Auszahlung:** 5×5 `[BT]`, `[SC]` fuehrt kein Layout; Hold-and-Win statt Linien `[UNSICHER]`
- **Kernmechanik:** **Hold-and-Win mit einem Multiplikator-Symbol in der Mitte.** Der
  Zugfuehrer sitzt im Zentrum und sammelt Multiplikatorwerte ein; am Ende der Runde wird
  sein Endwert auf **alle** Preissymbole angewandt. Es gibt zwei Sorten Multiplikator-Zugaben:
  eine, die einmal addiert, und eine **persistente, die in jedem Spin weiter addiert.** `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Train Bonus** (3 Symbole, Zugfuehrer startet bei 1x) und
  **Conductor Bonus** (4 Symbole, Zugfuehrer startet mit 2x bis 100x). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Train Bonus x100, Conductor Bonus x300 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-off-the-rails` `[UNSICHER]`
- **Optik-Notiz:** Rangierbahnhof. `[BT]` nennt Money Train 1 und 2 als Vorbild, in
  vereinfachter Form. **Der einzige echte Money-Train-Klon im Portfolio.**

### 26. Red Robin — 2026-02-23

- **Raster / Auszahlung:** 5×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Ein **Expanding Wild**, das bei Gewinnbeteiligung die Walze fuellt und
  einen Multiplikator bis **1.000x** aufdeckt. Im Bonus ein **wanderndes klebendes Wild**,
  das durch Gewinne mit hohen Symbolen aufgeladen wird: H5/H4 geben +5x, H3 gibt +10x,
  H2 vergroessert das Wild auf 2×2 oder 3×3. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen, je 10 Freispiele — **Bonus** (3 Scatter), **Super Bonus**
  (4 Scatter, Mindestmultiplikator 8x), **Hidden Bonus** (5 Scatter, Mindestmultiplikator 20x).
  Dazu **Robin Bonus** ueber Bonussymbole im Basisspiel. Zwei Einzelspins: **Hook Spin**
  (mindestens 2 Expanding Wilds, Gesamteinsatz 50x) und **Super Hook Spin** (mindestens 4,
  Gesamteinsatz 1.000x). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Bonus x100, Hook Spin x50, Super Hook Spin x1000 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-red-robin` `[UNSICHER]`
- **Optik-Notiz:** Dunkler Maerchenwald. `[BT]` nennt Round Robin und Fat Rabbit als Verwandte.

### 27. Knight Fall — 2026-02-17

- **Raster / Auszahlung:** 7×7, Cluster Pays, Tumble `[BELEGT, SC+BT]`
- **Kernmechanik:** **Zwei Wild-Typen mit unterschiedlichem Verhalten.** Das *Dummy Wild*
  landet natuerlich und **springt nach einem Gewinn auf eine zufaellige neue Position**, wenn
  kein anderes Wild am Cluster beteiligt war. Das *Knight Wild* entsteht **aus Clustergewinnen**
  und bleibt in den Freispielen klebend, sodass seine Multiplikatoren ueber Spins bestehen. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Knight Bonus** (ab 4 Bonussymbolen; Spinzahl richtet sich nach der
  Zahl der Symbole beim Ausloesen). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Knight Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-knight-fall` `[UNSICHER]`
- **Optik-Notiz:** Dunkles Mittelalter-Schlachtfeld, aufgeraeumtes 7×7-Raster. `[BELEGT, BT]`

### 28. Toon Pilot — 2026-02-11

- **Raster / Auszahlung:** 5×5, 15 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** **Walzen-Multiplikatoren.** Ein Wild addiert seinen Multiplikator auf
  seine Walze und schaltet sie fuer den Spin scharf. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Pilot Bonus** (3 Symbole, Freispiele mit aufbauenden
  Walzen-Multiplikatoren) und **Toon Bonus** (4 Symbole, jede Walze startet mit 2x bis 100x). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Pilot Bonus x100, Toon Bonus (Preis nicht angegeben)
  `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-toon-pilot` `[UNSICHER]`
- **Optik-Notiz:** Cartoon-Himmel, ueberzeichnete Figuren, Fluggeraete. `[BELEGT, BT]`

### 29. Forged in Plasma — 2026-02-02

- **Raster / Auszahlung:** 6×5, 21 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** **Level-Aufstieg ueber gesammelte Bonussymbole.** Je 4 gelandete
  Bonussymbole steigt nach Ende der Spins die Stufe, was 8 weitere Spins und einen staerkeren
  Zustand gibt. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Forge Bonus** (3 Symbole, 8 Freispiele, Start auf Stufe 1) und
  **Anvil Bonus** (4 Symbole, Zaehler startet auf 4, direkter Start auf Stufe 2). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Forge Bonus x100, Anvil Bonus (Preis nicht angegeben)
  `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96,01 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-forged-in-plasma` `[UNSICHER]`
- **Optik-Notiz:** Direkter Reskin von Forged in Fire — dieselbe Schmiede-Progression,
  vom geschmolzenen Stahl ins Plasma-Futuristische verschoben. `[BELEGT, BT]`

### 30. Lazy Viking — 2026-01-27

- **Raster / Auszahlung:** 6×5 `[SC]` — eine externe Quelle nennt 5×4, `[UNSICHER]`;
  19 feste Gewinnlinien `[BELEGT]`
- **Kernmechanik:** Wilds mit Zufallsmultiplikator; **mehrere Multiplikator-Wilds in
  demselben Gewinn multiplizieren sich, bis 50x.** `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen — **Viking Bonus** (3 Symbole; je drei gesammelte Bonussymbole
  +3 Freispiele), **Valhalla Bonus** (4 Symbole, Zaehler auf 3, eine Walze bereits aktiv),
  **Lazy Bonus** (5 Symbole, Zaehler auf 6, zwei Walzen aktiv). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Viking Bonus x100, weitere Preise nicht angegeben
  `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96,01 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-lazy-viking` `[BELEGT]`
- **Optik-Notiz:** Helle Cartoon-Nordik, gruene Landschaft, entspannter Wikinger.
  `[BT]` nennt Hacksaws Le Viking als optische Referenz. **Erster Titel der Lazy-Serie.**

### 31. Ritual — 2026-01-19

- **Raster / Auszahlung:** 5×4, 16 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** **Persistente Walzen-Multiplikatoren.** Pro Spin wird je Walze eine
  Zufallsposition mit einem Multiplikator markiert; landet dort ein Gewinnsymbol, gilt der
  Multiplikator dieser Walze. Die Werte **bleiben ueber die ganze Bonusrunde bestehen.** `[BELEGT, BT]`
- **Bonusrunden:** 2 — **The Offering Bonus** (3 Symbole) und **The Ritual Bonus**
  (4 Symbole, hoeherer Mindestwert). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, The Offering x100, The Ritual x300 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-ritual` `[UNSICHER]`
- **Datumshinweis:** `[BT]` gibt 01.01.2026 an, `[SC]` 19.01.2026. `[UNSICHER]`
- **Optik-Notiz:** Dunkle Kathedrale, Kerzen, Kronen, Reliquien, zurueckhaltender Gotik-Ton.
  `[BT]` nennt Hacksaws Chaos Crew 3 als Vorbild fuer die Multiplikator-Walze.

### 32. Afternoon Nap — 2026-01-12

- **Raster / Auszahlung:** 5×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Wilds mit Zufallsmultiplikator im Basisspiel; im Bonus **klebende Wilds,
  die ueber einen Zaehler dazukommen** und bis Rundenende liegenbleiben. `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen — **Regular Bonus** (3 Symbole, Zaehler ab 0; je drei Bonussymbole
  ein klebendes Wild), **Super Bonus** (4 Symbole, Zaehler auf 3, ein klebendes Wild vorab),
  **Epic Bonus** (5 Symbole, Zaehler auf 6, zwei klebende Wilds vorab). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Regular x100, Super x300, Epic (Preis nicht angegeben)
  `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96,01 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-afternoon-nap` `[UNSICHER]`
- **Optik-Notiz:** Ruhige, tagtraumartige Stimmung, aufgeraeumte Grafik, Katzen und Blumen.
  Laut `[BT]` einer der zwei am hoechsten bewerteten Paperclip-Titel.

### 33. Motor Ways — 2026-01-06

- **Raster / Auszahlung:** 4×4, **Ways** (Multiway) `[BELEGT, SC]`
- **Kernmechanik:** **Positions-Multiplikatoren mit Respin.** Bei einem Ways-Gewinn steigt
  der Multiplikator jeder Gewinnposition um 1, dann werden genau diese Positionen per Respin
  neu befuellt. Die Auszahlung nimmt den Basisgewinn und wendet die Positionswerte an. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Engine Bonus** (3 Symbole, Freispiele mit **persistentem**
  Multiplikatorbrett) und **Nitro Bonus** (4 Symbole, Brett startet vorbelegt). `[BELEGT, BT]`
- **Kaufmenue:** ueber „Feature Cards", Extra Chance x3; weitere Preise nicht angegeben
  `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-motor-ways` `[BELEGT]`
- **Optik-Notiz:** **Bereits vollstaendig analysiert** in
  `references/art/_evidence/paperclip-motorways.md` — Werkstatt-Kulisse, texturfreier
  Hintergrund, heller Keyline statt dunkler Kontur, gefraestes Aluminium als Rahmen.
  Der Titel ist der Referenzpunkt fuer das Paperclip-Aussehen.

### 34. Dragonspire — 2025-12-29

- **Raster / Auszahlung:** 5×5, Cluster Pays ab 4 verbundenen Symbolen, Tumble `[BELEGT, SC+BT]`
- **Kernmechanik:** Wilds mit Zufallsmultiplikator 2x bis 10x in einer Kaskadenkette. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Dragon Bonus** plus eine hoeherwertige Kaufstufe
  **Dragon Super x500**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Dragon Bonus x100, Dragon Super x500 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-dragonspire` `[BELEGT]`
- **Optik-Notiz:** Klassische Fantasy, edelsteingerahmtes 5×5-Feld, zurueckhaltender
  Mittelalterton. `[BT]` nennt Tome of Madness als Rhythmus-Vorbild.

### 35. Xmas Link — 2025-12-15

- **Raster / Auszahlung:** 5×5, 15 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Wilds mit Zufallsmultiplikator 1x bis 20x loesen einen **Respin aus, bei
  dem vorhandene Wilds klebend bleiben.** `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Link Bonus** (3 Symbole, 10 Freispiele, erhoehte Wild-Chance) und
  **Xmas Bonus** (4 Symbole, nur 5 Freispiele, dafuer mindestens ein Wild pro Spin garantiert).
  Ein Einzelspin: **Snowman Spin**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Snowman Spin x50, Link Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-xmas-link` `[UNSICHER]`
- **Optik-Notiz:** Winterliche Suessigkeiten-Palette. `[BT]` nennt die Praesentation
  ausdruecklich unauffaellig fuer ein Saison-Spiel.

### 36. Solar Eclipse — 2025-12-09

- **Raster / Auszahlung:** 5×5, **15 feste Gewinnlinien** `[BELEGT, BT]` — dies ist der
  Beleg, dass die SlotCatalog-Zahlen Linien und keine Ways sind
- **Kernmechanik:** **Expanding Wilds**, die eine ganze Walze in Wilds verwandeln und dabei
  einen Zufallsmultiplikator von **2x bis 1.000x** tragen koennen. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Solar Bonus** (3 Bonussymbole, 10 Freispiele, erhoehte
  Expanding-Chance) und **Eclipse Bonus** (4 Symbole, 10 Freispiele, **alle Wilds werden
  klebend** und bleiben bis Rundenende). Ein Einzelspin: **Celestial Spin**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Celestial Spin x50, Solar Bonus x100 (weitere nicht
  angegeben) `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-solar-eclipse` `[UNSICHER]`
- **Optik-Notiz:** Mondmagie mit zwei Prinzessinnen, tiefes Blau mit hellen Akzenten.
  `[BT]` ordnet die Optik derselben Dunkelfantasy-Linie wie Manor Gray zu.

### 37. Eggventure — 2025-11-24

- **Raster / Auszahlung:** 5×5, 15 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** **Kartenlauf ueber bis zu 12 Knoten**, der vor Beginn der Freispiele
  Freispielzahl, garantierte Wilds pro Spin und einen globalen Multiplikator festlegt. `[BELEGT, BT]`
- **Bonusrunden:** 3 — **Adventure Bonus** (3 Symbole), **Eggventure Bonus** (4 Symbole,
  hoeherer Mindestwert je Knoten), **Super Bonus** (hoehere Kartenvariante). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Adventure Bonus x100, Eggventure Bonus x250 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-eggventure` `[UNSICHER]`
- **Datumshinweis:** `[BT]` gibt 28.11.2025 an, `[SC]` 24.11.2025. `[UNSICHER]`
- **Optik-Notiz:** Mittelalterliches Bilderbuch mit Ritter-Vogel und Kueken, handgezeichneter
  Stil. `[BT]` vergleicht die Risikostruktur mit Dead Man's Hand aus Wanted Dead or a Wild.
  Laut `[BT]` einer der beiden bestbewerteten Paperclip-Titel.

### 38. Konbini — 2025-11-14

- **Raster / Auszahlung:** 5×4, 14 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** **Gacha-Multiplikator.** Ein Gacha-Symbol setzt einen Zufallsmultiplikator
  aufs Feld und speist gleichzeitig einen **gemeinsamen globalen Multiplikator.** `[BELEGT, BT]`
- **Bonusrunden:** 3 Stufen, je 10 Freispiele — **Bento Bonus** (3 Symbole, erhoehte
  Gacha-Chance), **Gacha Bonus** (4 Symbole, nur pinke und goldene Gacha-Kugeln),
  **Konbini Bonus** (5 Symbole, mindestens eine Gacha-Kugel pro Spin garantiert). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Bento Bonus x100, Gacha Bonus x250 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 20.000x / 96 % / mittel `[BELEGT]` — **auffaellig hoher Max Win
  fuer November 2025**, wo der Rest des Portfolios noch bei 10.000x lag
- **Demo:** `stake.com/casino/games/paperclip-konbini` `[UNSICHER]`
- **Optik-Notiz:** Japanischer Convenience Store, ruhige und moderne Animation,
  zurueckhaltendes Sounddesign. `[BELEGT, BT]`

### 39. Valoreel — 2025-11-03

- **Raster / Auszahlung:** 6×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Freispiele mit Modusauswahl, klebende Wilds, Wilds mit Multiplikator,
  garantiertes Wild im Freispiel, Zufallsmultiplikatoren. **Genaue Kernmechanik unbekannt**
  — die `[BT]`-Seite ist offline (HTTP 410), `[SC]` fuehrt nur Feature-Tags.
- **Bonusrunden:** **unbekannt** (Namen nicht auffindbar). Der `[BT]`-Eintrag war schon zur
  Archivzeit ein Platzhalter mit dem Vermerk „Not Reviewed Yet".
- **Kaufmenue:** unbekannt. Der Seitentitel im Archiv nennt ausdruecklich „Feature Buy",
  ein Kaufmenue existiert also. `[BELEGT, BT-Archiv]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT, SC + BT-Archiv]`
- **Demo:** `stake.com/casino/games/paperclip-valoreel` `[BELEGT]`, ebenso
  `stake.us/casino/games/paperclip-valoreel` `[BELEGT]`
- **Optik-Notiz:** Detektiv- und Verbrechensthema mit Waffen, Kartensymbolen, Schwarz und Blau. `[BELEGT, SC]`
- **LUECKE:** Der einzige Titel im Katalog ohne Bonusrunden-Namen. Nachrecherche noetig.

### 40. Witchy Wilds — 2025-10-27

- **Raster / Auszahlung:** 7×7, Cluster Pays ab **5** verbundenen Symbolen, Kaskaden `[BELEGT, BT]`
- **Kernmechanik:** **Jede Kaskade hebt einen globalen Multiplikator um 1x.** `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Witch Bonus** (ab 4 Bonussymbolen; Trank-Symbole fuellen einen
  Zaehler, je fuenf Traenke werden Wilds erzeugt). 3 Bonussymbole waehrend des Bonus geben
  **5 Respins**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Witch Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / **97 %** / hoch `[BELEGT]` — **hoechster RTP im Portfolio**
- **Demo:** `stake.com/casino/games/paperclip-witchy-wilds` `[UNSICHER]`
- **Optik-Notiz:** Waldfantasy, gemuetliche Waldsymbole mit leicht unheimlichem Zauberton.
  `[BT]` nennt die Optik selbst „modern und lesbar, aber nicht besonders unterscheidbar".

### 41. Candy Rush — 2025-10-16

- **Raster / Auszahlung:** 7×7, Cluster Pays ab 5 Symbolen, Tumble `[BELEGT, SC+BT]`
- **Kernmechanik:** Tumble mit **klebenden Multiplikatoren im Bonus**, im Spitzenmodus
  fuellt sich das Brett mit Zufallsmultiplikatoren **bis 1.024x**. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Party Bonus** (4 Bonussymbole, 10 Freispiele, Multiplikatoren klebend)
  und **Candy Bonus** (5 Symbole, 10 Freispiele, Brett voller Zufallsmultiplikatoren). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, weitere Preise nicht angegeben `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 5.000x `[SC + BT-Fliesstext]` — das `[BT]`-Spezifikationsfeld
  nennt 1.000x, **Konflikt**, `[UNSICHER]` / 96 % / mittel
- **Demo:** `stake.com/casino/games/paperclip-candy-rush` `[UNSICHER]`
- **Optik-Notiz:** Suessigkeitenwelt mit Spot-Multiplikatoren. `[BT]` nennt Sugar Rush und
  Sugar Rush 1000 als offensichtliche Vorbilder.

### 42. Knight Shift — 2025-10-06

- **Raster / Auszahlung:** 7×7, Cluster Pays ab 5 Symbolen, Avalanche `[BELEGT, SC+BT]`
- **Kernmechanik:** **Zwei Wild-Typen** — *Dummy Wilds* landen zufaellig und tun nichts
  Besonderes; *Knight Wilds* **entstehen aus Clustergewinnen** und bleiben in den Freispielen
  klebend, wobei mehrere sich in einem Gewinn verstaerken. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Knight Bonus** (ab 4 Bonussymbolen: 10 Freispiele bei 4,
  12 bei 5, 15 bei 6). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Knight Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 10.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-knight-shift` `[UNSICHER]`
- **Optik-Notiz:** Mittelalterlicher Uebungsplatz, Burgmauerwerk, stilisiert und gut lesbar.
  `[BT]` nennt Fire Portals und Gold Portals als Strukturvorbild. **Erster Titel der Knight-Serie.**

### 43. Farm and Merge — 2025-09-29

- **Raster / Auszahlung:** 6×6, **kein Linien- oder Clustermodell — Merge** `[BELEGT, SC+BT]`
- **Kernmechanik:** Landen zwei Symbole derselben Stufe, **verschmelzen sie zur naechsten
  Stufe** und machen Platz fuer neue Symbole. Spezialsymbole (Giesskanne, Schere) stufen hoch,
  fuellen nach, multiplizieren oder wandeln um. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Merge Bonus** (ab 3 Bonussymbolen, Freispielzahl nach Symbolanzahl,
  globaler Multiplikator ueber die ganze Runde). Retrigger: 3 weitere Bonussymbole geben
  +5 Freispiele. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Merge Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 5.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-farm-and-merge` `[UNSICHER]`
- **Optik-Notiz:** Bauernhof und Essen auf sauberem 6×6-Raster, zurueckhaltender Hintergrund.
  `[BT]` beschreibt es als „mehr leichtes Puzzle als Walzenspiel". **Mechanisch das
  ungewoehnlichste Slot-artige Spiel im Portfolio.**

### 44. Pinball Street — 2025-09-22

- **Raster / Auszahlung:** kein Walzenfeld, Pinball-Board `[BELEGT, SC+BT]`
- **Kernmechanik:** **Ball-Level statt Symbolen.** Der Ball startet auf Stufe 1 und wird
  durch Landung im Lastwagen hochgestuft; jeder Treffer zahlt nach aktueller Stufe. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Sewer Feature** (Ball faellt in den Gully und wird aus der Brettmitte
  neu gestartet, bounct weiter bis er unten austritt). `[BELEGT, BT]`
- **Kaufmenue:** Level 2 Ball x2, Level 6 Ball x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 5.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-pinball-street` `[UNSICHER]`
- **Optik-Notiz:** Strassen-Pinball mit Huetchen und Kanaldeckeln, sauber und funktional
  statt aufwendig, Retro-Anmutung. `[BELEGT, BT]`

### 45. Pigeon Mail — 2025-09-15

- **Raster / Auszahlung:** 6×5, **Scatter-Pays ab 8 gleichen Symbolen irgendwo**, Kaskaden `[BELEGT, SC+BT]`
- **Kernmechanik:** Kaskaden mit ueberraschenden Multiplikatoren; die beiden Bonusmodi
  unterscheiden sich darin, **wie aggressiv niedrig zahlende Symbole entfernt werden.** `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Postal Bonus** (4 Bonussymbole, 12 Freispiele, Niedrigsymbole
  verschwinden nur, wenn sie an einem Gewinn beteiligt sind) und **Express Bonus**
  (5 Symbole, 12 Freispiele, **alle** Niedrigsymbole werden sofort entfernt). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Postal Bonus x100, Express Bonus (Preis nicht angegeben)
  `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 5.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-pigeon-mail` `[UNSICHER]`
- **Optik-Notiz:** Helles Reise- und Postthema mit Cartoon-Brieftaube, klare Symbollesbarkeit. `[BELEGT, BT]`

### 46. Minedrop — 2025-09-08

- **Raster / Auszahlung:** 5×3 Zufuehrung ueber ein **5×6 Blockfeld**; bezahlt wird ueber
  zerschlagene Bloecke `[BELEGT, BT]`
- **Kernmechanik:** Symbole fallen aus dem 5×3-Walzensatz in das Blockfeld darunter.
  Verschiedene Blocktypen brauchen unterschiedlich viele Treffer — Erde bricht mit einem
  Schlag, haertere Bloecke brauchen mehr. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Bonus Game** (3 Scatter, **Hold-'n'-Win mit 3 Respins**, Respins
  setzen bei jedem Nicht-Leersymbol zurueck) und **Super Bonus** (4 Scatter, startet mit
  einem „Super Skin Patch" mit **x111 bis x999** Multiplikator). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Block Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 5.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-minedrop` `[BELEGT]`
- **Optik-Notiz:** Voxel-Bergbau nach Minecraft-Vorbild. `[BT]` nennt zusaetzlich
  Miner Donkey Trouble und TNT Tumble.

### 47. Manor Gray — 2025-09-03

- **Raster / Auszahlung:** 5×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** **Vertikal expandierende Wilds**, die beim Ausdehnen zusaetzlich
  Zufallsmultiplikatoren aufs Feld setzen koennen. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Gothic Bonus** (3 Bonussymbole, erhoehte Wild- und
  Multiplikatorchance) und **Super Bonus** (4 Symbole, **expandierende Wilds auf jedem
  Spin garantiert**). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Expander x50, weitere Preise nicht angegeben
  `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 5.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-manor-gray` `[UNSICHER]`
- **Optik-Notiz:** Halloween-Horror, schattiges Herrenhaus, gedaempfte Toene, gotische Details.
  `[BT]`: „die Atmosphaere traegt das Meiste". **Der duesterste Titel im Portfolio und damit
  ein gutes Gegenstueck zu Motor Ways, um die Bandbreite der Paperclip-Palette zu pruefen.**

### 48. Maze Quest — 2025-08-28

- **Raster / Auszahlung:** Labyrinth-Raster, kein Walzenfeld, keine Linien `[BELEGT, BT]`
- **Kernmechanik:** Ein Held laeuft durch ein Labyrinth, sammelt Muenzen und Truhen fuer
  Multiplikatoren und weicht Fallen aus. Der **Modus wird vor der Runde gewaehlt** und
  bestimmt Gefahren und Schutzregeln. `[BELEGT, BT]`
- **Bonusrunden:** keine klassische Bonusrunde. Stattdessen **kaufbare Modi**, u.a.
  **Solid Mode** (entfernt Falltueren, 5x pro Runde). `[BELEGT, BT]`
- **Kaufmenue:** Solid Mode x5, weitere Modi ohne Preisangabe `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 5.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-maze-quest` `[UNSICHER]`
- **Datumshinweis:** `[BT]` gibt 25.08.2025 an, `[SC]` 28.08.2025. `[UNSICHER]`
- **Optik-Notiz:** Dunkles Fantasy-Burglabyrinth, spielartige Oberflaeche, gedaempftes Licht. `[BELEGT, BT]`

### 49. Round Robin — 2025-08-22

- **Raster / Auszahlung:** 5×5, 19 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Ein **garantiertes wanderndes klebendes Wild** im Bonus, das durch
  Dreiergewinne mit bestimmten H-Symbolen aufgeladen wird. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Robin Bonus** (3 Bonussymbole, 10 Freispiele). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Robin Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 5.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-round-robin` `[UNSICHER]`
- **Optik-Notiz:** Nuechterne, moderne Casino-Anmutung, klare Ikonografie, hohe Lesbarkeit.
  `[BELEGT, BT]` **Erster Titel der Robin-Serie.**

### 50. Penguins Can Fly — 2025-08-12

- **Raster / Auszahlung:** kein Raster, **Crash- bzw. Flugspiel** `[BELEGT, SC+BT]`
- **Kernmechanik:** Ein Pinguin startet von einer Rampe und fliegt durch eine Bahn. Muenzen
  heben den Multiplikator um je 0,1x des aktuellen Werts, **Diamanten multiplizieren ihn
  um bis zu 100x**, Bomben **halbieren** ihn. Blasenschilde fangen eine Bombe ab, Magnete
  ziehen Aufsammelbares an, Fische geben Auftrieb. `[BELEGT, BT]`
- **Bonusrunden:** keine. Stattdessen zwei **vor der Runde kaufbare Upgrades**:
  **Glider** (garantierte Landung auf Eis) und **Jetpack** (schneller plus sichere Landung). `[BELEGT, BT]`
- **Kaufmenue:** Glider und Jetpack, Preise nicht angegeben `[BELEGT, BT]` / teils unbekannt
- **Max Win / RTP / Vola:** 10.000x / 96 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-penguins-can-fly` `[UNSICHER]`
- **Optik-Notiz:** Helle Antarktis-Skyline, arcade-artig, knappe Animationen, aufgeraeumtes HUD. `[BELEGT, BT]`

### 51. Forged in Fire — 2025-08-05

- **Raster / Auszahlung:** 6×5, 21 feste Gewinnlinien `[SC]`, `[UNSICHER]`
- **Kernmechanik:** Zwei getrennte Bonuswege — ein **Aufdeckraster** und eine
  **Level-Aufstiegs-Freispielrunde**. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Forge Bonus** (3 Bonussymbole, **6 Aufdeckungen auf einem
  Mystery-Kachelraster**, dahinter Preise, Bonusmultiplikatoren, Collectors oder Extras)
  und **Anvil Bonus** (ab 4 Bonussymbolen, 8 Freispiele, Scatter sammeln fuer Level-Aufstieg). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Forge Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 5.000x / 96 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-forged-in-fire` `[UNSICHER]`
- **Datumshinweis:** `[BT]` gibt 29.07.2025 an, `[SC]` 05.08.2025. `[UNSICHER]`
- **Optik-Notiz:** Gluehende Schmiede, Steinbloecke, Eimer, Werkzeug in sauberem,
  spielartigem Stil. Industriell und warm statt schmutzig. `[BELEGT, BT]`

### 52. Borrowed Time — 2025-08-05

- **Raster / Auszahlung:** **3-4-4-4-4-3** laut `[SC]`-Detailseite, **3-4-4-4-3** laut
  `[SC]`-Liste und `[BT]` — **Konflikt**, `[UNSICHER]`. Auszahlung: **Scatter-Pays**,
  3 oder mehr gleiche Symbole, Kaskaden `[BELEGT]`
- **Kernmechanik:** Ein **Uhren-Zaehler**. Landet der Aktivator im markierten Bereich,
  steigt der **globale Multiplikator** und es koennen abhaengig vom Uhrenstand Wilds
  erzeugt werden. Der Zaehler bleibt ueber Spins hinweg aktiv. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Rewind Bonus** (ab 4 Bonussymbolen: 10 Freispiele bei 4,
  12 bei 5, 15 bei 6). Ein Einzelspin: **Activator Spin**. `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance **x2,50**, Activator Spin **x25** `[BELEGT, BT]` — beides
  deutlich unter dem spaeteren Hausstandard, ein Hinweis auf die Fruehphase
- **Max Win / RTP / Vola:** 5.000x / 96,02 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-borrowed-time` `[BELEGT]`
- **Datumshinweis:** `[BT]` gibt 10.06.2025 an, `[SC]` 05.08.2025. Groesste Abweichung
  im Katalog. `[UNSICHER]`
- **Optik-Notiz:** Staubiger Wilder Westen mit Taschenuhren und Saloon-Symbolen. `[BELEGT, BT]`

### 53. Crown Conquest — 2025-07-22

- **Raster / Auszahlung:** 5×4, **10 feste Gewinnlinien** `[SC]`, `[UNSICHER]` — die
  niedrigste Linienzahl im Portfolio
- **Kernmechanik:** **Ritter-und-Kronen-Pfadfindung.** Landen Ritter und Krone zusammen,
  laeuft der Ritter auf einem Pfad zur Krone und **legt auf jedem Schritt ein Wild ab**,
  dessen Multiplikator dem Kronenwert entspricht. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Crown Bonus** (2 Bonussymbole plus 1 Ritter, 8 Freispiele, Ritter
  bleibt die ganze Runde, erhoehte Kronenchance) und **Conquest Bonus** (2 Bonussymbole plus
  2 Ritter, 8 Freispiele, beide Ritter bleiben). Ein Einzelspin: **Knight Spin**
  (garantiert Ritter und Krone, aber **keine Bonussymbole** — Bonus nicht ausloesbar). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Knight Spin x50 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 5.000x / 96,02 % / hoch `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-crown-conquest` `[UNSICHER]`
- **Optik-Notiz:** Mittelalterliches Schlachtfeld, Kronen und gepanzerte Ritter,
  aufgeraeumt statt ueberladen. `[BELEGT, BT]`
- **Besonderheit:** Der einzige Titel, dessen Bonus **eine Kombination aus zwei
  verschiedenen Symboltypen** verlangt statt nur einer Scatter-Zahl.

### 54. Candy Party — 2025-07-10

- **Raster / Auszahlung:** 7×7, Cluster Pays, Tumble `[BELEGT, SC]`
- **Kernmechanik:** Symbole landen mit angehefteten Multiplikatoren; im Spitzenmodus steigt
  der Maximalwert pro Symbol auf 10x. `[BELEGT, BT]`
- **Bonusrunden:** 2 — **Party Bonus** (4 Bonussymbole, **8** Freispiele, erhoehte
  Multiplikatorchance) und **Candy Bonus** (5 Symbole, 10 Freispiele, haeufigere
  Multiplikatoren, Maximalwert pro Symbol 10x). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance x3, Party Bonus x100 `[BELEGT, BT]` — die Bedienung laeuft
  ueber den **blauen Bueroklammer-Knopf**, was das Anbieter-Bedienzeichen belegt
- **Max Win / RTP / Vola:** 5.000x / **95,96 %** / mittel `[BELEGT]` — niedrigster RTP im Portfolio
- **Demo:** `stake.com/casino/games/paperclip-candy-party` `[UNSICHER]`
- **Optik-Notiz:** Suessigkeiten mit **pixeliger Anmutung**. `[BT]` nennt Fruit Party und
  Pixel Cafe als Vorbilder. **Erster Titel der Candy-Serie.**

### 55. Pinball Peak — 2025-06-26

- **Raster / Auszahlung:** kein Walzenfeld, **Pinball-Board mit Plinko-Charakter** `[BELEGT, SC+BT]`
- **Kernmechanik:** Kugeln werden abgeschossen und prallen durch Hindernisse, waehrend die
  Auszahlung steigt. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Respin** (Ball faellt ins Loch am unteren Rand, statt die Runde zu
  beenden wird automatisch ein neuer Ball ausgeworfen). `[BELEGT, BT]`
- **Kaufmenue:** Cannon Ball **x2,50**, Super Ball **x5** `[BELEGT, BT]` — die guenstigsten
  Kaufpreise im gesamten Portfolio
- **Max Win / RTP / Vola:** **103x** `[SC]` bzw. 104x `[BT]`, `[UNSICHER]` / 96 % / mittel
  — **mit Abstand der niedrigste Max Win im Portfolio**, weil es kein Slot ist
- **Demo:** `stake.com/casino/games/paperclip-pinball-peak` `[BELEGT]`
- **Optik-Notiz:** Arcade-Pinball in einer ruhigen Naturkulisse mit Frosch, Baeumen und
  Bach. Sauber, verspielt, minimalistisch. `[BELEGT, BT]` **Stilistisch am naechsten an
  Motor Ways und damit ein zweiter Pruefstein fuer die Paperclip-Reduktion.**

### 56. Deadspin Bonanza — 2025-05-26

- **Raster / Auszahlung:** 6×5, **Scatter-Pays ab 8 gleichen Symbolen**, Kaskaden `[BELEGT, SC+BT]`
- **Kernmechanik:** Tumble-Walzen; im Bonus koennen **Aktivator-Symbole ganze Walzen scharf
  schalten**, worauf diese Multiplikatorsymbole von **2x bis 100x** ausgeben. Zusaetzlich
  gibt es **rote Multiplikatorsymbole, die anders rechnen** (multiplikativ statt additiv). `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Ghost Bonus** (ab 4 Bonussymbolen). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance **x2,50**, Ghost Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 5.000x / 96,02 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-deadspin-bonanza` `[UNSICHER]`
- **Optik-Notiz:** Friedhofsszene mit Geistern, Gewitterhimmel, Saergen, Knochen, Pilzen.
  Halloween-Stimmung statt echtem Schrecken. `[BELEGT, BT]`
- **Besonderheit:** Zusammen mit Scroll Keeper der **aelteste Titel des Studios**.

### 57. Scroll Keeper — 2025-05-26

- **Raster / Auszahlung:** 5×4, feste Gewinnlinien, **Anzahl unbekannt** (`[SC]`-Feld leer) `[BELEGT, SC]`
- **Kernmechanik:** **Wilds nur auf Walze 2, 3 und 4**, mit Gewinnmultiplikator von
  1x bis 25x. `[BELEGT, BT]`
- **Bonusrunden:** 1 — **Scroll Bonus** (3 Bonussymbole; alle Wilds auf Walze 2 bis 4 werden
  klebend, die Freispielzahl **setzt sich bei jedem neuen Wild auf 3 zurueck**). `[BELEGT, BT]`
- **Kaufmenue:** Extra Chance **x2,50**, Scroll Bonus x100 `[BELEGT, BT]`
- **Max Win / RTP / Vola:** 5.000x / 96,03 % / mittel `[BELEGT]`
- **Demo:** `stake.com/casino/games/paperclip-scroll-keeper` `[UNSICHER]`
- **Optik-Notiz:** Orientalischer Tempel, ruhige Atmosphaere, verzierte Symbole, Tiermotive.
  Sauber und lesbar statt grell, zurueckhaltende Animation. `[BELEGT, BT]`
- **Besonderheit:** Zusammen mit Deadspin Bonanza der **aelteste Titel des Studios**. Das
  „Zaehler setzt sich zurueck"-Prinzip aus dem Scroll Bonus taucht ein Jahr spaeter in
  Loan Shark wieder auf.

---

## 4. GAPS — was hier fehlt

1. **Valoreel (2025-11-03) hat keine Bonusrunden-Namen.** Die bonustiime-Seite ist mit
   HTTP 410 offline; die archivierte Fassung ist ein Platzhalter ohne Feature-Abschnitt.
   SlotCatalog fuehrt nur Feature-Tags. Alle anderen 56 Titel sind vollstaendig.
   Der Rest der Eckdaten (6×5, 19 Linien, 96 %, 10.000x, hohe Volatilitaet) ist belegt.
   Die Bonusnamen sind nur noch in der Stake-Demo selbst zu holen.
2. **Kaufmenue-Preise sind bei 14 Titeln nur teilweise erfasst.** Betroffen sind vor allem
   Titel aus dem Zeitraum Januar bis Juni 2026, bei denen bonustiime die Preisliste nur im
   Fliesstext andeutet. Die Preise stehen im Spiel selbst — Live-Pruefung noetig.
3. **Keine numerischen game-IDs gefunden.** Anders als bei Hacksaw (`gameid=1067` usw.)
   gibt es fuer Paperclip keinen frei aufrufbaren Launcher. Die Stake Engine arbeitet mit
   `rgs.stakeengine.com` plus Session-Token. Sollte der Hauptagent in der Live-Analyse
   Netzwerkanfragen mitlesen, waeren die dort auftauchenden Spiel-Bezeichner wertvoll und
   sollten hier nachgetragen werden.
4. **Rasterangaben stammen fast alle von SlotCatalog.** Bestaetigt durch bonustiime sind
   nur die Titel, in deren Fliesstext ein Raster steht (Loan Shark 7×7, Lazy Knight 6×5,
   Puppetmaster 6×5, CTRL ALT DELETE 6×5, Hex Bloom 5×5, Soul Rush 7×7, Off the Rails 5×5,
   Deadspin Bonanza 6×5, Minedrop 5×3/5×6, Knight Fall 7×7, Crown Conquest 5×4,
   Dragonspire 5×5, Konbini 5×4, Pigeon Mail 6×5, Farm and Merge 6×6, Link Quest 6×6,
   Manor Gray 5×5, Round Robin 5×5, Solar Eclipse 5×5, Xmas Link 5×5, Candy Dream 7×7,
   Witchy Wilds 7×7, Knight Shift 7×7, Candy Rush 7×7). Bei den uebrigen ist das Raster
   `[UNSICHER]`.
5. **Kein visueller Befund ausser Motor Ways.** Die Optik-Notizen in den Dossiers sind
   fremdbeschrieben, nicht am Bild gemessen. Sie taugen als Auswahlhilfe fuer die
   Live-Analyse, **nicht als Stilbeleg**. Fuer den Stilbeleg gilt weiterhin nur
   `references/art/_evidence/paperclip-motorways.md`.
6. **Keine Hit-Frequenz-Angaben.** SlotCatalog fuehrt das Feld, es ist bei allen 57 Titeln
   „N/A".
7. **Empfehlung fuer die Live-Analyse** (Reihenfolge nach erwartetem Erkenntnisgewinn):
   Loan Shark (neuester, drei Bonusstufen plus zwei Spezialmodi, viele Zustaende),
   Hex Bloom (vierstufige Eskalation innerhalb einer Runde — der Sonderfall im Portfolio),
   Manor Gray (dunkelster Titel, prueft die Palettenbandbreite gegen Motor Ways),
   Minedrop 2 (Nicht-Walzen-Format mit 50.000x), Summer Day (weiche entsaettigte Palette),
   Pinball Peak (kein Walzenfeld, staerkste Reduktion nach Motor Ways).
