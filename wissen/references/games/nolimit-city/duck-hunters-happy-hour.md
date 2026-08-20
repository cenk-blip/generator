# Duck Hunters: Happy Hour — Nolimit City, 2026-01-13

Demo seit 2026-01-12. tableId `DuckHuntersHappyHour`.
Demo: `https://nolimitcity.com/demo?game=DuckHuntersHappyHour`

Untermarke **Nolimit Labs** — die kleine Linie mit reduziertem Format
(`_catalog/nolimit.md` §Sub-Marken).

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **4-5-6-6-5-4**, 6 Walzen, Rautenform | `[BELEGT]` bigwinboard + NLC-Datenbank |
| Auszahlung | **Scatter Pays** — 8 oder mehr gleiche Symbole irgendwo im Feld | `[BELEGT]` bigwinboard |
| RTP | 96,07 % / 94,04 % / 92,07 % | `[BELEGT]` bigwinboard |
| Volatilität | hoch, 10/10; Varianzindex 19,35 | `[BELEGT]` bigwinboard |
| Max Win | 33.333× | `[BELEGT]` NLC-Datenbank |
| Trefferquote | 16,66 % | `[BELEGT]` NLC-Datenbank |
| Freispielfrequenz | rund 1 zu 220 | `[BELEGT]` bigwinboard |
| Einsatzspanne | 0,20 – 100 | `[BELEGT]` bigwinboard |

**33.333×** ist eine gesetzte Schnapszahl, kein gerundeter Wert. Nolimit macht das
systematisch (19.999, 20.066, 11.111, 12.345, 44.444 — `_catalog/nolimit.md` §Spannweiten).

Trefferquote 16,66 % ist die **niedrigste** in dieser ganzen Gruppe von 30 Spielen.

### Kaufmenü `[BELEGT]` bigwinboard

| Typ | Position | Preis |
|---|---|---|
| Booster | Bonus Booster (5-fache Trigger-Chance) | 2× |
| Booster | Day 8 Spins | 10× |
| Booster | Day 64 Spins | 90× |
| Booster | Happy Hour Spins (Bomben auf der Mittelwalze garantiert) | **3.000×** |
| Buy | Duck Hunt Spins | 70× |
| Buy | Hawk Eye Spins | 200× |
| Buy | Big Game Spins | 600× |
| Buy | Lucky Draw | 235× |

**3.000×** für Happy Hour Spins ist der höchste Kaufpreis in der gesamten Gruppe von 30
Spielen. Zum Vergleich: Hacksaws teuerste Position liegt bei 1.000×, Paperclips bei 1.000×.

Die Booster-Namen *Day 8* und *Day 64* sind Potenzstufen — 8 und 64 sind 2³ und 2⁶. Das ist
kein Zufall, sondern verweist auf die Verdopplungsmechanik (siehe unten).

## Mechanik

**Der eine Kniff: Multiplikatoren kleben an Positionen, nicht an Symbolen.**

Wird eine Position durch einen Gewinn geräumt, bekommt **diese Position** einen Multiplikator
von ×2. Gewinnt dieselbe Position erneut, **verdoppelt** sich ihr Wert. Obergrenze **×8.192**.
`[BELEGT]` bigwinboard.

8.192 ist 2¹³ — die Position kann also dreizehnmal verdoppelt werden.

Warum das strukturell anders ist als alles andere in dieser Gruppe: bei Hacksaw, Paperclip und
den übrigen Nolimit-Titeln hängt der Multiplikator an einem **Symbol** oder an einer **Runde**.
Hier hängt er am **Ort**. Das Brett entwickelt über die Kaskadenkette ein Gedächtnis — eine
Landkarte aus heißen und kalten Feldern.

Für den Spieler heißt das: er verfolgt nicht einen Zähler, sondern **liest ein Feld**. Für die
Mathematik heißt es: die Auszahlung hängt von der räumlichen Verteilung der Treffer ab, nicht
nur von ihrer Zahl. Das ist derselbe Gedanke wie Hacksaws 2×2-Cursed-Cluster und Paperclips
nach oben feuernder Kanone — **räumliche Auswertung**, hier in der ausgebautesten Form.

Weitere Bausteine `[BELEGT]` bigwinboard:
- **xWays** verwandeln sich in reguläre Symbole und erhöhen Multiplikatoren um ×2, ×4 oder ×8.
- **Infectious xWays** breiten passende Symbole über mehrere Walzen aus.
- **Bomben** räumen angrenzende zahlende Symbole, **verdoppeln die betroffenen Multiplikatoren**
  und decken Zufallssymbole auf.

Die Bombe ist das Werkzeug, mit dem der Spieler die Landkarte aktiv formt statt sie nur zu
erleiden.

## Bonusrunden

Drei Stufen, gestaffelt über **Spinzahl** und **Zahl der Upgrades**.

### Duck Hunt Spins — 3 Scatter, **7** Spins, **1** Upgrade, Kauf 70×
### Hawk Eye Spins — 4 Scatter, **8** Spins, **2** Upgrades, Kauf 200×
### Big Game Spins — 5 Scatter, **10** Spins, **alle 3** Upgrades, Kauf 600×

Die drei Upgrades `[BELEGT]` `_catalog/nolimit.md` §13:
1. **Upgraded Bomb** — keine Mid-Pay-Symbole mehr
2. **Upgraded xWays** — werden zu Infectious xWays
3. **Extra +2 Shots** statt +1

**Das ist die sauberste Bonusarchitektur in der ganzen Gruppe.** Statt drei verschiedene Runden
zu bauen, gibt es **eine** Runde und **drei Schalter**. Die Stufen bestimmen, wie viele Schalter
umgelegt sind. Bei Stufe 1 wird der eine Upgrade **zufällig** gezogen — damit hat die
Basisstufe drei Spielarten statt einer.

Für einen Ein-Mann-Betrieb ist das die wichtigste übertragbare Struktur des ganzen Dossiers:
**eine Runde, n unabhängige Modifikatoren, Stufen = Anzahl aktiver Modifikatoren.** Kosten:
eine Runde plus n kleine Regeln. Ertrag: 2ⁿ Spielarten und eine glaubwürdige Bonusliste.

## Paytable

`[BELEGT]` bigwinboard.

| Rang | Symbole | Werte |
|---|---|---|
| Low | Dosen, Flaschen, Cocktails, Eier | 0,1× – 0,3× bei 8–9 Symbolen |
| High | **vier Figurentypen** | 1× – 5× bei 12+ Symbolen |
| High (Spitze) | dieselben | bis 5× |
| Wild | ersetzt zahlende Symbole | unbekannt |

Bei Scatter-Pays sind die Werte naturgemäß niedrig, weil 8 Symbole schon zahlen. Die
Größenordnung 0,1× bis 5× gegen 33.333× Decke zeigt, dass **alles** aus den
Positionsmultiplikatoren kommt — bei ×8.192 pro Position ist das rechnerisch stimmig.

## Thema und Welt

**Hinterhof-Grillfest mit Bier.** `[BELEGT]` bigwinboard: „backyard" mit BBQ und eiskalten
Getränken, Americana, „good 'ol boy"-Anspielungen, Partystimmung.

Der Titel ist ein Ableger von *Duck Hunters* (Nolimit Labs) und verlegt das Jagdthema vom
Feld in den Garten. *Happy Hour* ist die Bar-Stunde mit günstigen Getränken — daher Dosen,
Flaschen und Cocktails als Low-Symbole.

Bonusnamen: *Duck Hunt* → *Hawk Eye* → *Big Game*. Steigerung über die Größe der Beute:
Ente → Habichtsauge (Zielgenauigkeit) → Großwild. Booster: *Day 8*, *Day 64*, *Happy Hour*.

Objekte: Bierdosen, Flaschen, Cocktails, Eier, Enten, vier Figuren, Bomben, Gewehre.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Review-Text von bigwinboard, nicht aus dem laufenden Spiel.**

- **Register** `[BELEGT]` locker, festlich, „casual good-time atmosphere". Keine der düsteren
  Nolimit-Register (vgl. *Blood Diamond*, *Tanked*).
- **Kulturelle Verortung** Americana, Südstaaten-Hinterhof. `[BELEGT]`
- **Palette** unbekannt. Nicht gemessen.
- **Medium, Linie, Rahmen, Walzenfeld, Logo, Textur** unbekannt.
- **Layout** Das Raster ist eine **Raute** (4-5-6-6-5-4). Zusammen mit *True Grit Redemption 2*
  (2-3-4-4-3-2) ist das die zweite Rautenform in dieser Gruppe. Nolimit baut offenbar
  regelmäßig nicht-rechteckige Gitter — eine Rahmenaufgabe, die bei Hacksaw und Paperclip nie
  vorkommt.

## QUELLEN

- bigwinboard.com/duck-hunters-happy-hour-nolimit-city-slot-review/ (2026-01-07) — Raster,
  Scatter-Pays, RTP-Stufen, Volatilität, Max Win, Freispielfrequenz, Einsatzspanne,
  Positionsmultiplikator bis ×8.192, alle drei Runden, alle Booster- und Buy-Preise,
  Paytable-Spannen, Themenbeschreibung
- `references/games/_catalog/nolimit.md` §13 — tableId, die drei Upgrades im Wortlaut,
  Trefferquote, Varianzindex, Sub-Marke Labs

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Die Multiplikator-Landkarte.** Wie werden Positionswerte angezeigt — Zahl in der Zelle,
   Farbcodierung, Helligkeit? Bei 30 Positionen und Werten von ×2 bis ×8.192 ist das ein
   Lesbarkeitsproblem ersten Ranges. **Das ist die zentrale Frage dieses Titels**, weil die
   ganze Mechanik daran hängt, dass der Spieler das Feld liest.
2. **Verdopplungsanimation.** Wie wird gezeigt, dass ein Feld von ×64 auf ×128 springt?
3. **Rautenraster im Rahmen.** Läuft der Rahmen der Rautenform nach? Vergleich mit
   *True Grit Redemption 2*, das eine andere Raute hat — verwendet Nolimit dieselbe Lösung?
4. **Bomben-Wirkung.** Sie räumt, verdoppelt und deckt auf — drei Wirkungen in einer
   Animation. Wie wird das lesbar gemacht?
5. **Booster-Menü gegen Buy-Menü** — acht Positionen, davon eine bei 3.000×. Wie stellt
   Nolimit einen so teuren Kauf dar? Gegen `kaufmenue-konvention.md` halten.
6. **Zufälliger Upgrade in Stufe 1** — wird er vor der Runde gezogen und gezeigt, oder
   erscheint er unterwegs? Das entscheidet, ob die Runde einen eigenen Eröffnungsmoment hat.
7. **Trennung Welt-/Bedien-Assets bei Nolimit** — offen, siehe `_catalog/nolimit.md`.
8. **Paytable vollständig** aus der In-Game-Infoseite; bigwinboard gibt nur Spannen.
