# Dead by Noon — Hacksaw Gaming, 2026-08-23

`[UNSICHER]` beim Datum: bigwinboard führt die Review mit TBC, eine Sekundärquelle nennt
2026-07-23. Der Titel liegt hinter dem Stichtag 2026-08-14 und ist angekündigt, nicht ausgerollt.

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5×4 | `[BELEGT]` bigwinboard |
| Auszahlung | 14 Gewinnlinien | `[BELEGT]` bigwinboard |
| RTP | 96,27 % / 94,39 % / 92,18 % / 86,28 % (vier Stufen, Betreiber wählt) | `[BELEGT]` bigwinboard |
| Volatilität | hoch, 5/5 | `[BELEGT]` bigwinboard |
| Max Win | 10.000× | `[BELEGT]` bigwinboard |
| Trefferquote | 21,9 % | `[BELEGT]` bigwinboard |
| Einsatzspanne | 0,10 – 100 | `[BELEGT]` bigwinboard |
| gameid | **2395** | `[BELEGT]` bigwinboard-iframe |
| Demo | `https://static-live.hacksawgaming.com/launcher/static-launcher.html?gameid=2395&channel=desktop&language=en&partner=bigwinboard&mode=demo&token=123` | |

### Kaufmenü `[BELEGT]` bigwinboard

| Position | Preis | Was sie kauft |
|---|---|---|
| BonusHunt FeatureSpins | 3× | erhöhte Scatter-Dichte |
| Hold 'Em or Fold 'Em FeatureSpins | 50× | aufgeladener Einzelspin |
| Draw or Die | 80× | Bonusrunde 1 |
| No Aim, No Fame | 200× | Bonusrunde 2 |
| High-Roller FeatureSpins | 1.000× | Sonderspiel, siehe unten |

Fünf Plätze statt der üblichen vier. Der High-Roller-Platz bei 1.000× ist einer der
höchsten Kaufpreise im aktuellen Hacksaw-Katalog.

## Mechanik

Basisspiel: 5×4, 14 feste Linien, links nach rechts. Zwei Bausteine tragen das Spiel.

**Row Cascades.** Gewinnsymbole werden nur aus der **untersten Reihe** entfernt, die darüber
liegenden Symbole fallen nach, oben füllt neu auf. `[BELEGT]` bigwinboard. Das ist keine
gewöhnliche Kaskade — sie räumt zeilenweise von unten, nicht positionsweise. Dadurch bleibt
der obere Teil des Bildes über mehrere Kaskadenschritte stabil, und der Blick des Spielers
bleibt unten am Geschehen.

**Multiplier Chambers — der eine Kniff.** Über jeder Walze sitzt eine Kammer. Landet ein
Poker-Chip-Symbol auf einer Walze, öffnet sich die zugehörige Kammer und legt eine **einzelne
Ziffer von 1 bis 9** frei. Der Chip selbst wird zum Wild. Mehrere offene Kammern werden nicht
addiert und nicht multipliziert, sondern **von links nach rechts zu einer Zahl
aneinandergehängt**: 2, 5, 1 ergibt 251×. `[BELEGT]` bigwinboard. Die Kammern bleiben während
der Kaskadenkette aktiv.

Warum das besonders ist: bei jeder anderen Multiplikatormechanik kann der Spieler den Wert
mitrechnen. Hier springt der Wert um eine Größenordnung, sobald eine vierte Kammer aufgeht —
aus 251× wird 2.518×. Die Zahl ist nicht abschätzbar, und die Spannung liegt in der **Stelligkeit**,
nicht in der Höhe. Kein anderer Titel im erfassten Hacksaw-Bestand macht das.

Konsequenz für die Mathematik: der Multiplikatorraum ist grob logarithmisch gestaffelt statt
linear. Eine Kammer deckelt bei 9×, zwei bei 99×, drei bei 999×. Der Max Win von 10.000×
liegt genau eine Stelle über der Dreier-Kammer.

## Bonusrunden

### Draw or Die — 3 Scatter, 8 Freispiele, Kauf 80×
Erhöhte Poker-Chip-Frequenz. Landen während der Runde 2 oder 3 Scatter, gibt es +2 bzw. +4
Spins. `[BELEGT]` bigwinboard.
Unterschied zu Runde 2: hier ist der Chip nur **häufiger**, nicht garantiert.

### No Aim, No Fame — 4 Scatter, 10 Freispiele, Kauf 200×
Garantiert **mindestens einen Poker-Chip pro Spin**. `[BELEGT]` bigwinboard.
Damit ist in jedem Spin mindestens eine Kammer offen — der Multiplikator ist nie leer, aber
selten mehrstellig.

### High-Roller FeatureSpins — nur kaufbar, 1.000×
Kein Freispielmodus im üblichen Sinn. Auf den Walzen erscheinen ausschließlich **Wanted Poster
und Leerfelder**. Der Spieler hat **sechs Schüsse**, um Poster auf allen Walzen zu treffen; ein
volles Set ergibt den Max Win. `[BELEGT]` bigwinboard.
Das ist eine eigene Auszahlungslogik, kein modifiziertes Basisspiel — vergleichbar mit
Nolimits Sonderformaten. Es ist der einzige Weg, den Max Win direkt zu kaufen.

Die dritte Stufe des sonst üblichen Drei-Stufen-Scatters (5 Scatter → Hidden Epic) fehlt hier.
Dead by Noon hat nur zwei Scatter-Runden plus ein gekauftes Sonderspiel — eine Abweichung vom
Hausmuster. `[BELEGT]` bigwinboard nennt keine 5-Scatter-Stufe.

## Paytable

`[BELEGT]` bigwinboard, aber grob — die Review nennt nur die 5er-Werte und fasst die Premiums
in einer Spanne zusammen.

| Rang | Symbol | 5 gleiche |
|---|---|---|
| Wild | Wild (alle Walzen) | 5× |
| Premium | Räder, Schädel, Hüte, Revolver, Sterne (Badges) | 2× bis 5× |
| Low | Kartenfarben (Pik, Herz, Karo, Kreuz) | 1× |

Fünf Premiums, vier Lows, ein Wild — das Standardvokabular von Hacksaw für ein 14-Linien-5×4.
Die 3er- und 4er-Werte sind **unbekannt**.

Bemerkenswert: die Symbolwerte sind winzig. 5× für fünf Wilds bei einem Max Win von 10.000×
bedeutet, dass die gesamte Auszahlung aus dem Kammer-Multiplikator kommt, nicht aus der
Paytable. Das ist ein deutlicher Kalibrierungshinweis für den Nachbau.

## Thema und Welt

Wild West, Revolvermann-Duell. Nicht die romantisierte Frontier, sondern die harte, gewalttätige
Lesart. `[BELEGT]` bigwinboard beschreibt die Stimmung als „bleak, unforgiving".

Objekte im Spiel: Poker-Chips, Revolver, Sheriff-Sterne, Cowboyhüte, Schädel, Wagenräder,
Wanted-Poster. Ort: Saloon und Straße einer Westernstadt zur Mittagsstunde — der Titel spielt
auf „High Noon" an, das Duell um zwölf.

Die Namensgebung ist eine geschlossene Motivkette: *Draw or Die* (Ziehen), *No Aim, No Fame*
(Zielen), *Hold 'Em or Fold 'Em* (Poker), *High-Roller* (Poker). Zwei Vokabulare, Schusswaffe
und Kartentisch, sauber getrennt auf Bonus- und Kaufnamen verteilt.

## Visuell — soweit aus Bildern erkennbar

**Quelle: Review-Text und Screenshots von bigwinboard, nicht aus dem laufenden Spiel.**

- **Medium** `[BELEGT]` bigwinboard nennt die Grafik ausdrücklich **ölgemälde-artig**
  („oil-painted"). Das ist ein anderes Register als die Siebdruck-Plakatoptik von
  *Wanted Dead or a Wild* — sichtbarer Pinselauftrag statt flacher Druckfläche.
- **Figur** Ein verhärteter Revolvermann blickt von oben auf das Spielfeld herab.
  Das entspricht der Hacksaw-Konvention, eine Hauptfigur seitlich oder oberhalb des Rasters
  als Standbild zu setzen.
- **Palette** `[UNSICHER]` — aus dem Text nur „bleak" ableitbar. Vermutlich gebrannte Erdtöne,
  Staubgelb, Blutrot. Nicht gemessen.
- **Rahmen** unbekannt.
- **Walzenfeld hell oder dunkel** unbekannt.
- **Logo-Behandlung** unbekannt.
- **Zusatzflächen** Die Multiplier Chambers sitzen **oberhalb** des Rasters, eine je Walze —
  also eine echte Zusatzfläche außerhalb des Walzenfelds, die im Layout eingeplant sein muss.
  `[BELEGT]` bigwinboard.

## QUELLEN

- bigwinboard.com/dead-by-noon-hacksaw-gaming-slot-review/ — Raster, Linien, RTP-Stufen,
  Volatilität, Trefferquote, Max Win, Einsatzspanne, alle Bonusrunden, alle Kaufpreise,
  Paytable-Spannen, Themenbeschreibung, Grafiknotiz
- `references/games/_catalog/hacksaw.md` §3 — gameid 2395, Datumskonflikt

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Kammer-Darstellung.** Wie sehen die fünf Kammern über den Walzen aus, wenn sie geschlossen
   sind? Sind sie immer sichtbar oder erscheinen sie erst beim Öffnen? Wie wird die Ziffer
   gesetzt — als Objekt in der Welt (eingeritzte Zahl, Chip-Wert) oder als HUD-Zahl?
2. **Die Verkettung im Bild.** Wie wird gezeigt, dass aus 2, 5, 1 die Zahl 251 wird? Rücken
   die Ziffern zusammen? Das ist die Kernanimation des Spiels und muss gemessen werden —
   Dauer, Bewegungsrichtung, Tonbegleitung.
3. **Row Cascade gegen normale Kaskade.** Wie liest sich das zeilenweise Räumen visuell?
   Fällt nur eine Zeile oder rutscht das ganze Feld? Dauer je Kaskadenschritt.
4. **Farbdramaturgie der zwei Bonusrunden.** Nach `zustand-hacksaw-live.md` hat jede Bonusrunde
   eine eigene Farbe vom Emblem über das Übergangsbild bis in den Spielhintergrund. Welche
   Farbe trägt *Draw or Die*, welche *No Aim, No Fame*?
5. **High-Roller FeatureSpins** — das Sonderspiel mit sechs Schüssen hat vermutlich ein
   eigenes Layout ohne Walzenfeld. Prüfen, ob Rahmen und Hintergrund dort verschwinden.
6. **Palette messen.** Hex-Werte aus Screenshot ziehen. Prüfen, ob die These „ein Schattenton
   für die ganze Szene" aus `kohaesion.md` bei einem ölgemälde-artigen Medium überhaupt trägt.
7. **Ist der Rahmen ein Bauteil der Welt oder fehlt er?** (§2 und §6.1 in `hacksaw-live.md`)
8. **Kaufmenü** — bestätigt es die weiße Neutralkarte aus `hacksaw-live.md` §1 auch bei
   fünf statt vier Plätzen?
