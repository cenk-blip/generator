# Gesamtindex der Spielanalyse

Stand **2026-08-14**. Aufgenommen sind **253 Spiele** aus **13 Studios** in **253 Einzeldossiers** unter `references/games/`.

Diese Datei ist der Einstiegspunkt. Sie enthaelt keine eigenen Belege — jede Zahl steht im
verlinkten Dossier, dort mit `[BELEGT]` und Quelle oder `[UNSICHER]`. Was hier neu ist, sind
die **Querschnitte**: Familienbildung, Bewegung ueber die Zeit, Arbeitsreihenfolge.

**Wie die Familien gebildet wurden.** Nicht nach Anbieter, sondern in zwei Ebenen.
Ebene A ist das **Auszahlungsraster** — wie ein Gewinn ueberhaupt zustande kommt. Jedes Spiel
hat genau eine Klasse. Ebene B sind **Feature-Familien** — was die Mechanik darueber hinaus
tut. Ein Spiel gehoert zu mehreren. Ebene B wurde aus den Abschnitten *Mechanik*,
*Bonusrunden* und *Paytable* aller Dossiers durch Musterabgleich gewonnen, nicht per Hand
vergeben. Das ist schnell und reproduzierbar, aber unscharf: es findet, was ein Dossier
**benennt**. Ein Spiel, dessen Dossier eine Mechanik nur umschreibt, faellt durch. Die
Mitgliederlisten sind deshalb Untergrenzen, keine vollstaendigen Listen.

**Zwei Ordnernamen pro Studio.** Parallel arbeitende Laeufe haben `hacksaw/` und
`hacksaw-gaming/` bzw. `paperclip/` und `paperclip-gaming/` angelegt. Kein Titel liegt
doppelt vor, die Trennung ist rein historisch. Zusammenfuehren waere sauber, ist aber nicht
dringend — dieser Index verlinkt beide.

---

## 1. Der Bestand in Zahlen

| Anbieter | Titel | frueheste | spaeteste | mit gameid |
|---|---:|---|---|---:|
| Hacksaw Gaming | 61 | 2020-09-24 | 2026-09-03 | 54 |
| Paperclip Gaming | 57 | 2025-05-26 | 2026-08-10 | — |
| Nolimit City | 45 | 2024-07-23 | 2026-08-18 | — |
| Relax Gaming | 22 | 2025-09-02 | 2026-08-13 | — |
| Push Gaming | 17 | 2025-11 | 2026-07-29 | — |
| ELK Studios | 11 | 2026-03-24 | 2026-08-10 | — |
| Valkyrie | 11 | 2026-04-14 | 2026-08-03 | — |
| Peter & Sons | 7 | 2026-04-16 | 2026-08-10 | — |
| Colorful Play | 6 | 2026-07-05 | 2026-08-11 | — |
| Print Studios | 6 | 2025-11-04 | 2026-06-18 | — |
| Titan Gaming | 5 | 2026-07-05 | 2026-08-07 | — |
| Massive Studios | 4 | 2026-04-30 | 2026-07-31 | — |
| Hyper Play | 1 | 2026-08-03 | 2026-08-03 | — |
| **gesamt** | **253** | | | **54** |

**Zeitliche Verteilung.** 204 der 253 Titel (81 %) sind in den letzten zwoelf Monaten erschienen — die Vorgabe *neuere Releases zuerst* ist eingehalten.

```
2020-09  #                                        1
2021-09  #                                        1
2022-01  #                                        1
2023-01  #                                        1
2023-08  #                                        1
2024-05  #                                        1
2024-07  #                                        1
2024-08  ###                                      2
2024-09  ###                                      2
2024-10  ###                                      2
2024-11  #                                        1
2024-12  ###                                      2
2025-01  ###                                      2
2025-02  ###                                      2
2025-03  #####                                    4
2025-04  #######                                  5
2025-05  ####                                     3
2025-06  #####                                    4
2025-07  #####                                    4
2025-08  ##########                               8
2025-09  ################                         12
2025-10  ##############                           11
2025-11  ######################                   17
2025-12  ################                         12
2026-01  #################                        13
2026-02  #################                        13
2026-03  ######################                   17
2026-04  ##########################               20
2026-05  #####################                    16
2026-06  #################################        25
2026-07  ######################################   29
2026-08  ########################                 18
2026-09  #                                        1
```

**Belegungsgrad der Steckbrieffelder.** Raster 251/253 · Auszahlungsmodell 250/253 · Max Win 253/253 · RTP 252/253 · Volatilitaet 246/253 · Datum 252/253.

---

## 2. Gesamttabelle — alle 253 Spiele, neueste zuerst

`Modell` ist die Kurzform aus dem Steckbrief, `Klasse` die daraus abgeleitete Ebene-A-Familie.
Wo ein Feld leer ist, steht im Dossier ausdruecklich *unbekannt* — nicht geraten.

| # | Spiel | Anbieter | Datum | Raster | Modell | Klasse | Max Win | ID | Dossier |
|---:|---|---|---|---|---|---|---|---|---|
| 1 | Le Sortudo | Hacksaw Gaming | 2026-09-03 | 3×3 | 9 Gewinnlinien, Dreiergleiche | Feste Gewinnlinien | 2.500× | 2613 | [→](hacksaw-gaming/le-sortudo.md) |
| 2 | Minted Mike | Hacksaw Gaming | 2026-08-27 | 5×4 | 26 Gewinnlinien | Feste Gewinnlinien | 5.000× | 2248 | [→](hacksaw/minted-mike.md) |
| 3 | Dead by Noon | Hacksaw Gaming | 2026-08-23 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 10.000× | 2395 | [→](hacksaw-gaming/dead-by-noon.md) |
| 4 | Outsourced 2: Balkan Engineering | Nolimit City | 2026-08-18 | 4×5 (5-5-5-5) | 625 Ways, steigt durch Splits | Ways | 11.111× | — | [→](nolimit-city/outsourced-2-balkan-engineering.md) |
| 5 | Cash Crooks | Hacksaw Gaming | 2026-08-13 | 5 Walzen, Zeilenzahl unbekannt | 14 Gewinnlinien | Feste Gewinnlinien | 10.000× | 1834 | [→](hacksaw-gaming/cash-crooks.md) |
| 6 | AgroCulture | Relax Gaming | 2026-08-13 | 6 Walzen, ungleiche Höhe | 1.024 Ways | Ways | 10.000× | — | [→](relax-gaming/agroculture.md) |
| 7 | Cake Fiesta | Colorful Play | 2026-08-11 | 6×5 | Cluster Pays mit Avalanche/Kaskaden | Cluster Pays | 50.000× | — | [→](colorful-play/cake-fiesta.md) |
| 8 | Lucky Caiman | Peter & Sons | 2026-08-10 | 3×3 | 5 feste Gewinnlinien, links nach rechts | Feste Gewinnlinien | 5.000× | — | [→](peter-and-sons/lucky-caiman.md) |
| 9 | Loan Shark | Paperclip Gaming | 2026-08-10 | 7x7 | Cluster Pays, waagerecht und senkrecht verbun… | Cluster Pays | 25.000× | — | [→](paperclip-gaming/loan-shark.md) |
| 10 | Langley Street 23 | ELK Studios | 2026-08-10 | Widerspruch: Katalog nennt 5×… | 35 Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](elk-studios/langley-street-23.md) |
| 11 | Colin Flint | Titan Gaming | 2026-08-07 | 5×5 | 15 Ways | Ways | 50.000× | — | [→](titan-gaming/colin-flint.md) |
| 12 | Max Win Machine | Hacksaw Gaming | 2026-08-06 | 3×1 (drei Walzen, eine Reihe) | 1 Gewinnlinie | Feste Gewinnlinien | 10.000× | 2356 | [→](hacksaw/max-win-machine.md) |
| 13 | Bear Patrol | Peter & Sons | 2026-08-06 | 6×4 | 4.096 Ways, links nach rechts | Ways | 5.000× | — | [→](peter-and-sons/bear-patrol.md) |
| 14 | Quackers | ELK Studios | 2026-08-04 | 6x6 im Basisspiel, 8x8 in den… | Cluster Pays, ab 5 verbundenen Symbolen (waag… | Cluster Pays | 10.000× | — | [→](elk-studios/quackers.md) |
| 15 | Snake Temple | Valkyrie | 2026-08-03 | Quellen widersprechen sich: s… | 20 Ways laut slotcatalog; die Zweitquelle nen… | Ways | 20.000× | — | [→](valkyrie/snake-temple.md) |
| 16 | Lazy Thief | Paperclip Gaming | 2026-08-03 | 6×5 | 19 feste Gewinnlinien, links nach rechts | Feste Gewinnlinien | 25.000× | — | [→](paperclip/lazy-thief.md) |
| 17 | Fruit Fall | Hyper Play | 2026-08-03 | 6×5 | Cluster Pays | Cluster Pays | 50.000× | — | [→](hyper-play/fruit-fall.md) |
| 18 | Cursed 100K | Colorful Play | 2026-08-03 | 5×4 | 24 Ways | Ways | 100.000× | — | [→](colorful-play/cursed-100k.md) |
| 19 | Shadows Inc | Hacksaw Gaming | 2026-08-02 | 5 Walzen, Zeilenzahl unbekannt | 14 Gewinnlinien | Feste Gewinnlinien | 15.000× | 2711 | [→](hacksaw-gaming/shadows-inc.md) |
| 20 | Rollin' the Bones | Massive Studios | 2026-07-31 | 6×5 | Scatter Pays / Pay Anywhere | Scatter Pays / Pay Anywhere | 20.000× | — | [→](massive-studios/rollin-the-bones.md) |
| 21 | Tiki Wiki Wild | Valkyrie | 2026-07-30 | 5×4 | 14 Betways | Ways | 2.000× | — | [→](valkyrie/tiki-wiki-wild.md) |
| 22 | Supreme Zeus | Hacksaw Gaming | 2026-07-30 | 5×4 | 1.024 Ways, ab 3 gleichen Symbolen auf benach… | Ways | 12.500× | 2458 | [→](hacksaw/supreme-zeus.md) |
| 23 | Ninja Rabbit 2 | Titan Gaming | 2026-07-30 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 50.000× | — | [→](titan-gaming/ninja-rabbit-2.md) |
| 24 | Money Plane | Relax Gaming | 2026-07-30 | keins | Crash-Game | Sonderraster | 250× | — | [→](relax-gaming/money-plane.md) |
| 25 | 3 Liberty Eagles | Push Gaming | 2026-07-29 | Widerspruch, siehe unten. big… | 4.096 Ways, im erweiterten Raster 46.656 Ways | Ways | 5.091× | — | [→](push-gaming/3-liberty-eagles.md) |
| 26 | Wild Storm 2 | Colorful Play | 2026-07-28 | 5×4 | 18 Betways | Ways | 25.000× | — | [→](colorful-play/wild-storm-2.md) |
| 27 | Minedrop 2 | Paperclip Gaming | 2026-07-28 | 5×3 Zuführung über ein Blockf… | Blockzerstörung | Sonderraster | 50.000× | — | [→](paperclip/minedrop-2.md) |
| 28 | Epic Ze Zeus | Hacksaw Gaming | 2026-07-28 | 6×5 | Cluster Pays | Cluster Pays | 50.000× | — | [→](hacksaw/epic-ze-zeus.md) |
| 29 | Pirots 5 | ELK Studios | 2026-07-23 | 6x6, erweiterbar auf 8x8 | CollectR | Sonderraster | 10.000× | — | [→](elk-studios/pirots-5.md) |
| 30 | Greedy Alice 2: Bigger Bites | Peter & Sons | 2026-07-23 | Quellen widersprechen sich: b… | Scatter Pays | Scatter Pays / Pay Anywhere | 20.000× | — | [→](peter-and-sons/greedy-alice-2-bigger-bites.md) |
| 31 | Viva Lock Vegas | Push Gaming | 2026-07-22 | 5×3 | 10 Gewinnlinien | Feste Gewinnlinien | 13.154× | — | [→](push-gaming/viva-lock-vegas.md) |
| 32 | Journeys End TitanWays | Valkyrie | 2026-07-22 | 6×6 als Grundform; je Spin we… | TitanWays | Ways | 25.000× | — | [→](valkyrie/journeys-end-titanways.md) |
| 33 | Cybersaurus | Paperclip Gaming | 2026-07-22 | 5×4 | feste Gewinnlinien | Feste Gewinnlinien | 25.000× | — | [→](paperclip-gaming/cybersaurus.md) |
| 34 | Dojo Duel 2 | Titan Gaming | 2026-07-21 | 6×4 | 16 Gewinnlinien, links nach rechts auf benach… | Feste Gewinnlinien | 100.000× | — | [→](titan-gaming/dojo-duel-2.md) |
| 35 | Le Bruno | Hacksaw Gaming | 2026-07-20 | 6×5 | Cluster Pays | Cluster Pays | 2.500× | 2481 | [→](hacksaw-gaming/le-bruno.md) |
| 36 | Coins of Anubis | Colorful Play | 2026-07-18 | 6×5 | Cluster Pays mit Avalanche | Cluster Pays | 30.000× | — | [→](colorful-play/coins-of-anubis.md) |
| 37 | Knight Watch | Paperclip Gaming | 2026-07-14 | 7×7 | Cluster Pays ab 5 verbundenen Symbolen, mit K… | Cluster Pays | 25.000× | — | [→](paperclip/knight-watch.md) |
| 38 | Tipsy Tiger | Colorful Play | 2026-07-10 | 5×4 | 12 Betways | Ways | 25.000× | — | [→](colorful-play/tipsy-tiger.md) |
| 39 | Captain Death | Valkyrie | 2026-07-10 | 5×4 laut slotcatalog; bonusti… | Cluster laut slotcatalog; bonustiime nennt „w… | Cluster Pays | 100.000× | — | [→](valkyrie/captain-death.md) |
| 40 | Grug Make Fire | Hacksaw Gaming | 2026-07-09 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 10.000× | 2166 | [→](hacksaw/grug-make-fire.md) |
| 41 | Jiggy's Pot O'Gold | Push Gaming | 2026-07-08 | 3×3 | 5 Gewinnlinien | Feste Gewinnlinien | 13.380× | — | [→](push-gaming/jiggys-pot-o-gold.md) |
| 42 | Heist Guys 2 | ELK Studios | 2026-07-07 | 5x4 | 1.024 Ways | Ways | 10.000× | — | [→](elk-studios/heist-guys-2.md) |
| 43 | Airstrike 3 | Titan Gaming | 2026-07-07 | 6×5 | Cluster Pays | Cluster Pays | 100.000× | — | [→](titan-gaming/airstrike-3.md) |
| 44 | King of Gods | Paperclip Gaming | 2026-07-06 | 6×4 | 14 feste Gewinnlinien | Feste Gewinnlinien | 25.000× | — | [→](paperclip-gaming/king-of-gods.md) |
| 45 | Monkey Bay | Titan Gaming | 2026-07-05 | 6×5 | Cluster ab 8 verbundenen Symbolen, waagerecht… | Cluster Pays | 50.000× | — | [→](titan-gaming/monkey-bay.md) |
| 46 | Midas Multiplier | Valkyrie | 2026-07-05 | 6×5 | „pay anywhere" | Scatter Pays / Pay Anywhere | 25.000× | — | [→](valkyrie/midas-multiplier.md) |
| 47 | Guitar Slash | Colorful Play | 2026-07-05 | 5×4 | 12 Betways | Ways | 25.000× | — | [→](colorful-play/guitar-slash.md) |
| 48 | Big Bounty Bandits: 3 Pots | Peter & Sons | 2026-07-02 | 5×4 | 20 Gewinnlinien, links nach rechts | Feste Gewinnlinien | 10.000× | — | [→](peter-and-sons/big-bounty-bandits-3-pots.md) |
| 49 | Hex Bloom | Paperclip Gaming | 2026-06-30 | 5×5 | Cluster Pays ab 4 waagerecht/senkrecht verbun… | Cluster Pays | 20.000× | — | [→](paperclip-gaming/hex-bloom.md) |
| 50 | Toon Biker | Paperclip Gaming | 2026-06-25 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 20.000× | — | [→](paperclip/toon-biker.md) |
| 51 | Midnight Marauder | Relax Gaming | 2026-06-25 | 4×4 | Cluster Pays ab 5 zusammenhaengenden Symbolen… | Cluster Pays | 10.000× | — | [→](relax-gaming/midnight-marauder-clusterbreaker.md) |
| 52 | Ginger Wins: Wild Jungle | Peter & Sons | 2026-06-25 | 5×4, erweiterbar auf 6×4 laut… | 1.024 Ways, erweiterbar auf 4.096 laut slotca… | Ways | 5.000× | — | [→](peter-and-sons/ginger-wins-wild-jungle.md) |
| 53 | Death Becomes You | Hacksaw Gaming | 2026-06-25 | 5×4 | 14 Gewinnlinien, links nach rechts | Feste Gewinnlinien | 15.000× | 2319 | [→](hacksaw-gaming/death-becomes-you.md) |
| 54 | Boomberries | ELK Studios | 2026-06-24 | 6 Spalten × 7 Reihen | Cluster, ab 5 angrenzenden Symbolen; Drops (K… | Cluster Pays | 25.000× | — | [→](elk-studios/boomberries.md) |
| 55 | Soaked By Seamen | Nolimit City | 2026-06-23 | 4 Walzen, 3-5-5-3 | ways, 225 (3×5×5×3) | Ways | 30.000× | — | [→](nolimit-city/soaked-by-seamen.md) |
| 56 | Nitro Nights | Hacksaw Gaming | 2026-06-23 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 15.000× | 2328 | [→](hacksaw-gaming/nitro-nights.md) |
| 57 | Soul Rush | Paperclip Gaming | 2026-06-22 | 7x7 | Cluster Pays mit Tumble | Cluster Pays | 20.000× | — | [→](paperclip-gaming/soul-rush.md) |
| 58 | Waylanders Cup | Valkyrie | 2026-06-19 | unbekannt | unbekannt | unbekannt | 100.000× | — | [→](valkyrie/waylanders-cup.md) |
| 59 | Punk Penguin | Print Studios | 2026-06-18 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 20.000× | — | [→](print-studios/punk-penguin.md) |
| 60 | Red Strike | Valkyrie | 2026-06-15 | 5x4 | 1.024 Ways von links, mit Kaskaden (Tumble) | Ways | 50.000× | — | [→](valkyrie/red-strike.md) |
| 61 | Eggs Marks the Spot | Paperclip Gaming | 2026-06-11 | Quellen widersprechen sich: s… | 15 feste Gewinnlinien, links nach rechts | Feste Gewinnlinien | 10.000× | — | [→](paperclip/eggs-marks-the-spot.md) |
| 62 | Tanked 3: First Blood 2 | Nolimit City | 2026-06-09 | Start 4-5-6-5-6-5-4, in 3 Stu… | collect / eater (xLoot™) | Sonderraster | 25.584× | — | [→](nolimit-city/tanked-3-first-blood-2.md) |
| 63 | Magic Stacks | Massive Studios | 2026-06-08 | 5×6 | 50 feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](massive-studios/magic-stacks.md) |
| 64 | Le Hooligan | Hacksaw Gaming | 2026-06-08 | 6×5 | Cluster Pays, ab 5 verbundenen Symbolen | Cluster Pays | 10.000× | 2470 | [→](hacksaw/le-hooligan.md) |
| 65 | Four Leaf Fortune | Valkyrie | 2026-06-08 | 5×4 | 20 Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](valkyrie/four-leaf-fortune.md) |
| 66 | Marlin Masters OG | Hacksaw Gaming | 2026-06-05 | 5x3 | 9 Gewinnlinien | Feste Gewinnlinien | 7.500× | 2378 | [→](hacksaw-gaming/marlin-masters-og.md) |
| 67 | World Class Kick Off Dream Drop | Relax Gaming | 2026-06-04 | 6 Walzen, 4 bis 7 Reihen | Ways | Ways | 10.000× | — | [→](relax-gaming/world-class-kick-off-dream-drop.md) |
| 68 | Rise of Fortuna | Hacksaw Gaming | 2026-06-04 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 10.000× | 2213 | [→](hacksaw/rise-of-fortuna.md) |
| 69 | Razor Shark Jackpots | Push Gaming | 2026-06-03 | 5×4 | 20 Gewinnlinien | Feste Gewinnlinien | 11.007,7× | — | [→](push-gaming/razor-shark-jackpots.md) |
| 70 | Spark of Creation | ELK Studios | 2026-06-02 | 6×7 (6 Spalten, 7 Reihen) | Cluster mit CollectR | Cluster Pays | 10.000× | — | [→](elk-studios/spark-of-creation.md) |
| 71 | Hel's Domain | Valkyrie | 2026-06-01 | Widerspruch: slotcatalog nenn… | Ways / Way-to-Win | Ways | 20.000× | — | [→](valkyrie/hels-domain.md) |
| 72 | Dragonspire Frostfall | Paperclip Gaming | 2026-06-01 | 5×5 | Cluster Pays mit Tumble | Cluster Pays | 20.000× | — | [→](paperclip/dragonspire-frostfall.md) |
| 73 | AFK Airport Security | Nolimit City | 2026-06 | 5×3 (3-3-3-3-3) plus Feature-… | 243 Ways, meist links nach rechts, gelegentli… | Ways | 19.693× | — | [→](nolimit-city/afk-airport-security.md) |
| 74 | The Soapranos | Peter & Sons | 2026-05-28 | 5×3 | 243 Ways, mit Kaskaden | Ways | 30.000× | — | [→](peter-and-sons/the-soapranos.md) |
| 75 | Guitar Quest | Relax Gaming | 2026-05-28 | 5×4 | bis zu 1.024 Ways | Ways | 10.000× | — | [→](relax-gaming/guitar-quest.md) |
| 76 | True Grit Redemption 2 | Nolimit City | 2026-05-26 | 6×4 mit 6 gesperrten Boxen, S… | 576 Ways zum Start, wächst beim Öffnen der Bo… | Ways | 34.000× | — | [→](nolimit-city/true-grit-redemption-2.md) |
| 77 | Wild Toro 3 | ELK Studios | 2026-05-25 | 5×4, erweiterbar bis 5×7 (im… | 178 Gewinnlinien im Standard, bis 421 durch F… | Feste Gewinnlinien | 25.000× | — | [→](elk-studios/wild-toro-3.md) |
| 78 | Puppetmaster | Paperclip Gaming | 2026-05-25 | 6×5 | Cluster Pays ab 8 verbundenen Symbolen, mit T… | Cluster Pays | 20.000× | — | [→](paperclip-gaming/puppetmaster.md) |
| 79 | Purrrminator Dream Drop | Relax Gaming | 2026-05-21 | 6x4, erweitert sich in den Fr… | Connected Ways | Ways | 5.000× | — | [→](relax-gaming/purrrminator-dream-drop.md) |
| 80 | Vegas Vault | Push Gaming | 2026-05-20 | 3 Walzen × 5 Zeilen | eine einzige aktive Gewinnlinie | Feste Gewinnlinien | 8.976× | — | [→](push-gaming/vegas-vault.md) |
| 81 | MIKO | Paperclip Gaming | 2026-05-18 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](paperclip/miko.md) |
| 82 | Sand and Ashes | Hacksaw Gaming | 2026-05-14 | 5×5 | 19 Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](hacksaw/sand-and-ashes.md) |
| 83 | Ham Busters | Massive Studios | 2026-05-14 | 7×8 | Cluster Pays | Cluster Pays | 30.000× | — | [→](massive-studios/ham-busters.md) |
| 84 | Tombstone Begins | Nolimit City | 2026-05-12 | 4-5-5-5-4 (asymmetrisch, NLC-… | 22 Gewinnlinien | Feste Gewinnlinien | 20.000× | — | [→](nolimit-city/tombstone-begins.md) |
| 85 | CTRL ALT DELETE | Paperclip Gaming | 2026-05-11 | 6×5 | Cluster Pays, ab 5 verbundenen Symbolen, mit… | Cluster Pays | 20.000× | — | [→](paperclip-gaming/ctrl-alt-delete.md) |
| 86 | Le Digger | Hacksaw Gaming | 2026-05-07 | 6×5 | Cluster Pays, ab 5 verbundenen Symbolen | Cluster Pays | 15.000× | 2229 | [→](hacksaw-gaming/le-digger.md) |
| 87 | Deadcode | ELK Studios | 2026-05-05 | 5x5, erweiterbar auf 5x7 | Cluster Pays ab 3 verbundenen Symbolen (waage… | Cluster Pays | 5.000× | — | [→](elk-studios/deadcode.md) |
| 88 | Tome of Hades | Valkyrie | 2026-05-04 | 5×5 | Cluster Pays ab 4 verbundenen Symbolen, mit K… | Cluster Pays | 33.333× | — | [→](valkyrie/tome-of-hades.md) |
| 89 | Lazy Knight | Paperclip Gaming | 2026-05-04 | 6×5 | Quellen widersprechen sich: slotcatalog führt… | unbekannt | 20.000× | — | [→](paperclip-gaming/lazy-knight.md) |
| 90 | Pyramid Scheme | Massive Studios | 2026-04-30 | pyramidenförmig | Scatter Pays | Scatter Pays / Pay Anywhere | 20.000× | — | [→](massive-studios/pyramid-scheme.md) |
| 91 | Dynasty of Death | Hacksaw Gaming | 2026-04-30 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 12.500× | 2082 | [→](hacksaw/dynasty-of-death.md) |
| 92 | Phantom Pulse | Print Studios | 2026-04-29 | 7×7 | Cluster Pays ab 5 Symbolen mit Kaskaden | Cluster Pays | 20.000× | — | [→](print-studios/phantom-pulse.md) |
| 93 | Diamonds 4 The Win | Push Gaming | 2026-04-29 | 3×3 | 5 feste Gewinnlinien | Feste Gewinnlinien | 823× | — | [→](push-gaming/diamonds-4-the-win.md) |
| 94 | Crazy Chef | Paperclip Gaming | 2026-04-28 | 7×7 | Cluster Pays mit Kaskaden (Tumble) | Cluster Pays | 20.000× | — | [→](paperclip/crazy-chef.md) |
| 95 | Huff N' Puff CollectR | ELK Studios | 2026-04-23 | 6×6, waechst auf bis zu 8×8 | Cluster mit CollectR | Cluster Pays | 5.000× | — | [→](elk-studios/huff-n-puff-collectr.md) |
| 96 | San Quentin Manhunt | Nolimit City | 2026-04-21 | 1-3-5-5-3-1 | Scatter Pays mit Gitter-Multiplikatoren; 7+ g… | Scatter Pays / Pay Anywhere | 46.532× | — | [→](nolimit-city/san-quentin-manhunt.md) |
| 97 | The Frontier | Paperclip Gaming | 2026-04-20 | 6x5 | 19 feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](paperclip-gaming/the-frontier.md) |
| 98 | Roman Glory | Peter & Sons | 2026-04-16 | 5×4 | 40 Betways / Gewinnlinien | Ways | 5.000× | — | [→](peter-and-sons/roman-glory.md) |
| 99 | Power of Ten | Hacksaw Gaming | 2026-04-16 | 5×5 | 19 Gewinnlinien, links nach rechts | Feste Gewinnlinien | 10.000× | 2234 | [→](hacksaw-gaming/power-of-ten.md) |
| 100 | Bonsai Dragon Blitz (und Dream Drop) | Relax Gaming | 2026-04-16 | 6×4 | 4.096 Ways | Ways | 10.000× | — | [→](relax-gaming/bonsai-dragon-blitz.md) |
| 101 | RetroVerse | Push Gaming | 2026-04-15 | 6×9 | Cluster Pays, ab 5 verbundenen Symbolen, mit… | Cluster Pays | 10.000× | — | [→](push-gaming/retroverse.md) |
| 102 | Tavern Drop | Paperclip Gaming | 2026-04-14 | 5×5 | feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](paperclip/tavern-drop.md) |
| 103 | Link Quest | Paperclip Gaming | 2026-04-14 | 6×6 | Nachbarschaftsketten | Sonderraster | 10.000× | — | [→](paperclip/link-quest.md) |
| 104 | Castle of Ymir | Valkyrie | 2026-04-14 | 5 Walzen, Reihenzahl unbekannt | feste Gewinnlinien, links nach rechts; slotca… | Feste Gewinnlinien | 10.000× | — | [→](valkyrie/castle-of-ymir.md) |
| 105 | Punk Rocker 3 | Nolimit City | 2026-04-07 | 6x3 (3-3-3-3-3-3), dazu zwei… | 729 Ways (6 OAK) | Ways | 19.089× | — | [→](nolimit-city/punk-rocker-3.md) |
| 106 | Oxygen 3 | ELK Studios | 2026-04-07 | 6 Spalten × 7 Reihen | Cluster Pays mit Avalanche-Ketten (Redrops) | Cluster Pays | 25.000× | — | [→](elk-studios/oxygen-3.md) |
| 107 | Dungeon Run | Paperclip Gaming | 2026-04-06 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](paperclip-gaming/dungeon-run.md) |
| 108 | Epic Bullets & Bounty | Hacksaw Gaming | 2026-04-01 | 5×5 | 19 feste Gewinnlinien | Feste Gewinnlinien | 20.000× | 2185 | [→](hacksaw-gaming/epic-bullets-and-bounty.md) |
| 109 | World Class Kick Off (Fassung ohne Jackpot) | Relax Gaming | 2026-04 | 6×4, wachsend auf 6×7 | Ways | Ways | 10.000× | — | [→](relax-gaming/world-class-kick-off.md) |
| 110 | Potions | Paperclip Gaming | 2026-03-30 | 7×7 | Cluster Pays mit Tumble | Cluster Pays | 10.000× | — | [→](paperclip/potions.md) |
| 111 | Le Bunny | Hacksaw Gaming | 2026-03-26 | 6×5 | Cluster Pays, ab 5 verbundenen Symbolen | Cluster Pays | 20.000× | 2195 | [→](hacksaw/le-bunny.md) |
| 112 | Big Bamboo 2 | Push Gaming | 2026-03-25 | 5×6 (fünf Walzen, sechs Reihe… | 50 Gewinnlinien | Feste Gewinnlinien | 75.000× | — | [→](push-gaming/big-bamboo-2.md) |
| 113 | Cod of Thunder Dream Drop | Relax Gaming | 2026-03-24 | 5x4 | 1.024 Ways, mit Kaskaden | Ways | 7.500× | — | [→](relax-gaming/cod-of-thunder-dream-drop.md) |
| 114 | Bushido Gold | ELK Studios | 2026-03-24 | unbekannt | unbekannt | unbekannt | 25.000× | — | [→](elk-studios/bushido-gold.md) |
| 115 | Lazy Pirate | Paperclip Gaming | 2026-03-23 | 6×5 | 19 feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](paperclip-gaming/lazy-pirate.md) |
| 116 | Wild Swarm 3: Chocolate Eggs | Push Gaming | 2026-03-18 | 5×4 | 20 Gewinnlinien | Feste Gewinnlinien | 23.903× | — | [→](push-gaming/wild-swarm-3-chocolate-eggs.md) |
| 117 | Dusk Princess | Hacksaw Gaming | 2026-03-17 | 6x5 | Cluster Pays, ab 5 verbundenen Symbolen, mit… | Cluster Pays | 10.000× | 2190 | [→](hacksaw-gaming/dusk-princess.md) |
| 118 | Catfish Hunters | Nolimit City | 2026-03-17 | 5×3 (3-3-3-3-3) | 243 Ways (links nach rechts) plus eine zweite… | Ways | 20.000× | — | [→](nolimit-city/catfish-hunters.md) |
| 119 | Summer Day | Paperclip Gaming | 2026-03-16 | 5×5 | 19 | unbekannt | 10.000× | — | [→](paperclip-gaming/summer-day.md) |
| 120 | Treasure Tumble | Relax Gaming | 2026-03-12 | 8×8 | Cluster Pays, 5 oder mehr Symbole, senkrecht… | Cluster Pays | 10.000× | — | [→](relax-gaming/treasure-tumble.md) |
| 121 | Eternal Duel | Hacksaw Gaming | 2026-03-12 | 5×5 | 19 Gewinnlinien, links nach rechts | Feste Gewinnlinien | 15.000× | 2148 | [→](hacksaw/eternal-duel.md) |
| 122 | Candy Dream | Paperclip Gaming | 2026-03-11 | 7×7 | Cluster Pays mit Kaskaden (Tumble) | Cluster Pays | 5.000× | — | [→](paperclip/candy-dream.md) |
| 123 | Dark Spiral | Hacksaw Gaming | 2026-03-05 | 6×4 | Ways | Ways | 10.000× | — | [→](hacksaw/dark-spiral.md) |
| 124 | Beast Gains | Relax Gaming | 2026-03-05 | 6×4 | 4.096 Ways mit Kaskaden | Ways | 25.000× | — | [→](relax-gaming/beast-gains.md) |
| 125 | The Crypt 2 | Nolimit City | 2026-03-03 | 6 Walzen zu je 7 Positionen,… | ways | Ways | 31.248× | — | [→](nolimit-city/the-crypt-2.md) |
| 126 | Off the Rails | Paperclip Gaming | 2026-03-02 | 5x5 | Widerspruch. bonustiime schreibt an einer Ste… | unbekannt | 10.000× | — | [→](paperclip-gaming/off-the-rails.md) |
| 127 | Hot Ross | Hacksaw Gaming | 2026-02-26 | 5×5 | 19 Gewinnlinien | Feste Gewinnlinien | 15.000× | 2062 | [→](hacksaw-gaming/hot-ross.md) |
| 128 | Red Robin | Paperclip Gaming | 2026-02-23 | 5×5 | feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](paperclip/red-robin.md) |
| 129 | Superstar Sevens | Hacksaw Gaming | 2026-02-19 | 6 Walzen, Zeilenzahl unbekannt | Cluster Pays | Cluster Pays | 10.000× | 2138 | [→](hacksaw/superstar-sevens.md) |
| 130 | Pharaoh's Last Wish | Relax Gaming | 2026-02-19 | 6×5, ab Level 5 dauerhaft 6×6 | Cluster Pays ab 5 Symbolen, waagrecht und sen… | Cluster Pays | 10.000× | — | [→](relax-gaming/pharaohs-last-wish.md) |
| 131 | Knight Fall | Paperclip Gaming | 2026-02-17 | 7×7 | Cluster Pays mit Tumble | Cluster Pays | 10.000× | — | [→](paperclip/knight-fall.md) |
| 132 | 12 Burning Baseballs | Print Studios | 2026-02-17 | 5×3 | 10 Gewinnlinien | Feste Gewinnlinien | 20.000× | — | [→](print-studios/12-burning-baseballs.md) |
| 133 | Zeus Ze Zecond | Hacksaw Gaming | 2026-02-12 | 6×5 | 19 Gewinnlinien | Feste Gewinnlinien | 20.000× | 2077 | [→](hacksaw-gaming/zeus-ze-zecond.md) |
| 134 | Toon Pilot | Paperclip Gaming | 2026-02-11 | 5×5 | 15 feste Gewinnlinien; links nach rechts, ab… | Feste Gewinnlinien | 10.000× | — | [→](paperclip-gaming/toon-pilot.md) |
| 135 | Red Hot Multipliers | Push Gaming | 2026-02-11 | 3×3 | 5 feste Gewinnlinien | Feste Gewinnlinien | 2.500× | — | [→](push-gaming/red-hot-multipliers.md) |
| 136 | Supersized | Nolimit City | 2026-02-10 | 5×5 Start, per Clone-Symbol a… | 259 verbundene Ways („connected win ways") | Ways | 12.345× | — | [→](nolimit-city/supersized.md) |
| 137 | Olympus 7s Dream Drop | Relax Gaming | 2026-02-10 | 6×4 | 4.096 Ways | Ways | 13.000× | — | [→](relax-gaming/olympus-7s-dream-drop.md) |
| 138 | Le Fisherman | Hacksaw Gaming | 2026-02-05 | 6×5 | Cluster Pays, ab 5 waagerecht/senkrecht verbu… | Cluster Pays | 15.000× | 2057 | [→](hacksaw-gaming/le-fisherman.md) |
| 139 | Forged in Plasma | Paperclip Gaming | 2026-02-02 | 6×5 | 21 feste Gewinnlinien, links nach rechts, ab… | Feste Gewinnlinien | 10.000× | — | [→](paperclip/forged-in-plasma.md) |
| 140 | Pray for Six | Hacksaw Gaming | 2026-01-29 | 6×5 | Scatter Pays | Scatter Pays / Pay Anywhere | 20.000× | 2115 | [→](hacksaw/pray-for-six.md) |
| 141 | The Great Banker | Push Gaming | 2026-01-28 | 5x3 im Basisspiel, erweitert… | 20 Gewinnlinien | Feste Gewinnlinien | 10.317× | — | [→](push-gaming/the-great-banker.md) |
| 142 | Necromancer's Gate | Relax Gaming | 2026-01-27 | 5×4 im Basisspiel · 7×5 in de… | 20 Gewinnlinien im Basisspiel · Scatter Pays… | Scatter Pays / Pay Anywhere | 25.000× | — | [→](relax-gaming/necromancers-gate.md) |
| 143 | Lazy Viking | Paperclip Gaming | 2026-01-27 | 6×5 laut slotcatalog und bonu… | 19 feste Gewinnlinien, links nach rechts | Feste Gewinnlinien | 10.000× | — | [→](paperclip-gaming/lazy-viking.md) |
| 144 | Golden Shower | Nolimit City | 2026-01-27 | 6×5 | Cluster Pays | Cluster Pays | 19.999× | — | [→](nolimit-city/golden-shower.md) |
| 145 | Deal With Death | Hacksaw Gaming | 2026-01-22 | 5x4 | 14 Gewinnlinien (Classic Mode) | Feste Gewinnlinien | 20.000× | 2000 | [→](hacksaw-gaming/deal-with-death.md) |
| 146 | Ritual | Paperclip Gaming | 2026-01-19 | 5×4 | feste Gewinnlinien von links; slotcatalog nen… | Feste Gewinnlinien | 10.000× | — | [→](paperclip-gaming/ritual.md) |
| 147 | Circle of Life | Hacksaw Gaming | 2026-01-15 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 15.000× | 2019 | [→](hacksaw/circle-of-life.md) |
| 148 | Duck Hunters: Happy Hour | Nolimit City | 2026-01-13 | 4-5-6-6-5-4, 6 Walzen, Rauten… | Scatter Pays | Scatter Pays / Pay Anywhere | 33.333× | — | [→](nolimit-city/duck-hunters-happy-hour.md) |
| 149 | Afternoon Nap | Paperclip Gaming | 2026-01-12 | 5×5 | 19 feste Gewinnlinien, links nach rechts [BEL… | Feste Gewinnlinien | 10.000× | — | [→](paperclip/afternoon-nap.md) |
| 150 | Motor Ways | Paperclip Gaming | 2026-01-06 | 4x4 | Ways (Multiway, von links) | Ways | 10.000× | — | [→](paperclip-gaming/motor-ways.md) |
| 151 | Bill & Coin 2 Dream Drop | Relax Gaming | 2026-01 | 6×4 | 4.096 Ways mit Kaskaden | Ways | 15.000× | — | [→](relax-gaming/bill-and-coin-2-dream-drop.md) |
| 152 | Bait 'n' Bank | Push Gaming | 2026-01 | 3×3 | 5 Gewinnlinien | Feste Gewinnlinien | 8.118× | — | [→](push-gaming/bait-n-bank.md) |
| 153 | Dragonspire | Paperclip Gaming | 2025-12-29 | 5×5 | Cluster Pays ab 4 verbundenen Symbolen, keine… | Cluster Pays | 10.000× | — | [→](paperclip/dragonspire.md) |
| 154 | Toshi Ways Club | Hacksaw Gaming | 2025-12-22 | 6 Walzen, einzeln expandieren… | „Hackways" | Ways | 10.000× | — | [→](hacksaw/toshi-ways-club.md) |
| 155 | Donny and Danny | Hacksaw Gaming | 2025-12-18 | 5×5 | 19 Gewinnlinien | Feste Gewinnlinien | 12.500× | 2004 | [→](hacksaw-gaming/donny-and-danny.md) |
| 156 | Das xBoot 2wei! | Nolimit City | 2025-12-16 | 6 Walzen, 2-3-4-4-3-2 im Star… | 576 Ways im Startzustand | Ways | 59.999× | — | [→](nolimit-city/das-xboot-2wei.md) |
| 157 | Xmas Link | Paperclip Gaming | 2025-12-15 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](paperclip/xmas-link.md) |
| 158 | Jaws of Justice | Hacksaw Gaming | 2025-12-11 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 10.000× | 1946 | [→](hacksaw/jaws-of-justice.md) |
| 159 | Iron Bank 2 | Relax Gaming | 2025-12-10 | 6×4 | 4.096 Ways | Ways | 50.000× | — | [→](relax-gaming/iron-bank-2.md) |
| 160 | Diamond Supernova (5 / 20 / 40 / 100) | Push Gaming | 2025-12-10 | 5×3 | vier Fassungen mit 5, 20, 40 und 100 Linien l… | Feste Gewinnlinien | 1.016× | — | [→](push-gaming/diamond-supernova.md) |
| 161 | Solar Eclipse | Paperclip Gaming | 2025-12-09 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](paperclip-gaming/solar-eclipse.md) |
| 162 | Big Stack Nutcrack | Print Studios | 2025-12-09 | 5×3 | 10 Gewinnlinien | Feste Gewinnlinien | 20.000× | — | [→](print-studios/big-stack-nutcrack.md) |
| 163 | Army of Ares | Hacksaw Gaming | 2025-12-04 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 15.000× | 1977 | [→](hacksaw-gaming/army-of-ares.md) |
| 164 | Crazy Ex | Nolimit City | 2025-12-02 | 2-4-4-4-4-2 | Ways | Ways | 9.999× | — | [→](nolimit-city/crazy-ex-girlfriend.md) |
| 165 | Le Santa | Hacksaw Gaming | 2025-11-27 | 6×5 | Cluster Pays | Cluster Pays | 20.000× | 1965 | [→](hacksaw-gaming/le-santa.md) |
| 166 | Holy Hand Grenade 2 | Print Studios | 2025-11-27 | 5×4 im Basisspiel, erweitert… | 26 Linien im Basisspiel, 52 Linien in den Fre… | Feste Gewinnlinien | 30.000× | — | [→](print-studios/holy-hand-grenade-2.md) |
| 167 | 10 Santa's Reindeers | Push Gaming | 2025-11-26 | 5x3 im Basisspiel, in den Fre… | 60 Gewinnlinien laut aboutslots; der Katalog… | Feste Gewinnlinien | 5.620× | — | [→](push-gaming/10-santas-reindeers.md) |
| 168 | Eggventure | Paperclip Gaming | 2025-11-24 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 10.000× | — | [→](paperclip/eggventure.md) |
| 169 | Spear of Athena | Hacksaw Gaming | 2025-11-20 | 6×5 | 19 Gewinnlinien | Feste Gewinnlinien | 15.000× | 1938 | [→](hacksaw/spear-of-athena.md) |
| 170 | Sea of Spirits | Push Gaming | 2025-11-19 | 6×4 | 4.096 Ways im Basisspiel · bis 2.985.984 Ways… | Ways | 25.000× | — | [→](push-gaming/sea-of-spirits.md) |
| 171 | Santa Hopper | Push Gaming | 2025-11-19 | 7×7 | Cluster Pays ab 5 zusammenhängenden Symbolen,… | Cluster Pays | 10.231× | — | [→](push-gaming/santa-hopper.md) |
| 172 | Snake Arena 2 | Relax Gaming | 2025-11-18 | 6×4 im Basisspiel; Arena Spin… | 14 Gewinnlinien | Feste Gewinnlinien | 50.000× | — | [→](relax-gaming/snake-arena-2-kinesis-unleashed.md) |
| 173 | Bizarre | Nolimit City | 2025-11-18 | 5x4 (4-4-4-4-4) | 20 Gewinnlinien, von links | Feste Gewinnlinien | 20.000× | — | [→](nolimit-city/bizarre.md) |
| 174 | Konbini | Paperclip Gaming | 2025-11-14 | 5×4 | feste Gewinnlinien | Feste Gewinnlinien | 20.000× | — | [→](paperclip-gaming/konbini.md) |
| 175 | Steamrunners | Hacksaw Gaming | 2025-11-13 | 5x4 | 14 Gewinnlinien, von links | Feste Gewinnlinien | 10.000× | 1871 | [→](hacksaw-gaming/steamrunners.md) |
| 176 | Le Cowboy | Hacksaw Gaming | 2025-11-06 | 6×5 | Cluster Pays, ab 5 verbundenen gleichen Symbo… | Cluster Pays | 25.000× | 1924 | [→](hacksaw/le-cowboy.md) |
| 177 | Disorder | Nolimit City | 2025-11-04 | 4-3-4-3-4-3 | 1.728 Ways, steigt stark durch Splits | Ways | 23.500× | — | [→](nolimit-city/disorder.md) |
| 178 | Deck of Scurra | Print Studios | 2025-11-04 | 5×3, dargestellt als 15 Karten | 243 Ways | Ways | 20.000× | — | [→](print-studios/deck-of-scurra.md) |
| 179 | Valoreel | Paperclip Gaming | 2025-11-03 | 6×5 | 19 | unbekannt | 10.000× | — | [→](paperclip-gaming/valoreel.md) |
| 180 | Treasure Tumble Dream Drop | Relax Gaming | 2025-11-03 | 8×8 | Cluster Pays, ab 5 waagerecht/senkrecht angre… | Cluster Pays | 10.000× | — | [→](relax-gaming/treasure-tumble-dream-drop.md) |
| 181 | Santa's Vault | Push Gaming | 2025-11 | 3×3 | Widerspruch: Katalog nennt 5 Linien, bigwinbo… | Feste Gewinnlinien | 8.118× | — | [→](push-gaming/santas-vault.md) |
| 182 | Bangkok Hilton | Nolimit City | 2025-10-28 | 6 Walzen, 2-3-4-4-4-4, plus 4… | ways | Ways | 44.444× | — | [→](nolimit-city/bangkok-hilton.md) |
| 183 | Witchy Wilds | Paperclip Gaming | 2025-10-27 | 7×7 | Cluster Pays ab 5 verbundenen Symbolen, mit K… | Cluster Pays | 10.000× | — | [→](paperclip/witchy-wilds.md) |
| 184 | Sun Princess | Hacksaw Gaming | 2025-10-23 | 7×7 | Cluster Pays ab 5 verbundenen Symbolen | Cluster Pays | 10.000× | — | [→](hacksaw/sun-princess.md) |
| 185 | Frank's Diner | Relax Gaming | 2025-10-20 | 6×4 | 4.096 Ways | Ways | 10.000× | — | [→](relax-gaming/franks-diner.md) |
| 186 | The Count | Hacksaw Gaming | 2025-10-16 | 5×5 | 19 Gewinnlinien | Feste Gewinnlinien | 12.500× | 1803 | [→](hacksaw-gaming/the-count.md) |
| 187 | Candy Rush | Paperclip Gaming | 2025-10-16 | 7x7 | Cluster Pays ab 5 Symbolen, mit Tumble | Cluster Pays | 5.000× | — | [→](paperclip-gaming/candy-rush.md) |
| 188 | Breakout | Nolimit City | 2025-10-14 | 5×4 (4-4-4-4-4) | 20 Gewinnlinien | Feste Gewinnlinien | 20.000× | — | [→](nolimit-city/breakout.md) |
| 189 | Bash Bros | Hacksaw Gaming | 2025-10-09 | 5×4 | 1.024 Ways, mit Kaskade statt Linien | Ways | 10.000× | 1928 | [→](hacksaw/bash-bros.md) |
| 190 | Masked Treasures | Relax Gaming | 2025-10-06 | 5x3 | 15 Gewinnlinien, von links ab der linken Walze | Feste Gewinnlinien | 5.000× | — | [→](relax-gaming/masked-treasures.md) |
| 191 | Knight Shift | Paperclip Gaming | 2025-10-06 | 7×7 | Cluster Pays ab 5 Symbolen, pays anywhere, mi… | Cluster Pays | 10.000× | — | [→](paperclip/knight-shift.md) |
| 192 | The Wildwood Curse | Hacksaw Gaming | 2025-10-02 | 6×5 | 19 Gewinnlinien, links nach rechts | Feste Gewinnlinien | 10.000× | 1891 | [→](hacksaw-gaming/the-wildwood-curse.md) |
| 193 | Bacon Bankroll | Relax Gaming | 2025-09-30 | 5×3 | 20 Gewinnlinien, links nach rechts von der li… | Feste Gewinnlinien | 5.106× | — | [→](relax-gaming/bacon-bankroll.md) |
| 194 | Farm and Merge | Paperclip Gaming | 2025-09-29 | 6×6 | Merge | Sonderraster | 5.000× | — | [→](paperclip/farm-and-merge.md) |
| 195 | Chaos Crew 3 | Hacksaw Gaming | 2025-09-25 | 5×5 | 19 Gewinnlinien | Feste Gewinnlinien | 30.000× | 1867 | [→](hacksaw-gaming/chaos-crew-3.md) |
| 196 | Pinball Street | Paperclip Gaming | 2025-09-22 | keins | keine Gewinnlinien. Auszahlung ueber Bumper-T… | unbekannt | 5.000× | — | [→](paperclip-gaming/pinball-street.md) |
| 197 | Stormborn | Hacksaw Gaming | 2025-09-18 | 5×4 | 14 feste Gewinnlinien | Feste Gewinnlinien | 15.000× | 1875 | [→](hacksaw/stormborn.md) |
| 198 | Pigeon Mail | Paperclip Gaming | 2025-09-15 | 6×5 | Scatter Pays | Scatter Pays / Pay Anywhere | 5.000× | — | [→](paperclip/pigeon-mail.md) |
| 199 | Le Zeus | Hacksaw Gaming | 2025-09-11 | 6x5 | 19 Gewinnlinien | Feste Gewinnlinien | 20.000× | 1830 | [→](hacksaw-gaming/le-zeus.md) |
| 200 | Dead Men Walking | Nolimit City | 2025-09-09 | 5×3 im Basisspiel; Bonusrunde… | 17 Gewinnlinien im Basisspiel; Bonusrunden si… | Feste Gewinnlinien | 25.313× | — | [→](nolimit-city/dead-men-walking.md) |
| 201 | Minedrop | Paperclip Gaming | 2025-09-08 | 5×3 Walzensatz über einem 5×6… | keine Linien, keine Ways, kein Cluster | Sonderraster | 5.000× | — | [→](paperclip-gaming/minedrop.md) |
| 202 | Tiger Legends | Hacksaw Gaming | 2025-09-04 | 5×4 | 1.024 Ways | Ways | 10.000× | 1744 | [→](hacksaw/tiger-legends.md) |
| 203 | Manor Gray | Paperclip Gaming | 2025-09-03 | 5×5 | 19 Gewinnlinien | Feste Gewinnlinien | 5.000× | — | [→](paperclip-gaming/manor-gray.md) |
| 204 | Bill & Coin 2: Mummy Mischief | Relax Gaming | 2025-09-02 | 6×4 | 4.096 Ways mit Kaskaden | Ways | 15.000× | — | [→](relax-gaming/bill-and-coin-2-mummy-mischief.md) |
| 205 | Miami Mayhem | Hacksaw Gaming | 2025-08-28 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 15.000× | — | [→](hacksaw/miami-mayhem.md) |
| 206 | Maze Quest | Paperclip Gaming | 2025-08-28 | Labyrinth-Raster, kein Walzen… | kein Auszahlungsraster | Sonderraster | 5.000× | — | [→](paperclip/maze-quest.md) |
| 207 | Round Robin | Paperclip Gaming | 2025-08-22 | 5x5 | 19 feste Gewinnlinien, von links | Feste Gewinnlinien | 5.000× | — | [→](paperclip-gaming/round-robin.md) |
| 208 | Gator Hunters | Nolimit City | 2025-08-19 | 6×5 (5-5-5-5-5-5) | Scatter Pays | Scatter Pays / Pay Anywhere | 25.000× | — | [→](nolimit-city/gator-hunters.md) |
| 209 | Penguins Can Fly | Paperclip Gaming | 2025-08-12 | keines. slotcatalog führt aus… | Flugspiel | Sonderraster | 10.000× | — | [→](paperclip/penguins-can-fly.md) |
| 210 | Seamen | Nolimit City | 2025-08-05 | 4 Walzen, 3-5-5-3 | Ways | Ways | 20.000× | — | [→](nolimit-city/seamen.md) |
| 211 | Forged in Fire | Paperclip Gaming | 2025-08-05 | 6×5 | 21 feste Gewinnlinien | Feste Gewinnlinien | 5.000× | — | [→](paperclip/forged-in-fire.md) |
| 212 | Borrowed Time | Paperclip Gaming | 2025-08-05 | 3-4-4-4-4-3 | Scatter Pays | Scatter Pays / Pay Anywhere | 5.000× | — | [→](paperclip-gaming/borrowed-time.md) |
| 213 | Tsar Wars | Nolimit City | 2025-07-22 | 6×6 | Cluster Pays | Cluster Pays | 19.755× | — | [→](nolimit-city/tsar-wars.md) |
| 214 | Crown Conquest | Paperclip Gaming | 2025-07-22 | 5×4 | 10 feste Gewinnlinien | Feste Gewinnlinien | 5.000× | — | [→](paperclip/crown-conquest.md) |
| 215 | Candy Party | Paperclip Gaming | 2025-07-10 | 7×7 | Cluster Pays, ab 5 benachbarten Symbolen, mit… | Cluster Pays | 5.000× | — | [→](paperclip-gaming/candy-party.md) |
| 216 | Brute Force: Alien Onslaught | Nolimit City | 2025-07-08 | 6x5 (5-5-5-5-5-5) | 30 Gewinnlinien, von links | Feste Gewinnlinien | 80.000× | — | [→](nolimit-city/brute-force-alien-onslaught.md) |
| 217 | Pinball Peak | Paperclip Gaming | 2025-06-26 | keines | Treffer statt Spins: „hits, not spins, decide… | Sonderraster | 103,9× | — | [→](paperclip-gaming/pinball-peak.md) |
| 218 | Flight Mode | Nolimit City | 2025-06-17 | 6×4 | 729 Ways | Ways | 5.051× | — | [→](nolimit-city/flight-mode.md) |
| 219 | Booze Bash | Hacksaw Gaming | 2025-06-12 | 6 Walzen in 3 Sektionen, 4 Ze… | Match 2 Win | Sonderraster | 12.500× | 1783 | [→](hacksaw-gaming/booze-bash.md) |
| 220 | Fire in the Hole 3 | Nolimit City | 2025-06-03 | 6 Walzen, Start mit 3 aktiven… | ways | Ways | 70.000× | — | [→](nolimit-city/fire-in-the-hole-3.md) |
| 221 | Scroll Keeper | Paperclip Gaming | 2025-05-26 | 5x4 | 16 feste Gewinnlinien, von links | Feste Gewinnlinien | 5.000× | — | [→](paperclip-gaming/scroll-keeper.md) |
| 222 | Deadspin Bonanza | Paperclip Gaming | 2025-05-26 | 6×5 | Scatter Pays ab 8 gleichen Symbolen, mit Kask… | Scatter Pays / Pay Anywhere | 5.000× | — | [→](paperclip/deadspin-bonanza.md) |
| 223 | Kill Em All | Nolimit City | 2025-05-20 | eine Reihe mit 3 Positionen (… | kein Linien-, Ways- oder Clustermodell. Ausza… | unbekannt | 11.916× | — | [→](nolimit-city/kill-em-all.md) |
| 224 | Rad Maxx | Hacksaw Gaming | 2025-04-30 | 5×5 | omnidirektional | Sonderraster | 12.500× | 1732 | [→](hacksaw/rad-maxx.md) |
| 225 | Reign of Rome | Hacksaw Gaming | 2025-04-24 | 5×5 | 19 Gewinnlinien, ab 3 gleichen Symbolen | Feste Gewinnlinien | 15.000× | 1728 | [→](hacksaw-gaming/reign-of-rome.md) |
| 226 | Highway to Hell | Nolimit City | 2025-04-22 | 6×4 plus eine Reihe „Enhancer… | Ways | Ways | 20.066× | — | [→](nolimit-city/highway-to-hell.md) |
| 227 | Fighter Pit | Hacksaw Gaming | 2025-04-17 | 5×4 | 14 Gewinnlinien | Feste Gewinnlinien | 10.000× | 1715 | [→](hacksaw-gaming/fighter-pit.md) |
| 228 | Blood Diamond | Nolimit City | 2025-04-08 | 5×4 (4-4-4-4-4) | 1.024 Ways, fix | Ways | 14.780× | — | [→](nolimit-city/blood-diamond.md) |
| 229 | Life and Death | Hacksaw Gaming | 2025-03-27 | 6×5 | 19 Gewinnlinien | Feste Gewinnlinien | 15.000× | 1460 | [→](hacksaw/life-and-death.md) |
| 230 | Mental II | Nolimit City | 2025-03-25 | 3-2-3-2-3 (Zickzack, 5 Walzen… | Ways | Ways | 99.999× | — | [→](nolimit-city/mental-2.md) |
| 231 | Home of the Brave | Nolimit City | 2025-03-11 | 5×4, dazu ein Förderband oben… | Ways, 1.024 | Ways | 61.446× | — | [→](nolimit-city/home-of-the-brave.md) |
| 232 | Strength of Hercules | Hacksaw Gaming | 2025-03-06 | 5x5 | 3.125 Ways (5^5) | Ways | 10.000× | 1697 | [→](hacksaw-gaming/strength-of-hercules.md) |
| 233 | Dead, Dead Or Deader | Nolimit City | 2025-02-25 | 5x3 (3-3-3-3-3) | fixe 243 Ways, ausdrücklich kein xSplit | Ways | 19.349× | — | [→](nolimit-city/dead-dead-or-deader.md) |
| 234 | Duck Hunters | Nolimit City | 2025-02-11 | 6×5 (5-5-5-5-5-5) | Scatter Pays | Scatter Pays / Pay Anywhere | 30.000× | — | [→](nolimit-city/duck-hunters.md) |
| 235 | Tombstone Slaughter: El Gordo's Revenge | Nolimit City | 2025-01-28 | 2-3-3-3-3-2 (6 Walzen) | ways | Ways | 500.000× | — | [→](nolimit-city/tombstone-slaughter-el-gordos-revenge.md) |
| 236 | xWays Hoarder 2 | Nolimit City | 2025-01-14 | 6×3 (3-3-3-3-3-3) | 729 Ways, steigt stark durch Splits | Ways | 25.920× | — | [→](nolimit-city/xways-hoarder-2.md) |
| 237 | Outsourced: Payday | Nolimit City | 2024-12-17 | 5 Einzelpositionen (DB: `1-1-… | kein Walzenmodell. Der Greifer zieht ein Symb… | Sonderraster | 10.000× | — | [→](nolimit-city/outsourced-payday.md) |
| 238 | Tanked | Nolimit City | 2024-12-03 | 6 Walzen, 4-6-6-6-6-4 im Ausg… | weder Linien noch Ways noch Cluster noch Scat… | Sonderraster | 25.000× | — | [→](nolimit-city/tanked.md) |
| 239 | Munchies | Nolimit City | 2024-11-19 | variabel | keine Gewinnlinien. Gewinne entstehen durch M… | unbekannt | 10.000× | — | [→](nolimit-city/munchies.md) |
| 240 | Blood & Shadow 2 | Nolimit City | 2024-10-22 | 5 Walzen mit 4 Reihen im Ausg… | Ways | Ways | 16.161× | — | [→](nolimit-city/blood-and-shadow-2.md) |
| 241 | Brute Force | Nolimit City | 2024-10-08 | 5x5 (5-5-5-5-5) | nur 21 Ways | Ways | 40.000× | — | [→](nolimit-city/brute-force.md) |
| 242 | San Quentin 2: Death Row | Nolimit City | 2024-09-24 | 5×4 (4-4-4-4-4), über Enhance… | 1.024 Ways, expandierbar | Ways | 200.000× | — | [→](nolimit-city/san-quentin-2-death-row.md) |
| 243 | Skate or Die | Nolimit City | 2024-09-10 | 5×3 plus eine Extra Sauce Row… | ways | Ways | 30.000× | — | [→](nolimit-city/skate-or-die.md) |
| 244 | Stockholm Syndrome | Nolimit City | 2024-08-20 | 3-4-3-4-3 (Zickzack, 5 Walzen… | 432 Ways | Ways | 28.873× | — | [→](nolimit-city/stockholm-syndrome.md) |
| 245 | Outsourced | Nolimit City | 2024-08-06 | 4×4 | Ways | Ways | 5.000× | — | [→](nolimit-city/outsourced.md) |
| 246 | Apocalypse Super xNudge | Nolimit City | 2024-07-23 | 6×4 (4-4-4-4-4-4) | 4.096 Ways | Ways | 20.000× | — | [→](nolimit-city/apocalypse-super-xnudge.md) |
| 247 | Slayers Inc | Hacksaw Gaming | 2024-05-23 | 5×4 | 14 Gewinnlinien, links nach rechts | Feste Gewinnlinien | 15.000× | 1482 | [→](hacksaw/slayers-inc.md) |
| 248 | Le Bandit | Hacksaw Gaming | 2023-08-24 | 6×5 | Cluster Pays ab 5 verbundenen Symbolen | Cluster Pays | 10.000× | — | [→](hacksaw/le-bandit.md) |
| 249 | RIP City | Hacksaw Gaming | 2023-01-05 | 5×5 | 19 feste Gewinnlinien | Feste Gewinnlinien | 12.500× | 1233 | [→](hacksaw-gaming/rip-city.md) |
| 250 | Harvest Wilds | Hacksaw Gaming | 2022-01 | 7×7 | Cluster Pays, ab 5 angrenzenden Symbolen | Cluster Pays | 10.000× | 1140 | [→](hacksaw-gaming/harvest-wilds.md) |
| 251 | Wanted Dead or a Wild | Hacksaw Gaming | 2021-09-29 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 12.500× | 1067 | [→](hacksaw/wanted-dead-or-a-wild.md) |
| 252 | Chaos Crew | Hacksaw Gaming | 2020-09-24 | 5×5 | 15 feste Gewinnlinien | Feste Gewinnlinien | 10.000× | 1059 | [→](hacksaw-gaming/chaos-crew.md) |
| 253 | Cash Quest | Hacksaw Gaming | — | 5×5 | unbekannt | unbekannt | 7.500× | 1100 | [→](hacksaw/cash-quest.md) |

---

## 3. Mechanik-Familien

### 3.1 Ebene A — Auszahlungsraster

Fuenf Klassen plus eine Restklasse. Jedes Spiel gehoert zu genau einer.

| Klasse | Titel | Anteil | worin sie sich unterscheiden |
|---|---:|---:|---|
| **Feste Gewinnlinien** | 97 | 38 % | Gewinn nur auf vorgezeichneten Bahnen. Symbolwerte duerfen hoch sein, weil die Trefferzahl klein ist. |
| **Ways** | 67 | 26 % | Gewinn ueber jede Kombination benachbarter Walzen. Symbolwerte muessen flach sein — die Trefferzahl steigt mit der Wegzahl. |
| **Cluster Pays** | 52 | 21 % | Gewinn ueber Beruehrung im Raster, ohne Walzenlogik. Braucht ein grosses Feld (6x5 aufwaerts) und fast immer Kaskaden. |
| **Sonderraster** | 14 | 6 % | Kein Walzenmodell. Ersetzt das Raster durch ein eigenes Spielprinzip. |
| **Scatter Pays / Pay Anywhere** | 13 | 5 % | Gewinn allein ueber die Anzahl, egal wo. Der billigste Weg zu haeufigen Treffern ohne Rasterlogik. |
| **unbekannt** | 10 | 4 % | Quellen widersprechen sich oder schweigen. Nur live zu klaeren. |

**Feste Gewinnlinien** (97) — neueste zuerst  
Le Sortudo · Minted Mike · Dead by Noon · Cash Crooks · Langley Street 23 · Lucky Caiman · Max Win Machine · Lazy Thief · Shadows Inc · Ninja Rabbit 2 · Cybersaurus · Viva Lock Vegas · Dojo Duel 2 · Grug Make Fire · Jiggy's Pot O'Gold · King of Gods · Big Bounty Bandits: 3 Pots · Death Becomes You · Toon Biker · Nitro Nights · Punk Penguin · Eggs Marks the Spot · Magic Stacks · Four Leaf Fortune · Marlin Masters OG · Rise of Fortuna · Razor Shark Jackpots · Wild Toro 3 · Vegas Vault · MIKO · Sand and Ashes · Tombstone Begins · Dynasty of Death · Diamonds 4 The Win · The Frontier · Power of Ten · Tavern Drop · Castle of Ymir · Dungeon Run · Epic Bullets & Bounty · Big Bamboo 2 · Lazy Pirate · Wild Swarm 3: Chocolate Eggs · Eternal Duel · Hot Ross · Red Robin · 12 Burning Baseballs · Zeus Ze Zecond · Toon Pilot · Red Hot Multipliers · Forged in Plasma · The Great Banker · Lazy Viking · Deal With Death · Ritual · Circle of Life · Afternoon Nap · Bait 'n' Bank · Donny and Danny · Xmas Link · Jaws of Justice · Diamond Supernova (5 / 20 / 40 / 100) · Solar Eclipse · Big Stack Nutcrack · Army of Ares · Holy Hand Grenade 2 · 10 Santa's Reindeers · Eggventure · Spear of Athena · Bizarre · Snake Arena 2 · Konbini · Steamrunners · Santa's Vault · The Count · Breakout · Masked Treasures · The Wildwood Curse · Bacon Bankroll · Chaos Crew 3 · Stormborn · Le Zeus · Dead Men Walking · Manor Gray · Miami Mayhem · Round Robin · Forged in Fire · Crown Conquest · Brute Force: Alien Onslaught · Scroll Keeper · Reign of Rome · Fighter Pit · Life and Death · Slayers Inc · RIP City · Wanted Dead or a Wild · Chaos Crew

**Ways** (67) — neueste zuerst  
Outsourced 2: Balkan Engineering · AgroCulture · Colin Flint · Bear Patrol · Cursed 100K · Snake Temple · Supreme Zeus · Tiki Wiki Wild · 3 Liberty Eagles · Wild Storm 2 · Journeys End TitanWays · Tipsy Tiger · Heist Guys 2 · Guitar Slash · Ginger Wins: Wild Jungle · Soaked By Seamen · Red Strike · World Class Kick Off Dream Drop · Hel's Domain · AFK Airport Security · The Soapranos · Guitar Quest · True Grit Redemption 2 · Purrrminator Dream Drop · Roman Glory · Bonsai Dragon Blitz (und Dream Drop) · Punk Rocker 3 · World Class Kick Off (Fassung ohne Jackpot) · Cod of Thunder Dream Drop · Catfish Hunters · Dark Spiral · Beast Gains · The Crypt 2 · Supersized · Olympus 7s Dream Drop · Motor Ways · Bill & Coin 2 Dream Drop · Toshi Ways Club · Das xBoot 2wei! · Iron Bank 2 · Crazy Ex · Sea of Spirits · Disorder · Deck of Scurra · Bangkok Hilton · Frank's Diner · Bash Bros · Tiger Legends · Bill & Coin 2: Mummy Mischief · Seamen · Flight Mode · Fire in the Hole 3 · Highway to Hell · Blood Diamond · Mental II · Home of the Brave · Strength of Hercules · Dead, Dead Or Deader · Tombstone Slaughter: El Gordo's Revenge · xWays Hoarder 2 · Blood & Shadow 2 · Brute Force · San Quentin 2: Death Row · Skate or Die · Stockholm Syndrome · Outsourced · Apocalypse Super xNudge

**Cluster Pays** (52) — neueste zuerst  
Cake Fiesta · Loan Shark · Quackers · Fruit Fall · Epic Ze Zeus · Le Bruno · Coins of Anubis · Knight Watch · Captain Death · Airstrike 3 · Monkey Bay · Hex Bloom · Midnight Marauder · Boomberries · Soul Rush · Le Hooligan · Spark of Creation · Dragonspire Frostfall · Puppetmaster · Ham Busters · CTRL ALT DELETE · Le Digger · Deadcode · Tome of Hades · Phantom Pulse · Crazy Chef · Huff N' Puff CollectR · RetroVerse · Oxygen 3 · Potions · Le Bunny · Dusk Princess · Treasure Tumble · Candy Dream · Superstar Sevens · Pharaoh's Last Wish · Knight Fall · Le Fisherman · Golden Shower · Dragonspire · Le Santa · Santa Hopper · Le Cowboy · Treasure Tumble Dream Drop · Witchy Wilds · Sun Princess · Candy Rush · Knight Shift · Tsar Wars · Candy Party · Le Bandit · Harvest Wilds

**Sonderraster** (14) — neueste zuerst  
Money Plane · Minedrop 2 · Pirots 5 · Tanked 3: First Blood 2 · Link Quest · Farm and Merge · Minedrop · Maze Quest · Penguins Can Fly · Pinball Peak · Booze Bash · Rad Maxx · Outsourced: Payday · Tanked

**Scatter Pays / Pay Anywhere** (13) — neueste zuerst  
Rollin' the Bones · Greedy Alice 2: Bigger Bites · Midas Multiplier · Pyramid Scheme · San Quentin Manhunt · Pray for Six · Necromancer's Gate · Duck Hunters: Happy Hour · Pigeon Mail · Gator Hunters · Borrowed Time · Deadspin Bonanza · Duck Hunters

**unbekannt** (10) — neueste zuerst  
Waylanders Cup · Lazy Knight · Bushido Gold · Summer Day · Off the Rails · Valoreel · Pinball Street · Kill Em All · Munchies · Cash Quest


### 3.2 Ebene B — Feature-Familien

Was ueber dem Auszahlungsraster liegt. Ein Spiel gehoert zu mehreren; im Schnitt zu
**2.5**. 21 Titel bekamen keine Zuordnung — das sind fast durchweg die Stake-exklusiven
Titel mit duenner Quellenlage, nicht Titel ohne Mechanik.

#### Kaskade / Tumble — 95 Titel

Gewinnende Symbole verschwinden, neue fallen nach. Der Traeger fuer alles, was sich innerhalb eines Spins steigern soll.

Dead by Noon · Outsourced 2: Balkan Engineering · Cake Fiesta · Loan Shark · Max Win Machine · Fruit Fall · Rollin' the Bones · Supreme Zeus · Wild Storm 2 · Greedy Alice 2: Bigger Bites · Journeys End TitanWays · Le Bruno · Coins of Anubis · Knight Watch · Captain Death · Jiggy's Pot O'Gold · Heist Guys 2 · Airstrike 3 · Monkey Bay · Midas Multiplier · Hex Bloom · Ginger Wins: Wild Jungle · Midnight Marauder · Boomberries · Soul Rush · Red Strike · Tanked 3: First Blood 2 · Le Hooligan · Magic Stacks · Four Leaf Fortune · Marlin Masters OG · World Class Kick Off Dream Drop · Dragonspire Frostfall · The Soapranos · True Grit Redemption 2 · Wild Toro 3 · Puppetmaster · Purrrminator Dream Drop · CTRL ALT DELETE · Deadcode · Tome of Hades · Pyramid Scheme · Phantom Pulse · Crazy Chef · RetroVerse · Oxygen 3 · World Class Kick Off (Fassung ohne Jackpot) · Potions · Cod of Thunder Dream Drop · Dusk Princess · Treasure Tumble · Candy Dream · Dark Spiral · Beast Gains · Superstar Sevens · Pharaoh's Last Wish · Knight Fall · Pray for Six · Golden Shower · Deal With Death · Duck Hunters: Happy Hour · Motor Ways · Bill & Coin 2 Dream Drop · Dragonspire · Xmas Link · Big Stack Nutcrack · Le Santa · Holy Hand Grenade 2 · Santa Hopper · Le Cowboy · Treasure Tumble Dream Drop · Witchy Wilds · Sun Princess · Frank's Diner · Candy Rush · Bash Bros · Knight Shift · Pigeon Mail · Tiger Legends · Bill & Coin 2: Mummy Mischief · Gator Hunters · Penguins Can Fly · Seamen · Forged in Fire · Borrowed Time · Tsar Wars · Candy Party · Fire in the Hole 3 · Deadspin Bonanza · Scroll Keeper · Reign of Rome · Highway to Hell · Strength of Hercules · Outsourced: Payday · Harvest Wilds

#### Hold & Win / Lock-and-Respin — 79 Titel

Etwas bleibt liegen, der Rest dreht neu. Die haeufigste Bonusform im Bestand.

Le Sortudo · Minted Mike · Dead by Noon · Cash Crooks · Loan Shark · Lucky Caiman · Shadows Inc · Supreme Zeus · Viva Lock Vegas · Grug Make Fire · Death Becomes You · Midnight Marauder · Nitro Nights · Soaked By Seamen · Wild Toro 3 · Vegas Vault · Sand and Ashes · CTRL ALT DELETE · Le Digger · Dynasty of Death · Diamonds 4 The Win · The Frontier · Power of Ten · Roman Glory · Le Bunny · Dusk Princess · Eternal Duel · Dark Spiral · Off the Rails · Hot Ross · Superstar Sevens · 12 Burning Baseballs · Zeus Ze Zecond · Red Hot Multipliers · Le Fisherman · Pray for Six · The Great Banker · Necromancer's Gate · Deal With Death · Circle of Life · Motor Ways · Donny and Danny · Xmas Link · Jaws of Justice · Army of Ares · Crazy Ex · Spear of Athena · Bizarre · Steamrunners · Le Cowboy · Santa's Vault · Witchy Wilds · Sun Princess · The Count · Breakout · Bash Bros · The Wildwood Curse · Chaos Crew 3 · Stormborn · Le Zeus · Dead Men Walking · Minedrop · Tiger Legends · Miami Mayhem · Seamen · Pinball Peak · Scroll Keeper · Kill Em All · Rad Maxx · Reign of Rome · Fighter Pit · Life and Death · Strength of Hercules · Dead, Dead Or Deader · xWays Hoarder 2 · Apocalypse Super xNudge · Slayers Inc · RIP City · Chaos Crew

#### Sammeln und gebündelt auswerten — 68 Titel

In einer Phase sammeln, dann alles auf einmal abrechnen. Trennt Spannungsaufbau von Auszahlung.

AgroCulture · Langley Street 23 · Bear Patrol · Quackers · 3 Liberty Eagles · Epic Ze Zeus · Pirots 5 · Viva Lock Vegas · Jiggy's Pot O'Gold · Heist Guys 2 · Big Bounty Bandits: 3 Pots · Ginger Wins: Wild Jungle · Boomberries · Nitro Nights · Soul Rush · Eggs Marks the Spot · Tanked 3: First Blood 2 · Magic Stacks · Marlin Masters OG · Spark of Creation · Dragonspire Frostfall · Wild Toro 3 · CTRL ALT DELETE · Huff N' Puff CollectR · Roman Glory · Bonsai Dragon Blitz (und Dream Drop) · RetroVerse · Link Quest · Tavern Drop · Big Bamboo 2 · Cod of Thunder Dream Drop · Beast Gains · The Crypt 2 · Off the Rails · 12 Burning Baseballs · Forged in Plasma · Pray for Six · The Great Banker · Necromancer's Gate · Deal With Death · Afternoon Nap · Bait 'n' Bank · Army of Ares · Eggventure · Sea of Spirits · Bizarre · Snake Arena 2 · Le Cowboy · Disorder · Treasure Tumble Dream Drop · Santa's Vault · Breakout · Masked Treasures · Stormborn · Dead Men Walking · Maze Quest · Penguins Can Fly · Forged in Fire · Tsar Wars · Brute Force: Alien Onslaught · Reign of Rome · Fighter Pit · Home of the Brave · Strength of Hercules · Tanked · Stockholm Syndrome · Apocalypse Super xNudge · Wanted Dead or a Wild

#### Cluster Pays — 54 Titel

s. Ebene A — hier zusaetzlich gefuehrt, weil Cluster fast immer Kaskade und Multiplikator mitbringt.

Le Sortudo · Cake Fiesta · Loan Shark · Quackers · Fruit Fall · Epic Ze Zeus · Le Bruno · Coins of Anubis · Knight Watch · Captain Death · Airstrike 3 · Monkey Bay · Hex Bloom · Midnight Marauder · Boomberries · Soul Rush · Le Hooligan · Four Leaf Fortune · Dragonspire Frostfall · Puppetmaster · Ham Busters · CTRL ALT DELETE · Le Digger · Deadcode · Tome of Hades · Phantom Pulse · Crazy Chef · RetroVerse · Oxygen 3 · Potions · Le Bunny · Dusk Princess · Treasure Tumble · Candy Dream · Superstar Sevens · Pharaoh's Last Wish · Knight Fall · Le Fisherman · Golden Shower · Dragonspire · Le Santa · Santa Hopper · Bizarre · Le Cowboy · Treasure Tumble Dream Drop · Witchy Wilds · Sun Princess · Candy Rush · Knight Shift · The Wildwood Curse · Tsar Wars · Candy Party · Le Bandit · Harvest Wilds

#### Bonusstufen kaufbar (Menü mit ≥3 Preisen) — 43 Titel

Das Kaufmenue als eigene Flaeche mit drei bis neun Preisen. Jede Stufe braucht ein Emblem.

Max Win Machine · Epic Ze Zeus · Greedy Alice 2: Bigger Bites · Toon Biker · Soaked By Seamen · Le Hooligan · Rise of Fortuna · Sand and Ashes · Le Digger · Phantom Pulse · Crazy Chef · San Quentin Manhunt · Le Bunny · Big Bamboo 2 · Eternal Duel · Treasure Tumble · Candy Dream · Dark Spiral · The Crypt 2 · Pray for Six · Necromancer's Gate · Circle of Life · Afternoon Nap · Toshi Ways Club · Crazy Ex · Spear of Athena · Le Cowboy · Disorder · Bangkok Hilton · Sun Princess · Stormborn · Tiger Legends · Bill & Coin 2: Mummy Mischief · Miami Mayhem · Maze Quest · Tsar Wars · Fire in the Hole 3 · Life and Death · Home of the Brave · Tombstone Slaughter: El Gordo's Revenge · Blood & Shadow 2 · Skate or Die · Le Bandit

#### Symbolspaltung (xWays / xSplit) — 42 Titel

Ein Symbol wird zu mehreren, die Wegzahl steigt im Spin. Fast ausschliesslich Nolimit City.

Outsourced 2: Balkan Engineering · Cursed 100K · Soaked By Seamen · Punk Penguin · Spark of Creation · AFK Airport Security · True Grit Redemption 2 · Vegas Vault · Tombstone Begins · San Quentin Manhunt · Punk Rocker 3 · Cod of Thunder Dream Drop · Catfish Hunters · Dark Spiral · The Crypt 2 · Duck Hunters: Happy Hour · Das xBoot 2wei! · Crazy Ex · Bizarre · Snake Arena 2 · Disorder · Bangkok Hilton · Frank's Diner · Breakout · Bacon Bankroll · Dead Men Walking · Miami Mayhem · Seamen · Fire in the Hole 3 · Highway to Hell · Blood Diamond · Mental II · Home of the Brave · Dead, Dead Or Deader · Duck Hunters · Tombstone Slaughter: El Gordo's Revenge · xWays Hoarder 2 · Tanked · Blood & Shadow 2 · San Quentin 2: Death Row · Stockholm Syndrome · Outsourced

#### Symbol-Upgrade / Aufwertung — 40 Titel

Ein Symbol steigt eine Stufe. Fortschritt ohne neues Objekt — nur ein Tausch im vorhandenen Satz.

Minted Mike · Cash Crooks · Langley Street 23 · Pirots 5 · Viva Lock Vegas · Eggs Marks the Spot · Le Hooligan · Magic Stacks · Marlin Masters OG · AFK Airport Security · Tombstone Begins · Deadcode · Crazy Chef · Huff N' Puff CollectR · Roman Glory · Catfish Hunters · Treasure Tumble · Beast Gains · Necromancer's Gate · Deal With Death · Duck Hunters: Happy Hour · Bill & Coin 2 Dream Drop · Iron Bank 2 · Crazy Ex · Sea of Spirits · Snake Arena 2 · Le Cowboy · Deck of Scurra · Bangkok Hilton · Chaos Crew 3 · Bill & Coin 2: Mummy Mischief · Round Robin · Gator Hunters · Penguins Can Fly · Fire in the Hole 3 · Kill Em All · Blood Diamond · Dead, Dead Or Deader · Duck Hunters · xWays Hoarder 2

#### Wettereinsatz / Ante-Bet — 35 Titel

Erhoehter Einsatz kauft Wahrscheinlichkeit statt einer Runde. Der billige Bruder des Bonuskaufs.

Cake Fiesta · Colin Flint · Cursed 100K · Lazy Thief · Snake Temple · Rollin' the Bones · Tiki Wiki Wild · Wild Storm 2 · Coins of Anubis · Tipsy Tiger · Guitar Slash · Midas Multiplier · Toon Biker · Punk Penguin · Eggs Marks the Spot · Tanked 3: First Blood 2 · Razor Shark Jackpots · Guitar Quest · MIKO · Pyramid Scheme · Crazy Chef · Roman Glory · Tavern Drop · Potions · Candy Dream · Red Robin · Afternoon Nap · Dragonspire · Big Stack Nutcrack · Witchy Wilds · Crown Conquest · Deadspin Bonanza · Scroll Keeper · Home of the Brave · Skate or Die

#### Klebrige Wilds / Persistenz — 35 Titel

Was einmal liegt, bleibt. Die Runde ist das Basisspiel mit abgeschaltetem Zuruecksetzen.

Langley Street 23 · Lazy Thief · Snake Temple · Viva Lock Vegas · Dojo Duel 2 · Coins of Anubis · Jiggy's Pot O'Gold · Boomberries · Nitro Nights · Four Leaf Fortune · Spark of Creation · Wild Toro 3 · Oxygen 3 · Potions · Le Bunny · Lazy Pirate · Wild Swarm 3: Chocolate Eggs · Beast Gains · Off the Rails · Le Fisherman · Circle of Life · Motor Ways · Crazy Ex · Disorder · Valoreel · Treasure Tumble Dream Drop · Bangkok Hilton · Round Robin · Borrowed Time · Fire in the Hole 3 · Scroll Keeper · Kill Em All · Blood Diamond · Home of the Brave · Wanted Dead or a Wild

#### Jackpot-Leiter / Dream Drop — 32 Titel

Feste oder progressive Stufen neben dem Raster. Kostet RTP und braucht eine dauerhaft sichtbare Leiter.

Le Sortudo · AgroCulture · 3 Liberty Eagles · Viva Lock Vegas · Jiggy's Pot O'Gold · Big Bounty Bandits: 3 Pots · Magic Stacks · Rise of Fortuna · World Class Kick Off Dream Drop · Razor Shark Jackpots · Wild Toro 3 · Purrrminator Dream Drop · Vegas Vault · Roman Glory · Bonsai Dragon Blitz (und Dream Drop) · Epic Bullets & Bounty · World Class Kick Off (Fassung ohne Jackpot) · Le Bunny · Cod of Thunder Dream Drop · Wild Swarm 3: Chocolate Eggs · Eternal Duel · Treasure Tumble · Olympus 7s Dream Drop · The Great Banker · Bait 'n' Bank · Bill & Coin 2 Dream Drop · Le Santa · Holy Hand Grenade 2 · 10 Santa's Reindeers · Treasure Tumble Dream Drop · Santa's Vault · Masked Treasures

#### Räumliche Auswertung — 27 Titel

Die Position zaehlt, nicht nur das Symbol — 2x2-Bloecke, Nachbarschaft, Richtung. Kostet kein Asset.

Supreme Zeus · Ninja Rabbit 2 · Pirots 5 · Greedy Alice 2: Bigger Bites · Dojo Duel 2 · Boomberries · Le Hooligan · Four Leaf Fortune · Dragonspire Frostfall · Wild Toro 3 · MIKO · Le Digger · Lazy Knight · Link Quest · Lazy Pirate · Red Robin · 12 Burning Baseballs · Le Fisherman · Duck Hunters: Happy Hour · Spear of Athena · The Wildwood Curse · Stormborn · Round Robin · Tsar Wars · Fire in the Hole 3 · Apocalypse Super xNudge · Harvest Wilds

#### Nudge / wanderndes Wild — 27 Titel

Ein Symbol rueckt oder laeuft ueber das Feld. Bewegung als Mechanik statt als Verzierung.

Outsourced 2: Balkan Engineering · Ninja Rabbit 2 · Jiggy's Pot O'Gold · Nitro Nights · Punk Penguin · Razor Shark Jackpots · True Grit Redemption 2 · Wild Toro 3 · Sand and Ashes · Tombstone Begins · Candy Dream · The Crypt 2 · Das xBoot 2wei! · Dead Men Walking · Brute Force: Alien Onslaught · Highway to Hell · Blood Diamond · Mental II · Home of the Brave · Dead, Dead Or Deader · Tombstone Slaughter: El Gordo's Revenge · Tanked · Brute Force · Skate or Die · Stockholm Syndrome · Outsourced · Apocalypse Super xNudge

#### Scatter Pays / Pay Anywhere — 17 Titel

s. Ebene A.

Rollin' the Bones · Greedy Alice 2: Bigger Bites · Monkey Bay · Midas Multiplier · Pyramid Scheme · San Quentin Manhunt · Pray for Six · Necromancer's Gate · Duck Hunters: Happy Hour · Dragonspire · 10 Santa's Reindeers · Pigeon Mail · Gator Hunters · Borrowed Time · Deadspin Bonanza · Duck Hunters · Tanked

#### Positions- / Zellmultiplikator — 15 Titel

Der Multiplikator klebt an der Rasterposition, nicht am Symbol. Zwingt die Paytable radikal nach unten.

Outsourced 2: Balkan Engineering · Supreme Zeus · Captain Death · Grug Make Fire · Soaked By Seamen · Four Leaf Fortune · Tome of Hades · Golden Shower · Duck Hunters: Happy Hour · Motor Ways · Treasure Tumble Dream Drop · Seamen · Duck Hunters · Outsourced · Apocalypse Super xNudge

#### Steigender Multiplikator — 10 Titel

Ein Zaehler, der ueber die Runde waechst. Ein Zahlenfeld, kein Objekt.

Ninja Rabbit 2 · Captain Death · Monkey Bay · Oxygen 3 · Big Bamboo 2 · Cod of Thunder Dream Drop · Lazy Viking · Bill & Coin 2: Mummy Mischief · Scroll Keeper · Dead, Dead Or Deader

#### Untere Stufen abschneiden — 8 Titel

Die schwaechste Preisstufe wird entfernt. Aufwertung durch Weglassen — null neue Assets.

Epic Ze Zeus · Minedrop 2 · Monkey Bay · Red Strike · Spark of Creation · Big Bamboo 2 · Breakout · Bash Bros

> **Diese Liste ist nachweislich zu kurz** und zeigt die Grenze des Verfahrens gut.
> Beim Lesen der Dossiers sind zusaetzlich [Dungeon Run](paperclip-gaming/dungeon-run.md) (EXP entfernt Symbole),
> [Supersized](nolimit-city/supersized.md) (Germinator), [The Count](hacksaw-gaming/the-count.md) (Rest in Pieces), [Le Bruno](hacksaw-gaming/le-bruno.md) (keine
> Bronzemuenzen), [Donny and Danny](hacksaw-gaming/donny-and-danny.md) (Make it Reign) und [xWays Hoarder 2](nolimit-city/xways-hoarder-2.md)
> (Binge Spins) aufgefallen — jeweils umschrieben statt benannt, deshalb vom
> Musterabgleich nicht gefunden. **Mit diesen sind es 14 Titel aus sieben Studios,**
> und damit der am breitesten belegte einzelne Baustein des ganzen Bestands.
> Die beste Fassung hat [Breakout](nolimit-city/breakout.md): *Clearout Spins* entfernt ein Symbol **und**
> schreibt dessen Multiplikator dem besten verbleibenden gut — sichtbarer
> Fortschritt ohne ein einziges neues Asset.

#### Walzen-/Flächen-Umwandlung — 5 Titel

Ein Symbol vereinnahmt eine ganze Walze oder Flaeche.

Lucky Caiman · Eternal Duel · Solar Eclipse · Deadspin Bonanza · Slayers Inc

#### Raster wächst / Reihen kommen — 4 Titel

Das Feld selbst wird groesser. Der teuerste Effekt der Liste, weil das ganze Layout mitwandern muss.

3 Liberty Eagles · Huff N' Puff CollectR · The Great Banker · 10 Santa's Reindeers

---

## 4. Bewegung in den letzten zwoelf Monaten

Zwei Halbjahre gegeneinander: **H1 = 2025-09 bis 2026-02** (78 Titel), **H2 = 2026-03 bis 2026-09** (126 Titel). Aelter als das ist der Rest (48 Titel), der als Vergleichsbasis dient, aber verzerrt ist.

**Der Vorbehalt zuerst, weil er den halben Befund traegt.** Der Anbietermix ist ueber die
drei Fenster nicht gleich. Der aeltere Teil des Bestands besteht zu 25 von 48 Titeln aus
Nolimit City, weil dort gezielt in die Tiefe recherchiert wurde. Jede Familie, die Nolimit
praegt — xWays, xSplit, xNudge — sieht deshalb *rueckläufig* aus, obwohl der Bestand nur
anders zusammengesetzt ist. Belastbar sind daher nur die **anbieternormierten** Zahlen.

### 4.1 Anbieternormiert: Hacksaw + Paperclip, H1 gegen H2

Diese beiden Studios sind die einzigen mit ausgeglichener Belegung in beiden Halbjahren
(45 gegen 49 Titel) und zugleich die Prioritaeten 1 und 2 des Kunden. Was hier steigt,
steigt wirklich.

| Feature-Familie | H1 | H2 | Veraenderung |
|---|---:|---:|---:|
| Cluster Pays | 11 (24 %) | 17 (35 %) | **+10 pp** |
| Jackpot-Leiter / Dream Drop | 1 (2 %) | 5 (10 %) | **+8 pp** |
| Wettereinsatz / Ante-Bet | 4 (9 %) | 8 (16 %) | **+7 pp** |
| Nudge / wanderndes Wild | 0 (0 %) | 3 (6 %) | **+6 pp** |
| Symbol-Upgrade / Aufwertung | 3 (7 %) | 6 (12 %) | **+6 pp** |
| Räumliche Auswertung | 5 (11 %) | 8 (16 %) | **+5 pp** |
| Bonusstufen kaufbar (Menü mit ≥3 Preisen) | 9 (20 %) | 12 (24 %) | **+4 pp** |
| Klebrige Wilds / Persistenz | 4 (9 %) | 6 (12 %) | **+3 pp** |
| Sammeln und gebündelt auswerten | 8 (18 %) | 10 (20 %) | **+3 pp** |
| Symbolspaltung (xWays / xSplit) | 0 (0 %) | 1 (2 %) | **+2 pp** |
| Untere Stufen abschneiden | 1 (2 %) | 2 (4 %) | **+2 pp** |
| Positions- / Zellmultiplikator | 1 (2 %) | 2 (4 %) | **+2 pp** |
| Kaskade / Tumble | 16 (36 %) | 18 (37 %) | **+1 pp** |
| Walzen-/Flächen-Umwandlung | 1 (2 %) | 1 (2 %) | **-0 pp** |
| Steigender Multiplikator | 1 (2 %) | 0 (0 %) | **-2 pp** |
| Scatter Pays / Pay Anywhere | 3 (7 %) | 0 (0 %) | **-7 pp** |
| Hold & Win / Lock-and-Respin | 25 (56 %) | 21 (43 %) | **-13 pp** |

**Rauschgrenze.** Bei 45 gegen 49 Titeln entspricht ein einzelner Titel rund 2 pp. Alles
unter 5 pp ist nicht unterscheidbar von Zufall und wird unten nicht gedeutet — das
betrifft die untere Haelfte der Tabelle einschliesslich `Nudge`, `Symbolspaltung` und
`Positionsmultiplikator`, die hier alle mit ein bis drei Titeln je Fenster stehen.

### 4.2 Was zunimmt

Vier Familien liegen ueber der Rauschgrenze.

1. **Cluster Pays** — anbieternormiert **+10 pp**, im Gesamtbestand von 8 % (frueher)
   ueber 21 % (H1) auf 27 % (H2). Die deutlichste Bewegung des Bestands. Cluster loest
   feste Linien als Standardraster fuer neue Titel ab — bei Hacksaw ueber die gesamte
   `Le`-Reihe, bei Paperclip ueber `Knight`, `Candy` und `Dragonspire`. Fuer die eigene
   Produktion heisst das: ein grosses Feld (6x5 aufwaerts), symmetrisch lesbare Symbole
   ohne Vorzugsrichtung, und Kaskaden als Pflicht statt Kuer.
2. **Jackpot-Leiter / Dream Drop** — anbieternormiert **+8 pp**. Im aelteren Teil des
   Bestands **null** Titel, in H1 10, in H2 22. Relax treibt das ueber `Dream Drop`, aber
   Hacksaw, Push und Valkyrie ziehen mit eigenen Stufenleitern nach. Der Preis ist belegt
   und hoch: [Holy Hand Grenade 2](print-studios/holy-hand-grenade-2.md) zahlt **3,15 RTP-Punkte** fuer den Jackpot (96,01 % ohne,
   92,86 % mit, gleicher Max Win), [Olympus 7s Dream Drop](relax-gaming/olympus-7s-dream-drop.md) rund 2,1 Punkte.
3. **Wettereinsatz / Ante-Bet** — anbieternormiert **+7 pp**, im Gesamtbestand von 6 %
   auf 20 % und damit der groesste Sprung, den der Gesamtbestand zeigt. Statt eine Runde
   zu verkaufen, wird Wahrscheinlichkeit verkauft. Kostet **kein einziges neues Asset** —
   nur einen Schalter neben dem Einsatz. Fuer einen Kunden, dessen Engpass Zeit je Spiel
   ist, ist das die guenstigste Zusatzmechanik im ganzen Index.
4. **Symbol-Upgrade und raeumliche Auswertung** — **+6** und **+5 pp**. Beide erzeugen
   Fortschritt ohne ein neues Objekt: einmal durch Tausch im vorhandenen Symbolsatz,
   einmal durch eine Regel ueber die Position (2x2-Bloecke, Nachbarschaft, Richtung).
   `_catalog/hacksaw.md` fuehrt die 2x2-Auswertung noch als Einzelfall im Katalog — im
   Bestand sind es 27 Titel aus mehreren Studios.

### 4.3 Was verschwindet

1. **Hold & Win als Leitmechanik** — anbieternormiert **-13 pp**, von 56 auf 43 %. Der
   einzige Rueckgang, der den Anbietervorbehalt uebersteht und ueber der Rauschgrenze
   liegt. Hold & Win bleibt mit 79 Titeln die groesste Bonusform des Bestands, verliert
   aber Anteil an Cluster-plus-Kaskade. Naheliegende Deutung, im Bestand pruefbar:
   Hold & Win braucht ein Feld, das sich fuellt und stehen bleibt — das schliesst Kaskaden
   aus, und Kaskaden sind die Familie, die waechst. Die beiden konkurrieren um dieselbe
   Flaeche.
2. **Scatter Pays / Pay Anywhere** — **-7 pp**. Bei Hacksaw und Paperclip in H2 **kein**
   einziger neuer Titel. Bleibt eine Sache von Nolimit und den Kleinstudios.
3. **Symbolspaltung (xWays / xSplit)** sieht im Gesamtbestand nach starkem Rueckgang aus
   (33 % frueher gegen 12 % in H2), ist aber der reine Anbietereffekt: die Familie war
   bei Hacksaw und Paperclip **nie** vorhanden (H1: 0 Titel). Der richtige Satz lautet
   nicht *xWays verschwindet*, sondern **xWays hat sich nie ausgebreitet** — es ist eine
   Nolimit-Hausmechanik geblieben. Wer sie kopiert, kopiert erkennbar Nolimit. Das ist
   fuer den Kunden die praktisch wichtigere Aussage.
4. Unterhalb der Rauschgrenze, aber ueber alle drei Fenster hinweg konstant klein:
   **Walzen-Umwandlung** (5 Titel im ganzen Bestand) und **steigender Multiplikator als
   eigenstaendige Runde** (10 Titel). Beide existieren weiter, aber als Baustein in einer
   anderen Runde, nicht mehr als deren Kern.

### 4.4 Der Befund, der nicht in der Tabelle steht

Die drei Familien mit dem staerksten Zuwachs — Ante-Bet, raeumliche Auswertung,
Symbol-Upgrade — brauchen alle **null neue Assets**. Die Familie mit dem staerksten
Rueckgang, Hold & Win, braucht ein eigenes Bonusfeld, klebende Symbolvarianten und meist
eine Jackpotleiter. Der Bestand bewegt sich messbar in Richtung *mehr Mechanik pro Asset*.
Das deckt sich mit dem Engpass des Kunden und ist die wichtigste Einzelaussage dieses Index.

---

## 5. Arbeitsliste Live-Analyse

Priorisiert nach **Erkenntnis je Spielminute**, nicht nach Erscheinungsdatum. Oben stehen
kontrollierte Paare: zwei Titel, die sich in genau einer Groesse unterscheiden. Ein solches
Paar beantwortet eine Frage, die ein Einzeltitel nicht beantworten kann, und kostet nur
doppelt so viel Zeit.

### Stufe 1 — kontrollierte Paare (zuerst spielen)

| # | Paar | Konstant | Variabel | Was daran haengt | Zugang |
|---:|---|---|---|---|---|
| 1 | **RIP City / Hot Ross** | Figur, Mechanik, Paytable, Studio | drei Jahre Abstand (2023-01 / 2026-02) | Die reine Alterungsfrage. Was hat Hacksaw in drei Jahren an derselben Vorlage geaendert? Alles, was sich unterscheidet, ist Handschriftwandel und nichts anderes. | IDs 1233 / 2062 |
| 2 | **Le Bruno / Le Bandit** | Bonusnamen woertlich identisch, gleiche Reihe | nur das Multiplikatorsymbol getauscht (2023-08 / 2026-07) | Beziffert, was ein Reskin innerhalb einer laufenden Reihe wirklich kostet. Der billigste Weg zu einem neuen Titel, den der Bestand kennt. | IDs 1309 / 2481 |
| 3 | **Cake Fiesta / Cursed 100K** | Studio, RTP, acht Tage Abstand | entgegengesetzte Palette | Das sauberste Farbexperiment im Bestand: dasselbe Team, dieselbe Woche, dieselbe Mathematik, zwei gegensaetzliche Paletten. Direkt gegen die fuenf Kohaesionssignale messbar. | nur ueber Stake |
| 4 | **Spark of Creation / Huff N' Puff CollectR** | Engine, Studio, sechs Wochen | Thema | ELK gibt beide auf elk-studios.com frei spielbar. Zeigt, welche Bauteile eine Engine vorgibt und welche das Thema setzt. | elk-studios.com, frei |
| 5 | **Lazy Viking / Lazy Pirate** | erklaerter Reskin derselben Reihe | zwei Monate Abstand (2026-01 / 2026-03) | Das Paperclip-Gegenstueck zu Le Bruno / Le Bandit. Zwei Reskin-Rechnungen aus zwei Studios ergeben erst eine belastbare Kostenschaetzung. | nur ueber Stake |
| 6 | **The Soapranos / Ginger Wins: Wild Jungle** | Studio, ein Monat Abstand, derselbe Rezensent | Bewertung: eigenstaendig gegen austauschbar | Der einzige Fall im Bestand, in dem dieselbe Quelle zwei Titel desselben Studios gegensaetzlich bewertet. Beantwortet, woran *billig wirkend* festgemacht wird. | bigwinboard-Demo |
| 7 | **Lucky Caiman / RetroVerse** | beide 2026 | 3x3 gegen 6x9 — 9 gegen 54 Positionen | Die Spannweite des ganzen Bestands. Ergibt die Ober- und Untergrenze fuer Symbolgroesse, Detaildichte und Konturstaerke. | bigwinboard-Demo |
| 8 | **Pray for Six / Life and Death** | Studio, Verfahren: unbunte Welt, farbige Mechanik | zehn Monate Abstand | Beide fahren Schwarzweiss mit gezielten Farbspritzern, und die Farbe sitzt jeweils auf den mechanisch relevanten Objekten. Loest das Kohaesionsproblem an der Wurzel und ist per `sig.py` an beiden nachmessbar. | IDs 2115 / 1460 |

### Stufe 2 — offene Streitfragen aus dem bestehenden Skill

Das sind Regeln, die bereits in `references/art/_evidence/` stehen und durch neue Funde in
Frage gestellt wurden. Jede laesst sich mit **einem** Screenshot entscheiden. Solange sie
offen sind, steht eine falsche Regel im Skill — das ist teurer als eine fehlende.

1. **Die Paperclip-Kantenregel.** `paperclip-motorways.md` §1 haelt gemessen fest: keine
   dunklen Konturen, heller Keyline plus weicher Schatten. Vier Titel widersprechen dem in
   der Quellenbeschreibung — [Pigeon Mail](paperclip/pigeon-mail.md) (bold outlines, auf hellem Raster), [Lazy Viking](paperclip-gaming/lazy-viking.md) (chunky outlines),
   [Toon Biker](paperclip/toon-biker.md) und [Deadspin Bonanza](paperclip/deadspin-bonanza.md) (sharp/strong outlines). **Die Aufloesungshypothese steht schon da und ist
   pruefbar:** dunkles Walzenfeld → heller Keyline, helles Walzenfeld → dunkle Kontur. Waere
   die Regel damit ableitbar statt gelernt, und gaelte fuer alle Studios. Messgang: [Motor Ways](paperclip-gaming/motor-ways.md)
   als Referenz, dann die vier Gegenfaelle, `outline2.py` ueber alle fuenf.
2. **Bleiben Bedien-Assets neutral?** `hacksaw-live.md` §1 sagt ja, ueber vier Titel belegt.
   [Ninja Rabbit 2](titan-gaming/ninja-rabbit-2.md) hat laut Quelle eine ornamentierte Bedienleiste, [CTRL ALT DELETE](paperclip-gaming/ctrl-alt-delete.md) ein Interface, das
   Software nachahmt. Beide sind Nicht-Hacksaw — moeglich, dass die Regel eine reine
   Hacksaw-Regel ist und nicht verallgemeinert werden darf.
3. **[Chaos Crew](hacksaw-gaming/chaos-crew.md) — Kaufmenue und HUD.** Steht in `hacksaw-live.md` §GAPS als abgebrochen.
   2020 gegen [Chaos Crew 3](hacksaw-gaming/chaos-crew-3.md) (2025) entscheidet, ob die Zwei-Register-Trennung eine
   Gruendungsentscheidung war oder eine spaetere Optimierung. IDs 1059 / 1867.
4. **Die Zeus-Reihe als Tauschprotokoll.** [Le Zeus](hacksaw-gaming/le-zeus.md) (1830, 2025-09), [Zeus Ze Zecond](hacksaw-gaming/zeus-ze-zecond.md) (2077, 2026-02),
   [Epic Ze Zeus](hacksaw/epic-ze-zeus.md) (2408, 2026-07), [Supreme Zeus](hacksaw/supreme-zeus.md) (2458, 2026-07). Vier Titel, ein
   Mechanikkern, elf Monate, zwei davon zwei Tage auseinander. Was genau tauscht Hacksaw
   aus, wenn es so schnell nachlegt? Das ist die direkteste Antwort auf die Kernfrage
   des Kunden — *neues Thema, Richtung X* — die der Bestand hergibt.
5. **[Wild Toro 3](elk-studios/wild-toro-3.md)** ist der einzige Titel mit umschaltbarem Tag-/Nachtzustand **per Klick**,
   nicht bonusabhaengig. Damit ist der billigste Zustandswechsel des Index ohne Bonuskauf
   messbar: Vorher-nachher am identischen Frame.

### Stufe 3 — Negativfaelle, die mehr zeigen als gelungene Titel

Zwei Titel werden in den Quellen visuell ausdruecklich als misslungen bewertet. Sie sind
wertvoller als jede positive Beschreibung, weil sie *billig wirkend* messbar machen.

- **[World Class Kick Off Dream Drop](relax-gaming/world-class-kick-off-dream-drop.md)** — die Quelle nennt „blurry visuals". Der Messauftrag: Reduktion und
  Unschaerfe sehen in einer Beschreibung gleich aus, unterscheiden sich aber messbar in
  **Kantenhaerte und Tonwertkontrast**. Gegenprobe ist [Motor Ways](paperclip-gaming/motor-ways.md), das mit denselben
  Worten beschrieben wird und als gelungen gilt. Ein Messgang, zwei Zahlen, danach ist
  der Unterschied benennbar statt Geschmackssache.
- **[Tombstone Begins](nolimit-city/tombstone-begins.md)** — die Handschrift der Reihe sei „sanded away". Gegenprobe gegen einen
  aelteren Titel derselben Reihe ([Tombstone Slaughter: El Gordo's Revenge](nolimit-city/tombstone-slaughter-el-gordos-revenge.md)).
- **[Frank's Diner](relax-gaming/franks-diner.md)** ist der einzige Pixel-Titel im Bestand. 8-Bit **erzwingt** Palette und
  Kantenhaerte, statt sie zu verlangen — die vier haeufigsten Kohaesionsfehler sind dort
  baulich ausgeschlossen. Als Kontrollfall gegen alle anderen wertvoll.

### Stufe 4 — Datenloecher, die nur live zu schliessen sind

Diese Titel haben den hoechsten Informationsgewinn je Spielminute, weil ihr Dossier fast
leer ist — sechs davon, weil kein Reviewportal sie fuehrt. Die letzten beiden stehen aus
anderem Grund hier: bei ihnen ist die eine Haelfte bereits erfasst und die andere ganz offen.

| Titel | Anbieter | Datum | Was fehlt |
|---|---|---|---|
| [Guitar Slash](colorful-play/guitar-slash.md) | Colorful Play | 2026-07-05 | ueber 90 % unbelegt — weder Mechanik noch Bonusnamen |
| [Snake Temple](valkyrie/snake-temple.md) | Valkyrie | 2026-08-03 | Raster widerspruechlich: 5x4 Ways gegen 5x3 Linien |
| [Magic Stacks](massive-studios/magic-stacks.md) | Massive Studios | 2026-06-08 | existiert oeffentlich nur als Datenbankzeile |
| [Coins of Anubis](colorful-play/coins-of-anubis.md) | Colorful Play | 2026-07-18 | auf keinem Reviewportal, Stake liefert 403 — Abschnitt *Visuell* ist leer |
| [Valoreel](paperclip-gaming/valoreel.md) | Paperclip Gaming | 2025-11-03 | bonustiime HTTP 410, slotcatalog 404 — Kernmechanik und Bonusnamen fehlen ganz |
| [Bushido Gold](elk-studios/bushido-gold.md) | ELK Studios | 2026-03-24 | reiner Platzhalter, zwei Zahlen aus einer Einzelquelle |
| [Waylanders Cup](valkyrie/waylanders-cup.md) | Valkyrie | 2026-06-19 | reiner Platzhalter; entscheidet zugleich, ob slotcatalog fuer Valkyrie brauchbar ist |
| [Cash Quest](hacksaw/cash-quest.md) | Hacksaw Gaming | — | Optik bereits live erfasst, Mechanik vollstaendig offen — vier Zahlen aus der Spielinfo genuegen (ID 1100) |

### Zugang — die 55 bekannten Hacksaw-gameids

```
https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=<ID>&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123
```

`token` beliebig aendern erzwingt eine frische Sitzung mit vollem Demo-Guthaben. Das ist der
Weg, mehrere Bonusrunden nacheinander zu kaufen. Tastenkuerzel stehen in `_LIVE-PROTOKOLL.md`;
`SHIFT+B` oeffnet das Kaufmenue, `SHIFT+1..4` springt direkt auf eine Bonusrunde.

| ID | Spiel | ID | Spiel | ID | Spiel |
|---|---|---|---|---|---|
| 2711 | [Shadows Inc](hacksaw-gaming/shadows-inc.md) | 2148 | [Eternal Duel](hacksaw/eternal-duel.md) | 1867 | [Chaos Crew 3](hacksaw-gaming/chaos-crew-3.md) |
| 2613 | [Le Sortudo](hacksaw-gaming/le-sortudo.md) | 2143 | [Dark Spiral](hacksaw/dark-spiral.md) | 1834 | [Cash Crooks](hacksaw-gaming/cash-crooks.md) |
| 2481 | [Le Bruno](hacksaw-gaming/le-bruno.md) | 2138 | [Superstar Sevens](hacksaw/superstar-sevens.md) | 1830 | [Le Zeus](hacksaw-gaming/le-zeus.md) |
| 2470 | [Le Hooligan](hacksaw/le-hooligan.md) | 2115 | [Pray for Six](hacksaw/pray-for-six.md) | 1824 | [Miami Mayhem](hacksaw/miami-mayhem.md) |
| 2458 | [Supreme Zeus](hacksaw/supreme-zeus.md) | 2082 | [Dynasty of Death](hacksaw/dynasty-of-death.md) | 1803 | [The Count](hacksaw-gaming/the-count.md) |
| 2408 | [Epic Ze Zeus](hacksaw/epic-ze-zeus.md) | 2062 | [Hot Ross](hacksaw-gaming/hot-ross.md) | 1783 | [Booze Bash](hacksaw-gaming/booze-bash.md) |
| 2395 | [Dead by Noon](hacksaw-gaming/dead-by-noon.md) | 2057 | [Le Fisherman](hacksaw-gaming/le-fisherman.md) | 1744 | [Tiger Legends](hacksaw/tiger-legends.md) |
| 2378 | [Marlin Masters OG](hacksaw-gaming/marlin-masters-og.md) | 2019 | [Circle of Life](hacksaw/circle-of-life.md) | 1732 | [Rad Maxx](hacksaw/rad-maxx.md) |
| 2356 | [Max Win Machine](hacksaw/max-win-machine.md) | 2004 | [Donny and Danny](hacksaw-gaming/donny-and-danny.md) | 1715 | [Fighter Pit](hacksaw-gaming/fighter-pit.md) |
| 2328 | [Nitro Nights](hacksaw-gaming/nitro-nights.md) | 2000 | [Deal With Death](hacksaw-gaming/deal-with-death.md) | 1697 | [Strength of Hercules](hacksaw-gaming/strength-of-hercules.md) |
| 2319 | [Death Becomes You](hacksaw-gaming/death-becomes-you.md) | 1971 | [Toshi Ways Club](hacksaw/toshi-ways-club.md) | 1482 | [Slayers Inc](hacksaw/slayers-inc.md) |
| 2248 | [Minted Mike](hacksaw/minted-mike.md) | 1965 | [Le Santa](hacksaw-gaming/le-santa.md) | 1460 | [Life and Death](hacksaw/life-and-death.md) |
| 2243 | [Sand and Ashes](hacksaw/sand-and-ashes.md) | 1946 | [Jaws of Justice](hacksaw/jaws-of-justice.md) | 1309 | [Le Bandit](hacksaw/le-bandit.md) |
| 2229 | [Le Digger](hacksaw-gaming/le-digger.md) | 1938 | [Spear of Athena](hacksaw/spear-of-athena.md) | 1233 | [RIP City](hacksaw-gaming/rip-city.md) |
| 2213 | [Rise of Fortuna](hacksaw/rise-of-fortuna.md) | 1928 | [Bash Bros](hacksaw/bash-bros.md) | 1140 | [Harvest Wilds](hacksaw-gaming/harvest-wilds.md) |
| 2195 | [Le Bunny](hacksaw/le-bunny.md) | 1924 | [Le Cowboy](hacksaw/le-cowboy.md) | 1100 | [Cash Quest](hacksaw/cash-quest.md) |
| 2190 | [Dusk Princess](hacksaw-gaming/dusk-princess.md) | 1914 | [Sun Princess](hacksaw/sun-princess.md) | 1067 | [Wanted Dead or a Wild](hacksaw/wanted-dead-or-a-wild.md) |
| 2185 | [Epic Bullets & Bounty](hacksaw-gaming/epic-bullets-and-bounty.md) | 1875 | [Stormborn](hacksaw/stormborn.md) |  |  |
| 2166 | [Grug Make Fire](hacksaw/grug-make-fire.md) | 1871 | [Steamrunners](hacksaw-gaming/steamrunners.md) |  |  |

**Nolimit City** laeuft ohne numerische IDs ueber `nolimitcity.com/demo?game=<tableId>`.
Alle 45 Dossiers fuehren ihre tableId im Steckbrief (`FireInTheHole3`, `Mental2`,
`SanQuentin2`, `Outsourced2`, `Disorder`, `TombstoneBegins`, …).

**Paperclip, Valkyrie, Titan, Colorful Play, Massive Studios** sind Stake-exklusiv auf der
Stake Engine und haben **keinen offenen Launcher** — Zugang nur ueber eine Stake-Sitzung mit
Session-Token. Das betrifft 83 Titel, also 33 % des Bestands, darunter die komplette
Prioritaet 2 des Kunden. Fuer die Live-Runde ist das die groesste organisatorische Huerde.

---

## 6. Offene Luecken

### 6.1 Im Katalog selbst

- **Kein dokumentiertes Erscheinungsdatum** bei 6 Titeln. Bei [Cash Quest](hacksaw/cash-quest.md) fehlt es ganz.
  Bei [Harvest Wilds](hacksaw-gaming/harvest-wilds.md), [Bait 'n' Bank](push-gaming/bait-n-bank.md), [Santa's Vault](push-gaming/santas-vault.md),
  [Bill & Coin 2 Dream Drop](relax-gaming/bill-and-coin-2-dream-drop.md) und [World Class Kick Off (Fassung ohne Jackpot)](relax-gaming/world-class-kick-off.md) ist es aus Rezensionsdaten
  oder der Studio-Reihenfolge erschlossen und in der Tabelle oben als Naeherung gefuehrt.
- **Auszahlungsraster unbestimmt** bei 10 Titeln, weil die Quellen sich widersprechen oder
  schweigen: [Bushido Gold](elk-studios/bushido-gold.md), [Cash Quest](hacksaw/cash-quest.md), [Kill Em All](nolimit-city/kill-em-all.md), [Munchies](nolimit-city/munchies.md), [Lazy Knight](paperclip-gaming/lazy-knight.md), [Off the Rails](paperclip-gaming/off-the-rails.md), [Pinball Street](paperclip-gaming/pinball-street.md), [Summer Day](paperclip-gaming/summer-day.md), [Valoreel](paperclip-gaming/valoreel.md), [Waylanders Cup](valkyrie/waylanders-cup.md).
- **Volatilitaet** ist bei 9 Titeln als *unbekannt* gefuehrt, **RTP** bei 2. **Hit Rate**
  gibt es ueberhaupt nur fuer einen Bruchteil des Bestands — sie steht nur bei bigwinboard
  und damit praktisch nur fuer Hacksaw und Nolimit City.
- **Cluster-Staffeln** (welche Clustergroesse zahlt was) fehlen bei fast allen
  Cluster-Titeln ausser Pharaoh's Last Wish. Bei 52 Cluster-Titeln ist das die groesste
  einzelne Zahlenluecke des Index — und sie ist der Grund, warum eine Cluster-Paytable
  nicht aus dem Bestand abgeleitet, sondern live abgelesen werden muss.
- **Paperclip-Paytables** sind bei einem grossen Teil der 57 Titel vollstaendig unbelegt —
  weder bonustiime noch slotcatalog fuehren Symbolwerte. Das ist kein Rechercheversaeumnis,
  sondern eine Eigenschaft der Quellenlage bei Stake-exklusiven Titeln.

### 6.2 Widersprueche, die als solche markiert und nicht aufgeloest sind

Diese stehen so in den Dossiers und sind jeweils mit **einem Blick ins laufende Spiel**
entscheidbar. Sie hier zu sammeln spart den Weg durch 253 Dateien.

| Titel | Widerspruch | Quellen |
|---|---|---|
| [AgroCulture](relax-gaming/agroculture.md) | 2-6-6-6-6-2 ergibt 5.184 statt der belegten 1.024 Ways; nur 2-4-4-4-4-2 geht auf | bigwinboard gegen Katalog |
| [Boomberries](elk-studios/boomberries.md) | 2.500.000x Max Win und kein Bonuskauf gegen 25.000x und fuenf X-iter-Stufen | vegasslotsonline gegen Studioseite |
| [3 Liberty Eagles](push-gaming/3-liberty-eagles.md) | 4.096/46.656 Ways erzwingen rechnerisch 6x4 → 6x6; die Quelle nennt 5x4 | bigwinboard-Zaehlfehler |
| [Langley Street 23](elk-studios/langley-street-23.md) | Raster 5x4 gegen 5x5 | Katalog gegen bigwinboard |
| [Hel's Domain](valkyrie/hels-domain.md) | Raster 6x4 gegen 6x5 | zwei Quellen |
| [Santa's Vault](push-gaming/santas-vault.md) | 5 gegen 50 Gewinnlinien | zwei Quellen |
| [Eggs Marks the Spot](paperclip/eggs-marks-the-spot.md) | Raster 5x3 gegen 5x5 | zwei Quellen |
| [Snake Temple](valkyrie/snake-temple.md) | 5x4 Ways gegen 5x3 Linien | zwei Quellen |
| [Tavern Drop](paperclip/tavern-drop.md) | 15 gegen 20 Linien | zwei Quellen |
| [Red Robin](paperclip/red-robin.md) | 15 gegen 19 Linien, dazu zwei verschiedene Kaufmenues | zwei Quellen |
| [Big Bounty Bandits: 3 Pots](peter-and-sons/big-bounty-bandits-3-pots.md) | RTP 96,10 gegen 96,47 % | zwei Quellen |
| [Borrowed Time](paperclip-gaming/borrowed-time.md) | RTP 96,02 gegen 96,53 % | zwei Quellen |
| [Big Stack Nutcrack](print-studios/big-stack-nutcrack.md) | RTP 96,22 gegen 96,27 % | zwei Quellen |
| [Greedy Alice 2: Bigger Bites](peter-and-sons/greedy-alice-2-bigger-bites.md) | drei verschiedene RTP-Angaben in drei Quellen | drei Quellen |
| [Manor Gray](paperclip-gaming/manor-gray.md) | zweite Bonusrunde heisst im Kaufmenue *Nocturne Bonus*, im Katalog *Super Bonus* | Katalog gegen Kaufmenue |
| [Monkey Bay](titan-gaming/monkey-bay.md) | Cluster ab 8 verbundenen Symbolen gegen *Pay Anywhere* | bonustiime gegen Katalog |
| [Red Strike](valkyrie/red-strike.md) | 500.000x ist vermutlich die Multiplikatordecke, nicht der Max Win (50.000x) | slotcatalog gegen bonustiime |
| [Oxygen 3](elk-studios/oxygen-3.md) | Einsatzobergrenze 10 waere ein Zehntel der ELK-Norm | Einzelquelle |
| [Motor Ways](paperclip-gaming/motor-ways.md) | Volatilitaet hoch gegen mittel | bonustiime gegen slotcatalog |

### 6.3 Ein Datumsproblem, das der Index selbst aufgedeckt hat

Die Hacksaw-gameid steigt mit dem Erscheinungsdatum. Ueber alle 53 Titel mit ID **und**
Datum stehen **92 %** aller Paare in derselben Reihenfolge — die ID ist damit ein
unabhaengiger Pruefstein fuer die Datumsangaben, und die Ausreisser sind zaehlbar. Drei
Titel tragen den Loewenanteil der Abweichungen:

| Titel | ID | Datum im Dossier | Datum laut ID-Nachbarn | Bewertung |
|---|---:|---|---|---|
| [Cash Crooks](hacksaw-gaming/cash-crooks.md) | 1834 | 2026-08-13 | **ca. 2025-09** | liegt zwischen 1830 Le Zeus (2025-09-11) und 1867 Chaos Crew 3 (2025-09-25). Klarster Fehler des Bestands, 35 Inversionen. |
| [Grug Make Fire](hacksaw/grug-make-fire.md) | 2166 | 2026-07-09 | **ca. 2026-03/04** | liegt zwischen 2148 Eternal Duel (2026-03-12) und 2185 Epic Bullets (2026-04-01). |
| [Minted Mike](hacksaw/minted-mike.md) | 2248 | 2026-08-27 | **ca. 2026-05** | liegt zwischen 2234 Power of Ten (2026-04-16) und 2319 Death Becomes You (2026-06-25). |

Alle drei tragen im Dossier ein Datum, das die Quelle als TBC oder erschlossen fuehrt. Die
ID ist in diesen Faellen das staerkere Signal. **Nicht** korrigiert — hier nur vermerkt,
weil eine Korrektur ohne zweite Quelle wieder nur eine Schaetzung waere.

### 6.4 Was dieser Index bewusst nicht enthaelt

- **Keine visuellen Befunde.** Die stehen in `references/art/_evidence/` und entstehen in
  der Live-Runde, nicht aus Reviewtexten. Die Abschnitte *Visuell* in den Dossiers sind
  ausdruecklich als schwach gekennzeichnet und teils leer statt geraten.
- **Keine Bewertung.** Der Index ordnet und zaehlt; welche Mechanik fuer den naechsten
  eigenen Titel taugt, entscheidet sich am Asset-Aufwand, und der ist erst nach der
  Live-Runde bezifferbar.
- **Die elf `CLONE-SPEC.md`-Dateien** in `fruit-party/`, `gates-of-olympus-1000/`,
  `sugar-rush-1000/` und den uebrigen Einzelordnern sind Pragmatic-Nachbauspezifikationen
  aus einem anderen Arbeitsgang. Sie sind hier **nicht** mitgezaehlt, weil sie eine andere
  Struktur haben und einen anderen Zweck erfuellen.

---

## 7. Wo was liegt

| Pfad | Inhalt |
|---|---|
| `references/games/<anbieter>/<spiel>.md` | die 253 Einzeldossiers |
| `references/games/_catalog/` | Rohkataloge je Anbietergruppe, aus denen die Dossiers entstanden |
| `references/games/00-DATENBANK.md` | die aeltere Live-Tabelle mit Stil-Familien und Regelstand |
| `references/games/_LIVE-PROTOKOLL.md` | Ablauf und Tastenkuerzel fuer die Live-Analyse |
| `references/art/_evidence/` | die gemessenen visuellen Befunde — `kohaesion.md`, `hacksaw-live.md`, `zustand-hacksaw-live.md`, `paperclip-motorways.md` |

