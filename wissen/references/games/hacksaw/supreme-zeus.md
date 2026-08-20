# Supreme Zeus — Hacksaw Gaming, 2026-07-30

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5×4 | [BELEGT] bigwinboard |
| Auszahlungsmodell | 1.024 Ways, ab 3 gleichen Symbolen auf benachbarten Walzen von links | [BELEGT] bigwinboard |
| RTP | 96,39 % · Betreiberstufen 94,30 / 92,31 / 86,32 | [BELEGT] bigwinboard |
| Volatilität | hoch, 4/5 | [BELEGT] bigwinboard |
| Max Win | 12.500× | [BELEGT] bigwinboard |
| Hit Rate | 37,11 % | [BELEGT] bigwinboard |
| Einsatzspanne | 0,10 – 75 (€/$) | [BELEGT] bigwinboard |
| Bonuskauf | BonusHunt FeatureSpins 5×, Sacred FeatureSpins 500×, dazu beide Bonusrunden direkt | [BELEGT] bigwinboard; Preise der beiden Direktkäufe unbekannt |
| gameid | **2458** | [BELEGT] iframe der Reviewseite |

Die Trefferquote von 37,11 % bei Volatilität 4/5 ist auffällig hoch. Der Katalog zeigt sonst
23–30 % in diesem Volatilitätsband. Der Grund liegt vermutlich im Ways-Modell mit Kaskaden:
viele kleine Treffer, der Ertrag entsteht über die Münzmultiplikation.

## Mechanik

**CoinWays** ist der Kniff. Das Spiel hat zwei Auszahlungsebenen übereinander:

1. **Normale Ways-Gewinne.** 1.024 Ways auf 5×4. Drei gleiche Symbole auf benachbarten Walzen
   von links zahlen. [BELEGT]
2. **Münzen als eigene Symbolklasse.** Bronze (1×), Silber (2×–4×), Gold (5×–10×). Landen
   Münzen auf mindestens 3 benachbarten Walzen, bilden sie eine eigene Gewinnkombination, und
   **ihre Werte werden von links nach rechts multipliziert**, nicht addiert. [BELEGT]

Der Unterschied zu allem anderen im Hacksaw-Katalog: Münzen sind bei Hacksaw sonst ein
*Reveal*-Bauteil — sie liegen unter markierten Feldern und werden von einem Sammler eingezogen
(Golden Squares, Divine Squares, Fortune Reveals, siehe `_catalog/hacksaw.md` §4). Hier sind sie
selbst ein zahlendes Symbol, das dem Ways-Modell folgt. Statt „sammeln und einziehen" heißt es
„in einer Reihe multiplizieren".

Rechenbeispiel aus den Werten: Gold ×10 auf Walze 1, Silber ×4 auf Walze 2, Gold ×5 auf Walze 3
ergibt 200× Einsatz aus drei Symbolen. Die Multiplikation macht die dritte und vierte Walze
überproportional wertvoll — das ist der Spannungsbogen jedes einzelnen Spins.

**Super Cascades** räumen Gewinnsymbole ab und lassen nachrücken, damit die Münzketten über
mehrere Auswertungen wachsen können. [BELEGT]

Wild- und Scatter-Verhalten im Detail: unbekannt. Die Quelle nennt Scatter nur als Auslöser.

## Bonusrunden

Drei Runden, davon zwei nach dem Hacksaw-Standardmuster (3 und 4 Scatter) und eine über einen
eigenen Symboltyp.

### Thunder Reign — 3 Scatter, 10 Freispiele
Grundstufe. Was sich mechanisch ändert, ist in der Quelle nicht ausgeführt. [UNSICHER]
Kaufpreis unbekannt.

### Wrath of Olympus — 4 Scatter, 10 Freispiele
**Mindestens eine Münze je Spin ist garantiert.** [BELEGT] Das ist die typische zweite Stufe bei
Hacksaw: nicht mehr Spins, sondern der Kernmodifikator wird verlässlich. Kaufpreis unbekannt.

### Hot 100 — 3 Hot-100-Symbole, **100 Freispiele**
Der Ausreißer. Ausgelöst nicht über Scatter, sondern über einen **eigenen Symboltyp**. 100
Freispiele sind der einzige Fall in den 45 erfassten Hacksaw-Titeln, der aus dem Korridor
8/10/12 ausbricht. [BELEGT]

Was das mechanisch bedeutet, ist offen: bei 100 Spins muss der Einzelspin deutlich flacher
ausgelegt sein als in den 10-Spin-Runden, sonst sprengt die Runde den Max Win. Vermutlich läuft
Hot 100 ohne die Garantien der anderen beiden Runden. [UNSICHER]

**Sacred FeatureSpins (500×)** ist der Platz-2-Kauf nach Hacksaw-Schema: garantiert den
Kernmodifikator (also Münzen), ohne Freispiele zu geben. Der Preis von 500× ist für diesen Platz
ungewöhnlich hoch — der Katalogschnitt liegt bei 50×–100×. [BELEGT]

## Paytable

| Klasse | Wert bei 5 gleichen | Beleg |
|---|---|---|
| Niedrigsymbole (5 Edelsteine) | 0,3× Einsatz | [BELEGT] |
| Hochsymbole (5 Stück) | 0,5× bis 0,8× | [BELEGT] |
| Bronzemünze | 1× | [BELEGT] |
| Silbermünze | 2× – 4× | [BELEGT] |
| Goldmünze | 5× – 10× | [BELEGT] |

Reihenfolge der Wertigkeit: Edelsteine (5 Stufen) → Premiumsymbole (5 Stufen) → Bronze → Silber
→ Gold.

Bemerkenswert: die regulären Symbole zahlen **lächerlich wenig** — 0,3× bis 0,8× für einen
Fünferlauf. Bei einem Spiel mit 12.500× Max Win heißt das, dass praktisch der gesamte Ertrag
über die Münzen läuft. Die reguläre Paytable ist nur Grundrauschen und Kaskadenfutter. Das ist
eine Designentscheidung, die man beim Nachbau kennen muss: **wer CoinWays kopiert, muss die
normale Paytable radikal abflachen**, sonst kippt die Mathematik.

Die Namen der einzelnen Hochsymbole sind unbekannt.

## Thema und Welt

Griechische Mythologie, Zeus als Hauptfigur. bigwinboard beschreibt ihn wörtlich als
„ridiculously jacked" — also als übertrieben muskulöse Karikatur, nicht als würdevollen
Götterhirten. [BELEGT]

Ort im Basisspiel: eine **belaubte Welt mit Bögen** — Säulenarchitektur mit Grün überwachsen.
[BELEGT] Die Bonusrunden spielen in **anderen griechisch geprägten Welten**. [BELEGT] Das ist
genau das Muster aus `art/_evidence/zustand-hacksaw-live.md`: pro Bonusrunde ein eigener
Schauplatz, das Symbol-Vokabular bleibt.

Objekte: Münzen in drei Metallstufen als tragendes Bildmotiv, Edelsteine als Niedrigsymbole,
fünf Premiumsymbole (Motive unbekannt).

Namensfeld: *Thunder Reign*, *Wrath of Olympus*, *Hot 100*, *Sacred FeatureSpins*. Zeus ist bei
Hacksaw ein Dauerthema — Le Zeus, Zeus Ze Zecond, Epic Ze Zeus, Spear of Athena, Army of Ares,
Strength of Hercules, Eternal Duel. Supreme Zeus ist der ernste Zweig davon, die „Ze"-Titel sind
der Comedy-Zweig.

## Visuell — soweit aus Bildern erkennbar

**Quellenlage: nur Textbeschreibung der Reviewseite, keine eigenen Screenshots ausgewertet.**
Alles hier ist [UNSICHER] und muss live geprüft werden.

- **Medium** unbekannt. Der Zeus-Zweig bei Hacksaw läuft üblicherweise als weich gerendertes
   Cartoon-3D, nicht als Siebdruck.
- **Palette** aus der Beschreibung ableitbar: Grün (Laub) plus Steinton (Bögen) im Basisspiel,
  dazu Bronze/Silber/Gold als Münzstufen. Die drei Metallstufen müssen sich auf einen Blick
  unterscheiden — das ist die härteste Anforderung an die Palette in diesem Spiel.
- **Rahmen** unbekannt.
- **Walzenfeld** hell oder dunkel unbekannt.
- **Logo** unbekannt.

## QUELLEN

- bigwinboard.com/supreme-zeus-hacksaw-gaming-slot-review/ — Raster, Ways, RTP-Stufen,
  Volatilität, Hit Rate 37,11 %, Einsatzspanne, Max Win, Paytable-Werte, alle drei Bonusrunden,
  BonusHunt 5× und Sacred FeatureSpins 500×, gameid 2458, Thema
- `references/games/_catalog/hacksaw.md` §7 — Einordnung im Katalog, Kaufmenü-Struktur
- `references/art/_evidence/zustand-hacksaw-live.md` — Zustandsregel pro Bonusrunde
- Demo: `https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=2458&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123`

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Münzoptik.** Wie unterscheiden sich Bronze, Silber und Gold visuell? Nur Metallton, oder
   auch Form, Prägung, Rahmen, Leuchten? Das ist die zentrale Lesbarkeitsfrage des Spiels.
2. **Wie wird die Multiplikation gezeigt?** Werden die Münzwerte beim Gewinn nacheinander von
   links nach rechts hochgezählt? Gibt es eine Kette, eine Linie, eine wachsende Zahl?
3. **Hot 100 live auslösen oder kaufen.** 100 Freispiele sind eine eigene Dramaturgie. Wie hält
   das Spiel über 100 Spins Spannung? Gibt es Zwischenstufen, einen Zähler, ein Level?
4. **Zustandsvergleich** nach `zustand-hacksaw-live.md`: Basisspiel gegen Thunder Reign gegen
   Wrath of Olympus gegen Hot 100. Hintergrund, Rahmen, Walzenfeld je Zustand fotografieren.
   Hat jede Runde ihre eigene Farbe? Welche?
5. **Übergangsbild** je Bonusrunde: Emblem, Farbe, Typografie.
6. **Die fünf Premiumsymbole** identifizieren — welche Motive?
7. **Kaufmenü** vollständig abfotografieren: die beiden fehlenden Direktkaufpreise, Reihenfolge
   der Kacheln, Farbcodierung der Stufen.
8. **Super Cascades**: Timing, wie viele Kaskaden typisch, ob ein Kaskadenmultiplikator läuft.
9. **Zeus als Figur**: steht er neben dem Feld, über dem Feld, im Hintergrund? Ist er animiert?
10. **Rahmen ja oder nein** und ob er ein reales Bauteil ist (Regel aus `00-DATENBANK.md`).
