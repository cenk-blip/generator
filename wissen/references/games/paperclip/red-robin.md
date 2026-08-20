# Red Robin — Paperclip Gaming, 2026-02-23

## Steckbrief

| Feld | Wert | Beleg |
|---|---|---|
| Raster | 5×5 | [BELEGT] bonustiime, slotcatalog |
| Auszahlungsmodell | feste Gewinnlinien — **Quellen widersprechen sich:** bonustiime **15 Linien**, slotcatalog **19** | [UNSICHER] |
| RTP | 96 % | [BELEGT] bonustiime |
| Volatilität | hoch | [BELEGT] bonustiime |
| Max Win | 10.000× | [BELEGT] bonustiime |
| Hit Rate | unbekannt | — |
| Einsatzspanne | 0,10 – 1.000 € | [BELEGT] bonustiime |
| Bonuskauf | siehe unten — **zwei Preislisten aus zwei Abrufen, widersprüchlich** | [UNSICHER] |
| Demo | `stake.com/casino/games/paperclip-red-robin` | [UNSICHER], aus dem Muster abgeleitet |

Zweiter Titel der **Robin-Serie** nach Round Robin (08/25). Konstant: 5×5, ein wanderndes
klebendes Wild, das über Gewinne mit Hochsymbolen aufgeladen wird. [BELEGT,
`_catalog/paperclip.md` §1.5] bonustiime nennt außerdem **Fat Rabbit** (Push Gaming) als
Vorbild. [BELEGT]

## Mechanik

**Zwei Wild-Typen, sauber getrennt nach Spielphase.** Das ist der Kniff: Basisspiel und Bonus
benutzen dasselbe Bauteil in zwei völlig verschiedenen Bauformen.

### Basisspiel — Expanding Wild
Ein Wild, das an einer Gewinnkombination beteiligt ist, **füllt die ganze Walze** und **deckt
einen Multiplikator auf**. [BELEGT]
- Spanne: **×2 bis ×1.000**. [BELEGT]
- Der Multiplikator **kann sich aufwerten**. [BELEGT]
- Greifen mehrere auf derselben Linie, **zählt der höchste**, nicht die Summe. [BELEGT]

Die Regel „höchster statt Summe" ist bemerkenswert. Fast alle Vergleichstitel addieren
(Slayers Inc, Circle of Life) oder multiplizieren (Tavern Drop). Hier wird **gedeckelt**. Das
ist die Bremse, die 10.000× Max Win trotz ×1.000-Einzelmultiplikator ermöglicht.

### Bonus — wanderndes klebendes Wild
Im Bonus gibt es stattdessen ein **umherwanderndes klebendes Wild**, das durch Gewinne mit
Hochsymbolen aufgeladen wird: [BELEGT]

| Auslöser | Wirkung |
|---|---|
| Gewinn mit **H5** oder **H4** | **+5×** auf das Wild |
| Gewinn mit **H3** | **+10×** |
| Gewinn mit **H2** | **Wild wächst auf 2×2 oder 3×3** |

Das ist eine sehr saubere Konstruktion: **die drei Hochsymbolstufen haben je eine eigene
Belohnungsart.** Zwei geben wenig Multiplikator, eins gibt viel, das beste gibt **Fläche statt
Zahl**. Für den Kunden ist das die mitzunehmende Idee — **die Paytable-Hierarchie wird zur
Feature-Hierarchie.** Ein Hochsymbol ist dann nicht mehr nur „zahlt mehr", sondern „tut etwas
anderes".

Das Wachsen auf 2×2 oder 3×3 bei einem wandernden Wild ist zugleich der Ertragshebel: eine
3×3-Fläche auf 5×5 deckt über ein Drittel des Felds ab.

**Wild allgemein:** ersetzt jedes reguläre Symbol, **aber keine Bonussymbole**. [BELEGT]

## Bonusrunden

Sechs Einträge. Drei Free-Game-Stufen, ein eigenständiger Robin Bonus, zwei Einzelspins.

### Bonus — 3 Scatter, 10 Freispiele
Wandernde klebende Wilds, Aufladung über Hochsymbole. **Retrigger: 3 Bonussymbole während der
Runde geben +5 Spins.** [BELEGT]

### Super Bonus — 4 Scatter, 10 Freispiele
**Garantierter Mindestmultiplikator 8×.** [BELEGT] Zusätzlich besteht die Möglichkeit, über
5 Scatter in den Hidden Bonus aufzusteigen. [BELEGT]

### Hidden Bonus — 5 Scatter, 10 Freispiele
**Mindestmultiplikator-Boden 20×.** [BELEGT]

Dritte Bestätigung derselben Regel in dieser Gruppe: **die höheren Stufen heben den Boden**
(0 → 8× → 20×), die Länge bleibt bei 10 Spins.

### Robin Bonus — 3 Bonussymbole im Basisspiel, 10 Freispiele
Eine **eigenständige zweite Bonusrunde**, ausgelöst über einen anderen Symboltyp als die
Scatter. **Retrigger: 3 Bonussymbole geben +5 Spins.** [BELEGT] Was mechanisch anders ist als
im normalen Bonus, sagt die Quelle nicht. [UNSICHER]

Zwei getrennte Auslösersymbole für zwei getrennte Bonusfamilien ist bei Paperclip
ungewöhnlich; bei Hacksaw kommt es vor (Supreme Zeus: Scatter für zwei Runden, Hot-100-Symbol
für die dritte).

### Hook Spin und Super Hook Spin
Zwei kaufbare Einzelspins:
- **Hook Spin** — mindestens 2 Expanding Wilds, Preis ×50 Gesamteinsatz
- **Super Hook Spin** — mindestens 4 Expanding Wilds, Preis ×1.000 Gesamteinsatz

[BELEGT über `_catalog/paperclip.md` §2 Nr. 26; im aktuellen bonustiime-Abruf **nicht**
enthalten]

**Kaufmenü — zwei widersprüchliche Fassungen** [UNSICHER]:

| Quelle | Preise |
|---|---|
| bonustiime-Abruf 08/2026 | Extra Chance ×3 · Bonus ×100 · Super Bonus ×200 · Robin Bonus ×100 |
| `_catalog/paperclip.md` (früherer bonustiime-Abruf) | Extra Chance ×3 · Bonus ×100 · Hook Spin ×50 · Super Hook Spin ×1000 |

Beide Listen führen Extra Chance ×3 und Bonus ×100. Danach gehen sie auseinander. Möglich ist,
dass das Kaufmenü mehr Kacheln hat, als eine einzelne Quelle abbildet, oder dass es zwischen
den Abrufen geändert wurde. **Nur im Spiel zu klären.**

## Paytable

Symbolwerte: **unbekannt.** Keine Quelle führt Zahlen.

Bekannt ist die **Hierarchie**, und sie ist ungewöhnlich gut dokumentiert:

```
H2   höchstes Hochsymbol   →  Wild wächst auf 2×2 / 3×3
H3                          →  +10×
H4                          →  +5×
H5   niedrigstes Hochsymbol →  +5×
```

Es gibt also mindestens **vier Hochsymbole (H2 bis H5)** und vermutlich ein **H1**, das nicht
genannt wird — möglicherweise das Rotkehlchen selbst. [UNSICHER]

Die Zählweise „H1 bis H5" von oben nach unten ist Paperclip-Konvention und taucht in mehreren
Titeln auf. Für den eigenen Bau ist sie eine brauchbare Ordnung: **Symbole werden nach Rang
benannt, nicht nach Motiv, und das Motiv wird pro Thema getauscht.** Genau die Serienlogik, die
Paperclip trägt.

Werte der Niedrigsymbole: unbekannt. → Live-Liste.

## Thema und Welt

**Quellen widersprechen sich beim Ort.**

- bonustiime nennt zugleich einen **dunklen Märchenwald** („dark fairy tale woodland tone",
  „modern Red Riding Hood-style mood") **und** einen **städtischen Dachgarten**
  („urban rooftop garden") als Rahmen der Symbole. [BELEGT als Textaussage, in sich
  widersprüchlich]
- `_catalog/paperclip.md` führt nur „dunkler Märchenwald".

Die Objektliste stützt eher den Dachgarten: **Gießkannen, Marienkäfer, Äpfel, Vasen** und das
**Rotkehlchen** als Symbole. [BELEGT] Das sind Gartenobjekte, keine Waldobjekte. Ein
Rotkehlchen auf einem Stadtdach mit Gießkannen und Vasen ergibt ein stimmiges Bild; ein
Rotkehlchen im Märchenwald mit Gießkannen nicht.

**Wahrscheinlichste Auflösung:** städtischer Dachgarten in düster-märchenhafter Anmutung.
[UNSICHER] Muss live entschieden werden.

**Figur:** das Rotkehlchen (Red Robin) als Titelfigur.

Der Titel ist ein doppeltes Wortspiel: „Red Robin" ist der Vogel, „Robin" die Serienkonstante
(nach Round Robin), und die Rotkäppchen-Anspielung liegt im Namen mit.

## Visuell — soweit aus Bildern erkennbar

**Quellenlage: nur Textbeschreibung von bonustiime. Keine eigenen Screenshots ausgewertet.**
Alles hier ist [UNSICHER].

- **Tonwert: dunkel.** „darker tones". [BELEGT als Textaussage] Der einzige Titel dieser
  Paperclip-Gruppe, der ausdrücklich dunkel ist.
- **Linie: „crisp outlines".** [BELEGT als Textaussage] **Das widerspricht dem
  Motor-Ways-Kernbefund** direkt: dort hat kein Symbol eine dunkle Kontur, getrennt wird über
  hellen Keyline plus weichen Schatten (`paperclip-motorways.md` §1). Hier nennt die Quelle
  ausdrücklich klare Konturen.

  **Das ist der schärfste offene Widerspruch der ganzen Paperclip-Gruppe.** Entweder
  - ist die Keyline-Regel themenabhängig (dunkles Thema → Kontur, helles Thema → Keyline), oder
  - meint „crisp outlines" nur „sauber abgegrenzte Formen" und nicht „dunkle Linie".

  Die zweite Lesart ist wahrscheinlicher, weil „crisp" die Schärfe beschreibt und nicht die
  Farbe. **Muss aber am Bild entschieden werden** — davon hängt ab, ob das Rezept aus
  `paperclip-motorways.md` universell ist oder nicht.
- **Palette:** unbekannt außer „dunkel" und dem namensgebenden Rot des Rotkehlchens. Bei einem
  dunklen Bild mit einem roten Titelvogel ist Rot vermutlich die einzige starke Akzentfarbe —
  dasselbe Ein-Akzentfarben-Prinzip wie bei Circle of Life und Slayers Inc.
- **Rahmen:** die Symbole sind laut Quelle „framed by an urban rooftop garden", also vom
  Schauplatz gerahmt. Ob es einen eigenen Feldrahmen gibt: unbekannt.
- **Walzenfeld:** unbekannt.
- **Logo:** unbekannt.

## QUELLEN

- bonustiime.com/slots/all-slots/red-robin/ — Raster 5×5, 15 Linien (widersprüchlich),
  RTP 96 %, Volatilität hoch, Max Win 10.000×, Einsatzspanne 0,10–1.000 €, alle drei
  Free-Game-Stufen mit Multiplikatorböden 8× und 20×, Robin Bonus mit Retrigger,
  Expanding-Wild-Mechanik mit ×2–×1.000 und Höchstwertregel, klebendes Wanderwild mit
  H2–H5-Aufladewerten, Kaufpreise, Wild-Verhalten, Objektliste und Optikbeschreibung
- slotcatalog.com — 19 Linien (widersprüchlich), Erscheinungsdatum 2026-02-23
- `references/games/_catalog/paperclip.md` §2 Nr. 26, §1.5 — Hook Spin ×50 und Super Hook Spin
  ×1000, Serieneinordnung, Fat Rabbit als Vorbild
- `references/art/_evidence/paperclip-motorways.md` — Keyline-Regel, gegen die dieser Titel
  möglicherweise verstößt

## OFFEN — was nur im laufenden Spiel zu klären ist

1. **Kontur oder Keyline?** Ein Symbol heranzoomen und nachsehen, ob es eine dunkle Linie hat
   oder einen hellen Rand mit weichem Schatten. **Das ist die wichtigste Einzelfrage dieser
   Gruppe** — davon hängt ab, ob das Motor-Ways-Rezept ein Hausstandard ist.
2. **Wald oder Dachgarten?** Der Hintergrund klärt den Widerspruch in einem Screenshot.
3. **Linienzahl:** 15 oder 19?
4. **Kaufmenü vollständig abfotografieren.** Zwei Quellen nennen verschiedene Kachelsätze.
   Stehen Bonus, Super Bonus, Robin Bonus, Hook Spin und Super Hook Spin alle nebeneinander?
5. **Die komplette Paytable**, insbesondere: gibt es ein H1, und welches Symbol ist es?
6. **Das wandernde Wild** filmen: wie wandert es — springt es, gleitet es, wählt es
   Nachbarfelder? Wie wird das Wachsen auf 2×2 und 3×3 gezeigt?
7. **Die Aufladeanzeige:** wo steht der Multiplikatorwert des Wanderwilds? Auf dem Wild? Am
   Rand? Wie wird +5× gegen +10× unterschieden — gleiche Animation, andere Zahl, oder andere
   Farbe?
8. **Robin Bonus** kaufen (×100) und protokollieren, was ihn vom normalen Bonus unterscheidet.
   Die Quellen sagen es nicht.
9. **Super Hook Spin (×1.000)** ist der teuerste bekannte Einzelspin bei Paperclip — falls im
   Menü vorhanden, kaufen und dokumentieren.
10. **Vergleich mit Round Robin** (08/25): was wurde übernommen? Bei zwei Titeln derselben
    Serie im Abstand von sechs Monaten zeigt sich, wie viel Asset-Arbeit ein Reskin kostet.
