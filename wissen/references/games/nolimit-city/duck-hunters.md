# Duck Hunters — Nolimit City (Nolimit Labs), 2025-02-11

Demo seit 2025-02-07. [BELEGT, NLC-Datenbank]

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 6×5 (5-5-5-5-5-5) | [BELEGT] beide Quellen |
| Auszahlungsmodell | **Scatter Pays** — 8 oder mehr gleiche Symbole irgendwo im Feld. **NLCs erster Scatter-Pays-Titel** | [BELEGT] bigwinboard |
| RTP | 96,05 % (höchste Stufe) | [BELEGT] beide Quellen |
| Volatilität | „highly volatile" · Varianzindex 18.03 | [BELEGT] |
| Max Win | **30.000×** · Wahrscheinlichkeit **1 zu 22 Mio.** | [BELEGT] |
| Hit Rate | 17,07 % · Freispielfrequenz 1 zu 203 | [BELEGT] |
| Einsatzspanne | 0,20 – 100 | [BELEGT] bigwinboard |
| Bonuskauf | vier Booster, vier Käufe — siehe unten | [BELEGT] bigwinboard |
| Mechaniken | Infectious xWays®, xBet®, xWays®, xTra™ | [BELEGT] NLC-DB |
| Sub-Marke | **Nolimit Labs** | [BELEGT] NLC-DB |
| tableId | `DuckHunters` | [BELEGT] NLC-DB |
| Demo | `https://nolimitcity.com/demo?game=DuckHunters` | [BELEGT] |

**17,07 % Trefferquote** ist die niedrigste der ganzen 30er-Gruppe. Zusammen mit 30.000× Max
Win und einer Max-Win-Chance von 1 zu 22 Millionen ergibt das eine harte Auslegung: **fünf von
sechs Spins zahlen nichts.**

Der Nachfolger *Duck Hunters: Happy Hour* übernimmt die Positionsmultiplikator-Mechanik eins zu
eins. [BELEGT, `_catalog/nolimit.md`]

## Mechanik

**Positionsmultiplikatoren, die sich verdoppeln — bis ×8.192.**

Ablauf:
1. Ein Scatter-Pays-Gewinn (8+ gleiche Symbole) wird ausgezahlt.
2. **Die Gewinnsymbole werden entfernt**, neue fallen nach. [BELEGT]
3. **Auf jede geräumte Position kommt ein ×2-Multiplikator.** [BELEGT]
4. Liegt dort bereits ein Multiplikator und die Position gewinnt erneut, **verdoppelt er sich**
   — bis maximal **×8.192**. [BELEGT]

×8.192 sind 2¹³ — dreizehn Verdopplungen auf derselben Position.

**Der Kniff ist die Positionsbindung in Kombination mit Scatter Pays.** Bei Linien- oder
Ways-Spielen ist eine Position immer Teil einer festen Struktur. Bei Scatter Pays zählt nur,
wie viele gleiche Symbole irgendwo liegen — **die Position ist eigentlich egal**. Genau
deshalb wirkt der Positionsmultiplikator hier so stark: er gibt einem Auszahlungsmodell, das
Positionen ignoriert, wieder eine Landkarte.

Für den Spieler entsteht daraus ein zweiter Blick auf dasselbe Feld: einmal „wie viele
Enten liegen da", einmal „wo liegen die aufgeladenen Felder".

**Vergleich innerhalb der NLC-Gruppe:**

| Titel | Multiplikator wächst | Träger |
|---|---|---|
| Duck Hunters | **×2 verdoppelnd**, bis ×8.192 | Position |
| Outsourced 2 | **+1 additiv** | Position |
| Flight Mode | **+1 additiv** | nächstes Symbol |
| Catfish Hunters | **×2 verdoppelnd**, bis ×1.024 | Symbolwert (global) |

Vier Titel, zwei Rechenoperationen, drei Träger. **Das ist der Baukasten in Reinform** — und
für den Kunden eine fertige Auswahlmatrix: Rechenart und Träger sind unabhängig wählbar.

### Weitere Bausteine
- **xWays®** — erhöht den Positionsmultiplikator um ×2, ×4 oder ×8. [BELEGT]
- **Infectious xWays®** — vergrößert passende Symbole auf dieselbe Größe im Walzenbereich.
  [BELEGT]
- **Bomb** — entfernt Nachbarsymbole im **3×3-Muster** (oder **5×5**, wenn aufgewertet) und
  **verdoppelt den Symbolmultiplikator auf den betroffenen Positionen**. [BELEGT]
- **+1 Shot** — gibt einen Extra-Freispin. Aufgewertet: **+2 Shots**. [BELEGT]

## Bonusrunden

Drei Runden, gestaffelt über Spinzahl **und** Zahl der Upgrades.

| Runde | Scatter | Freispiele | Upgrades | Kauf |
|---|---|---|---|---|
| **Duck Hunt Spins** | 3 | 7 | 1 | 70× |
| **Hawk Eye Spins** | 4 | 8 | 2 | 200× |
| **Big Game Spins** | 5 | 10 | 3 | 600× |

[BELEGT] **Positionsmultiplikatoren bleiben während der Freispiele erhalten.** [BELEGT]

**Die drei Upgrades** [BELEGT]:
1. **Upgraded xWays** — Infectious xWays ersetzen normale xWays
2. **Upgraded Bomb** — 5×5-Muster statt 3×3
3. **Extra +2 Shots** — +2 Shots ersetzen +1 Shot

**Die Upgrade-Konstruktion ist sauber und kopierbar:** jedes Upgrade **ersetzt ein
vorhandenes Objekt durch seine stärkere Fassung**. Es kommt nichts Neues hinzu. Man braucht
also nur je eine zweite Fassung von drei Objekten — kein viertes Bauteil, keine neue Regel.

**Extra Spin (xTra™):** am Rundenende kann ein Zusatzspin gekauft werden, der die
**Positionsmultiplikatoren behält**. Der Preis **berechnet sich aus den vorhandenen
Positionsmultiplikatoren**. [BELEGT]

Also derselbe Mechanismus wie bei Catfish Hunters, aber hier ist die Preisformel explizit
benannt: **je mehr auf dem Tisch liegt, desto teurer der Zusatzspin.** Ein sauber
selbstregulierendes Preismodell.

**Booster und Käufe, vollständig** [BELEGT]:

| Name | Preis | Wirkung |
|---|---|---|
| xBet | 2× | Scatter auf Walze 2 garantiert |
| **Day 2 Spins** | 2,8× | **×2 Startmultiplikator auf allen Positionen** |
| **Day 64 Spins** | unbekannt | **×90 Startmultiplikator auf allen Positionen** |
| Duck Hunt Spins | 70× | Bonus 1 |
| Hawk Eye Spins | 200× | Bonus 2 |
| Lucky Draw | 235× | Zufallskauf |
| Big Game Spins | 600× | Bonus 3 |
| **Day 1024 Spins** | **3.000×** | **×1.024 Startmultiplikator auf allen Positionen** |

**Die „Day"-Leiter ist die interessanteste Kaufform der Gruppe.** Sie ist nach dem
**Multiplikatorwert benannt**, nicht nach einer Steigerungsform: *Day 2*, *Day 64*, *Day 1024*.
Der Name **ist** die Zahl. Das erspart jede Erklärung im Menü — der Spieler weiß sofort, was er
kauft.

Für den Kunden ein sofort übernehmbares Benennungsverfahren:

> **Wenn eine Kaufstufe genau einen Zahlenwert setzt, nenne sie nach dieser Zahl.**

3.000× für Day 1024 Spins ist der zweitteuerste Einzelkauf der ganzen 30er-Gruppe (nach
Legend Catch bei Catfish Hunters, 2.000×, und San Quentin 2, 2.500×).

## Paytable

| Klasse | Symbole | Beleg |
|---|---|---|
| Niedrig | **Bierdose, Schnapsflasche, Armbrust, Nest mit Eiern, Ente mit Gewehr** | [BELEGT] |
| Hoch | **vier Figuren** (der Rezensent kommentiert eine mit „is that Hillary?") | [BELEGT] |

**Scatter-Pays-Werte** [BELEGT]:

| Anzahl gleicher Symbole | Auszahlung |
|---|---|
| 8 – 9 | 0,1× – 0,3× |
| 12 und mehr | 1× – 5× |

**Wild:** ersetzt reguläre Zahlsymbole. [BELEGT]

Die Werteangabe ist bei Scatter Pays anders strukturiert als bei Linien und Ways: nicht
„fünf gleiche zahlen X", sondern **Wert pro Mengenstufe**. Für den eigenen Bau ist das die
wichtigste Konsequenz des Modells — **die Paytable hat zwei Achsen (Symbol und Menge) statt
einer.**

Auch hier: **keine Kartenwerte.** Bierdose, Flasche, Armbrust, Eiernest, bewaffnete Ente.
Dritter NLC-Titel dieser Gruppe ohne Royals — bei Nolimit City ist das Standard.

**Die „Ente mit Gewehr" als Niedrigsymbol** ist der Kernwitz des Spiels im Symbolset: die
Beute schießt zurück. Ein einziges Symbol trägt die Pointe.

## Thema und Welt

**US-Hinterwäldler-Satire.** Die Quelle nennt ausdrücklich **Duck Dynasty** als Vorbild und
beschreibt die Bildwelt mit **„beards, guns, camo"**. [BELEGT] Vergleichspunkt: Big Stack
Lumberjack, mit **„autumnal chaos"**. [BELEGT]

**Figuren:** vier Hochsymbol-Charaktere, plus die bewaffnete Ente.

**Ort:** Hinterwald, herbstlich. [BELEGT]

**Objekte:** Bierdose, Schnapsflasche, Armbrust, Eiernest, Gewehre, Tarnmuster.

**Register:** die Quelle betont, der Humor sei **„sharp"** mit **„cultural jabs"** statt
plumper Zoten. [BELEGT] Also gezielte Satire, nicht Fäkalhumor — ein Unterschied, den der
Rezensent ausdrücklich macht.

Namensfeld: *Duck Hunt Spins*, *Hawk Eye Spins*, *Big Game Spins* — eine Jagdleiter von
Ente über Habicht zu Großwild. **Die Rundennamen steigern die Beutegröße.** Wieder ein
Fachvokabular mit eingebauter Rangordnung, wie bei Disorder (Diagnosen). Und die
Freispieleinheit heißt folgerichtig **„Shot"** statt „Spin".

## Visuell — soweit aus Bildern erkennbar

**Quellenlage: nur Textbeschreibung der Reviewseite. Keine eigenen Screenshots ausgewertet.**
Alles hier ist [UNSICHER].

- **Palette: herbstlich.** „autumnal chaos". [BELEGT als Textaussage] Also Orange, Braun,
  Ocker, Rotbraun — eine eng zusammenliegende warme Palette, dazu Tarngrün.
- **Bildwelt: Bärte, Waffen, Tarnmuster.** Eine Objektwelt mit starker Textur (Fell, Bart,
  Camouflage-Muster, Holz).
- **Register:** Karikatur mit satirischer Schärfe.
- **Rahmen, Walzenfeld, Logo:** unbekannt.
- **Die Positionsmultiplikatoren** sind das visuell tragende Element: auf einem 6×5-Feld können
  bis zu 30 Zahlen gleichzeitig stehen, jede bis fünfstellig (×8.192). **Das ist die härteste
  Lesbarkeitsaufgabe der ganzen 30er-Gruppe** und der Hauptgrund, dieses Spiel live anzusehen.

## QUELLEN

- bigwinboard.com/duck-hunters-nolimit-city-slot-review/ (2025-02-05) — Raster 6×5, Scatter
  Pays ab 8, RTP 96,05 %, Volatilität, Max Win 30.000× mit Wahrscheinlichkeit 1 zu 22 Mio.,
  Hit 17,07 %, Freispielfrequenz 1 zu 203, Einsatzspanne 0,20–100, Symbolliste und
  Scatter-Pays-Werte nach Mengenstufe, Positionsmultiplikator-Mechanik bis ×8.192,
  xWays/Infectious xWays/Bomb/+1 Shot, alle drei Bonusrunden mit Spinzahlen und Upgrades,
  Extra-Spin-Preisformel, **alle Booster- und Kaufpreise einschließlich der Day-Leiter**,
  Themenbeschreibung mit Duck-Dynasty-Bezug
- Offizielle NLC-Datenbank — Datum, tableId, Varianzindex 18.03, Sub-Marke Labs, xMechanics
- `references/games/_catalog/nolimit.md` §33 — Katalogeinordnung, Happy-Hour-Nachfolger
- Demo: `https://nolimitcity.com/demo?game=DuckHunters`

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Wie werden bis zu 30 Positionsmultiplikatoren gleichzeitig lesbar gemacht?** Der
   wichtigste Auftrag. Screenshot bei vollem Feld ziehen. Wo steht die Zahl in der Zelle
   (Ecke? Mitte? unter dem Symbol)? Wie groß? Wie ist der Kontrast gelöst, wenn ein buntes
   Symbol darunterliegt? Ändert sich die Farbe mit der Höhe (×2 anders als ×512)?
   **Das ist ein Problem, das der Kunde bei jedem Positionsmultiplikator-Spiel selbst haben
   wird.**
2. **Das Verdopplungsereignis** filmen: wie wird gezeigt, dass ×2 zu ×4 wird?
3. **Scatter-Pays-Auswertung:** wie werden 8 verstreute Symbole als zusammengehörig markiert?
   Leuchten sie? Werden sie verbunden?
4. **Die Bombe** in beiden Fassungen (3×3 und 5×5) auslösen und vergleichen.
5. **Die „Day"-Kaufkacheln** abfotografieren. Drei Stufen mit Zahlen im Namen — wie ist die
   Kachel gestaltet, steht die Zahl groß darauf?
6. **Extra Spin auslösen** und den berechneten Preis bei verschiedenen Multiplikatorständen
   notieren. Zwei oder drei Messpunkte reichen, um die Formel abzuschätzen.
7. **Die vier Figurensymbole** fotografieren (Karikaturen realer Personen?).
8. **Die Ente mit Gewehr** — als Niedrigsymbol ungewöhnlich prominent; wie ist sie gezeichnet?
9. **Palette messen** (Hex-Werte der Herbsttöne).
10. **Vergleich mit Duck Hunters: Happy Hour** (Nachfolger). Derselbe Positionsmultiplikator,
    anderes Thema — **der beste verfügbare Fall, um zu sehen, wie viel Asset-Arbeit ein
    NLC-Reskin kostet.**
