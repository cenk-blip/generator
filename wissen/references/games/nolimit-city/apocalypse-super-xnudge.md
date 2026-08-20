# Apocalypse Super xNudge — Nolimit City, 2024-07-23

Demo seit 2024-07-15. tableId `Apocalypse`.
Demo: `https://nolimitcity.com/demo?game=Apocalypse`

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 6×4 (4-4-4-4-4-4) | `[BELEGT]` bigwinboard + NLC-Datenbank |
| Auszahlung | **4.096 Ways** | `[BELEGT]` bigwinboard |
| RTP | 96,03 % / 94,01 % / 92,08 % / 87,01 % | `[BELEGT]` bigwinboard |
| Volatilität | **Extreme, 10/10**; Varianzindex 24,28 | `[BELEGT]` bigwinboard |
| Max Win | 20.000× | `[BELEGT]` NLC-Datenbank |
| Trefferquote | 25,12 % | `[BELEGT]` NLC-Datenbank |
| Freispielfrequenz | 1 zu 250 | `[BELEGT]` bigwinboard |
| Einsatzspanne | 0,20 – 100 | `[BELEGT]` bigwinboard |

### Kaufmenü `[BELEGT]` bigwinboard

| Typ | Position | Preis |
|---|---|---|
| Booster | xBet (+50 % Einsatz, 3-fache Trigger-Chance) | +50 % |
| Booster | Super xNudge Feature Spin (1 Spin, 2 garantierte Super xNudges) | 50× |
| Buy | Carnage Spins | 80× |
| Buy | Doomsday Spins | 500× |
| Buy | Cataclysm Spins | **2.000×** |
| Buy | Lucky Draw (50 % / 40 % / 10 %) | **444×** |

Der **Lucky Draw mit offengelegter Verteilung 50/40/10** ist bemerkenswert: Nolimit nennt die
Wahrscheinlichkeiten, mit denen der Zufallskauf die drei Stufen trifft. Paperclip fährt
denselben Mechanismus als „Mystery Bonus" mit identischer 50/40/10-Verteilung
(`_catalog/paperclip.md` §1.3) — **derselbe Mathe-Baustein in zwei Häusern**.

**444×** ist wieder eine Schnapszahl statt eines gerundeten Preises.

## Mechanik

**Der eine Kniff: ein Wild, das nur zu zweit funktioniert.**

Das **Super xNudge Wild** landet ausschließlich auf **Walze 3 und 4**. Es aktiviert sich nur,
wenn **beide** auf **derselben Reihe** liegen. Dann fallen beide zur untersten Position — und
bekommen **+1 Multiplikator je Schritt**. Danach expandieren sie über die ganze Walze.
Obergrenze **×8**. `[BELEGT]` bigwinboard.

Dazu die reguläre Variante: **xNudge Wilds** auf Walze 2 bis 5, die nach unten rutschen und
je Schritt +1 bekommen. `[BELEGT]` bigwinboard.

Warum das der Kniff ist: die Bedingung ist **räumlich und paarweise**. Zwei Symbole, zwei
festgelegte Walzen, eine gemeinsame Reihe. Der Spieler sieht ein Super xNudge auf Walze 3
landen und weiß sofort, was er auf Walze 4 braucht — **auf welcher Reihe**, nicht nur ob.

Das erzeugt einen präzisen Erwartungsmoment, der auf eine einzige Zelle zeigt. Es ist derselbe
Gedanke wie bei Hacksaws 2×2-Formation und Duck Hunters' Positionsmultiplikatoren:
**räumliche Auswertung schlägt Mengenauswertung**, weil sie ein sichtbares Ziel erzeugt.

Der Multiplikator ist bei ×8 gedeckelt — bei 4 Reihen sind maximal 3 Schritte plus Startwert
möglich, für **zwei** Wilds also bis ×8 gemeinsam. Die Grenze ist also nicht willkürlich
gesetzt, sondern folgt aus der Rastergeometrie. Sauber gebaut.

## Bonusrunden

Drei Stufen über 3, 4 und 5 Scatter. Die ersten beiden sind **zweigeteilt**:

### Carnage Spins — 3 Scatter, Kauf 80×
- **Hoarding-Phase**: 3 Spins, die sich bei **jedem neuen Wertsymbol auf 3 zurücksetzen**
- **Feasting-Phase**: 5 Spins

`[BELEGT]` bigwinboard.

### Doomsday Spins — 4 Scatter, Kauf 500×
Gleiche Struktur, **Feasting-Phase hat 10 Spins** statt 5. `[BELEGT]` bigwinboard.

### Cataclysm Spins — 5 Scatter, Kauf 2.000×
In der Feasting-Phase erscheinen **nur noch persistente Figurensymbole**. `[BELEGT]` bigwinboard.

**Die Zweiteilung ist die verwertbare Struktur.** Phase 1 sammelt (Hold & Win mit
zurücksetzendem Zähler), Phase 2 verwertet (feste Spinzahl, das Gesammelte wirkt). Das trennt
zwei Spannungsarten sauber: erst „bitte noch eins", dann „jetzt zahlt es".

Hacksaw und Paperclip bauen ihre Runden **einphasig**. Nolimit ist im Bestand das einzige Haus
mit einer belegten Zweiphasen-Runde. Für die Kalibrierung ist das interessant, weil es die
Rundenlänge in zwei unabhängig einstellbare Teile zerlegt.

## Paytable

`[BELEGT]` bigwinboard, 6er-Werte.

| Rang | Symbole | 6 gleiche |
|---|---|---|
| High | **Creator, Triplet, Cutter, Licker, Crawler** | 1× – 2,5× |
| Low | Armbrüste, Gasmasken, Verbandskästen, Benzinkanister, Konservendosen | 0,4× – 0,8× |

Fünf High, fünf Low. Die High-Symbole sind **benannte Figuren mit eigener Funktion**:
`[BELEGT]` bigwinboard

| Figur | Wirkung |
|---|---|
| **Creator** | erzeugt neue Symbole |
| **Triplet** | wertet 3 auf |
| **Cutter** | multipliziert mit 2 |
| **Licker** | addiert das höchste |
| **Crawler** | sammelt alles ein |

**Das ist der zweite große Befund des Titels.** Die Premium-Symbole sind nicht nur Wertträger,
sondern **Modifikatoren mit je eigener Regel**. Ein Symbolsatz erfüllt zwei Aufgaben: Paytable
und Feature-Vokabular. Das spart fünf Sonder-Assets.

Die Werte selbst sind extrem klein — 1× bis 2,5× für sechs gleiche bei 4.096 Ways. Bei 20.000×
Decke heißt das: die Ways-Menge und die Modifikatorketten tragen alles, die Einzelwerte nichts.

## Thema und Welt

**Postnuklear.** `[BELEGT]` bigwinboard: „a post-nuclear playground filled with crazed
delinquents", radioaktive Bildsprache, „broken-down world, burning cars, busted-up buildings".

Objekte: Armbrüste, Gasmasken, Verbandskästen, Benzinkanister, Konservendosen — das
vollständige Endzeit-Inventar, und alle fünf sind **Überlebensgegenstände**. Das ist ein
geschlossenes Vokabular, kein zusammengewürfeltes.

Figuren: Creator, Triplet, Cutter, Licker, Crawler — Mutantennamen nach ihrer Funktion.

Bonusnamen: *Carnage* → *Doomsday* → *Cataclysm*. Gemetzel → Weltuntergang → Kataklysmus.
Wieder eine echte Steigerungsreihe. *Carnage* verwendet Nolimit auch in *Tanked* — die
Namen wandern zwischen Titeln.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Review-Text von bigwinboard, nicht aus dem laufenden Spiel.**

- **Ort** `[BELEGT]` zerstörte Welt, brennende Autos, kaputte Gebäude.
- **Register** „crazed delinquents" — also die komische, überdrehte Lesart der Endzeit, nicht
  die ernste. Damit fällt der Titel ins selbe Register wie *Duck Hunters*, nicht wie
  *Blood Diamond*.
- **Palette** unbekannt. Bei radioaktiver Bildsprache ist ein Giftgrün-Akzent wahrscheinlich —
  nicht gemessen.
- **Medium, Linie, Rahmen, Walzenfeld, Logo, Textur** unbekannt.

## QUELLEN

- bigwinboard.com/apocalypse-nolimit-city-slot-review/ — Raster, Ways, RTP-Stufen,
  Volatilität, Max Win, Freispielfrequenz, Einsatzspanne, Super-xNudge-Bedingung,
  **vollständige Paytable mit Symbolnamen und Werten**, die fünf Figurenfunktionen,
  alle drei Runden mit Phasenstruktur, alle Booster- und Buy-Preise inkl. Lucky-Draw-Verteilung,
  Themenbeschreibung
- `references/games/_catalog/nolimit.md` §45 — tableId, Trefferquote, Varianzindex,
  geschützte Bauteile xBet® und xNudge®
- `references/games/_catalog/paperclip.md` §1.3 — dieselbe 50/40/10-Verteilung bei Paperclip

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Die Paarbedingung sichtbar machen.** Landet ein Super xNudge auf Walze 3, muss der Spieler
   erkennen, **welche Reihe** er auf Walze 4 braucht. Wird die Reihe markiert? Leuchtet sie?
   **Das ist die entscheidende Messung dieses Titels** — ohne diese Anzeige ist der Kniff
   verschenkt, mit ihr ist er der beste Erwartungsmoment im Bestand.
2. **Der Nudge selbst.** Zwei Wilds fallen gleichzeitig nach unten, zählen dabei hoch,
   expandieren dann. Drei Bewegungen in einer Sequenz — Timing und Tonfolge messen.
   Gegen `references/feel/` halten.
3. **Zweiphasige Runde.** Wie wird der Übergang von Hoarding zu Feasting inszeniert? Ein
   Phasenwechsel innerhalb einer Bonusrunde ist ein eigener dramaturgischer Moment und kommt
   sonst im Bestand nicht vor.
4. **Die fünf Figuren als Doppelrolle.** Sie sind Premium-Symbol **und** Modifikator. Wird
   ihre Funktion am Symbol angezeigt, oder muss der Spieler sie lernen? Fünf Regeln sind viel.
5. **Persistente Figurensymbole in Cataclysm** — wie sieht ein Feld aus, auf dem nur noch
   Figuren liegen?
6. **Lucky Draw 50/40/10** — wie wird die Ziehung dargestellt? Nolimit legt die Verteilung
   offen; das ist eine Vertrauensgeste, die auch gezeigt werden will.
7. **Palette messen**, besonders ob es einen Giftgrün-Akzent gibt und wie breit die
   Farbfamilie ist.
