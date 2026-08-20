# Outsourced — Nolimit City, 2024-08-06

> Demo ab 2024-08-05. Sub-Marke **Nolimit Labs**.
> Der Ursprung der Outsourced-Reihe; *Outsourced: Payday* (12/2024) und
> *Outsourced 2 — Balkan Engineering* (2026) folgen.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | **4×4** | [BELEGT] NLC-DB, bigwinboard |
| Auszahlungsmodell | **Ways** — 256 im Grundzustand, steigt durch xWays | [BELEGT] |
| RTP | 96,08 % (vier Varianten) | [BELEGT] |
| Volatilitaet | **bigwinboard 10/10 „extreme"**; Varianzindex 21.77 | [BELEGT] |
| Max Win | **5.000×** — zweitniedrigster der NLC-Auswahl | [BELEGT] NLC-DB |
| Hit Rate | **22,38 %** | [BELEGT] NLC-DB |
| Freispielfrequenz | **1 zu 355** — die seltenste Bonusrunde der NLC-Auswahl | [BELEGT] NLC-DB |
| Einsatzspanne | 0,20 bis 100 (Booster koennen bis 5× auf den Grundeinsatz legen) | [BELEGT] bigwinboard |
| Demo | `https://nolimitcity.com/demo?game=Outsourced` — tableId `Outsourced` | [BELEGT] |

**Mechaniken laut Datenbank:** xGOD®, xWays®, xNudge®, xBet®, xTra™ — fuenf Stueck.

**Bonuskauf** `[BELEGT]` bigwinboard

| Position | Preis |
|---|---|
| Lucky Draw 50/50 | **130×** |
| Sweatshop Spins | **60×** |
| Sweatiershop Spins | **200×** |
| God Mode | **1.300×** |
| **Slash Game** | **5.000×** |

**Der Slash-Game-Preis von 5.000× ist der hoechste Kaufpreis im gesamten erfassten Bestand** —
und er entspricht exakt dem **Max Win** des Spiels. Man kauft also fuer den Preis des
Maximalgewinns.

Das ist ein bemerkenswerter Zug: mathematisch bedeutet es, dass der Kauf sich nur lohnen kann,
wenn er mit hoher Wahrscheinlichkeit ueber 5.000× **nicht** hinauskommt — was unmoeglich ist.
Der Preis ist also weniger ein Angebot als eine **Aussage ueber die Extremitaet des Spiels**.
Nolimit stellt ihn ins Menue, damit man ihn sieht, nicht damit man ihn kauft.

**Die Spannbreite ist die eigentliche Beobachtung: 60× bis 5.000×, Faktor 83.**
Zum Vergleich Hacksaw: meist 3× bis 250×, Faktor 83 ebenfalls — aber auf einem viel
niedrigeren Niveau. Nolimit setzt die absolute Obergrenze deutlich hoeher.

## Mechanik

4×4 mit Ways ab 256 — ein sehr kleines Feld, 16 Zellen.

**Der Kniff: Print Spins — die geraeumte Position merkt sich, wie oft sie geraeumt wurde.**

1. **Gewinnsymbole verschwinden.**
2. Ihre Positionen **tragen einen Multiplikator**.
3. Dieser Multiplikator **steigt pro Print Spin um +1**.

Additiv, nicht multiplikativ. Das ist die **ruhigste** der drei Positionsmultiplikator-
Varianten im Bestand:

| Titel | Studio | Wachstum |
|---|---|---|
| **Outsourced** | Nolimit City | **+1 pro Spin (additiv)** |
| Golden Shower | Nolimit City | ×2 pro Raeumung (multiplikativ), Deckel ×999 |
| Grug Make Fire | Hacksaw | ×3 beim zweiten Brand |

Trotzdem steht Outsourced bei Volatilitaet 10/10 und Golden Shower ebenfalls bei 10/10. Die
Wachstumsfunktion allein entscheidet also nicht — bei Outsourced kommt die Extremitaet aus
dem **kleinen Feld** (16 Zellen, also viele Wiederholungen derselben Position) und der
**sehr seltenen Bonusrunde** (1 zu 355).

**Fuer den Kunden die Kalibrierungslehre:** dieselbe Mechanik ergibt bei kleinem Feld ein
anderes Spiel als bei grossem. 4×4 mit additiven Positionsmultiplikatoren ist extrem;
6×5 mit multiplikativen ebenfalls. Man kann an zwei Reglern drehen, um dasselbe Ziel zu
erreichen.

*Outsourced 2* baut dieselbe Print-Spin-Mechanik auf 4×5 aus. `[BELEGT]` `_catalog/nolimit.md`

## Bonusrunden

Zwei Runden, plus zwei eigenstaendige Zusatzebenen.

### Sweatshop Spins — 3 Scatter, **3 Freispiele**, Kauf 60×
`[BELEGT]` bigwinboard

### Sweatiershop Spins — 4 Scatter, **5 Freispiele**, Kauf 200×
`[BELEGT]` bigwinboard

**Drei und fuenf Freispiele.** Das sind die kuerzesten Bonusrunden im gesamten Bestand —
kuerzer noch als Dead Men Walking (3 bis 5). Zum Vergleich: der Branchenkorridor liegt bei
8 bis 12.

Bei Print Spins ist das folgerichtig: jeder Spin baut Multiplikatoren auf, die **bleiben**.
Fuenf Spins auf einem 16-Zellen-Feld reichen, um einen erheblichen Teil des Feldes zu
markieren. Die Runde muss kurz sein, damit sie nicht ins Absurde laeuft.

**Namensschema** *Sweatshop* → *Sweatiershop*. Ein Komparativ, der grammatisch nicht
existiert (sweaty → sweatier, aber „sweatiershop" ist gebaut). Dieselbe Technik wie
*Steamy/Steamier/Steamiest* (Golden Shower) und *Claw/Clawier/Clawiest* (Payday).
**Nolimit hat ein Namensschema, das aus einem Substantiv drei Stufen macht, indem es ein
Adjektiv hineinbeugt.**

### Slash Game und God Mode — eigene Ebenen
Beide werden von bigwinboard als eigene Ebenen gefuehrt, Trigger- und Spinzahlen sind
**unbekannt** `[UNSICHER]`. Das Slash Game kostet 5.000×.

## Paytable

`[BELEGT]` bigwinboard, **4-of-a-kind** (4 Walzen):

| Rang | Symbol | 4 gleiche |
|---|---|---|
| Wild | Wild | **5×** |
| Mittel | Plastikhaende, Koepfe, Sneaker, Spielkonsolen, Puppenkoepfe | **0,15× bis 0,5×** |
| Niedrig | J, Q, K, A | **0,05×** |

**Die niedrigsten absoluten Werte im gesamten erfassten Bestand.** Vier gleiche Kartenwerte
zahlen ein Zwanzigstel des Einsatzes. Selbst das beste Zahlsymbol bleibt unter dem Einsatz.
Nur das Wild zahlt mehr als 1×.

Faktor 10 zwischen niedrigstem und hoechstem Zahlsymbol, Faktor 100 zum Wild.

**Warum das noetig ist:** 256 Ways auf 16 Zellen bedeutet, dass praktisch jede Zelle an sehr
vielen Kombinationen beteiligt ist. Dazu kommen wachsende Positionsmultiplikatoren, die
jeden Grundwert vervielfachen. Die Grundwerte muessen deshalb so klein sein, dass die RTP
nicht kippt.

**Die uebertragbare Regel, jetzt an drei Datenpunkten belegt:**

| Spiel | Ways | Niedrig (max. OAK) | Hoch (max. OAK) |
|---|---|---|---|
| Outsourced | 256 | 0,05× | 0,5× |
| Bash Bros | 1.024 | 0,3× | 2× |
| Highway to Hell | 1.296+ | 0,6× | 2× |

**Ways-Spiele haben Symbolwerte weit unter 1×.** Wer ein Ways-Spiel baut und Werte wie
„5× fuer fuenf gleiche" ansetzt, hat die RTP um Groessenordnungen verfehlt. Das ist eine
Zahl, die man nicht schaetzen kann und die hier belegt vorliegt.

**Symbolvokabular:** Plastikhaende, Koepfe, Sneaker, Spielkonsolen, Puppenkoepfe — also
**Billigwaren aus der Fabrik**, die das Spiel darstellt. Der Symbolsatz ist das Produkt der
erzaehlten Arbeit. Dazu unthematisierte Kartenwerte als unterste Klasse.

## Thema und Welt

Billigproduktion und Ausbeutung, als Cartoon.

Ort: eine **Fabrikhalle** — „a factory floor". [BELEGT] bigwinboard
Objekte: Roboterarme, Plastikschrott, Konsumartikel, Foerderbaender.
Figuren: in der Quelle nicht namentlich genannt.

Bonusnamen: *Sweatshop Spins*, *Sweatiershop Spins*. Der Stoff ist offen benannt —
„sweatshop" ist kein verschleiernder Begriff.

**Reihenbefund:** Outsourced (4×4 Ways, Print Spins) → Outsourced: Payday (Greifautomat,
gar kein Raster) → Outsourced 2 (4×5 Ways, Print Spins ausgebaut). **Ein Thema, drei
Mechaniken.** Nolimit behandelt das Thema als Marke.

## Visuell — soweit aus Bildern erkennbar

> **Aus Screenshots und Review-Text, nicht aus dem laufenden Spiel.**

- **Stilreferenz** „Cartoon, faux **Beavis and Butt-Head** 1990's brightly coloured look".
  [BELEGT] bigwinboard

  **Das ist die praeziseste Stilangabe in dieser gesamten Sammlung**, weil sie auf ein
  konkretes, allgemein bekanntes Werk zeigt. Beavis and Butt-Head (MTV, 1993) heisst
  konkret: sehr einfache Figuren mit wenigen Linien, flache Fuellfarben ohne Verlauf,
  ungleichmaessige Handkontur, gesaettigte aber begrenzte Palette, absichtlich billige
  Anmutung.

  **Zusammen mit „scribbly" bei *Outsourced: Payday* ergibt das eine konsistente Handschrift
  fuer die ganze Reihe:** unruhige Handlinie, flache Farbe, keine Modellierung.

  Fuer unsere Prompts ist ein Werkverweis dieser Art mehr wert als zehn Adjektive — er legt
  Linienfuehrung, Farbauftrag und Detailgrad in einem fest.

- **Palette** „brightly coloured", 1990er. [BELEGT] Also gesaettigt und warm, nicht die
  Neon-Kaelte spaeterer Jahrzehnte.
- **Ort** Fabrikhalle mit „robotic arms, bits of plastic junk, consumer items". [BELEGT]
- **Ton** „a sweet, laid-back tune" — der Klang steht im Gegensatz zum Stoff. Dieselbe
  Ironie wie bei *Payday* („playfulness tinged with punishment").
- **Rahmen, Walzenfeld, Kontur im Detail, Logo, Textur, Licht** unbekannt.

## QUELLEN

- bigwinboard.com/outsourced-nolimit-city-slot-review/ (2024-07-29) — vollstaendige Paytable
  mit drei Klassen, Einsatzspanne, Kaufpreisliste, Freispieltrigger und -zahlen,
  Stilreferenz Beavis and Butt-Head
- `references/games/_catalog/nolimit.md` §44 — Print Spins, Slash Game, God Mode,
  Freispielfrequenz, tableId, Sub-Marke Labs
- `references/games/nolimit-city/golden-shower.md`, `.../outsourced-payday.md`,
  `references/games/hacksaw/bash-bros.md` — Vergleichsdaten fuer Wachstumsfunktionen und
  Ways-Paytables

## OFFEN — was nur im laufenden Spiel zu klaeren ist

Demo: `https://nolimitcity.com/demo?game=Outsourced`

1. **Wie sieht eine markierte Position aus, bevor und nachdem sie einen Wert hat?** Dieselbe
   Frage wie bei Golden Shower, aber hier auf nur 16 Zellen — also viel groesser dargestellt
   und damit besser ablesbar. **Der ideale Ort, um diese Anzeigefrage zu klaeren.**
2. **Wie wird das +1 gezeigt?** Additives Wachstum ist unspektakulaerer als multiplikatives.
   Wie erzeugt Nolimit trotzdem einen Moment daraus?
3. **„Beavis and Butt-Head"-Anmutung pruefen.** Konkret messen: Linienstaerke,
   Gleichmaessigkeit der Kontur, Anzahl der Tonwerte pro Objekt (Erwartung: einer, flach),
   Saettigungsband. **Wenn sich bestaetigt, dass die ganze Reihe eine unruhige Handkontur
   ohne Modellierung nutzt, ist das ein direkt uebersetzbares Prompt-Rezept** — und eines,
   das gegen die Glaettungstendenz der Bildmodelle arbeitet.
4. **Zittert die Linie** (Boiling Line) in der Animation, oder ist sie statisch? Bei einer
   Cartoon-Referenz aus den 1990ern waere das das teuerste und wirksamste Detail.
5. **Wie sieht ein 4×4-Feld mit Ways aus?** Nur 16 Zellen bedeutet sehr grosse Symbole. Wie
   ist das Verhaeltnis Zellgroesse zu Bildflaeche, und was macht der Rest des Bildschirms?
6. **xWays-Symbolstapel auf 4×4.** Wenn ein Symbol mehrfach zaehlt, muss das auf einem so
   kleinen Feld sehr deutlich sein.
7. **Slash Game ansehen** — was ist es ueberhaupt? Der Preis von 5.000× macht es zum teuersten
   Kauf im Bestand, und niemand hat beschrieben, was passiert. **Groesste inhaltliche Luecke
   an diesem Titel.**
8. **Das Kaufmenue mit dem 5.000×-Eintrag ansehen.** Wie stellt man einen Preis dar, der dem
   Max Win entspricht? Wird er hervorgehoben, gewarnt, versteckt?
9. **Paytable-Overlay abschreiben** — Rangfolge der fuenf mittleren Symbole und die Werte fuer
   2 und 3 Gleiche.
10. **Direktvergleich mit Outsourced: Payday und Outsourced 2** — wie viel Asset-Bestand
    laeuft ueber drei Titel mit drei verschiedenen Mechaniken durch?
