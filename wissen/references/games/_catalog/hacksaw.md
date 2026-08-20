# Hacksaw Gaming — Katalog der 45 neuesten Titel

Stand: 2026-08-14. Sortiert nach Erscheinungsdatum absteigend.
Abgedeckter Zeitraum: 2025-09-18 bis 2026-09-03.

---

## Wie diese Daten erhoben wurden

**Hauptquelle** ist bigwinboard.com. Die Review-Einzelseiten folgen dem Muster

```
https://www.bigwinboard.com/<slug>-hacksaw-gaming-slot-review/
```

und enthalten Erscheinungsdatum, Raster, RTP-Stufen, Volatilität, Max Win, alle Bonusnamen
**und die numerische gameid** des eingebetteten Demo-iframes. Das ist der Fund, der diesen
Katalog trägt: 45 gameids ohne einen einzigen Browseraufruf.

Die **Listenseiten** von bigwinboard antworten mit 403, die Einzelseiten nicht. Ebenfalls 403
und damit unbrauchbar: slotsmate, clashofslots, hideousslots, hacksawgaming.uk.com, ltccasino.
SlotCatalog liefert nur eine Handvoll Daten und teils falsche Datumsangaben.
hacksawgaming.com/news taugt für Monatsübersichten, nennt aber keine Tagesdaten.

**Demo-Aufruf** über den Hacksaw-Launcher, gameid tauschen:

```
https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=<ID>&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123
```

Tags: `[BELEGT]` mit Quelle · `[UNSICHER]` nur eine Sekundärquelle oder Quellen widersprechen sich.

### Was an den Daten unsicher ist

- bigwinboard veröffentlicht Reviews teils **vor** dem Live-Datum. Die drei obersten Titel
  (Le Sortudo, Minted Mike, Dead by Noon) tragen Daten nach dem Stichtag 14.08.2026 und sind
  angekündigt, nicht ausgerollt.
- Portale weichen bei Erscheinungsdaten um bis zu drei Wochen ab, weil sie teils den Review-Tag,
  teils den Soft-Launch, teils den globalen Rollout datieren. Wo Widerspruch besteht, steht das
  bigwinboard-Datum vorn und die Abweichung dahinter.
- RTP liefert Hacksaw fast immer in vier Stufen aus, der Betreiber wählt. Angegeben ist die
  höchste Stufe, die weiteren in Klammern. Die Spanne liegt fast immer bei 96,1 bis 96,4 %.
- Die Zeilenzahl fehlt bei einigen Titeln, weil die Quelle nur „5 Walzen" schreibt. Steht dann
  so da statt geraten zu werden.

---

## Muster, die über den ganzen Katalog laufen

Das ist der eigentliche Ertrag. Die Bonusarchitektur ist bei Hacksaw ein wiederverwendetes
Gerüst — nur Thema und **ein** Kernmodifikator wechseln.

### 1. Der Drei-Stufen-Scatter, 41 von 45 Mal

Fast jeder Titel seit Herbst 2025 hat exakt dieselbe Trigger-Leiter:

```
3 Scatter  →  Basis-Bonus            10 Freispiele (8 bei 6×5-Cluster)
4 Scatter  →  stärkerer Bonus        10 Freispiele, eine Zutat wird persistent
5 Scatter  →  HIDDEN EPIC BONUS      10 Freispiele, der Kernmodifikator ist garantiert
```

Die dritte Stufe steht im Kaufmenü meist gar nicht — daher „hidden". Die Steigerungslogik ist
dreimal dieselbe: *häufiger* → *bleibt kleben* → *garantiert jeden Spin*.

### 2. Das Kaufmenü hat vier feste Plätze

| Platz | Preis | Was er tut | Name |
|---|---|---|---|
| 1 | 3× bis 5× | erhöht nur die Scatter-Dichte | **immer** „BonusHunt FeatureSpins" |
| 2 | 50× bis 100× | garantiert den Kernmodifikator, keine Freispiele | thematisiert |
| 3 | 50× bis 110× | Bonus 1 direkt | Name der Bonusrunde |
| 4 | 200× bis 300× | Bonus 2 direkt | Name der Bonusrunde |

Optional eine fünfte Stufe 500× bis 2.100× für den Epic-Zugang.
**Nur Platz 2 ist thematisiert benannt** — *Fangtasia*, *666*, *Rainbow Trout*, *Pharaoh Frenzy*,
*Road Rage*, *Dynamighty*, *Spray the System*, *Grug Play*, *Feisty*, *Beach Please*,
*Feline Frenzy*, *Le God Mode*, *SmokeShow*, *Carnage*, *Death Row*, *Cursed*, *Stellar*,
*Godly*, *Divine*, *Sacred*, *Mighty*, *Lazzzer*, *Juiced!*, *Blessed*, *Flippin'*, *SoulMate*.
Das ist eine Namensliste, aus der sich ein Generator direkt bedienen kann.

Der Name „BonusHunt FeatureSpins" ist über **alle 45 Titel identisch**. Das ist dieselbe
Beobachtung wie bei den Bedien-Assets in `_evidence/hacksaw-live.md`: Systemteile werden nicht
thematisiert, auch nicht sprachlich.

### 3. Zwei Raster-Familien, sonst fast nichts

| Familie | Anteil | Auszahlung | Was drin steckt |
|---|---|---|---|
| **5×4** | 16/45 | 14 Gewinnlinien | expandierende Wilds mit Multiplikator ×2–×200 |
| **5×5** | 9/45 | 19 Gewinnlinien | dasselbe, mehr Platz |
| **6×5** | 13/45 | Cluster Pays **oder** 19 Linien | Kaskaden plus Feldmarkierung |

Ausreißer, alle einzeln: Dark Spiral (6×4 Ways), Pray for Six (6×5 Scatter Pays), Sun Princess
(7×7 Cluster), Bash Bros und Tiger Legends und Supreme Zeus (5×4 mit 1.024 Ways), Toshi Ways
Club (6 Walzen, bis 1 Mio. Ways), Booze Bash (6 Walzen in 3 Sektionen, „Match 2 Win"),
Marlin Masters OG (5×3, 9 Linien), Le Sortudo (3×3, 9 Linien), Max Win Machine (3×1, 1 Linie).

**Die Kombination Raster + Auszahlung ist bei Hacksaw praktisch fixiert.** Wer 5×4 sagt, sagt
14 Linien. Wer 5×5 sagt, sagt 19 Linien. Das ist keine Mathematik, das ist Hausstandard.

### 4. Drei Namen, eine Mechanik

*Golden Squares* (Le Bandit, Le Fisherman, Le Bunny, Le Santa) = *Divine Squares*
(Epic Ze Zeus) = *Marked Squares* (Le Hooligan) = *Mystery Reveal* (Le Zeus) =
*Wonder Reveal* (Zeus Ze Zecond) = *Fortune Reveals* (Spear of Athena) =
*Golden Reveals* (Le Digger).

Immer dasselbe: Gewinnpositionen werden markiert, ein Auslösersymbol deckt sie auf, darunter
liegen Münzen (Bronze / Silber / Gold, 0,2× bis 500×), Multiplikatoren (×2 bis ×20) und ein
Sammlersymbol, das alle sichtbaren Münzen einzieht. Sieben Namen, ein Bauteil.

### 5. Max Win ist ein Positionierungssignal, keine Zahl

10.000× ist der Normalfall (17 Titel). Alles darüber markiert die Titel, auf die Hacksaw setzt:

```
50.000×  Epic Ze Zeus
30.000×  Chaos Crew 3
25.000×  Le Cowboy
20.000×  Le Bunny, Zeus Ze Zecond, Pray for Six, Deal With Death, Epic Bullets & Bounty, Le Santa
15.000×  zwölf Titel
12.500×  fünf Titel
```

Nach unten: Marlin Masters OG 7.500×, Minted Mike 5.000×, Le Bruno und Le Sortudo 2.500×.
Die niedrigen Werte gehören zu den kleinen Rastern — 3×3, 5×3, 3×1. **Max Win skaliert mit der
Feldgröße**, nicht mit dem Thema.

### 6. Die „Le"-Reihe ist die Blaupause für den Kunden

Smokey der Waschbär, elf Titel im Katalogzeitraum: Le Fisherman, Le Digger, Le Hooligan,
Le Bunny, Le Bruno, Le Santa, Le Cowboy, Le Zeus, Le Sortudo, dazu die älteren Le Bandit und
Le King. Fast immer 6×5 Cluster, immer Golden Squares mit Münzen und Klee-Multiplikatoren,
immer niedrige bis mittlere Volatilität, Max Win 10.000× bis 25.000×.

Le Hooligan ist laut bigwinboard ein Fußball-Reskin von Le Bandit „mit nahezu identischer
Mechanik". Le Santa ist ein Weihnachts-Reskin von Le King. Le Bruno tauscht Klee gegen
Löwenpfoten. **Eine Mechanik, beliebig viele Themen** — genau das Modell, das der Kunde für
sich braucht. Le Sortudo bricht das Raster auf 3×3 und ersetzt Cluster durch Hold & Win, bleibt
aber bei Rainbow, Klee und Pot of Gold.

### 7. Volatilität ist an die Reihe gekoppelt, nicht ans Thema

- „Le"-Titel: durchweg niedrig bis mittel (2/5 bis 3/5). Le Fisherman mit 2/5 ist der
  niedrigste Wert im ganzen Katalog.
- DuelReels-Titel (Shadows Inc, Death Becomes You, Eternal Duel, Epic Bullets & Bounty,
  Dynasty of Death, Slayers Inc): durchweg 4/5 bis 5/5.
- Die Trefferquote läuft gegenläufig: Dusk Princess 40,4 %, Le Hooligan 32,4 %,
  Power of Ten 25 %, Circle of Life 23,5 %, Max Win Machine 7,5 %.

### 8. Wiederkehrende Mechanik-Bausteine, nach Häufigkeit

| Baustein | Titel |
|---|---|
| Expandierendes Wild mit Multiplikator ×2–×200 | Hot Ross, Grug Make Fire, The Count, Miami Mayhem, Steamrunners, Fighter Pit, Army of Ares, Jaws of Justice, Life and Death |
| DuelReels (VS-Symbol, Duell um Multiplikator) | Shadows Inc, Death Becomes You, Eternal Duel, Epic Bullets & Bounty, Dynasty of Death, Slayers Inc, Wanted Dead or a Wild |
| Markierte Felder + Münz-Reveal | die elf „Le"-Titel, Epic Ze Zeus, Zeus Ze Zecond, Le Zeus, Spear of Athena |
| Kaskade / Super Cascades | alle Cluster-Titel, Reign of Rome, Dark Spiral, Superstar Sevens, Bash Bros |
| Sammler-Leiste über mehrere Spins | Pray for Six (Total Win Bar), Le Fisherman (Big Catch Bar), Dusk Princess (Blessing Bar), Miami Mayhem (Mayhem Bar), Reign of Rome (LootBar), Nitro Nights (Nudges), Fighter Pit (Victory Level) |
| Rad / Wheel als Preisvergabe | Rise of Fortuna, Power of Ten, Pray for Six, Cash Crooks |
| Hold & Win | Le Sortudo, Stormborn (Thunder Respins), Wildwood Curse (Nightmare Respins) |

**RotoGrid** (Strength of Hercules) — Feldrotation statt Kaskade — ist die einzige Mechanik im
gesamten erfassten Bestand, die sonst nirgends wieder auftaucht.

---

## gameid-Tabelle für die Live-Analyse

Nach ID sortiert. Die ID ist **nicht** chronologisch — sie wird offenbar bei Projektstart
vergeben, nicht bei Release. Cash Crooks (08/2026) hat 1834, The Count (10/2025) hat 1803.

| gameid | Titel | Release |
|---|---|---|
| 1059 | Chaos Crew | 2020-09-24 |
| 1067 | Wanted Dead or a Wild | 2021-09-29 |
| 1100 | Cash Quest | unbekannt |
| 1140 | Harvest Wilds | unbekannt |
| 1233 | RIP City | 2023-01-05 |
| 1251 | Bloodthirst | 2023-02-02 |
| 1309 | Le Bandit | 2023-08-24 |
| 1460 | Life and Death | 2025-03-27 |
| 1482 | Slayers Inc | 2024-05-23 |
| 1697 | Strength of Hercules | 2025-03-06 |
| 1715 | Fighter Pit | 2025-04-17 |
| 1728 | Reign of Rome | 2025-04-24 |
| 1732 | Rad Maxx | 2025-04-30 |
| 1744 | Tiger Legends | 2025-09-04 |
| 1783 | Booze Bash | 2025-06-12 |
| 1803 | The Count | 2025-10-16 |
| 1824 | Miami Mayhem | 2025-08-28 |
| 1830 | Le Zeus | 2025-09-11 |
| 1834 | Cash Crooks | 2026-08-13 |
| 1867 | Chaos Crew 3 | 2025-09-25 |
| 1871 | Steamrunners | 2025-11-13 |
| 1875 | Stormborn | 2025-09-18 |
| 1891 | The Wildwood Curse | 2025-10-02 |
| 1914 | Sun Princess | 2025-10-23 |
| 1924 | Le Cowboy | 2025-11-06 |
| 1928 | Bash Bros | 2025-10-09 |
| 1938 | Spear of Athena | 2025-11-20 |
| 1946 | Jaws of Justice | 2025-12-11 |
| 1965 | Le Santa | 2025-11-27 |
| 1971 | Toshi Ways Club | 2025-12-22 |
| 1977 | Army of Ares | 2025-12-04 |
| 2000 | Deal With Death | 2026-01-22 |
| 2004 | Donny and Danny | 2025-12-18 |
| 2019 | Circle of Life | 2026-01-15 |
| 2057 | Le Fisherman | 2026-02-05 |
| 2062 | Hot Ross | 2026-02-26 |
| 2077 | Zeus Ze Zecond | 2026-02-12 |
| 2082 | Dynasty of Death | 2026-04-30 |
| 2115 | Pray for Six | 2026-01-29 |
| 2138 | Superstar Sevens | 2026-02-19 |
| 2143 | Dark Spiral | 2026-03-05 |
| 2148 | Eternal Duel | 2026-03-12 |
| 2166 | Grug Make Fire | 2026-07-09 |
| 2185 | Epic Bullets & Bounty | 2026-04-01 |
| 2190 | Dusk Princess | 2026-03-17 |
| 2195 | Le Bunny | 2026-03-26 |
| 2213 | Rise of Fortuna | 2026-06-04 |
| 2229 | Le Digger | 2026-05-07 |
| 2234 | Power of Ten | 2026-04-16 |
| 2243 | Sand and Ashes | 2026-05-14 |
| 2248 | Minted Mike | 2026-08-27 |
| 2319 | Death Becomes You | 2026-06-25 |
| 2328 | Nitro Nights | 2026-06-23 |
| 2356 | Max Win Machine | 2026-08-06 |
| 2378 | Marlin Masters OG | 2026-06-05 |
| 2395 | Dead by Noon | 2026-08-23 |
| 2408 | Epic Ze Zeus | 2026-07-28 |
| 2458 | Supreme Zeus | 2026-07-30 |
| 2470 | Le Hooligan | 2026-06-08 |
| 2481 | Le Bruno | 2026-07-20 |
| 2613 | Le Sortudo | 2026-09-03 |
| 2711 | Shadows Inc | 2026-08-02 |

---

## Übersichtstabelle der 45

| # | Titel | Release | Raster | Auszahlung | Max Win | RTP | Vola | gameid |
|---|---|---|---|---|---|---|---|---|
| 1 | Le Sortudo | 2026-09-03 | 3×3 | 9 Linien | 2.500× | 96,27 | 3/5 | 2613 |
| 2 | Minted Mike | 2026-08-27 | 5×4 | 26 Linien | 5.000× | 96,31 | 3/5 | 2248 |
| 3 | Dead by Noon | 2026-08-23 | 5×4 | 14 Linien | 10.000× | 96,27 | 5/5 | 2395 |
| 4 | Cash Crooks | 2026-08-13 | 5 Walzen | 14 Linien | 10.000× | 96,22 | 3/5 | 1834 |
| 5 | Max Win Machine | 2026-08-06 | 3×1 | 1 Linie | 10.000× | 96,22 | 5/5 | 2356 |
| 6 | Shadows Inc | 2026-08-02 | 5 Walzen | 14 Linien | 15.000× | 96,28 | hoch | 2711 |
| 7 | Supreme Zeus | 2026-07-30 | 5×4 | 1.024 Ways | 12.500× | 96,39 | 4/5 | 2458 |
| 8 | Epic Ze Zeus | 2026-07-28 | 6×5 | Cluster | 50.000× | 96,22 | 5/5 | 2408 |
| 9 | Le Bruno | 2026-07-20 | 6×5 | Cluster | 2.500× | s. u. | mittel | 2481 |
| 10 | Grug Make Fire | 2026-07-09 | 5×4 | 14 Linien | 10.000× | 96,19 | 4/5 | 2166 |
| 11 | Death Becomes You | 2026-06-25 | 5×4 | 14 Linien | 15.000× | 96,34 | 4/5 | 2319 |
| 12 | Nitro Nights | 2026-06-23 | 5×4 | 14 Linien | 15.000× | 96,31 | 4/5 | 2328 |
| 13 | Le Hooligan | 2026-06-08 | 6×5 | Cluster | 10.000× | 96,34 | 3/5 | 2470 |
| 14 | Marlin Masters OG | 2026-06-05 | 5×3 | 9 Linien | 7.500× | 96,25 | 3/5 | 2378 |
| 15 | Rise of Fortuna | 2026-06-04 | 5×4 | 14 Linien | 10.000× | 96,28 | 3/5 | 2213 |
| 16 | Sand and Ashes | 2026-05-14 | 5×5 | 19 Linien | 10.000× | 96,27 | 3/5 | 2243 |
| 17 | Le Digger | 2026-05-07 | 6×5 | Cluster | 15.000× | 96,26 | 3/5 | 2229 |
| 18 | Dynasty of Death | 2026-04-30 | 5×4 | 14 Linien | 12.500× | 96,27 | 4/5 | 2082 |
| 19 | Power of Ten | 2026-04-16 | 5×5 | 19 Linien | 10.000× | 96,23 | 5/5 | 2234 |
| 20 | Epic Bullets & Bounty | 2026-04-01 | 5×5 | 19 Linien | 20.000× | 96,24 | 5/5 | 2185 |
| 21 | Le Bunny | 2026-03-26 | 6×5 | Cluster | 20.000× | 96,14 | 3/5 | 2195 |
| 22 | Dusk Princess | 2026-03-17 | 6×5 | Cluster | 10.000× | 96,21 | 3/5 | 2190 |
| 23 | Eternal Duel | 2026-03-12 | 5×5 | 19 Linien | 15.000× | 96,42 | 4/5 | 2148 |
| 24 | Dark Spiral | 2026-03-05 | 6×4 | bis 331.776 Ways | 10.000× | 96,22 | 4/5 | 2143 |
| 25 | Hot Ross | 2026-02-26 | 5×5 | 19 Linien | 15.000× | 96,32 | 5/5 | 2062 |
| 26 | Superstar Sevens | 2026-02-19 | 6 Walzen | Cluster | 10.000× | 96,37 | 3/5 | 2138 |
| 27 | Zeus Ze Zecond | 2026-02-12 | 6×5 | 19 Linien | 20.000× | 96,26 | 3/5 | 2077 |
| 28 | Le Fisherman | 2026-02-05 | 6×5 | Cluster | 15.000× | 96,33 | 2/5 | 2057 |
| 29 | Pray for Six | 2026-01-29 | 6×5 | Scatter Pays | 20.000× | 96,35 | 4/5 | 2115 |
| 30 | Deal With Death | 2026-01-22 | 5×4 | 14 Linien | 20.000× | 96,25 | 4/5 | 2000 |
| 31 | Circle of Life | 2026-01-15 | 5×4 | 14 Linien | 15.000× | 96,33 | 5/5 | 2019 |
| 32 | Toshi Ways Club | 2025-12-22 | 6 Walzen | bis 1 Mio. Ways | 10.000× | 96,09 | 4/5 | 1971 |
| 33 | Donny and Danny | 2025-12-18 | 5×5 | 19 Linien | 12.500× | 96,29 | 3/5 | 2004 |
| 34 | Jaws of Justice | 2025-12-11 | 5×4 | 14 Linien | 10.000× | 96,20 | 4/5 | 1946 |
| 35 | Army of Ares | 2025-12-04 | 5×4 | 14 Linien | 15.000× | 96,26 | 4/5 | 1977 |
| 36 | Le Santa | 2025-11-27 | 6×5 | Cluster | 20.000× | 96,14 | 3/5 | 1965 |
| 37 | Spear of Athena | 2025-11-20 | 6×5 | 19 Linien | 15.000× | 96,20 | 3/5 | 1938 |
| 38 | Steamrunners | 2025-11-13 | 5×4 | 14 Linien | 10.000× | 96,32 | 3/5 | 1871 |
| 39 | Le Cowboy | 2025-11-06 | 6×5 | Cluster | 25.000× | 96,28 | 3/5 | 1924 |
| 40 | Sun Princess | 2025-10-23 | 7×7 | Cluster | 10.000× | 96,29 | 3/5 | 1914 |
| 41 | The Count | 2025-10-16 | 5×5 | 19 Linien | 12.500× | 96,36 | 4/5 | 1803 |
| 42 | Bash Bros | 2025-10-09 | 5×4 | 1.024 Ways | 10.000× | 96,26 | 2/5 | 1928 |
| 43 | The Wildwood Curse | 2025-10-02 | 6×5 | 19 Linien | 10.000× | 96,30 | 3/5 | 1891 |
| 44 | Chaos Crew 3 | 2025-09-25 | 5×5 | 19 Linien | 30.000× | 96,18 | 5/5 | 1867 |
| 45 | Stormborn | 2025-09-18 | 5×4 | 14 Linien | 15.000× | 96,27 | 4/5 | 1875 |

Alle Zeilen `[BELEGT]` über die jeweilige bigwinboard-Review-Seite.

---

# Die Titel im Detail

## 1. Le Sortudo — 2026-09-03
- **Raster** 3×3 · **Auszahlung** 9 Linien, Dreiergleiche
- **Mechanik** Hold & Win statt Cluster. Münz- und Jackpot-Marker decken Auszahlungen auf
  (Bronze 0,2×–2×, Silber 3×–9×, Gold 10×–50×) oder einen von vier Jackpots
  (Mini 5×, Medio 25×, Major 250×, Grand 2.500×). Klee multipliziert Münzen und Pot-of-Gold um
  ×2–×20, der Pot of Gold zieht alle Münzwerte ein.
- **Bonusrunden** 2 — *Rainbow Fortune Hold & Win* (Rainbow-Scatter, 3 nachfüllbare Leben,
  klebende Symbole setzen den Zähler zurück), *Rainbow Epic Drop Hold & Win* (volles Feld von
  Beginn, Münzen mindestens 1×)
- **Kauf** Rainbow Fortune 35×, Rainbow Epic Drop 100×
- **Max Win** 2.500× · **RTP** 96,27 % (94,29 / 92,23 / 86,28) · **Volatilität** mittel 3/5
- **Demo** gameid **2613** `[BELEGT]` bigwinboard — als TBC markiert, Datum nach Stichtag
- **Für uns** der einzige 3×3-Titel. Zeigt, dass die „Le"-Marke auch ohne Cluster funktioniert:
  Rainbow, Klee, Pot of Gold und Smokey reichen als Wiedererkennung.

## 2. Minted Mike — 2026-08-27
- **Raster** 5×4 · **Auszahlung** 26 Gewinnlinien
- **Mechanik** Sticker verändern das Feld: Pink Marker markiert 2–26 „Hot Lines" mit
  Multiplikatoren ×2–×183, Blue Spray Can setzt 3–20 Wilds, Green Sticker Roll wirft Scatter
  und Upgrade-Scatter ein.
- **Bonusrunden** 3 — *Steezy Skater* (8–20 Freispiele), *Ink the City* (progressive Hot Lines
  mit steigenden Multiplikatoren), *Tag and Dash* (ein Sticker je Spin garantiert)
- **Kauf** BonusHunt (3×), Spray the System (60×), Steezy Skater (50×), Ink the City (200×)
- **Max Win** 5.000× · **RTP** 96,31 % (94,29 / 92,27 / 86,28) · **Volatilität** mittel 3/5
- **Demo** gameid **2248** `[BELEGT]` bigwinboard — Datum nach Stichtag
- **Thema** Skater und Graffiti. 26 Linien ist ein Sonderwert, sonst nirgends im Katalog.

## 3. Dead by Noon — 2026-08-23
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Poker-Chips öffnen Multiplier Chambers. Deren Ziffern 1–9 werden ab Walze 1 zu
  **einer** Zahl aneinandergehängt (2, 5, 1 → 251×) statt addiert. Dazu Row Cascades.
- **Bonusrunden** 2 — *Draw or Die* (8 Freispiele), *No Aim, No Fame* (10 Freispiele)
- **Kauf** BonusHunt, Hold 'Em or Fold 'Em, High-Roller FeatureSpins
- **Max Win** 10.000× · **RTP** 96,27 % (94,39 / 92,18 / 86,28) · **Volatilität** hoch 5/5
- **Demo** gameid **2395** `[BELEGT]` bigwinboard (dort TBC) — eine Sekundärquelle nennt
  2026-07-23 `[UNSICHER]`
- **Für uns** die Verkettung statt Addition ist die originellste Multiplikatoridee im Katalog.
  Sie erzeugt Zahlen, die man als Spieler nicht abschätzen kann — genau das ist der Reiz.

## 4. Cash Crooks — 2026-08-13
- **Raster** 5 Walzen (Zeilenzahl unbekannt) · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Vault Dials: Tresorsymbole drehen Scheiben, die Max Win, additive Multiplikatoren
  2×–250× oder multiplikative ×2–×20 vergeben; Werte über das Feld kombiniert.
- **Bonusrunden** 3 — *Grab'n Go* (3 Scatter, 10 Freispiele, Gamble-Rad für Zusatzspins oder
  Upgrade), *Fierce & Fur-ious* (4 Scatter, 10 Freispiele, höhere Multiplikatoren),
  *Vault to Victory* (5 Scatter, 10 Freispiele, ein Vault Dial je Spin)
- **Kauf** BonusHunt (3×), Safe & Sound (50×), Grab'n Go (100×), Fierce & Fur-ious (250×)
- **Max Win** 10.000× · **RTP** 96,22 % (94,23 / 92,11 / 86,28) · **Volatilität** mittel 3/5
- **Demo** gameid **1834** `[BELEGT]` bigwinboard

## 5. Max Win Machine — 2026-08-06
- **Raster** 3×1 · **Auszahlung** 1 Gewinnlinie
- **Mechanik** Reduziertes Klassikgerät. Nur Lucky Sevens zahlen: eine 1×, zwei 10×, drei
  = Max Win. Dazu ein Blockersymbol „NOPE". Keine Freispiele.
- **Bonusrunden** keine — stattdessen 4 Kaufstufen: *Heavy Core* (11×), *Power Core* (105×),
  *Epic Core* (1.050×), *Super Core* (2.100×). Max-Win-Chance steigt von 1:990 auf 1:5.
- **Max Win** 10.000× · **RTP** 96,22 % (94,28 / 92,20) · **Volatilität** hoch 5/5,
  Trefferquote 7,5 % · **Einsatz** 0,05–100
- **Demo** gameid **2356** `[BELEGT]` bigwinboard
- **Für uns** der einzige Titel ohne Bonusrunde und ohne thematisierte Welt. Das ganze Spiel
  **ist** das Kaufmenü. Als Gegenbeispiel wertvoll: es zeigt, wie wenig Asset-Aufwand ein
  Hacksaw-Titel unterschreiten darf.

## 6. Shadows Inc — 2026-08-02
- **Raster** 5 Walzen (Zeilenzahl unbekannt) · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Nachfolger von Slayers Inc. VS-Symbole expandieren eine Walze zu Wild und lösen
  ein Duell mit Multiplikatoren ×2–×500 aus (DuelReels); der Slicer füllt ganze Reihen mit Wilds.
- **Bonusrunden** 3 — *Rise of the Syndicate* (3 Scatter, 10 Freispiele, Retrigger +2 bis +4),
  *Wild Slayers* (4 Scatter, 10 Freispiele, Slicer), *One Slayer to Slay Them All* (5 Scatter,
  DuelReels und Slicer jeden Spin)
- **Kauf** Bonus Hunt (3×), Duo Duel (2+ VS garantiert), Trouble Trio (3+ VS),
  Rise of the Syndicate (100×), Wild Slayers (200×), dazu *Best of Bonus*: die Runde läuft
  dreimal, das beste Ergebnis zählt
- **Max Win** 15.000× · **RTP** 96,28 % · **Volatilität** hoch · **Einsatz** 0,10–50
- **Demo** gameid **2711** `[BELEGT]` bigwinboard
- **Hinweis** Bonusnamen sind zu Slayers Inc (2024, gameid 1482) **wörtlich identisch**.
  Hacksaw baut Fortsetzungen als Reskin mit einer Zusatzmechanik, nicht als neues Spiel.

## 7. Supreme Zeus — 2026-07-30
- **Raster** 5×4 · **Auszahlung** 1.024 Ways
- **Mechanik** CoinWays: Bronze- (1×), Silber- (2×–4×) und Goldmünzen (5×–10×) auf mindestens
  3 benachbarten Walzen bilden Gewinne, Werte werden von links nach rechts multipliziert.
  Dazu Super Cascades.
- **Bonusrunden** 3 — *Thunder Reign* (3 Scatter, 10 Freispiele), *Wrath of Olympus* (4 Scatter,
  10 Freispiele, Münze je Spin garantiert), *Hot 100* (3 Hot-100-Symbole, **100 Freispiele**)
- **Kauf** BonusHunt (5×), Sacred FeatureSpins (500×), beide Bonusrunden direkt
- **Max Win** 12.500× · **RTP** 96,39 % (94,30 / 92,31 / 86,32) · **Volatilität** hoch 4/5
- **Demo** gameid **2458** `[BELEGT]` bigwinboard
- **Hinweis** 100 Freispiele über einen eigenen Symboltyp ist der einzige Fall im Katalog, in
  dem die Freispielzahl aus dem 8/10/12-Korridor ausbricht.

## 8. Epic Ze Zeus — 2026-07-28
- **Raster** 6×5 · **Auszahlung** Cluster Pays
- **Mechanik** Super Cascades plus „Divine Squares": aufgedeckte Felder liefern Bronze-, Silber-
  und Goldmünzen (0,2×–500×), Zap-of-Zeus-Multiplikatoren (×2–×10) und Vessel-of-Wealth-Sammler.
- **Bonusrunden** 3 — *What If Zeus Was One Of Us?* (3 Scatter, 8 Freispiele),
  *Ze Zeus Take The Wheel* (4 Scatter, 12 Freispiele, Markierungen bleiben),
  *Ze Zeus Might Superstar Epic Bonus* (5 Scatter, 12 Freispiele, Hand of Zeus garantiert,
  keine Bronzemünzen)
- **Kauf** BonusHunt (3× / 100×), Mighty FeatureSpins (50× / 250× / 2.000×)
- **Max Win** **50.000×** — höchster Wert im Katalog · **RTP** 96,22 % (94,16 / 92,35)
- **Volatilität** hoch 5/5 · **Einsatz** 0,10–20
- **Demo** gameid **2408** `[BELEGT]` bigwinboard — SlotCatalog nennt 2026-08-10 `[UNSICHER]`
- **Hinweis** dritter Zeus-Titel binnen elf Monaten (Le Zeus 09/2025, Zeus Ze Zecond 02/2026).
  Alle drei teilen die Reveal-Mechanik, unterscheiden sich in Raster und Max Win.

## 9. Le Bruno — 2026-07-20
- **Raster** 6×5 · **Auszahlung** Cluster Pays
- **Mechanik** Super Cascades markieren geleerte Positionen; Rainbow-Symbole verwandeln sie in
  Bronze-, Silber- und Goldmünzen, Lion-Paw-Multiplikatoren (×2–×10) oder Chests of Gold.
  Truhen sammeln sichtbare Münzen und benachbarte Truhen in Folge ein.
- **Bonusrunden** 3 — *Luck of the Bandit* (8 Freispiele), *All That Glitters Is Gold*
  (12 Freispiele, Markierungen bleiben nach Rainbow), *Treasure at the End of the Rainbow*
  (12 Freispiele, Rainbow je Spin garantiert, keine Bronzemünzen)
- **Kauf** Rainbow-Garantie und beide Bonusrunden
- **Max Win** 2.500× · **RTP** nur 94,29 % in der Quelle genannt `[UNSICHER]` — die höchste
  Stufe fehlt · **Volatilität** mittel · **Einsatz** 0,10–400
- **Demo** gameid **2481** `[BELEGT]` bigwinboard
- **Hinweis** Bonusnamen wörtlich von Le Bandit (2023) übernommen. Klee ist durch Löwenpfoten
  ersetzt — die einzige inhaltliche Änderung.

## 10. Grug Make Fire — 2026-07-09
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Feuer verwandelt Symbole: niedrige werden zu Wilds, hohe zu Multiplikator-Wilds
  ×2–×200. Zweimal verbrannt verdreifacht den Multiplikator.
- **Bonusrunden** 2 — *Grug Find Food* (3 Scatter, 6–18 Freispiele), *Grug Fight Dino*
  (4 Scatter, 8–24 Freispiele plus Wildlife-Leiste, die bei Schwellenwerten Burnt Reels auslöst)
- **Kauf** BonusHunt (5×), Grug Play (50×), Grug Find Food (100×), Grug Fight Dino (200×)
- **Max Win** 10.000× · **RTP** 96,19 % (94,28 / 92,27 / 86,22) · **Volatilität** hoch 4/5
- **Demo** gameid **2166** `[BELEGT]` bigwinboard
- **Hinweis** variable Freispielzahl (6–18 statt fix 10) ist selten. Steinzeitthema.

## 11. Death Becomes You — 2026-06-25
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** DuelReels mit VS-Symbolen, Multiplikatorduelle ×2–×100. Wird D-E-A-T-H über eine
  Reihe buchstabiert, startet *Duel with Death*.
- **Bonusrunden** 3 — *Meet Your Maker* (3 Scatter, 10 Freispiele), *Drop Dead* (4 Scatter,
  Lebensleiste), *Epic Death* Hidden Epic (5 Scatter, startet mit Duel with Death)
- **Kauf** BonusHunt (3×), Death Row (60×), Duel with Death (500×), Meet Your Maker (100×),
  Drop Dead (250×)
- **Max Win** 15.000× · **RTP** 96,34 % (94,36 / 92,23 / 86,28) · **Volatilität** hoch 4/5
- **Demo** gameid **2319** `[BELEGT]` bigwinboard
- **Hinweis** das Buchstabieren eines Worts als Zusatztrigger taucht auch bei Chaos Crew 3
  (CHAOS) auf — ein zweiter Trigger neben dem Scatter, ohne eigenen Symboltyp.

## 12. Nitro Nights — 2026-06-23
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Burnout Mode: Nitro-Symbole vergeben 5–10 Nudges; das Feld schiebt sich nach
  unten, Wilds und Multiplikatoren ×2–×5 bleiben kleben.
- **Bonusrunden** 3 — *Seoul* (3 Scatter, 8 Freispiele), *Tokyo* (4 Scatter, 8 Freispiele,
  globaler Multiplikator ab ×2, Epic-Nitro erhöht ihn je Nudge um +1), *Fukushima* Hidden Epic
  (5 Scatter, ein Spin, 10–20 Nudges garantiert, kein Speicherlimit)
- **Kauf** BonusHunt (5×), Road Rage (50×), Seoul (90×), Tokyo (200×)
- **Max Win** 15.000× · **RTP** 96,31 % (94,34 / 92,22 / 86,26) · **Volatilität** hoch 4/5
- **Einsatz** 0,10–50
- **Demo** gameid **2328** `[BELEGT]` bigwinboard
- **Hinweis** Bonusrunden nach Städten benannt — die einfachste denkbare Namensmatrix. Für einen
  Themengenerator direkt übertragbar.

## 13. Le Hooligan — 2026-06-08
- **Raster** 6×5 · **Auszahlung** Cluster Pays (ab 5 verbundenen Symbolen)
- **Mechanik** Fußball-Reskin von *Le Bandit*, Mechanik laut bigwinboard nahezu identisch.
  Super Cascades, Win-to-Win, Marked Squares durch Rainbow-Symbole (Münzen 0,2×–500× oder
  Klee ×2–×10), Buckets-of-Gold-Sammler.
- **Bonusrunden** 3 — 8 Freispiele (Basis), 12 Freispiele mit persistenten Marked Squares,
  12 Freispiele mit garantiertem Rainbow je Spin
- **Kauf** BonusHunt (3×), Rainbow-Garantie (50×), Basisbonus (50×), Upgrade (250×)
- **Max Win** 10.000× · **RTP** 96,34 % (94,23 / 92,17) · **Volatilität** mittel 3/5,
  Trefferquote 32,4 %
- **Demo** gameid **2470** `[BELEGT]` bigwinboard
- **Hinweis** zur WM 2026 gestartet. Hacksaw fuhr dazu lokalisierte Ausgaben unter dem Namen
  *Le Football Fan* (Ankündigung 2026-06-02, hacksawgaming.com/news) `[BELEGT]`. Ein Spiel,
  mehrere Länderfassungen — die billigste Form von Varianz.

## 14. Marlin Masters OG — 2026-06-05
- **Raster** 5×3 · **Auszahlung** 9 Gewinnlinien
- **Mechanik** Marlin-Cash-Symbole tragen Werte 0,5×–1.000×, Fisherman-Collectors ziehen sie
  ein und multiplizieren mit ×1–×20.
- **Bonusrunden** Freispiele in drei Stufen über 3, 4 oder 5 Scatter mit progressiven Upgrades
- **Kauf** Enhanced Spins, Freispiele (50×), Off The Hook (200×)
- **Max Win** 7.500× · **RTP** 96,25 % (94,23 / 92,27) · **Volatilität** mittel 3/5,
  Trefferquote 29,2 %
- **Demo** gameid **2378** `[BELEGT]` bigwinboard
- **Hinweis** „OG" im Titel signalisiert eine bewusst altmodische Fassung: kleinstes Raster
  nach Le Sortudo und Max Win Machine, keine Kaskade, keine Feldmarkierung.

## 15. Rise of Fortuna — 2026-06-04
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Fortuna Wheels in drei Stufen (Regular, Super, Epic) vergeben additive und
  multiplikative Multiplikatoren sowie Jackpots.
- **Bonusrunden** 3 — *Lucky Charm* (3 Scatter, 10 Freispiele), *She Who Spins* (4 Scatter,
  10 Freispiele, alle Räder mindestens Super), *Fortune is Blind* Hidden Epic (5 Scatter,
  3 Räder je Spin garantiert)
- **Kauf** BonusHunt (3×), Fortuna's Favor (75×), Roll the Dice (500×), Lucky Charm (50×),
  She Who Spins (250×)
- **Max Win** 10.000× · **RTP** 96,28 % (94,38 / 92,28 / 86,33) · **Volatilität** mittel 3/5
- **Einsatz** 0,10–100
- **Demo** gameid **2213** `[BELEGT]` bigwinboard
- **Hinweis** bigwinboard nennt den Titel eine Verfeinerung für ein breiteres Publikum statt
  einer Weiterentwicklung — Hacksaw bedient inzwischen auch das massentaugliche Segment.

## 16. Sand and Ashes — 2026-05-14
- **Raster** 5×5 · **Auszahlung** 19 Gewinnlinien
- **Mechanik** Wild-Skarabäen tragen Multiplikatoren ×2–×200 und lösen Respins aus; Firestorms
  erhöhen sie um ×1–×100, Sandstorms schieben sie nach links.
- **Bonusrunden** 2 — *Desert Fury* (8 Freispiele), *Storming Sphinx* (10 Freispiele mit
  persistenten Multiplikatoren)
- **Kauf** BonusHunt, Pharaoh Frenzy, beide Bonusrunden direkt
- **Max Win** 10.000× · **RTP** 96,27 % (94,21 / 92,30 / 86,19) · **Volatilität** mittel 3/5
- **Demo** gameid **2243** `[BELEGT]` bigwinboard

## 17. Le Digger — 2026-05-07
- **Raster** 6×5 · **Auszahlung** Cluster Pays (ab 5 verbundenen Symbolen)
- **Mechanik** Schichtenabbau. Gewinnsymbole und Gitterschichten werden entfernt und geben
  darunterliegende Felder frei; Smokey wirft 1–5 Dynamitstangen, die je 2×2 Felder räumen.
  Golden Reveals liefern Bronze-, Silber-, Gold- und Diamantmünzen, Klee-Multiplikatoren, Sammler.
- **Bonusrunden** 3 — *Tomb Service* (3 Scatter, 10 Freispiele), *Dig It* (4 Scatter,
  10 Freispiele), *Gold Digger* Hidden Epic (5 Scatter, 10 Freispiele)
- **Kauf** BonusHunt, Dynamighty, Tomb Service, Dig It
- **Max Win** 15.000× · **RTP** 96,26 % (94,29 / 92,32 / 86,21) · **Volatilität** mittel 3/5
- **Demo** gameid **2229** `[BELEGT]` bigwinboard
- **Hinweis** Diamantmünze als vierte Münzstufe — sonst gibt es nur Bronze, Silber, Gold.
  Die Schichtenidee ist die einzige echte Abwandlung der Golden-Squares-Mechanik im Katalog.

## 18. Dynasty of Death — 2026-04-30
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** DuelReels: expandierende Wilds mit Multiplikatoren ×2–×100, die auch Barpreise
  vergeben; mehrere DuelReels im selben Gewinn kombinieren ihre Werte.
- **Bonusrunden** 3 — *King's Defence* (3 Scatter, 10 Freispiele, Retrigger möglich),
  *Queen's Dominion* (4 Scatter, 10 Freispiele, DuelReels garantieren einen Barpreis),
  *Immortal Mate* Hidden Epic (5 Scatter, 10 Freispiele, 2 VS-Symbole je Spin mit mindestens 10×)
- **Kauf** BonusHunt (5×), SoulMate (75×), King's Defence (100×), Queen's Dominion (200×)
- **Max Win** 12.500× · **RTP** 96,27 % (94,29 / 92,37 / 86,28) · **Volatilität** hoch 4/5
- **Demo** gameid **2082** `[BELEGT]` bigwinboard
- **Thema** Schach und Tod, Bonusnamen aus dem Schachvokabular.

## 19. Power of Ten — 2026-04-16
- **Raster** 5×5 · **Auszahlung** 19 Gewinnlinien, links nach rechts
- **Mechanik** Power-Wheel-Symbole zahlen feste Beträge (10×, 100×, 1.000× oder Max Win);
  mehrere gleichzeitig gelandete Räder addieren sich.
- **Bonusrunden** 3 — *Deck of Fortune* (3 Scatter, 10 Freispiele), *Whopping Wheels*
  (4 Scatter, 3 Startspins), *On the House* Hidden Epic (5 Scatter, 10 Freispiele)
- **Kauf** BonusHunt, Deal the Wheels, High-Roller FeatureSpins (mit Power-Arrow-Symbolen)
- **Max Win** 10.000× · **RTP** 96,23 % (94,35 / 92,19 / 86,20) · **Volatilität** hoch 5/5,
  Trefferquote 25 % · **Einsatz** 0,10–100
- **Demo** gameid **2234** `[BELEGT]` bigwinboard — Sekundärquelle nennt 2026-03-17 `[UNSICHER]`
- **Hinweis** feste Preisstufen statt Multiplikatoren. Der Titel läuft auch als Sweepstake-Version
  in den US-Märkten.

## 20. Epic Bullets & Bounty — 2026-04-01
- **Raster** 5×5 · **Auszahlung** 19 feste Gewinnlinien
- **Mechanik** VS- und Bounty-VS-Symbole starten DuelReels: zwei Figuren duellieren um einen
  Multiplikator, der über die ganze Walze gilt. Mehrere DuelReels addieren sich.
- **Bonusrunden** 3 Stufen über 3/4/5 Scatter — *True Grit* Freispiele mit progressivem
  Bounty-Multiplikator, ein Four-Shot-Feature mit externer Fortschrittsleiste, sowie ein
  Hidden Epic Bonus, der beide Multiplikatorsysteme zugleich fährt
- **Kauf** bis 1.000× für den Epic Bonus
- **Max Win** 20.000× · **RTP** 96,24 % (94,28 / 92,25) · **Volatilität** hoch 5/5
- **Demo** gameid **2185** `[BELEGT]` bigwinboard

## 21. Le Bunny — 2026-03-26
- **Raster** 6×5 · **Auszahlung** Cluster Pays (ab 5 verbundenen Symbolen)
- **Mechanik** Golden Squares decken Münzen, Klee, Körbe und Jackpot-Eier auf.
- **Bonusrunden** 3 — *Spell of Luck* (10 Freispiele, klebende Golden Squares),
  *Swiping the Streets* (10 Freispiele, permanente Golden Squares), *Rainbow Riches* Hidden
  Epic (10 Freispiele, Rainbow je Spin garantiert)
- **Kauf** BonusHunt, RainbowCatching, beide Bonusrunden
- **Jackpots** Mini, Major, Mega, Max Win
- **Max Win** 20.000× · **RTP** 96,14 % (94,18 / 92,25 / 88,25) · **Volatilität** mittel 3/5
- **Demo** gameid **2195** `[BELEGT]` bigwinboard
- **Hinweis** identische RTP-Stufen wie Le Santa (96,14 / 94,18 / 92,25 / 88,25). Dieselbe
  Mathematik, zweimal ausgespielt.

## 22. Dusk Princess — 2026-03-17
- **Raster** 6×5 · **Auszahlung** Cluster Pays (ab 5 verbundenen Symbolen)
- **Mechanik** Blessing Bar füllt sich mit Gewinnen und schüttet Multiplikator-Wilds aus
  (Start: 3 Wilds mit ×2, skalierend).
- **Bonusrunden** 3 — *Dusk Court* (3 Scatter, 10 Freispiele), *Lunar Court* (4 Scatter,
  10 Freispiele ab 4 Wilds mit ×5), *Night Court* Hidden Epic (5 Scatter, Blessing Bar dauerhaft
  voll, ab 6 Wilds mit ×10)
- **Kauf** BonusHunt (3×), Blessed FeatureSpins (50×), Dusk Court (65×), Lunar Court (250×)
- **Max Win** 10.000× · **RTP** 96,21 % (94,42 / 92,30 / 86,10) · **Volatilität** mittel 3/5,
  Trefferquote **40,4 %** — höchster Wert im Katalog · **Einsatz** 0,10–100
- **Demo** gameid **2190** `[BELEGT]` bigwinboard

## 23. Eternal Duel — 2026-03-12
- **Raster** 5×5 · **Auszahlung** 19 Gewinnlinien
- **Mechanik** DuelReels: VS-Symbole expandieren zu Wild-Walzen mit Multiplikatoren ×2–×100.
  FS-DuelReels lassen Scatter gegeneinander antreten, die Freispielwerte addieren sich.
- **Bonusrunden** 3 — *Hades Havoc* (ab 6 Freispiele, progressive Walzenmultiplikatoren ×2–×50,
  Deckel ×999), *Zeus Fury* (ab 8 Freispiele, Wilds übernehmen den Walzenmultiplikator),
  *Eternal Destruction* (ab 10 Freispiele, je ein Wild, Relikt oder Zyklop und ein DuelReel
  garantiert)
- **Kauf** BonusHunt (3×), Godly (50×), Deadly (1.000×), Hades Havoc (80×), Zeus Fury (300×)
- **Max Win** 15.000× · **RTP** **96,42 %** — höchster Wert im Katalog (94,24 / 92,39 / 86,31)
- **Volatilität** hoch 4/5, Trefferquote 30,6 % · **Einsatz** 0,10–50
- **Demo** gameid **2148** `[BELEGT]` bigwinboard
- **Hinweis** einziger Titel mit variabler Freispielzahl nach unten offen („mindestens 6").

## 24. Dark Spiral — 2026-03-05
- **Raster** 6×4 · **Auszahlung** Ways, 4.096 im Basisspiel, bis 331.776 durch Expansion
- **Mechanik** Summoning-Symbole (1×2 bis 1×4) decken Stapel gleicher Symbole oder Wilds auf,
  bleiben während Kaskaden aktiv und decken weiter auf, solange gewonnen wird.
- **Bonusrunden** 3 — *Shattered* (3 Scatter, 10 Freispiele), *Twisted* (4 Scatter,
  10 Freispiele, Summoning-Symbole kleben über alle Spins), *Tortured* Hidden Epic (5 Scatter,
  10 Freispiele, 2 Summoning-Symbole im ersten Spin)
- **Kauf** BonusHunt (3×), FeatureSpins Summon (100×), Shattered (100×), Twisted (200×)
- **Max Win** 10.000× · **RTP** 96,22 % (94,22 / 92,32 / 86,24) · **Volatilität** hoch 4/5
- **Einsatz** 0,10–100
- **Demo** gameid **2143** `[BELEGT]` bigwinboard
- **Hinweis** einziger Ways-Titel mit expandierendem Raster im Katalogzeitraum außer
  Toshi Ways Club.

## 25. Hot Ross — 2026-02-26
- **Raster** 5×5 · **Auszahlung** 19 Gewinnlinien
- **Mechanik** Ro$$- und Hot-Ro$$-Symbole expandieren nach unten bis zum Feldrand;
  Multiplikatoren ×2–×200 greifen, wenn dabei Standard-Wilds überdeckt werden, und addieren sich.
- **Bonusrunden** 3 — *Cat Calls* (3 Scatter, 10 Freispiele), *Nine Lives* (4 Scatter,
  10 Freispiele, aktivierte Walzen garantieren ein Ro$$-Symbol je Spin), *Bigg Boss Ross*
  (5 Scatter, 10 Freispiele, mindestens zwei Hot Ro$$ und ein Wild je Spin)
- **Kauf** BonusHunt (3×), Feisty (60×), Epic Drop (1.000×), Bonusrunden zu 100× / 200× / 1.000×
- **Max Win** 15.000× · **RTP** 96,32 % (94,23 / 92,23 / 86,16) · **Volatilität** hoch 5/5
- **Demo** gameid **2062** `[BELEGT]` bigwinboard
- **Hinweis** Ro$$ ist dieselbe Katzenfigur wie in RIP City (2023) und Rad Maxx (2025). Hacksaw
  führt wiederkehrende Maskottchen über Jahre und Genres hinweg — neben Smokey der zweite Fall.

## 26. Superstar Sevens — 2026-02-19
- **Raster** 6 Walzen · **Auszahlung** Cluster Pays
- **Mechanik** Gewinnsymbole verschwinden und füllen einen Cascade Counter, der die
  Endauszahlung multipliziert; Blitzsymbole lösen zusätzliche Kaskaden aus.
- **Bonusrunden** 3 — *Reel Charge* (3 Scatter, 10 Freispiele), *Lucky Strike* (4 Scatter,
  10 Freispiele), *Juicy Joltz* Hidden Epic (5 Scatter, 10 Freispiele)
- **Kauf** BonusHunt, Juiced!, Reel Charge, Lucky Strike
- **Max Win** 10.000× · **RTP** 96,37 % (94,27 / 92,38 / 86,21) · **Volatilität** mittel 3/5
- **Demo** gameid **2138** `[BELEGT]` bigwinboard
- **Thema** Retro-Arcade mit klassischen Früchten
- **Hinweis** der Multiplikator sitzt nicht auf Symbolen, sondern zählt Kaskaden. Das ist die
  sparsamste Multiplikatorumsetzung im Katalog — kein einziges Zusatz-Asset nötig.

## 27. Zeus Ze Zecond — 2026-02-12
- **Raster** 6×5 · **Auszahlung** 19 Gewinnlinien
- **Mechanik** Wonder-Symbole decken hohe Symbole, Wilds oder ganze Wonder-Walzen auf; Münz- und
  Diamantwerte werden mit Klee ×2–×20 multipliziert und in Pots of Olympus gesammelt.
- **Bonusrunden** 3 — *Gates of Hades* (3 Scatter, 8 Freispiele, klebende Wonder-Symbole),
  *Godly Ascension* (4 Scatter, 8 Freispiele, Wonder-Meter füllt sich mit 25 Symbolen und löst
  Belohnungsspins aus), *Zeus Unleashed* Hidden Epic (5 Scatter, 8 Freispiele, Walzen 2–5 von
  Beginn an voll, Münzen mindestens 5×)
- **Kauf** BonusHunt (3×), Divine (50×), Gates of Hades (80×), Godly Ascension (300×)
- **Max Win** 20.000× · **RTP** 96,26 % (94,18 / 92,37 / 86,27) · **Volatilität** mittel 3/5
- **Demo** gameid **2077** `[BELEGT]` bigwinboard
- **Hinweis** RTP-Stufen und Bonusstruktur sind zu Le Zeus (09/2025) praktisch identisch —
  Zeus Ze Zecond ist die Nicht-Smokey-Fassung desselben Spiels.

## 28. Le Fisherman — 2026-02-05
- **Raster** 6×5 · **Auszahlung** Cluster Pays (ab 5 verbundenen Symbolen)
- **Mechanik** Golden Squares: Gewinnpositionen werden golden markiert, Rainbow-Symbole
  aktivieren sie und decken Münzen, Klee und Eimer auf. Dazu Super Cascades.
- **Bonusrunden** 3 — *On Thin Ice* (3 Scatter, 10 Freispiele, Big-Catch-Leiste wandelt
  Rainbow-Symbole je Sammelstufe um), *Slippery When Wet* (4 Scatter, 10 Freispiele, Golden
  Squares bleiben die ganze Runde), *Smokey Under Water* Hidden Epic (5 Scatter, 10 Freispiele,
  Start auf Leistenstufe 4)
- **Kauf** BonusHunt (3×), Rainbow Trout (50×), Rainbow Epic Drop (500×), On Thin Ice (60×),
  Slippery When Wet (250×)
- **Max Win** 15.000× · **RTP** 96,33 % (94,33 / 92,34 / 86,25) · **Volatilität** **niedrig 2/5**
- **Einsatz** 0,10–50
- **Demo** gameid **2057** `[BELEGT]` bigwinboard
- **Hinweis** niedrigste Volatilität im ganzen Katalog. Die „Le"-Reihe ist Hacksaws
  Zugangsprodukt, nicht das Hochrisikosegment.

## 29. Pray for Six — 2026-01-29
- **Raster** 6×5 · **Auszahlung** Scatter Pays (ab 8 gleichen Symbolen irgendwo)
- **Mechanik** Total Win Bar sammelt alle Gewinne eines Spins ein; „6"-Symbole aktivieren
  Wailing Wheels mit Sofortpreisen und Multiplikatoren.
- **Bonusrunden** 3 — *Unholy Offspring* (3 Scatter, 10 Freispiele), *Cradle of Chaos*
  (4 Scatter, 10 Freispiele, progressive Total Win Bar), *Playtime in Purgatory* Hidden Epic
  (5 Scatter, 10 Freispiele, mindestens eine „6" je Spin)
- **Kauf** BonusHunt (3×), 666 FeatureSpins (50×)
- **Max Win** 20.000× · **RTP** 96,35 % (94,29 / 92,27 / 86,21) · **Volatilität** hoch 4/5
- **Demo** gameid **2115** `[BELEGT]` bigwinboard
- **Thema** Zeichentrick der 1940er, Höllenstoff — dieselbe Medien-Idee wie Wanted Dead or a
  Wild, nur ein anderes Jahrzehnt
- **Widerspruch** eine Sekundärquelle nennt 666× Max Win. Das ist mit 20.000× unvereinbar und
  vermutlich der Name eines Kaufmenüpunkts `[UNSICHER]`
- **Einziger Scatter-Pays-Titel** im Katalogzeitraum.

## 30. Deal With Death — 2026-01-22
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Poker Mode: landet ein Joker, werden alle Auszahlsymbole zu Spielkarten und nach
  einer Poker-Tabelle bewertet (zwei Paare bis Royal Flush). Vier Joker-Varianten — normal,
  Hand-Multiplikator ×2–×10 je Reihe, globaler Multiplikator ×2–×10, Triple Trouble (mischt neu
  und gibt drei beste Hände).
- **Bonusrunden** 3 — *Deal With It* (3 Scatter, 10 Freispiele), *Dealbreaker* (4 Scatter,
  10 Freispiele, jede Pokerhand erhöht die Auszahlung um ihren Grundbetrag), *Fool's Gold*
  Hidden Epic (5 Scatter, 10 Freispiele, Joker je Spin garantiert)
- **Kauf** BonusHunt (3×), Flippin' (60×), Deal With It (100×), Dealbreaker (200×)
- **Max Win** 20.000× · **RTP** 96,25 % (94,30 / 92,25 / 86,22) · **Volatilität** hoch 4/5
- **Demo** gameid **2000** `[BELEGT]` bigwinboard
- **Für uns** der einzige Titel, der die Auszahlungslogik selbst austauscht statt sie zu
  modifizieren. Aus Slot wird für die Dauer des Modus Poker. Mechanisch der ungewöhnlichste
  Eintrag im Katalog.

## 31. Circle of Life — 2026-01-15
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Tree of Life expandiert als Wild-Multiplikator; mehrere gleichzeitig aktive Bäume
  kombinieren ihre Werte. Circle of Life ist ein Multiplikator-Drehteller, Spreading-FS-Symbole
  verbreiten Scatter über das Feld.
- **Bonusrunden** 3 — *Origin*, *Eternal*, *Rebirth* Hidden Epic
- **Kauf** BonusHunt, Life or Death, Origin, Eternal
- **Max Win** 15.000× · **RTP** 96,33 % (94,19 / 92,33 / 86,17) · **Volatilität** hoch 5/5,
  Trefferquote 23,53 % · **Einsatz** 0,10–50
- **Demo** gameid **2019** `[BELEGT]` bigwinboard

## 32. Toshi Ways Club — 2025-12-22
- **Raster** 6 Walzen, einzeln expandierend bis 10 Zeilen · **Auszahlung** „Hackways", bis
  1.000.000 Ways
- **Mechanik** Flash Frames markieren Gewinnpositionen; Symbole darin decken neue Symbole auf
  und verketten Gewinne, bis nichts Neues mehr entsteht. Swap-Symbole ersetzen alle markierten
  Positionen durch ein einziges Auszahlsymbol.
- **Bonusrunden** 3 — *Retro Reboot* (3 Scatter, 10 Freispiele, mehr Swap-Symbole),
  *Sucker Punch* (4 Scatter, 10 Freispiele, Slicing-Swap-Symbole verkleinern Flash Frames),
  *Tokyo Data Drift* (5 Scatter, 10 Freispiele, ein Swap oder Slicing Swap je Spin garantiert)
- **Kauf** BonusHunt (3×), Toshi FeatureSpins (100×), Retro Reboot (100×), Sucker Punch (200×)
- **Max Win** 10.000× · **RTP** 96,09 % — niedrigster Wert im Katalog (94,37 / 92,46 / 86,15)
- **Volatilität** hoch 4/5 · **Einsatz** 0,10–100
- **Demo** gameid **1971** `[BELEGT]` bigwinboard
- **Hinweis** Nachfolger von Toshi Video Club. Cyberpunk-Tokio, Neon.

## 33. Donny and Danny — 2025-12-18
- **Raster** 5×5 · **Auszahlung** 19 Gewinnlinien
- **Mechanik** LootLines: Gewinnlinien mit 3+ Donny-Symbolen lösen auf jedem Donny einen
  zufälligen Barwert von 1× bis 12.500× aus. Danny-Symbole expandieren nach oben und decken
  Multiplikatoren ×2–×10 auf.
- **Bonusrunden** 3 — *Rollin' in Dough* (3 Scatter, 10 Freispiele), *Make it Reign* (4 Scatter,
  10 Freispiele, Booster entfernen die niedrigsten Werte vom Cash Board), *Cash Kings Forever*
  (5 Scatter, 10 Freispiele, volles Donny-Feld im letzten Spin garantiert)
- **Kauf** BonusHunt (3×), Dollars to Donuts (50×), Rollin' in Dough (80×), Make it Reign (250×)
- **Max Win** 12.500× · **RTP** 96,29 % (94,35 / 92,26 / 86,27) · **Volatilität** mittel 3/5
- **Einsatz** 0,10–75
- **Demo** gameid **2004** `[BELEGT]` bigwinboard

## 34. Jaws of Justice — 2025-12-11
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Laser-Hai-Symbole landen ausschließlich in der untersten Reihe und schießen in
  drei Richtungen; getroffene Symbole werden zu Wilds mit Multiplikatoren bis ×200. Force Fields
  am Feldrand lenken die Strahlen zurück und erhöhen die Werte.
- **Bonusrunden** 3 — *Killer Cosmos* (3 Scatter, 10 Freispiele), *Chompocalypse* (4 Scatter,
  10 Freispiele, jeder Hai schießt in zwei Richtungen), *Nuclear Nebula* Hidden Epic (5 Scatter,
  10 Freispiele, mindestens ein Hai je Spin)
- **Kauf** BonusHunt (3×), Lazzzer (100×), Killer Cosmos (100×), Chompocalypse (250×)
- **Max Win** 10.000× · **RTP** 96,20 % (94,27 / 92,32 / 86,36) · **Volatilität** hoch 4/5
- **Demo** gameid **1946** `[BELEGT]` bigwinboard
- **Für uns** die geometrisch interessanteste Mechanik: Strahlrichtung plus Reflektor am Rand.
  Der Modifikator wirkt räumlich, nicht auf Symbolebene.

## 35. Army of Ares — 2025-12-04
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Wrath Reels: Symbole expandieren, decken Multiplikatoren ×2–×300 auf und setzen
  Wilds an zufällige Positionen. Mehrere Wrath Reels kombinieren ihre Multiplikatoren.
- **Bonusrunden** 3 — *Fear and Flame* (3 Scatter, 10 Freispiele, Wild-Multiplikatoren ×2–×100),
  *Wrath and Ruin* (4 Scatter, Lebensystem, Walzenmultiplikatoren steigen über Disc-Symbole
  ×1–×100, Battle-Horse-Symbole lösen am Rundenende aus), *Ares Ascends* Hidden Epic (5 Scatter,
  volles Disc-Feld und ein Battle Horse zum Start)
- **Kauf** BonusHunt (3×), Carnage (60×), Fear and Flame (100×), Wrath and Ruin (200×)
- **Max Win** 15.000× · **RTP** 96,26 % (94,34 / 92,28 / 86,22) · **Volatilität** hoch 4/5
- **Einsatz** 0,10–50
- **Demo** gameid **1977** `[BELEGT]` bigwinboard

## 36. Le Santa — 2025-11-27
- **Raster** 6×5 · **Auszahlung** Cluster Pays
- **Mechanik** Golden Squares decken Münzen, Klee, Schatztöpfe und Jackpot-Marker auf; grüner
  und goldener Klee multiplizieren bis ×20.
- **Bonusrunden** 3 — *Santa Spins*, *Jackpot of Gold*, Hidden Epic Bonus (genaue Spinzahlen in
  der Quelle nicht genannt) `[UNSICHER]`
- **Max Win** 20.000× · **RTP** 96,14 % (94,18 / 92,25 / 88,25) · **Volatilität** mittel 3/5
- **Demo** gameid **1965** `[BELEGT]` bigwinboard
- **Hinweis** laut bigwinboard ein Weihnachts-Reskin von *Le King*: Vegas-Neon wird zu
  Schneegassen, Smokey trägt Weihnachtsmannkostüm. Identische RTP-Stufen wie Le Bunny.
  **Das ist das reinste Beispiel für das Modell, das der Kunde braucht** — dieselbe Mathematik,
  dieselbe Mechanik, ein neues Asset-Set, ein Saisonanlass.

## 37. Spear of Athena — 2025-11-20
- **Raster** 6×5 · **Auszahlung** 19 Gewinnlinien
- **Mechanik** Goddess Respins und Fortune Reveals — Reveal-Mechanik wie bei den Zeus-Titeln.
- **Bonusrunden** 3 — *Omen of War* (10 Freispiele), *Siege of Troy* (12 Freispiele),
  *Athena Ascends* Hidden Epic (12 Freispiele)
- **Kauf** BonusHunt FeatureSpins, Fortune FeatureSpins, beide Bonusrunden
- **Max Win** 15.000× · **RTP** 96,20 % (94,34 / 92,30 / 86,44) · **Volatilität** mittel 3/5
- **Demo** gameid **1938** `[BELEGT]` bigwinboard

## 38. Steamrunners — 2025-11-13
- **Raster** 5×4 · **Auszahlung** 14 Gewinnlinien
- **Mechanik** Gaskanister als Wildquelle: grüne breiten sich waagerecht und senkrecht aus und
  verwandeln niedrige Symbole in Wilds, lila verwandeln alle niedrigen Symbole auf dem Feld.
  Multiplikatoren ×2–×200, additiv.
- **Bonusrunden** 3 — *Sky City* (3 Scatter, 8 Freispiele, klebende Wild-Multiplikatoren
  verdoppeln sich bis ×5.000), *Gaslight District* (4 Scatter, 10 Freispiele, mindestens ein
  Wild bleibt), *Court of High Steam* Hidden Epic (5 Scatter, 10 Freispiele, ein Kanister je Spin)
- **Kauf** BonusHunt (3×), SmokeShow (50×), Sky City (80×), Gaslight District (200×)
- **Max Win** 10.000× · **RTP** 96,32 % (94,30 / 92,24 / 86,26) · **Volatilität** mittel 3/5,
  Trefferquote 20,7 % · **Einsatz** 0,10–100
- **Demo** gameid **1871** `[BELEGT]` bigwinboard
- **Thema** Steampunk. Der ×5.000-Deckel innerhalb einer Runde ist einer der höchsten im Katalog.

## 39. Le Cowboy — 2025-11-06
- **Raster** 6×5 · **Auszahlung** Cluster Pays
- **Mechanik** Revolver Reveals: Gewinncluster mit einem Wild werden zu einer Revolvertrommel
  mit 2–6 Schuss, die zufällig feuern und Multiplikatoren und Sammelsymbole aufdecken.
- **Bonusrunden** 3 — *High Noon Saloon* (3 Scatter, 10 Freispiele mit Gamble-Option auf
  Barpreis oder Bonus-Upgrade), *Trail of Trickery* (4 Scatter, 10 Freispiele, Bullet Collector
  baut sich auf), *Pistols at Dawn* Hidden Epic (5 Scatter, Bullet Collector löst jeden Spin aus)
- **Kauf** BonusHunt (3×), Wild West (75×), High Noon Saloon (65×), Trail of Trickery (250×)
- **Max Win** **25.000×** · **RTP** 96,28 % (94,31 / 92,30 / 86,33) · **Volatilität** mittel 3/5,
  Trefferquote 38,7 %
- **Demo** gameid **1924** `[BELEGT]` bigwinboard
- **Hinweis** die stärkste Kombination im Katalog: 25.000× Max Win bei mittlerer Volatilität und
  38,7 % Trefferquote. Der einzige „Le"-Titel mit einer eigenen Mechanik statt Golden Squares.

## 40. Sun Princess — 2025-10-23
- **Raster** 7×7 · **Auszahlung** Cluster Pays (ab 5 verbundenen Symbolen)
- **Mechanik** Sun Ray Frames breiten sich in geraden Linien aus; treffen sie Wilds, wachsen
  deren Multiplikatoren um ×2. Treffen sie gleiche Symbole, entstehen Kettenreaktionen.
- **Bonusrunden** 3 — *Solaris Grove* (3 Scatter, 10 Freispiele), *Sunfire Palace* (4 Scatter,
  10 Freispiele, Wilds werden klebrig und wachsen), *Golden Eclipse* (5 Scatter, 10 Freispiele,
  ein Sun Ray Frame je Spin garantiert)
- **Kauf** BonusHunt (2×), Stellar (50×), Bonusrunden 80× bis 200×
- **Max Win** 10.000× · **RTP** 96,29 % (94,25 / 92,35 / 86,25) · **Volatilität** mittel 3/5
- **Demo** gameid **1914** `[BELEGT]` bigwinboard
- **Hinweis** einziges 7×7 im Katalogzeitraum — dasselbe Raster wie Harvest Wilds (gameid 1140),
  das in `_evidence/hacksaw-live.md` bereits live erfasst ist. BonusHunt zu 2× ist der
  günstigste Kaufpreis im ganzen Katalog.

## 41. The Count — 2025-10-16
- **Raster** 5×5 · **Auszahlung** 19 Gewinnlinien
- **Mechanik** Blutsymbole expandieren zu Bloody Wilds mit Multiplikatoren ×2–×500, die sich
  innerhalb eines Gewinns addieren. Wild-Fledermäuse tragen eigene Multiplikatoren; Epic Wild
  Bats übertragen ihren Wert auf alle anderen Wilds auf dem Feld.
- **Bonusrunden** 3 — *Bat to the Bone* (3 Scatter, 10 Freispiele), *Rest in Pieces* (4 Scatter,
  10 Freispiele, Symbolzähler ersetzt niedrige Symbole durch Wild-Fledermäuse), *Count on Blood*
  Hidden Epic (5 Scatter, 10 Freispiele, fünf Wild-Fledermäuse je Spin)
- **Kauf** BonusHunt (3×), Fangtasia (50×), Bonusrunden zu 100× und 300×
- **Max Win** 12.500× · **RTP** 96,36 % (94,28 / 92,34 / 86,19) · **Volatilität** hoch 4/5
- **Demo** gameid **1803** `[BELEGT]` bigwinboard

## 42. Bash Bros — 2025-10-09
- **Raster** 5×4 · **Auszahlung** 1.024 Ways, mit Kaskade statt Linien
- **Mechanik** Cash Stacks decken Multiplikatoren von 1× bis 10.000× auf. Zwei Figuren wirken
  darauf ein: Oskar entfernt 1–4 Symbole und lässt neue Cash Stacks fallen, Fred staucht Stapel
  zusammen und addiert Multiplikatoren.
- **Bonusrunden** 3 — *Bros Before Blows* (3 Scatter, 10 Freispiele), *Cash Me Outside*
  (4 Scatter, 10 Freispiele, jeder Cash Stack wird bearbeitet), *Reactor Riot* Hidden Epic
  (5 Scatter, je ein Bash und ein Smash pro Spin)
- **Kauf** BonusHunt (3×), Stacked (50×), Bros Before Blows (50×), Cash Me Outside (200×)
- **Max Win** 10.000× · **RTP** 96,26 % (94,25 / 92,41 / 86,13) · **Volatilität** niedrig 2/5,
  Trefferquote 36,3 % · **Einsatz** 0,10–100
- **Demo** gameid **1928** `[BELEGT]` bigwinboard
- **Hinweis** zwei benannte Figuren mit **unterschiedlichen** Wirkungen auf dasselbe Objekt —
  eine erzählerische Lösung für zwei Modifikatoren, die sonst als abstrakte Symbole erschienen.
  Für Asset-Erzeugung interessant: die Figur trägt die Mechanik.

## 43. The Wildwood Curse — 2025-10-02
- **Raster** 6×5 · **Auszahlung** 19 Gewinnlinien
- **Mechanik** Nightmare Respins: gelandete Wilds bleiben kleben und lösen Respins aus; alle
  weiteren Wilds bleiben bis zum Ende der Sequenz. Vier Wilds im 2×2-Quadrat bilden einen
  Cursed Cluster in drei Ausprägungen — *Psycho* (×2–×100), *Monster* (verteilt Multiplikatoren
  zufällig), *Twins* (×2, verdoppelt sich je Respin bis ×1.000).
- **Bonusrunden** 3 — *The Swamp* (3 Scatter, 8 Freispiele), *The Playground* (4 Scatter,
  10 Freispiele), *No Escape* Hidden Epic (5 Scatter, 10 Freispiele, ein Cursed Cluster garantiert)
- **Kauf** BonusHunt, Cursed FeatureSpins, The Swamp (80×), The Playground (300×)
- **Max Win** 10.000× · **RTP** 96,30 % (94,30 / 92,27 / 86,26) · **Volatilität** mittel 3/5
- **Demo** gameid **1891** `[BELEGT]` bigwinboard
- **Hinweis** Halloween-Titel. Der Cursed Cluster als **2×2-Formation** ist die einzige
  Mechanik im Katalog, die eine räumliche Anordnung von Wilds auswertet.

## 44. Chaos Crew 3 — 2025-09-25
- **Raster** 5×5 · **Auszahlung** 19 Gewinnlinien
- **Mechanik** Cranky Cat ist ein Wild-Multiplikator ×2–×20, der andere Cranky Cats
  multipliziert. Glitch Dogs springen über das Feld und decken Multiplikatorwerte auf; Chaos
  Upgrades legen Multiplikatoren ×1–×100 auf 3×3-Bereiche.
- **Bonusrunden** 3 — *CTRL + ALT + CHAOS* (3 Scatter), *The Korrupted K9* (4 Scatter, mit Chaos
  Upgrades), *An Epic Glitch* Hidden Epic (5 Scatter, volles Feld garantiert); dazu *Epic Drop*
  im Basisspiel, wenn CHAOS mit niedrigen Symbolen buchstabiert wird
- **Kauf** BonusHunt (5×), Byte Me Epic Drop (200×), CTRL + ALT + CHAOS (100×),
  The Korrupted K9 (200×)
- **Max Win** **30.000×** — zweithöchster Wert im Katalog · **RTP** 96,18 % (94,17 / 92,27 / 86,19)
- **Volatilität** hoch 5/5
- **Demo** gameid **1867** `[BELEGT]` bigwinboard
- **Hinweis** dritter Teil der Reihe. Cranky Cat läuft seit Chaos Crew (2020, gameid 1059)
  unverändert durch. Für die Live-Analyse der ideale Kandidat für einen Serienvergleich über
  fünf Jahre: 1059 → 1361 (Chaos Crew 2) → 1867.

## 45. Stormborn — 2025-09-18
- **Raster** 5×4 · **Auszahlung** 14 feste Gewinnlinien
- **Mechanik** Thunder Respins: ab 5 Münzsymbolen startet eine Hold-&-Win-Sequenz. Münzen zahlen
  Bronze 0,5×–4×, Silber 5×–20×, Gold 25×–500×; Collector Chests multiplizieren die Summe bis ×20.
- **Bonusrunden** **5** — *Stormbreaker* (3 Freispiele mit Thunder Respins, mindestens 2 Münzen
  und 1 Truhe), *The Wild Storm* (10 Freispiele, klebende Wilds bis ×100, vier Wilds auf einer
  Walze bilden eine klebende Wild God Reel), *Legacy of Lightning* (Thunder Respins mit
  mindestens 4 Münzen und 1 Truhe, Mjölnir multipliziert Münzen ×2–×20), *Hammer of the Heavens*
  (Wild Storm mit Mjölnir-Multiplikatoren auf Wilds), *Blessings of the Bifrost* Hidden Epic
  (5 Freispiele, mindestens 5 Münzen, 1 Truhe, 1 Mjölnir)
- **Kauf** BonusHunt (3×), Godly (50×), Heir of Thunder (100×), Mighty Mjolnir (200×)
- **Max Win** 15.000× · **RTP** 96,27 % (94,21 / 92,28 / 86,23) · **Volatilität** hoch 4/5
- **Demo** gameid **1875** `[BELEGT]` bigwinboard
- **Hinweis** fünf Bonusrunden statt drei — die höchste Zahl im Katalog. Zwei Mechanikstränge
  (Hold & Win und klebende Wilds) werden über je zwei Stufen plus einen Epic-Bonus gekreuzt.

---

# Anhang A — Titel knapp außerhalb der 45

Daten liegen vor, Erscheinungsdatum liegt vor dem 2025-09-18.

| Titel | Release | Raster | Auszahlung | Max Win | RTP | Vola | gameid |
|---|---|---|---|---|---|---|---|
| Le Zeus | 2025-09-11 | 6×5 | 19 Linien | 20.000× | 96,26 | mittel | 1830 |
| Tiger Legends | 2025-09-04 | 5×4 | 1.024 Ways | 10.000× | 96,30 | 3/5 | 1744 |
| Miami Mayhem | 2025-08-28 | 5×4 | 14 Linien | 15.000× | 96,35 | 4/5 | 1824 |
| Booze Bash | 2025-06-12 | 6 W. / 3 Sektionen | Match 2 Win | 12.500× | 96,31 | 4/5 | 1783 |
| Rad Maxx | 2025-04-30 | 5×5 | omnidirektional | 12.500× | 96,32 | 4/5 | 1732 |
| Reign of Rome | 2025-04-24 | 5×5 | 19 Linien | 15.000× | 96,27 | 4/5 | 1728 |
| Fighter Pit | 2025-04-17 | 5×4 | 14 Linien | 10.000× | 96,30 | 4/5 | 1715 |
| Life and Death | 2025-03-27 | 6×5 | 19 Linien | 15.000× | 96,36 | 4/5 | 1460 |
| Strength of Hercules | 2025-03-06 | 5×5 | 3.125 Ways | 10.000× | 96,31 | mittel/hoch | 1697 |

Drei davon sind mechanisch bemerkenswert und deshalb hier ausführlicher:

**Strength of Hercules — RotoGrid.** Ein Symbol wird zu Wild und dreht das **ganze Feld** ein-
bis dreimal im Uhrzeigersinn. Wilds auf derselben Walze verbinden sich nach der Drehung und
füllen die Zwischenpositionen. *Might of Hercules* ersetzt zufällig alle Vorkommen eines
niedrigen Symbols durch Wilds. Vier Bonusrunden: *Labors*, *Godly Labors*, *Labyrinth*,
*Godly Labyrinth*. **Die einzige Mechanik im gesamten erfassten Bestand, die das Raster selbst
bewegt statt seinen Inhalt.** Für den Kunden der interessanteste Kandidat zum Nachbauen, weil
sie mit denselben Assets auskommt wie ein normaler Slot.

**Rad Maxx — omnidirektionale Auszahlung.** Gewinne laufen links→rechts, rechts→links,
oben→unten und unten→oben. Pfeilsymbole und Wild-Plus schalten zusätzliche Richtungen frei;
in *To The Maxx* (5 Scatter, nicht kaufbar) sind alle Richtungen dauerhaft aktiv. Crazy Cat als
Wild-Multiplikator ×2–×20, der andere Crazy Cats multipliziert.

**Booze Bash — Match 2 Win.** Keine Linien, keine Ways, keine Cluster. Sechs Walzen in drei
Sektionen; passende linke und rechte Symbolhälften bilden Paare. Globale Multiplikatoren ×2–×20.
Trefferquote 28 %. Zeigt, dass Hacksaw die Auszahlungslogik selbst als Variable behandelt.

---

# Anhang B — Referenztitel des Kunden mit gameid

Vom Kunden genannt, alle Hacksaw, alle deutlich älter als der Katalogzeitraum, für die
Live-Analyse aber als Vergleichspunkte gesetzt.

| Titel | Release | Raster | Auszahlung | Max Win | RTP | Vola | gameid |
|---|---|---|---|---|---|---|---|
| Slayers Inc | 2024-05-23 | 5×4 | 14 Linien | 15.000× | 96,28 | 5/5 | 1482 |
| Le Bandit | 2023-08-24 | 6×5 | Cluster | 10.000× | 96,34 | 3/5 | 1309 |
| Bloodthirst | 2023-02-02 | 5×4 | 10 Linien | 10.000× | 96,19 | 4/5 | 1251 |
| RIP City | 2023-01-05 | 5×5 | 19 Linien | 12.500× | 96,22 | 3/5 | 1233 |
| Wanted Dead or a Wild | 2021-09-29 | 5×5 | 15 Linien | 12.500× | 96,38 | 4/5 | 1067 |
| Chaos Crew | 2020-09-24 | 5×5 | 15 Linien | 10.000× | 96,30 | 5/5 | 1059 |
| Cash Quest | unbekannt | — | — | — | — | — | 1100 |
| Harvest Wilds | unbekannt | 7×7 | Cluster | — | — | — | 1140 |

**Slayers Inc** (1482) — Bonusnamen wörtlich identisch mit Shadows Inc (2711, 08/2026):
*Rise of the Syndicate*, *Wild Slayers*, *One Slayer to Slay Them All*, *Best of Bonus*.
Sieben Kaufstufen von 3× bis 400×. Der direkte Vorher-Nachher-Vergleich über zwei Jahre.

**Le Bandit** (1309) — Urform der „Le"-Reihe. Golden Squares, Super Cascades, drei Bonusrunden
mit 8 / 12 / 12 Freispielen. Le Hooligan (2470) und Le Bruno (2481) übernehmen die Bonusnamen
wörtlich.

**RIP City** (1233) — Wild-Katze Ro$$, die vertikal expandiert, Multiplikatoren ×2–×200.
Dieselbe Figur wie in Hot Ross (2062, 02/2026) und Rad Maxx (1732). *Maxx Bonus* für 2.000×
kaufbar — einer der höchsten Kaufpreise, die Hacksaw je angesetzt hat.

**Chaos Crew** (1059) — ältester Titel mit gameid. Freispiele ohne feste Spinzahl: Start bei 3,
Reset auf 3 bei jedem Gewinnsymbol, Ende nach drei gewinnlosen Spins. Bonuskauf für 129× — ein
einzelner, ungerader Preis, ohne die spätere Vier-Platz-Struktur. **Das Kaufmenü, wie es 2020
aussah, gegen das Kaufmenü von 2026 zu stellen, ist die aufschlussreichste Einzelmessung, die
aus diesem Katalog folgt.**

---

# Anhang C — Nicht-Hacksaw-Titel, die als Hacksaw geführt werden

Hacksaw betreibt mit **OpenRGS** eine Plattform für Partnerstudios. Deren Spiele erscheinen auf
Portalen und in Casinolobbys unter dem Hacksaw-Dach, sind aber nicht von Hacksaw gebaut. Wer den
Katalog erweitert, muss hier trennen.

- **Henry 8th: Calves of Steel** — Kitsune Studios, ca. 2026-07-21 `[UNSICHER]`. SlotCatalog
  führt den Titel unter Hacksaw. Er ist es nicht.
- **Banana Farm** — Backseat Gaming, 10/2025
- **Forbidden Fury** — NowNow Gaming, 10/2025
- **Belle The Blade Hunter** — Bullshark Games, 10/2025
- **Grinning Harvest** — Trusty Gaming, 10/2025

Bekannte OpenRGS-Partnerstudios laut hacksawgaming.com/news: Zerplaay Games (08/2026),
Aloha Gaming (05/2026), Good Times Studios (04/2026), dazu Backseat, NowNow, Bullshark, Trusty,
Kitsune. Hacksaw Ventures hat außerdem in Jinx Gaming investiert (03/2026). `[BELEGT]`

---

# GAPS

- **Acht Release-Wochen konnten keinem Titel zugeordnet werden.** Hacksaw liefert wöchentlich;
  in diesen Wochen fehlt mir der Name: 2026-01-08, 2026-04-09, 2026-04-23, 2026-05-21,
  2026-05-28, 2026-06-16, 2026-07-02, 2026-07-16. Der Katalog reicht dadurch weiter zurück als
  eine lückenlose Zählung es täte — die tatsächlichen 45 neuesten enden vermutlich erst im
  November 2025, nicht im September. Die Positionsnummern 40 bis 45 sind entsprechend unsicher.
- **Le Clubber** wird von zwei Portalen als Hacksaw-Titel mit Datum 2026-09-28 geführt
  `[UNSICHER]`. Keine bigwinboard-Seite gefunden, keine gameid.
- **Lit City** erscheint in einer SlotCatalog-Liste unter Hacksaw, ist sonst nirgends belegbar.
  Möglicherweise ein Fehleintrag oder ein OpenRGS-Titel. `[UNSICHER]`
- **Le Football Fan** ist als Ankündigung belegt (hacksawgaming.com/news, 2026-06-02), aber ohne
  eigene Review, eigene gameid oder Angabe, ob es ein eigenständiger Titel oder nur die
  Länderfassung von Le Hooligan ist.
- **Le King** wird als Vorlage von Le Santa genannt, ist selbst aber nicht erfasst — Datum,
  Werte und gameid fehlen.
- **Chaos Crew 2** ist nicht erfasst; die gameid 1361 in der Anmerkung zu Chaos Crew 3 ist
  **geraten** und muss vor Gebrauch geprüft werden. `[UNSICHER]`
- **Zeilenzahlen** fehlen bei Shadows Inc, Cash Crooks, Superstar Sevens und Toshi Ways Club,
  weil die Quelle nur die Walzenzahl nennt.
- **Le Bruno** hat nur eine RTP-Stufe in der Quelle (94,29 %). Die höchste Stufe fehlt und liegt
  nach dem Hausmuster vermutlich bei rund 96,3 %, ist aber nicht belegt.
- **Le Santa** hat keine Freispielzahlen in der Quelle.
- **Trefferquoten** liegen nur für 9 der 45 Titel vor.
- **Keine der Angaben ist am laufenden Spiel geprüft.** Alles stammt aus Reviews. Die gameids
  sind aus iframe-URLs gelesen und ebenfalls ungetestet — vor der Live-Analyse sollte
  stichprobenartig geprüft werden, ob der Launcher sie annimmt.
- Volatilitätsangaben mischen zwei Systeme: manche Quellen nennen eine Zahl von 5, manche nur
  „niedrig/mittel/hoch". Beides steht so da, wie es belegt ist.
