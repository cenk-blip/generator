# True Grit Redemption 2 — Nolimit City, 2026-05-26

Demo seit 2026-05-19. tableId `TrueGrit2`.
Demo: `https://nolimitcity.com/demo?game=TrueGrit2`

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **6×4 mit 6 gesperrten Boxen**, Startform 2-3-4-4-3-2 | `[BELEGT]` bigwinboard + NLC-Datenbank |
| Auszahlung | **576 Ways** zum Start, wächst beim Öffnen der Boxen und bei Splits | `[BELEGT]` bigwinboard |
| RTP | 96,07 % / 94,04 % / 92,03 % | `[BELEGT]` bigwinboard |
| Volatilität | **extrem, 10/10**; Varianzindex 19,27 | `[BELEGT]` bigwinboard |
| Max Win | 34.000× | `[BELEGT]` NLC-Datenbank |
| Trefferquote | 22,81 % | `[BELEGT]` NLC-Datenbank |
| Freispielfrequenz | 1 zu 246 | `[BELEGT]` bigwinboard |
| Max-Win-Chance | rund 1 zu 21 Mio. Spins | `[BELEGT]` bigwinboard |
| Einsatzspanne | **0,20 – 100** | `[BELEGT]` bigwinboard |

Nolimit veröffentlicht als einziges der vier Häuser in dieser Gruppe die
**Max-Win-Wahrscheinlichkeit**. 1 zu 21 Mio. bei 34.000× ist eine direkt verwertbare
Kalibrierung für den Schwanz eines eigenen Modells (vgl. `references/math/`).

### Kaufmenü `[BELEGT]` bigwinboard

Nolimit trennt **Booster** (billige Aufwertungen des laufenden Spiels) von **Bonus Buys**
(direkter Einstieg in eine Runde). Das ist der wichtigste Unterschied zu Hacksaw und Paperclip,
die alles in ein Menü legen.

| Typ | Position | Preis |
|---|---|---|
| Booster | Bonus Booster (Scatter-Garantie) | 1,5× |
| Booster | Gritty Spins (globaler Multiplikator ×5 garantiert) | 7,5× |
| Booster | Grittier Spins (×20 garantiert) | 30× |
| Booster | Grittiest Spins (×500 garantiert) | **1.869×** |
| Buy | Reckoning Spins | 66× |
| Buy | Vengeance Spins | 239× |
| Buy | Redemption Spins | 669× |
| Buy | Lucky Draw | 260× |

**Die Preise sind krumm.** 66, 239, 669, 260, 1.869 — kein einziger runder Wert. Hacksaw
rundet immer (80/100/200/300), Paperclip hat eine feste Hausliste (100/300/500). Nolimit
rechnet den Preis offenbar direkt aus dem Erwartungswert und rundet nicht.

**1.869×** ist außerdem eine Jahreszahl — der Wilde Westen. Der Preis ist ein Themenwitz.
Das ist übertragbar und kostet nichts.

## Mechanik

**Das Raster ist teilweise verschlossen.** Von den 24 Positionen eines 6×4-Gitters sind
**6 als Boxen gesperrt**; übrig bleibt die Rautenform 2-3-4-4-3-2 mit 576 Ways. Boxen öffnen
sich im Lauf des Spiels und erhöhen die Ways. `[BELEGT]` bigwinboard.

**Enhancer Reel.** Über dem Gitter läuft eine **zusätzliche Walze**, die Spezialsymbole in
die Lawinen einwirft. `[BELEGT]` bigwinboard.
Diese Randfläche über dem Raster ist ein Nolimit-Markenzeichen — dieselbe Bauform in
*Punk Rocker 3* (Enhancer Train), *Home of the Brave* (Förderband), *Bangkok Hilton* und
*San Quentin Manhunt* (Enhancer Cells). `_catalog/nolimit.md` §Offene Punkte nennt diese
Rahmenflächen ausdrücklich als **die eigentliche Layout-Aufgabe beim Nachbau**.

**Der eine Kniff: der globale Multiplikator wird vererbt.**
Ein globaler Multiplikator startet bei ×1 und steigt nach **jedem** Gewinn. Neu einfallende
Symbole **erben den aktuellen Stand**. `[BELEGT]` bigwinboard + `_catalog/nolimit.md` §5.

Der Unterschied zu einem normalen Kaskadenmultiplikator: dort multipliziert der Zähler den
Gesamtgewinn am Ende. Hier hängt der Wert **an den Symbolen selbst**, und damit trägt jedes
neu eingefallene Symbol den Stand mit sich. Das macht die spätere Lawine strukturell wertvoller
als die frühere — und es erlaubt, dass verschiedene Symbole auf demselben Brett
**verschiedene** Multiplikatoren tragen.

**Feature-Vokabular** (alle `[BELEGT]` `_catalog/nolimit.md` §5): Enhancer Reel,
Symbol Multipliers, xBomb, xSplit, xWays, Toxic xWays, Infectious xWays, xWild,
Redemption Girl (Wild), Reckoning Girl, the Hunter (×50), Rat (×1–×5),
Rat King (×15/×20/×25), Extra Spins.

**Das ist der eigentliche Nolimit-Befund:** die Mechaniken sind **markenrechtlich benannt und
über Titel hinweg wiederverwendet** (xWays®, xNudge®, xSplit®, xBomb®, xTra™). Nolimit baut
keine Mechanik pro Spiel, sondern einen **Baukasten mit Eigennamen** und setzt pro Titel eine
Auswahl daraus zusammen. Für den Kunden ist das die dritte Variante des Wiederverwendungs-
Modells — nach Hacksaws Bonusgerüst und Paperclips Preisliste.

## Bonusrunden

### Reckoning Spins — 3 Scatter, **7** Spins, Kauf 66×
Der globale Multiplikator und die geöffneten Boxen **bleiben** über die Runde.
`[BELEGT]` `_catalog/nolimit.md` §5.

### Vengeance Spins — 4 Scatter, **10** Spins, Kauf 239×
Zusätzlich öffnen sich die Boxen der **zwei rechten Walzen**; Infectious xWays kann im
Enhancer Reel erscheinen. `[BELEGT]` `_catalog/nolimit.md` §5.

### Redemption Spins — 5 Scatter, **12** Spins, Kauf 669×
**Alle Boxen offen.** `[BELEGT]` `_catalog/nolimit.md` §5.

Nolimit staffelt damit **beides**: Spinzahl (7/10/12) **und** Startzustand (Boxen). Hacksaw
staffelt meist nur den Startzustand bei fester Spinzahl, Paperclip nur die Startposition.
Nolimit ist die einzige der drei Häuser, die die Rundenlänge mitvariiert.

### Extra Spins
Eine Option, die Runde gegen Zahlung fortzusetzen — Multiplikator und geöffnete Boxen bleiben
erhalten. `[BELEGT]` bigwinboard.
Das ist ein eigener Verkaufsmoment **innerhalb** der Runde und kommt bei Hacksaw und Paperclip
nicht vor.

## Paytable

**Unbekannt** im Detail. bigwinboard führt für diesen Titel keine Symbolwerte.
Belegt sind nur die Sondermultiplikatoren:

| Symbol | Wert |
|---|---|
| the Hunter | ×50 |
| Rat | ×1 – ×5 |
| Rat King | ×15 / ×20 / ×25 |

## Thema und Welt

Wilder Westen, **15 Jahre nach dem ersten Teil**. `[BELEGT]` bigwinboard.

Ort: **verschneite, kalte Gegend an einem Holzfort.** `[BELEGT]` bigwinboard.
Das ist bemerkenswert — der Vorgänger spielt in der Wüste. Ein Sequel, das dasselbe Genre
in eine andere Jahreszeit und Landschaft verlegt, bekommt ein völlig neues Kunstpaket bei
gleichem Vokabular. **Für einen Themengenerator ist das eine billige Achse: Genre halten,
Klima wechseln.**

Figuren: Redemption Girl, Reckoning Girl, the Hunter, Ratten, Rattenkönig.

Bonusnamen: *Reckoning* → *Vengeance* → *Redemption*. Eine echte Steigerungserzählung
(Abrechnung → Rache → Erlösung), nicht nur eine Wortleiter. `_catalog/nolimit.md` weist genau
das als den konkret übertragbaren Baustein aus: **pro Thema drei Namen finden, die eine
Steigerung erzählen.**

## Visuell — soweit aus Bildern erkennbar

**Quelle: Review-Text von bigwinboard, nicht aus dem laufenden Spiel.**

- **Ort** verschneite Kälte, Holzfort. `[BELEGT]`
- **Figurenzeichnung** `[BELEGT]` **„cartoonish"** — und ausdrücklich als Gegengewicht zur
  düsteren Western-Stimmung beschrieben. Nolimit setzt also bewusst eine **komische
  Figurenzeichnung gegen einen ernsten Schauplatz**. Das ist eine benennbare Entwurfsregel
  und erklärt, warum Nolimit-Titel trotz drastischer Themen nicht abstoßend wirken.
- **Palette** unbekannt. Bei Schnee wahrscheinlich hell und entsättigt — nicht gemessen.
- **Rahmen, Walzenfeld, Logo, Textur** unbekannt.
- **Layout** Der Enhancer Reel über dem Gitter und die 6 gesperrten Boxen im Gitter sind beide
  sichtbare Strukturelemente. Das Raster ist **nicht rechteckig** — die Rautenform 2-3-4-4-3-2
  muss im Rahmen aufgehen.

## QUELLEN

- bigwinboard.com/true-grit-2-nolimit-city-slot-review/ (2026-05-19) — Raster, Ways, RTP-Stufen,
  Volatilität, Max Win, Trefferquote, Freispielfrequenz, Max-Win-Chance, Einsatzspanne,
  alle Trigger und Spinzahlen, alle Booster- und Buy-Preise, Ort und Figurenzeichnung
- `references/games/_catalog/nolimit.md` §5 — tableId, vollständiges Feature-Vokabular,
  Rundendetails, Einordnung der Enhancer-Randflächen

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Der Enhancer Reel als Layoutteil.** Wie hoch ist er im Verhältnis zum Gitter, wie ist er
   gerahmt, gehört er optisch zum Walzenfeld oder ist er abgesetzt? Das ist nach
   `_catalog/nolimit.md` die zentrale Nolimit-Layoutaufgabe und an keinem Textmaterial zu klären.
2. **Die 6 gesperrten Boxen.** Wie sehen sie geschlossen aus, wie öffnen sie sich? Ein
   nicht-rechteckiges Raster ist eine Rahmenaufgabe — läuft der Rahmen der Rautenform nach
   oder bleibt er rechteckig mit sichtbaren Blindfeldern?
3. **Vererbter globaler Multiplikator.** Wo steht der Zähler? Und: tragen die Symbole ihre
   geerbten Werte sichtbar (Zahl am Symbol) oder nur rechnerisch? Das ist der Unterschied
   zwischen lesbarer und unlesbarer Mechanik.
4. **Trennung Welt-Assets / Bedien-Assets bei Nolimit.** Bei Hacksaw belegt
   (`hacksaw-live.md` §1), bei Nolimit offen. Spin-Button, Einsatzleiste, Menü mit einem
   zweiten Nolimit-Titel vergleichen.
5. **Booster-Menü gegen Buy-Menü.** Zwei getrennte Ansichten — wie sind sie aufgebaut, wie
   wechselt man, wie werden acht Preise dargestellt? Gegen `kaufmenue-konvention.md` halten.
6. **„Cartoonish gegen bleak" verifizieren.** Wie weit geht die komische Zeichnung? Betrifft
   sie nur die Figuren oder auch Objekte und Hintergrund?
7. **Paytable** aus der In-Game-Infoseite — für diesen Titel liegt sie in keiner Textquelle vor.
8. **Vergleich mit True Grit Redemption 1** (Wüste gegen Schnee). Zeigt, was ein
   Klimawechsel an Assets kostet.
